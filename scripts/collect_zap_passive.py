"""Wait for ZAP passive scanning to finish and export evidence reports."""

from __future__ import annotations

import json
import logging
import os
import time
import urllib.parse
import urllib.request
from pathlib import Path

ZAP = os.environ.get("ZAP_API_URL", "http://127.0.0.1:8080")
API_KEY = os.environ["ZAP_API_KEY"]
TARGET = os.environ.get("ZAP_TARGET", "http://127.0.0.1:8000")
OUTPUT = Path("reports/zap")
LOGGER = logging.getLogger(__name__)


def api(path: str, params: dict[str, str] | None = None) -> bytes:
    query = {"apikey": API_KEY, **(params or {})}
    url = f"{ZAP}{path}?{urllib.parse.urlencode(query)}"
    if urllib.parse.urlsplit(url).scheme not in {"http", "https"}:
        raise ValueError("ZAP API URL must use HTTP or HTTPS.")
    request = urllib.request.Request(url, headers={"Accept": "application/json"})  # noqa: S310
    with urllib.request.urlopen(request, timeout=30) as response:  # noqa: S310
        return response.read()


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + 240
    remaining = None
    while time.monotonic() < deadline:
        payload = json.loads(api("/JSON/pscan/view/recordsToScan/"))
        remaining = int(payload.get("recordsToScan", 0))
        if remaining == 0:
            break
        time.sleep(3)
    else:
        raise SystemExit(
            f"ZAP passive scan did not drain before timeout; recordsToScan={remaining}"
        )
    alerts = json.loads(
        api(
            "/JSON/core/view/alerts/",
            {"baseurl": TARGET, "start": "0", "count": "9999"},
        )
    )
    (OUTPUT / "alerts.json").write_text(json.dumps(alerts, indent=2), encoding="utf-8")
    (OUTPUT / "report.html").write_bytes(api("/OTHER/core/other/htmlreport/"))
    version = json.loads(api("/JSON/core/view/version/"))
    summary = {
        "target": TARGET,
        "zap_version": version.get("version"),
        "passive_records_remaining": remaining,
        "alert_count": len(alerts.get("alerts", [])),
        "alerts_by_risk": {},
        "scan_type": "passive-only",
        "active_scan_executed": False,
    }
    for alert in alerts.get("alerts", []):
        risk = alert.get("risk", "Unknown")
        summary["alerts_by_risk"][risk] = summary["alerts_by_risk"].get(risk, 0) + 1
    (OUTPUT / "summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )
    LOGGER.info("%s", json.dumps(summary, indent=2))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
