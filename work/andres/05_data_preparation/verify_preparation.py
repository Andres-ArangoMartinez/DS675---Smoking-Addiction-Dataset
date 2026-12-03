"""Independently verify a preparation export against the source CSV and proposal."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROPOSAL = HERE.parent / "04_methodology/propose_methodology.md"
OUT = ROOT / "data/processed/next_day"
SOURCE_SPEC = ROOT / "data/provenance_AI_assisted/sources.json"
PARTICIPANT, DAY, TARGET_DAY = "Participant_ID", "Day_Number", "target_day"
TARGET, ANXIETY = "Overall_Craving_Score", "Daily_Anxiety_Score"
KEY = [PARTICIPANT, TARGET_DAY]
CSV_FILES = ("features", "targets", "history_baselines", "kaggle_features")
STAGE_PERIODS = {
    "development": (("Training", "training", 2, 20), ("Model-family validation", "model_family_validation", 21, 25)),
    "test": (("Final test", "final_test", 26, 30),),
}


def require(condition, message):
    """Report a failed check even when Python assertions are disabled."""
    if not condition:
        raise ValueError(message)


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def text_digest(file):
    """Recreate the manifest's UTF-8 text fingerprint with LF line endings."""
    return hashlib.sha256(file.read_text(encoding="utf-8").encode("utf-8")).hexdigest()


def table_cells(proposal, title):
    """Read the cells of a named row in the methodology's working tables."""
    match = re.search(rf"^\|\s*{re.escape(title)}\s*\|(.*)\|\s*$", proposal, re.MULTILINE)
    require(match is not None, f"Proposal row missing: {title}")
    return [cell.strip() for cell in match[1].split("|")]


def quoted_columns(text):
    return re.findall(r"\x60([A-Za-z_][A-Za-z_0-9]*)\x60", text)


def read_source(path, nominal, last_day, participants):
    """Read through the stage's last day, retaining the source's text values."""
    buffer = io.StringIO(newline="")
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        writer = csv.DictWriter(buffer, fieldnames=reader.fieldnames)
        writer.writeheader()
        writer.writerows(row for row in reader if int(row[DAY]) <= last_day)
    buffer.seek(0)
    raw = pd.read_csv(buffer, dtype=dict.fromkeys([PARTICIPANT, *nominal], object),
                      keep_default_na=False, na_values=[""]).sort_values([PARTICIPANT, DAY])
    require(not raw.duplicated([PARTICIPANT, DAY]).any(), "Duplicate raw participant-day key")
    counts = raw.groupby(PARTICIPANT)[DAY].nunique()
    require(len(counts) == participants and counts.eq(last_day).all() and raw[DAY].between(1, last_day).all(),
            f"Expected days 1 through {last_day} for all {participants} participants")
    return raw


def load_exports(directory, manifest, stage, nominal):
    """Check the byte fingerprints and schema against the expected stage and types."""
    csv_files = (*CSV_FILES, "fold_memberships") if stage == "development" else CSV_FILES
    expected_files = {f"{name}.csv" for name in csv_files}
    if stage == "development":
        expected_files.add("training_quality.json")
    require(set(manifest["files"]) == expected_files, f"Unexpected {stage} manifest inventory")
    for name, description in manifest["files"].items():
        require(digest(directory / name) == description["sha256"], f"SHA-256 mismatch in {name}")

    tables = {}
    for name in csv_files:
        file = f"{name}.csv"
        spec = manifest["files"][file]
        dtypes = {}
        for field in spec["columns"]:
            column = field["name"]
            expected_type = "number"
            if column in (PARTICIPANT, "role", *nominal):
                expected_type = "string"
                dtypes[column] = object
            elif column in (TARGET_DAY, "origin_day", "fold", "First_Pouch_Minutes") or "_count_" in column:
                expected_type = "integer"
                dtypes[column] = "Int64"
            require(field["type"] == expected_type, f"Unexpected type for {file}.{column}: expected {expected_type}")
        observed = pd.read_csv(directory / file, dtype=dtypes, keep_default_na=False, na_values=[""])
        require(len(observed) == spec["rows"], f"Row count mismatch in {file}")
        require(list(observed) == [col["name"] for col in spec["columns"]], f"Column order mismatch in {file}")
        tables[name] = observed
    return tables


def history(raw, measure, counts):
    """Recompute lags and windows with pandas, independently of the exporter."""
    groups = raw.groupby(PARTICIPANT)[measure]
    columns = {f"{measure}_lag{lag}": groups.shift(lag) for lag in (0, 1, 2)}
    for width in (3, 7):
        rolling = groups.rolling(width, min_periods=1)
        columns[f"{measure}_mean_{width}d"] = rolling.mean().droplevel(0)
        columns[f"{measure}_std_{width}d"] = rolling.std(ddof=0).droplevel(0)
        if counts:
            columns[f"{measure}_count_{width}d"] = rolling.count().droplevel(0).fillna(0)
    return pd.DataFrame(columns, index=raw.index)


def expected_tables(raw, proposal, first, last):
    """Construct the observed labels and every predictor from separate origin and target rows."""
    profile, recent, psychology, habits = (
        quoted_columns(table_cells(proposal, name)[0])
        for name in ("Profile", "Recent history", "Psychological measurements", "Daily habits")
    )
    measures, strength = recent[:-1], recent[-1]
    origin_keys = raw[[PARTICIPANT, DAY]].rename(columns={DAY: "origin_day"})
    origin_keys.insert(1, TARGET_DAY, raw[DAY] + 1)
    eligible = raw[TARGET].notna().groupby(raw[PARTICIPANT]).cummax() & raw[DAY].between(first - 1, last - 1)
    keys = origin_keys.loc[eligible]

    # The profile is carried forward within a participant. Other daily columns use day t.
    reference = pd.concat([
        raw.groupby(PARTICIPANT)[profile].ffill(),
        *(history(raw, measure, counts=True) for measure in measures),
        raw[[strength]],
    ], axis=1)
    team = pd.concat([reference, raw[psychology], raw[habits]], axis=1)

    # Preserve the published benchmark's origin-day columns and its derived indicators.
    daily = raw.drop(columns=[PARTICIPANT, DAY, TARGET, ANXIETY]).rename(
        columns={"First_Pouch_Time": "First_Pouch_Minutes"})
    clock = pd.to_datetime(daily["First_Pouch_Minutes"], format="%H:%M")
    daily["First_Pouch_Minutes"] = 60 * clock.dt.hour + clock.dt.minute
    derived = pd.DataFrame({
        "Craving_Diurnal_Ratio": raw.Morning_Cravings_Score / (raw.Evening_Cravings_Score + 1e-6),
        "Anxiety_Diurnal_Ratio": raw.Morning_Anxiety_Score / (raw.Evening_Anxiety_Score + 1e-6),
        "Stress_x_Craving_Peak": raw.Perceived_Stress_Score * raw.Craving_Intensity_Peak,
        "Sleep_Composite": raw.Sleep_Quality_Score * raw.Sleep_Duration_Hours,
    })
    kaggle = pd.concat([daily, history(raw, TARGET, counts=False),
                       history(raw, ANXIETY, counts=False), derived], axis=1)

    craving = raw.groupby(PARTICIPANT)[TARGET]
    baselines = pd.DataFrame({
        "persistence": craving.ffill(),
        "historical_median": craving.expanding().median().droplevel(0),
    })
    outcomes = raw[[PARTICIPANT, DAY, TARGET]].rename(columns={DAY: TARGET_DAY}).dropna(subset=[TARGET])
    tables = {
        "features": keys.join(team),
        "kaggle_features": keys.join(kaggle),
        "history_baselines": keys.join(baselines),
        "targets": keys[KEY].merge(outcomes, on=KEY, validate="one_to_one"),
    }
    groups = {
        "reference": list(reference),
        "add_psychology": [*reference, *psychology],
        "add_habits": [*reference, *habits],
        "add_both": list(team),
        "kaggle_ridge": list(kaggle),
    }
    return tables, groups


def expected_folds(proposal, targets):
    """Derive memberships from the proposal's displayed day ranges and row counts."""
    number = r"([\d,]+)"
    day_range = r"(\d+)[–-](\d+)"
    pattern = rf"^\|\s*(\d+)\s*\|\s*{day_range}\s*\|\s*{number}\s*\|\s*{day_range}\s*\|\s*{number}\s*\|$"
    definitions = re.findall(pattern, proposal, re.MULTILINE)
    require(len(definitions) == 3, "Expected three chronological fold rows in the proposal")
    memberships = []
    manifest_folds = []
    for fold, first, last, fit_rows, val_first, val_last, val_rows in definitions:
        fold, first, last, fit_rows, val_first, val_last, val_rows = [
            int(value.replace(",", "")) for value in (fold, first, last, fit_rows, val_first, val_last, val_rows)
        ]
        require(last < val_first, f"Fold {fold} dates overlap")
        for role, start, end, count in (("fit", first, last, fit_rows),
                                        ("validation", val_first, val_last, val_rows)):
            selected = targets.loc[targets[TARGET_DAY].between(start, end), KEY].copy()
            require(len(selected) == count, f"Fold {fold} {role} count differs from the proposal")
            memberships.append(selected.assign(fold=fold, role=role)[["fold", "role", *KEY]])
        manifest_folds.append({
            "fold": fold, "fit_target_days": [first, last], "fit_rows": fit_rows,
            "validation_target_days": [val_first, val_last], "validation_rows": val_rows,
        })
    return pd.concat(memberships, ignore_index=True), manifest_folds


def compare_table(actual, expected, name):
    """Match exact keys and values, allowing for floating-point window arithmetic."""
    order = ["fold", "role", TARGET_DAY, PARTICIPANT] if name == "fold_memberships" else [TARGET_DAY, PARTICIPANT]
    require(not actual.duplicated(order).any(), f"Duplicate keys in {name}")
    actual = actual.sort_values(order).reset_index(drop=True)
    expected = expected.sort_values(order).reset_index(drop=True)
    pd.testing.assert_frame_equal(actual[order], expected[order], check_dtype=False, check_exact=True,
                                  obj=f"{name} keys")
    pd.testing.assert_frame_equal(
        actual, expected,
        check_dtype=False, check_exact=False, atol=1e-7, rtol=1e-10, obj=name,
    )


def verify_quality(quality, tables):
    """Check reported quantiles and missing values using pandas summaries."""
    require(quality["target_days"] == [2, 20], "Unexpected dates in the training quality report")
    for name in ("features", "kaggle_features"):
        table = tables[name].loc[lambda frame: frame[TARGET_DAY].between(2, 20)]
        stats = quality["predictors_before_imputation"][name]
        inputs = table.drop(columns=[*KEY, "origin_day"])
        require(len(table) == stats["forecastable_rows"], f"Unexpected quality-report cohort for {name}")
        require(set(inputs) == set(stats["summary"]), f"Unexpected quality-report columns for {name}")
        missing = inputs.isna().groupby(table[TARGET_DAY]).sum()
        require(missing.rename(index=str).to_dict("index") == stats["missing_by_target_day"],
                f"Daily missingness differs in the report for {name}")
        for feature, summary in stats["summary"].items():
            values = inputs[feature].dropna()
            require(len(values) == summary["observed"], f"Observed count differs for {name}.{feature}")
            if "categories" in summary:
                require(values.value_counts().to_dict() == summary["categories"],
                        f"Category counts differ for {name}.{feature}")
            elif len(values):
                np.testing.assert_allclose(values.quantile([0, .25, .5, .75, 1]),
                                           [summary[field] for field in ("min", "q1", "median", "q3", "max")],
                                           rtol=1e-10, atol=1e-7, err_msg=f"{name}.{feature}")


def verify(directory, stage="development"):
    """Compare a stage export with the current proposal and pinned raw file."""
    proposal = PROPOSAL.read_text(encoding="utf-8")
    manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    source = json.loads(SOURCE_SPEC.read_text(encoding="utf-8"))["csv"]
    periods = STAGE_PERIODS[stage]
    first, last = periods[0][2], periods[-1][3]
    require(manifest["stage"] == stage and manifest["target_days"] == [first, last],
            f"Expected {stage} target days {first}–{last}")
    require(manifest["forecast_key"] == KEY and manifest["prediction_horizon_days"] == 1,
            "Unexpected forecast key or horizon")
    require(manifest["source_csv"] == source["path"]
            and digest(ROOT / source["path"]) == manifest["source_sha256"] == source["sha256"],
            "Source fingerprint differs from the pinned dataset")
    require(manifest.get("text_hash_format") == "utf-8-lf"
            and manifest["protocol"] == PROPOSAL.relative_to(ROOT).as_posix()
            and text_digest(PROPOSAL) == manifest["protocol_sha256"]
            and text_digest(HERE / "prepare.py") == manifest["preparation_sha256"],
            "Regenerate with the current proposal and preparation script")

    nominal = quoted_columns(table_cells(proposal, "31 daily measurements")[0].split("Treat ")[1])
    raw = read_source(ROOT / source["path"], nominal, last, source["participants"])
    tables = load_exports(directory, manifest, stage, nominal)
    expected, groups = expected_tables(raw, proposal, first, last)
    fold_definitions = []
    if stage == "development":
        expected["fold_memberships"], fold_definitions = expected_folds(proposal, expected["targets"])
    require(manifest["predictor_groups"] == groups, "Predictor lists differ from the proposal")
    require(manifest["counts"]["folds"] == fold_definitions, "Manifest fold details differ from the proposal")
    forecast_counts = expected["features"][TARGET_DAY].value_counts()
    outcome_counts = expected["targets"][TARGET_DAY].value_counts()
    daily = {str(day): {
        "candidate_rows": source["participants"],
        "forecastable_rows": int(forecast_counts.get(day, 0)),
        "observed_targets": int(outcome_counts.get(day, 0)),
    } for day in range(first, last + 1)}
    require(daily == manifest["counts"]["daily"], "Manifest daily counts differ from the reconstructed data")
    for phase, period, start, end in periods:
        cells = table_cells(proposal, phase)
        phase_counts = {field: sum(daily[str(day)][field] for day in range(start, end + 1))
                        for field in daily[str(start)]}
        require(tuple(int(cells[i].replace(",", "")) for i in (1, 3, 5)) == tuple(phase_counts.values()),
                f"Cohort totals differ from the proposal for {phase}")
        require(manifest["counts"]["periods"][period] == phase_counts,
                f"Manifest cohort totals differ for {phase}")
    for name, table in expected.items():
        compare_table(tables[name], table, name)
    validation_count = 0
    if stage == "development":
        verify_quality(json.loads((directory / "training_quality.json").read_bytes()), tables)
        folds = expected["fold_memberships"]
        validation = folds.loc[folds.role.eq("validation"), KEY]
        require(not validation.duplicated().any(), "Expected distinct validation keys in the pooled folds")
        validation_count = len(validation)
    require(validation_count == manifest["counts"]["pooled_inner_validation_rows"],
            "Unexpected pooled validation count")
    return len(tables["features"]), len(tables["targets"]), validation_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=tuple(STAGE_PERIODS), default="development")
    parser.add_argument("--directory", type=Path, help="Override the export directory for this stage.")
    args = parser.parse_args()
    try:
        forecasts, outcomes, validation = verify(args.directory or OUT / args.stage, args.stage)
    except (AssertionError, KeyError, OSError, ValueError) as exc:
        parser.exit(1, f"Verification failed: {exc}\n")
    print(f"Verified {args.stage}: {forecasts:,} forecast keys and {outcomes:,} observed outcomes.")
    print("Predictors, outcomes, and historical baselines matched the source and proposal.")
    if args.stage == "development":
        print(f"Training summaries and {validation:,} validation keys matched.")


if __name__ == "__main__":
    main()
