import csv
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[3] / "scripts" / "generate_pareto.py"
SPEC = importlib.util.spec_from_file_location("generate_pareto", SCRIPT)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Unable to load the Pareto generator test module.")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ParetoGeneratorTests(unittest.TestCase):
    def test_empty_register_produces_explicit_no_data_report(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "defects.csv"
            source.write_text(
                "defect_id,title,category,severity,priority,status\n", encoding="utf-8"
            )
            output = root / "reports"
            with (
                patch.object(MODULE, "SOURCE", source),
                patch.object(MODULE, "OUTPUT", output),
            ):
                MODULE.main()
            svg = (output / "pareto.svg").read_text()
            self.assertIn("No confirmed defect data", svg)  # noqa: PT009
            with (output / "pareto.csv").open(newline="", encoding="utf-8") as stream:
                self.assertEqual(list(csv.DictReader(stream)), [])  # noqa: PT009

    def test_confirmed_rows_are_sorted_and_cumulative(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "defects.csv"
            source.write_text(
                "defect_id,title,category,severity,priority,status\n"
                "DEF-1,One,Security,High,P1,Open\n"
                "DEF-2,Two,Security,Medium,P2,Open\n"
                "DEF-3,Three,Usability,Low,P3,Open\n"
                "DEF-4,Duplicate,Usability,Low,P3,Duplicate\n",
                encoding="utf-8",
            )
            output = root / "reports"
            with (
                patch.object(MODULE, "SOURCE", source),
                patch.object(MODULE, "OUTPUT", output),
            ):
                MODULE.main()
            with (output / "pareto.csv").open(newline="", encoding="utf-8") as stream:
                rows = list(csv.DictReader(stream))
            categories = [row["category"] for row in rows]
            counts = [row["count"] for row in rows]
            cumulative = [row["cumulative_percentage"] for row in rows]
            self.assertEqual(categories, ["Security", "Usability"])  # noqa: PT009
            self.assertEqual(counts, ["2", "1"])  # noqa: PT009
            self.assertEqual(cumulative, ["66.67", "100.0"])  # noqa: PT009


if __name__ == "__main__":
    unittest.main()
