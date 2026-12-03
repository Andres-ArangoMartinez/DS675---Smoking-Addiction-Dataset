"""Build the cutoff-safe next-day dataset defined by the Milestone 4 proposal."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path
from statistics import fmean, median, pstdev, quantiles

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE_SPEC = ROOT / "data/provenance_AI_assisted/sources.json"
PROTOCOL = HERE.parent / "04_methodology/propose_methodology.md"
OUTPUT_ROOT = ROOT / "data/processed/next_day"

ID = "Participant_ID"
DAY = "Day_Number"
TARGET = "Overall_Craving_Score"
ANXIETY = "Daily_Anxiety_Score"
KEY = (ID, "target_day")
FEATURE_KEYS = (*KEY, "origin_day")
CLOCK = "First_Pouch_Time"
MINUTES = "First_Pouch_Minutes"
PROFILE = ("Age_Group", "Gender", "Occupation_Status", "Nicotine_Use_Duration_Months")
PSYCHOLOGY = (ANXIETY, "Perceived_Stress_Score", "Mood_Score", "Irritability_Score", "Restlessness_Score")
HABITS = (
    "Sleep_Duration_Hours", "Sleep_Quality_Score", "Caffeine_Intake_mg",
    "Exercise_Minutes", "Screen_Time_Hours", "Social_Interaction_Hours",
)
BINARY_FIELDS = ("Attempted_To_Resist_Craving", "Successfully_Resisted", "Major_Stress_Event_Today")
CATEGORICAL = (*PROFILE[:3], "Craving_Triggers", *BINARY_FIELDS)
POUCHES = "Pouches_Per_Day"
POUCH_STRENGTH = "Pouch_Strength_mg"
HISTORY_SERIES = (TARGET, POUCHES)
KAGGLE_SERIES = (TARGET, ANXIETY)
LAGS = (0, 1, 2)
WINDOWS = (3, 7)
ENGINEERED = (
    ("Craving_Diurnal_Ratio", "Morning_Cravings_Score", "Evening_Cravings_Score"),
    ("Anxiety_Diurnal_Ratio", "Morning_Anxiety_Score", "Evening_Anxiety_Score"),
    ("Stress_x_Craving_Peak", "Perceived_Stress_Score", "Craving_Intensity_Peak"),
    ("Sleep_Composite", "Sleep_Quality_Score", "Sleep_Duration_Hours"),
)

FOLDS = ((2, 10, 11, 13), (2, 13, 14, 16), (2, 16, 17, 20))
PERIODS = {"training": (2, 20), "model_family_validation": (21, 25), "final_test": (26, 30)}
STAGES = {"development": (2, 25), "test": (26, 30)}
EXPECTED_COUNTS = {
    "training": (19_000, 18_990, 18_789),
    "model_family_validation": (5_000, 5_000, 4_932),
    "final_test": (5_000, 5_000, 4_930),
}
EXPECTED_FOLD_COUNTS = ((8_901, 2_964), (11_865, 2_960), (14_825, 3_964))


def read_source(path, spec, last_day):
    """Verify the source and parse only the daily measurements needed for this stage."""
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != spec["sha256"]:
        raise ValueError(f"Source SHA-256 differs from the verified Kaggle CSV: {path}")

    reader = csv.DictReader(io.StringIO(raw.decode("utf-8"), newline=""))
    columns = reader.fieldnames or []
    if len(columns) != spec["columns"] or len(set(columns)) != len(columns):
        raise ValueError("Unexpected source columns")
    required = {
        ID, DAY, TARGET, CLOCK, *PROFILE, *PSYCHOLOGY, *HABITS, *CATEGORICAL,
        POUCHES, POUCH_STRENGTH, *(field for _, left, right in ENGINEERED for field in (left, right)),
    }
    if missing := required - set(columns):
        raise ValueError(f"Missing source columns: {', '.join(sorted(missing))}")

    panel = {}
    last_source_day = max(spec["days_per_participant"])
    for raw_row in reader:
        if None in raw_row or None in raw_row.values():
            raise ValueError(f"Invalid CSV row width at line {reader.line_num}")
        participant, day = raw_row[ID], int(raw_row[DAY])
        if not participant or not 1 <= day <= last_source_day:
            raise ValueError(f"Invalid participant/day at line {reader.line_num}")
        if day > last_day:
            # Development uses records through day 25.
            continue
        days = panel.setdefault(participant, {})
        if day in days:
            raise ValueError(f"Duplicate participant-day: {(participant, day)}")
        try:
            days[day] = {
                column: parse_value(column, raw_row[column])
                for column in columns if column not in (ID, DAY)
            }
        except ValueError as exc:
            raise ValueError(f"Invalid value for {(participant, day)}: {exc}") from exc

    expected_days = set(range(1, last_day + 1))
    if len(panel) != spec["participants"] or any(set(days) != expected_days for days in panel.values()):
        raise ValueError(f"Expected {spec['participants']} participants with all days 1–{last_day}")
    return panel, columns


def parse_value(column, text):
    """Distinguish missing cells, nominal categories, clock times, and numbers."""
    value = text.strip()
    if not value:
        return None
    if column in BINARY_FIELDS and value not in ("Yes", "No"):
        raise ValueError(f"{column} must be Yes, No, or missing")
    if column in CATEGORICAL:
        return value
    if column == CLOCK:
        if not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", value, flags=re.ASCII):
            raise ValueError(f"{column} must be a 24-hour HH:MM time")
        hour, minute = map(int, value.split(":"))
        return hour * 60 + minute
    number = float(value)
    is_score = column.endswith("_Score") or column == "Craving_Intensity_Peak"
    if not math.isfinite(number) or number < 0 or (is_score and number > 10):
        raise ValueError(f"{column} is out of range: {value}")
    return number


def history_features(days, origin, measures, include_counts):
    """Compute exact-day lags and trailing statistics for one participant."""
    features = {}
    for measure in measures:
        for lag in LAGS:
            features[f"{measure}_lag{lag}"] = days.get(origin - lag, {}).get(measure)
        for width in WINDOWS:
            # Missing values stay in their day positions and are skipped in the statistics.
            observed = [
                value for day in range(max(1, origin - width + 1), origin + 1)
                if (value := days[day][measure]) is not None
            ]
            features[f"{measure}_mean_{width}d"] = fmean(observed) if observed else None
            features[f"{measure}_std_{width}d"] = pstdev(observed) if observed else None
            if include_counts:
                features[f"{measure}_count_{width}d"] = len(observed)
    return features


def team_features(days, origin):
    """Create the four predictor blocks defined by the proposed team comparison."""
    today = days[origin]
    profile = {
        field: next(
            (days[day][field] for day in range(origin, 0, -1) if days[day][field] is not None),
            None,
        )
        for field in PROFILE
    }
    return {
        **profile,
        **history_features(days, origin, HISTORY_SERIES, include_counts=True),
        POUCH_STRENGTH: today[POUCH_STRENGTH],
        **{field: today[field] for field in (*PSYCHOLOGY, *HABITS)},
    }


def kaggle_features(days, origin, columns):
    """Adapt the published Kaggle feature blocks to the previous day's cutoff."""
    today = days[origin]
    features = {
        MINUTES if field == CLOCK else field: today[field]
        for field in columns if field not in (ID, DAY, TARGET, ANXIETY)
    }
    features.update(history_features(days, origin, KAGGLE_SERIES, include_counts=False))
    for name, left, right in ENGINEERED:
        a, b = today[left], today[right]
        if a is None or b is None:
            features[name] = None
        elif name.endswith("_Ratio"):
            features[name] = a / (b + 1e-6)
        else:
            features[name] = a * b
    return features


def prepare_tables(panel, columns, stage):
    """Keep forecastable feature rows and observed targets in separate keyed tables."""
    first, last = STAGES[stage]
    tables = {name: [] for name in ("features", "targets", "history_baselines", "kaggle_features")}
    participants = sorted(panel)
    for day in range(first, last + 1):
        origin = day - 1
        for participant in participants:
            days = panel[participant]
            history = [
                score for index in range(1, origin + 1)
                if (score := days[index][TARGET]) is not None
            ]
            if not history:
                continue
            key = {ID: participant, "target_day": day}
            forecast = {**key, "origin_day": origin}
            tables["features"].append({**forecast, **team_features(days, origin)})
            tables["kaggle_features"].append({**forecast, **kaggle_features(days, origin, columns)})
            tables["history_baselines"].append({
                **forecast, "persistence": history[-1], "historical_median": median(history),
            })
            # Read the next-day outcome only for the label table after building the inputs.
            if (observed := days[day][TARGET]) is not None:
                tables["targets"].append({**key, TARGET: observed})

    if stage == "development":
        tables["fold_memberships"] = [
            {"fold": number, "role": role, **{field: target[field] for field in KEY}}
            for number, (fit_start, fit_end, val_start, val_end) in enumerate(FOLDS, 1)
            for role, lower, upper in (("fit", fit_start, fit_end), ("validation", val_start, val_end))
            for target in tables["targets"] if lower <= target["target_day"] <= upper
        ]
    return tables


def validate_tables(tables, stage, participant_count):
    """Verify key relationships, protocol cohort counts, and chronological folds."""
    def forecast_keys(rows):
        keys = {(row[ID], row["target_day"]) for row in rows}
        if len(keys) != len(rows):
            raise ValueError("Duplicate forecast key in a working table")
        return keys

    keys = forecast_keys(tables["features"])
    for table in ("features", "history_baselines", "kaggle_features"):
        if forecast_keys(tables[table]) != keys:
            raise ValueError(f"Forecast keys differ in {table}.csv")
        if any(row["origin_day"] != row["target_day"] - 1 for row in tables[table]):
            raise ValueError(f"Invalid date alignment in {table}.csv")
    targets = forecast_keys(tables["targets"])
    if not targets <= keys or any(row[TARGET] is None for row in tables["targets"]):
        raise ValueError("Scoring keys must have forecast inputs and observed labels")

    first, last = STAGES[stage]
    issued, observed = Counter(day for _, day in keys), Counter(day for _, day in targets)
    daily_counts = {
        day: {
            "candidate_rows": participant_count,
            "forecastable_rows": issued[day],
            "observed_targets": observed[day],
        }
        for day in range(first, last + 1)
    }
    period_counts = {}
    for period, (start, end) in PERIODS.items():
        if first <= start <= end <= last:
            summary = {field: sum(daily_counts[d][field] for d in range(start, end + 1))
                       for field in daily_counts[start]}
            if tuple(summary.values()) != EXPECTED_COUNTS[period]:
                raise ValueError(f"Unexpected {period} cohort: {summary}")
            period_counts[period] = summary

    memberships = tables.get("fold_memberships", [])
    fold_counts = []
    validation_keys = set()
    for number, (fit_start, fit_end, val_start, val_end) in enumerate(FOLDS, 1):
        if stage != "development":
            break
        fit = forecast_keys([r for r in memberships if r["fold"] == number and r["role"] == "fit"])
        validation = forecast_keys([r for r in memberships if r["fold"] == number and r["role"] == "validation"])
        expected_fit = {(pid, day) for pid, day in targets if fit_start <= day <= fit_end}
        expected_val = {(pid, day) for pid, day in targets if val_start <= day <= val_end}
        if fit_end >= val_start or validation & validation_keys or fit != expected_fit or validation != expected_val:
            raise ValueError(f"Fold {number} has invalid membership")
        if (len(fit), len(validation)) != EXPECTED_FOLD_COUNTS[number - 1]:
            raise ValueError(f"Unexpected counts in fold {number}")
        validation_keys.update(validation)
        fold_counts.append({
            "fold": number, "fit_target_days": [fit_start, fit_end], "fit_rows": len(fit),
            "validation_target_days": [val_start, val_end], "validation_rows": len(validation),
        })
    return {"daily": daily_counts, "periods": period_counts, "folds": fold_counts,
            "pooled_inner_validation_rows": len(validation_keys)}


def predictor_lists(tables):
    """Record the ordered columns accepted by each model variant."""
    full = tuple(field for field in tables["features"][0] if field not in FEATURE_KEYS)
    reference = tuple(field for field in full if field not in (*PSYCHOLOGY, *HABITS))
    kaggle = tuple(field for field in tables["kaggle_features"][0] if field not in FEATURE_KEYS)
    groups = {
        "reference": reference,
        "add_psychology": (*reference, *PSYCHOLOGY),
        "add_habits": (*reference, *HABITS),
        "add_both": full,
        "kaggle_ridge": kaggle,
    }
    if tuple(map(len, groups.values())) != (23, 28, 29, 34, 49):
        raise ValueError("Predictor widths do not match the methodology")
    return groups


def column_type(column):
    """Describe how to read identifiers, categories, day counts, and measurements."""
    if column in (ID, "role", *CATEGORICAL):
        return "string"
    if column in ("fold", "target_day", "origin_day", MINUTES) or "_count_" in column:
        return "integer"
    return "number"


def training_quality(tables):
    """Describe pre-imputation forecast inputs for target days 2–20."""
    report = {}
    for table in ("features", "kaggle_features"):
        rows = [row for row in tables[table] if row["target_day"] <= 20]
        missing_by_day = {
            day: {column: 0 for column in rows[0] if column not in FEATURE_KEYS}
            for day in range(2, 21)
        }
        values = {column: [] for column in missing_by_day[2]}
        for row in rows:
            for column in values:
                if row[column] is None:
                    missing_by_day[row["target_day"]][column] += 1
                else:
                    values[column].append(row[column])
        summary = {}
        for column, observed in values.items():
            if column_type(column) == "string":
                summary[column] = {"observed": len(observed), "categories": dict(sorted(Counter(observed).items()))}
            elif observed:
                lower, middle, upper = quantiles(observed, n=4, method="inclusive") if len(observed) > 1 else observed * 3
                summary[column] = {
                    "observed": len(observed), "min": min(observed), "q1": lower,
                    "median": middle, "q3": upper, "max": max(observed),
                }
            else:
                summary[column] = {"observed": 0}
        report[table] = {"forecastable_rows": len(rows), "summary": summary, "missing_by_target_day": missing_by_day}
    return {"target_days": [2, 20], "predictors_before_imputation": report}


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
                    encoding="utf-8", newline="\n")


def text_digest(path):
    """Hash UTF-8 text with LF endings so checkout line endings do not change provenance."""
    return hashlib.sha256(path.read_text(encoding="utf-8").encode("utf-8")).hexdigest()


def export_tables(root, stage, tables, manifest):
    """Publish a complete stage directory and verify identical reruns."""
    root.mkdir(parents=True, exist_ok=True)
    destination = root / stage
    with tempfile.TemporaryDirectory(prefix=f".{stage}-", dir=root) as temporary:
        draft = Path(temporary) / stage
        draft.mkdir()
        files = {}
        for table, rows in tables.items():
            fields = tuple(rows[0])
            name = f"{table}.csv"
            path = draft / name
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
            files[name] = {"rows": len(rows), "columns": [
                {"name": field, "type": column_type(field)} for field in fields
            ]}
        if stage == "development":
            write_json(draft / "training_quality.json", training_quality(tables))
            files["training_quality.json"] = {"target_days": [2, 20]}
        for name, info in files.items():
            info["sha256"] = hashlib.sha256((draft / name).read_bytes()).hexdigest()
        write_json(draft / "manifest.json", {**manifest, "files": files})

        if not destination.exists():
            try:
                draft.rename(destination)
                return destination, "created"
            except OSError:
                if not destination.exists():
                    raise
        names = {path.name for path in draft.iterdir()}
        # Preserve an existing preparation until all generated files match it.
        if destination.is_dir() and names == {path.name for path in destination.iterdir()}:
            if all((destination / name).is_file() and (draft / name).read_bytes() == (destination / name).read_bytes()
                   for name in names):
                return destination, "verified existing output"
        raise ValueError(f"Different output already exists at {destination}; choose a new --output-root")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=tuple(STAGES), default="development",
                        help="Prepare test tables only after model selection is frozen.")
    parser.add_argument("--source", type=Path, help="Use a byte-identical copy of the pinned Kaggle CSV.")
    parser.add_argument("--output-root", type=Path, default=OUTPUT_ROOT)
    args = parser.parse_args()

    try:
        spec = json.loads(SOURCE_SPEC.read_text(encoding="utf-8"))["csv"]
        panel, columns = read_source(args.source or ROOT / spec["path"], spec, STAGES[args.stage][1])
        tables = prepare_tables(panel, columns, args.stage)
        counts = validate_tables(tables, args.stage, spec["participants"])
        manifest = {
            "stage": args.stage,
            "source_csv": spec["path"],
            "source_sha256": spec["sha256"],
            "protocol": PROTOCOL.relative_to(ROOT).as_posix(),
            "protocol_sha256": text_digest(PROTOCOL),
            "preparation_sha256": text_digest(Path(__file__)),
            "text_hash_format": "utf-8-lf",
            "python_version": sys.version.split()[0],
            "target_days": STAGES[args.stage],
            "forecast_key": KEY,
            "prediction_horizon_days": 1,
            "predictor_groups": predictor_lists(tables),
            "counts": counts,
        }
        destination, status = export_tables(args.output_root, args.stage, tables, manifest)
    except (KeyError, OSError, ValueError) as exc:
        parser.exit(1, f"Preparation failed: {exc}\n")

    print(f"{status}: {destination}")
    for period, summary in counts["periods"].items():
        print(f"{period}: {summary['forecastable_rows']:,} forecastable rows, "
              f"{summary['observed_targets']:,} observed outcomes")
    for fold in counts["folds"]:
        print(f"fold {fold['fold']}: {fold['fit_rows']:,} fitting rows, {fold['validation_rows']:,} scoring rows")


if __name__ == "__main__":
    sys.exit(main())
