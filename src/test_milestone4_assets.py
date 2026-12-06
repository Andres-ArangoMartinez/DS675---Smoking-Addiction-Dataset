"""Check that the committed report tables match the experiment records."""

import tempfile
import unittest
from pathlib import Path

from build_milestone4_assets import ROOT, build, keyed


class ReportTableTests(unittest.TestCase):
    def test_tables_regenerate_from_archived_runs(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            build(output)
            recorded = ROOT / "results/tables"
            for name in (
                "milestone4_test_metrics.tex",
                "milestone4_test_differences.tex",
                "milestone4_paired_test_metrics.tex",
                "milestone4_paired_test_contrasts.tex",
            ):
                with self.subTest(table=name):
                    self.assertEqual((recorded / name).read_text(encoding="utf-8"),
                                     (output / "tables" / name).read_text(encoding="utf-8"))

    def test_keyed_rows_reject_duplicate_methods(self):
        with self.assertRaises(ValueError):
            keyed([{"method": "ridge"}, {"method": "ridge"}], "method", ("ridge",))

    def test_keyed_rows_reject_missing_methods(self):
        with self.assertRaises(ValueError):
            keyed([{"method": "ridge"}], "method", ("ridge", "median"))


if __name__ == "__main__":
    unittest.main()
