import csv
import hashlib
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import prepare


def example_panel():
    measurements = {
        *prepare.PROFILE, *prepare.HISTORY_SERIES, *prepare.PSYCHOLOGY, *prepare.HABITS,
        prepare.POUCH_STRENGTH, prepare.CLOCK, *prepare.CATEGORICAL,
        *(field for _, left, right in prepare.ENGINEERED for field in (left, right)),
        "Afternoon_Cravings_Score", "Craving_Duration_Minutes", "Longest_Nicotine_Free_Period_Hours",
        "Time_Since_Last_Pouch_Minutes", "Work_Or_Study_Hours",
    }
    row = dict.fromkeys(sorted(measurements), 2.0)
    row.update({column: "Category" for column in prepare.CATEGORICAL})
    row.update(dict.fromkeys(prepare.BINARY_FIELDS, "No"))
    row[prepare.CLOCK] = 315
    columns = (prepare.ID, prepare.DAY, *row)
    panel = {
        participant: {day: row.copy() for day in range(1, 31)}
        for participant in ("A", "B")
    }
    for day, craving in enumerate((2.0, None, 4.0, 0.0), 1):
        panel["A"][day][prepare.TARGET] = craving
    panel["A"][2]["Age_Group"] = None
    panel["A"][1]["Age_Group"] = "18-24"
    panel["B"][1][prepare.TARGET] = 8.0
    return panel, columns


def row_at(table, participant, day):
    return next(row for row in table if (row[prepare.ID], row["target_day"]) == (participant, day))


class PreparationTests(unittest.TestCase):
    def test_exact_lags_preserve_missingness_and_participant_boundaries(self):
        panel, columns = example_panel()
        tables = prepare.prepare_tables(panel, columns, "development")
        a4 = row_at(tables["features"], "A", 4)
        target = prepare.TARGET
        self.assertEqual((a4[f"{target}_lag0"], a4[f"{target}_lag1"], a4[f"{target}_lag2"]),
                         (4.0, None, 2.0))
        self.assertEqual((a4[f"{target}_mean_3d"], a4[f"{target}_std_3d"], a4[f"{target}_count_3d"]),
                         (3.0, 1.0, 2))
        a3 = row_at(tables["features"], "A", 3)
        self.assertEqual(a3["Age_Group"], "18-24")
        b2 = row_at(tables["features"], "B", 2)
        self.assertEqual((b2[f"{target}_mean_3d"], b2[f"{target}_std_3d"], b2[f"{target}_lag1"]),
                         (8.0, 0.0, None))
        self.assertEqual(row_at(tables["targets"], "A", 4)[target], 0.0)
        self.assertFalse(any(row[prepare.ID] == "A" and row["target_day"] == 2 for row in tables["targets"]))
        a4_baseline = row_at(tables["history_baselines"], "A", 4)
        self.assertEqual((a4_baseline["persistence"], a4_baseline["historical_median"]), (4.0, 3.0))

    def test_future_change_affects_label_but_not_inputs_or_other_participant(self):
        def relevant(row):
            return row[prepare.ID] == "B" or row["target_day"] <= 4

        panel, columns = example_panel()
        before = prepare.prepare_tables(panel, columns, "development")
        panel["A"][4][prepare.TARGET] = None
        panel["A"][4]["Mood_Score"] = 10
        after = prepare.prepare_tables(panel, columns, "development")
        for name in ("features", "history_baselines", "kaggle_features"):
            self.assertEqual([r for r in before[name] if relevant(r)], [r for r in after[name] if relevant(r)])
        self.assertTrue(any(r[prepare.ID] == "A" and r["target_day"] == 4 for r in before["targets"]))
        self.assertFalse(any(r[prepare.ID] == "A" and r["target_day"] == 4 for r in after["targets"]))

    def test_fold_roles_use_observed_targets_and_chronological_ranges(self):
        panel, columns = example_panel()
        panel["A"][11][prepare.TARGET] = None
        tables = prepare.prepare_tables(panel, columns, "development")
        rows = tables["fold_memberships"]
        self.assertFalse(any(r[prepare.ID] == "A" and r["target_day"] == 11 for r in rows))
        self.assertTrue(any(r[prepare.ID] == "B" and r["target_day"] == 11 and r["fold"] == 1
                            and r["role"] == "validation" for r in rows))
        self.assertTrue(any(r[prepare.ID] == "B" and r["target_day"] == 11 and r["fold"] == 2
                            and r["role"] == "fit" for r in rows))
        self.assertTrue(all(r["target_day"] <= 20 for r in rows))

    def test_explicit_test_stage_can_use_prior_completed_test_day(self):
        panel, columns = example_panel()
        panel["A"][25][prepare.TARGET] = 2.0
        panel["A"][26][prepare.TARGET] = 9.0
        tables = prepare.prepare_tables(panel, columns, "test")
        self.assertNotIn("fold_memberships", tables)
        self.assertEqual({r["target_day"] for r in tables["features"]}, set(range(26, 31)))
        before, after = (row_at(tables["features"], "A", day) for day in (26, 27))
        self.assertEqual((before[f"{prepare.TARGET}_lag0"], after[f"{prepare.TARGET}_lag0"]), (2.0, 9.0))
        kaggle = row_at(tables["kaggle_features"], "A", 26)
        self.assertEqual(kaggle[prepare.MINUTES], 315)
        self.assertAlmostEqual(kaggle["Craving_Diurnal_Ratio"], 2 / (2 + 1e-6))
        self.assertEqual(kaggle["Sleep_Composite"], 4.0)
        self.assertNotIn(prepare.TARGET, kaggle)
        self.assertNotIn(f"{prepare.TARGET}_count_3d", kaggle)

    def test_export_is_idempotent_and_preserves_existing_output(self):
        tables = {"features": [{prepare.ID: "A", "target_day": 26, "origin_day": 25}]}
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            destination, action = prepare.export_tables(root, "test", tables, {"stage": "test"})
            self.assertEqual(action, "created")
            original = (destination / "features.csv").read_bytes()
            self.assertEqual(prepare.export_tables(root, "test", tables, {"stage": "test"})[1],
                             "verified existing output")
            updated = {"features": [{prepare.ID: "A", "target_day": 27, "origin_day": 26}]}
            with self.assertRaisesRegex(ValueError, "Different output already exists"):
                prepare.export_tables(root, "test", updated, {"stage": "test"})
            self.assertEqual((destination / "features.csv").read_bytes(), original)

    def test_text_fingerprints_ignore_checkout_line_endings(self):
        with TemporaryDirectory() as temporary:
            path = Path(temporary) / "protocol.md"
            path.write_bytes(b"First line\nSecond line\n")
            expected = prepare.text_digest(path)
            path.write_bytes(b"First line\r\nSecond line\r\n")
            self.assertEqual(prepare.text_digest(path), expected)
            path.write_bytes(b"Different line\r\nSecond line\r\n")
            self.assertNotEqual(prepare.text_digest(path), expected)

    def test_independent_verifier_checks_synthetic_final_export(self):
        import verify_preparation

        panel, columns = example_panel()
        panel["A"][26][prepare.TARGET] = None
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "fixture.csv"
            with source.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=columns)
                writer.writeheader()
                for participant, days in panel.items():
                    for day, values in days.items():
                        writer.writerow({
                            prepare.ID: participant, prepare.DAY: day, **values, prepare.CLOCK: "05:15",
                        })
            spec = {
                "path": source.name, "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                "participants": 2, "days_per_participant": list(range(1, 31)), "columns": len(columns),
            }
            source_spec = root / "sources.json"
            prepare.write_json(source_spec, {"csv": spec})
            proposal = root / "proposal.md"
            fixture_proposal = re.sub(
                r"^\| Final test \|.*$", "| Final test | 26–30 | 10 | 0 | 10 | 1 | 9 |",
                prepare.PROTOCOL.read_text(encoding="utf-8"), flags=re.MULTILINE,
            )
            proposal.write_text(fixture_proposal, encoding="utf-8")
            script = Path(prepare.__file__)
            tables = prepare.prepare_tables(panel, columns, "test")
            with patch.dict(prepare.EXPECTED_COUNTS, {"final_test": (10, 10, 9)}):
                counts = prepare.validate_tables(tables, "test", 2)
            manifest = {
                "stage": "test", "target_days": [26, 30], "forecast_key": prepare.KEY,
                "prediction_horizon_days": 1, "source_csv": spec["path"], "source_sha256": spec["sha256"],
                "protocol": proposal.name, "protocol_sha256": prepare.text_digest(proposal),
                "preparation_sha256": prepare.text_digest(script), "text_hash_format": "utf-8-lf",
                "predictor_groups": prepare.predictor_lists(tables), "counts": counts,
            }
            destination, _ = prepare.export_tables(root, "test", tables, manifest)
            with patch.multiple(verify_preparation, ROOT=root, PROPOSAL=proposal, SOURCE_SPEC=source_spec):
                self.assertEqual(verify_preparation.verify(destination, "test"), (10, 9, 0))
                # A correct file hash alone does not validate an incorrect column type.
                exported = destination / "manifest.json"
                metadata = json.loads(exported.read_bytes())
                metadata["files"]["features.csv"]["columns"][1]["type"] = "number"
                prepare.write_json(exported, metadata)
                with self.assertRaisesRegex(ValueError, "Unexpected type for features.csv.target_day"):
                    verify_preparation.verify(destination, "test")


if __name__ == "__main__":
    unittest.main()
