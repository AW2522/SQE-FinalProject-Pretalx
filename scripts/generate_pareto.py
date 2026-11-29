"""Generate Pareto CSV and SVG from confirmed rows in the defect register."""

from __future__ import annotations

import csv
import logging
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "defect-register.csv"
OUTPUT = ROOT / "reports" / "defects"
LOGGER = logging.getLogger(__name__)


def read_categories() -> Counter[str]:
    with SOURCE.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or "category" not in reader.fieldnames:
            raise SystemExit("Defect register must contain a category column.")
        counts: Counter[str] = Counter()
        for row in reader:
            defect_id = (row.get("defect_id") or "").strip()
            category = (row.get("category") or "").strip()
            status = (row.get("status") or "").strip().lower()
            if defect_id and category and status not in {"rejected", "duplicate"}:
                counts[category] += 1
        return counts


def main() -> None:
    counts = read_categories()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    total = sum(counts.values())
    rows = []
    cumulative = 0
    for category, count in counts.most_common():
        cumulative += count
        rows.append(
            {
                "category": category,
                "count": count,
                "percentage": round(count / total * 100, 2) if total else 0,
                "cumulative_percentage": (
                    round(cumulative / total * 100, 2)
                    if total
                    else 0
                ),
            }
        )

    with (OUTPUT / "pareto.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=["category", "count", "percentage", "cumulative_percentage"],
        )
        writer.writeheader()
        writer.writerows(rows)

    if not rows:
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="800" height="180">'
            '<rect width="100%" height="100%" fill="white"/>'
            '<text x="400" y="90" text-anchor="middle" font-size="20">'
            "No confirmed defect data available</text></svg>"
        )
    else:
        width, height = 900, 520
        left, top, chart_w, chart_h = 90, 55, 740, 360
        max_count = max(item["count"] for item in rows) or 1
        slot = chart_w / len(rows)
        bars = []
        points = []
        for index, item in enumerate(rows):
            x = left + index * slot + slot * 0.18
            bar_w = slot * 0.64
            bar_h = item["count"] / max_count * chart_h
            y = top + chart_h - bar_h
            bars.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" '
                f'height="{bar_h:.1f}" fill="#4779a8"/>'
                f'<text x="{x + bar_w / 2:.1f}" y="{y - 8:.1f}" '
                f'text-anchor="middle" font-size="13">{item["count"]}</text>'
                f'<text x="{x + bar_w / 2:.1f}" y="{top + chart_h + 24}" '
                f'text-anchor="middle" font-size="12">{escape(item["category"])}</text>'
            )
            points.append(
                f"{x + bar_w / 2:.1f},"
                f"{top + chart_h - item['cumulative_percentage'] / 100 * chart_h:.1f}"
            )
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">'
            '<rect width="100%" height="100%" fill="white"/>'
            '<text x="450" y="28" text-anchor="middle" font-size="20">Defect Pareto Analysis</text>'
            f'<line x1="{left}" y1="{top + chart_h}" x2="{left + chart_w}" y2="{top + chart_h}" stroke="#333"/>'
            f"{''.join(bars)}"
            f'<polyline points="{" ".join(points)}" fill="none" stroke="#d97706" stroke-width="3"/>'
            '<text x="450" y="500" text-anchor="middle" font-size="13">'
            "Category (counts and cumulative percentage)</text>"
            "</svg>"
        )
    (OUTPUT / "pareto.svg").write_text(svg, encoding="utf-8")
    LOGGER.info("Processed %s confirmed defect record(s).", total)
    LOGGER.info("CSV: %s", OUTPUT / "pareto.csv")
    LOGGER.info("SVG: %s", OUTPUT / "pareto.svg")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
