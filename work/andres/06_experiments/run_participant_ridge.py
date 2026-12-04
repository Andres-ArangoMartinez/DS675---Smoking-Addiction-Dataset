"""Compare shared and participant-specific Ridge forecasts on development data."""

import argparse
import json
import random
import sys
import tempfile
from importlib.metadata import version
from pathlib import Path

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

from run_development import DATA, HERE, KEY, digest, fit_predict, in_days, load_development, require


SEED = 42
SETTINGS = {"alpha": 1}
FIT_DAYS = (2, 20)
VALIDATION_DAYS = (21, 25)
MAE_COLUMNS = ["shared_mae", "individual_mae", "historical_median_mae"]


def compare_group(group, participants, features, target, history, categorical, columns,
                  fit_keys, validation_keys, shared):
    rows, predictions, audits = [], [], {}
    for position, participant in participants:
        own_fit = fit_keys[fit_keys.get_level_values(KEY[0]) == participant]
        own_validation = validation_keys[validation_keys.get_level_values(KEY[0]) == participant]
        individual, _, audit = fit_predict(
            features, target, categorical, own_fit, own_validation, columns, "ridge", SETTINGS,
        )
        audits[participant] = {field: audit[field] for field in ("dropped_all_missing", "warnings")}
        scored = pd.DataFrame({
            "observed": target.loc[own_validation],
            "shared": shared.loc[own_validation],
            "individual": individual,
            "historical_median": history.loc[own_validation, "historical_median"],
        })
        require(np.isfinite(scored.to_numpy()).all(), f"Missing outcome or forecast for {participant}")
        errors = scored[["shared", "individual", "historical_median"]].sub(scored["observed"], axis=0).abs()
        maes = errors.mean().set_axis(MAE_COLUMNS).to_dict()
        rows.append({
            "group": group, "draw_position": position, KEY[0]: participant,
            "fit_rows": len(own_fit), "validation_rows": len(scored), **maes,
            "shared_minus_individual_mae": maes["shared_mae"] - maes["individual_mae"],
        })
        predictions.append(scored.assign(group=group, draw_position=position))

    metrics = pd.DataFrame(rows)
    averages = metrics[MAE_COLUMNS].mean().to_dict()
    summary = {
        "group": group, "participants": len(metrics), "validation_rows": int(metrics.validation_rows.sum()),
        "participants_improved": int(metrics.shared_minus_individual_mae.gt(0).sum()), **averages,
        "shared_minus_individual_mae": averages["shared_mae"] - averages["individual_mae"],
    }
    return metrics, pd.concat(predictions), summary, audits


def run(destination):
    require(not destination.exists(), f"Choose a new run directory: {destination}")
    manifest_path = DATA / "manifest.json"
    manifest = json.loads(manifest_path.read_bytes())
    require(manifest["stage"] == "development" and manifest["target_days"] == [2, 25],
            "Expected the prepared development export for target days 2–25")
    inputs = ("features.csv", "targets.csv", "history_baselines.csv", "fold_memberships.csv")
    for name in inputs:
        require(digest(DATA / name) == manifest["files"][name]["sha256"], f"SHA-256 mismatch in {name}")

    features, target, history, _, categorical = load_development(manifest)
    target = target.dropna()
    fit_keys = in_days(target.index, *FIT_DAYS)
    validation_keys = in_days(target.index, *VALIDATION_DAYS)
    require(target.index.isin(features.index).all(), "Each observed outcome needs a forecast key")
    periods = manifest["counts"]["periods"]
    require(len(fit_keys) == periods["training"]["observed_targets"]
            and len(validation_keys) == periods["model_family_validation"]["observed_targets"],
            "Observed outcome counts differ from the manifest")
    eligible = sorted(set(fit_keys.get_level_values(KEY[0])) & set(validation_keys.get_level_values(KEY[0])))
    random.Random(SEED).shuffle(eligible)
    draw = list(enumerate(eligible, start=1))
    require(len(draw) >= 5, "Five eligible participants are required for the first group")

    columns = manifest["predictor_groups"]["reference"]
    with threadpool_limits(limits=1):
        shared, _, shared_audit = fit_predict(
            features, target, categorical, fit_keys, validation_keys, columns, "ridge", SETTINGS,
        )
        group_arguments = (features, target, history, categorical, columns, fit_keys, validation_keys, shared)
        results = [compare_group("first_5", draw[:5], *group_arguments)]
        first = results[0][2]
        continued = first["shared_minus_individual_mae"] > 0 and first["participants_improved"] >= 3
        if continued:
            require(len(draw) >= 15, "Ten more eligible participants are required after the first group")
            results.append(compare_group("next_10", draw[5:15], *group_arguments))

    metrics, predictions, summaries, audits = zip(*results)
    tables = {
        "participant_mae.csv": pd.concat(metrics, ignore_index=True),
        "group_mae.csv": pd.DataFrame(summaries),
        "validation_predictions.csv": pd.concat(predictions).reset_index(),
    }
    with tempfile.TemporaryDirectory(prefix="participant-ridge-", dir=destination.parent) as temporary:
        stage = Path(temporary) / "run"
        stage.mkdir()
        for name, table in tables.items():
            table.to_csv(stage / name, index=False, float_format="%.17g", lineterminator="\n")
        record = {
            "stage": "exploratory_shared_vs_individual_ridge",
            "manifest_sha256": digest(manifest_path),
            "runner_sha256_utf8_lf": digest(Path(__file__), text=True),
            "shared_experiment_sha256_utf8_lf": digest(HERE / "run_development.py", text=True),
            "model": "Ridge", "settings": SETTINGS, "predictors": columns,
            "fit_target_days": FIT_DAYS, "validation_target_days": VALIDATION_DAYS,
            "reserved_test_target_days": [26, 30], "shared_fit_rows": len(fit_keys),
            "shared_fit_participants": fit_keys.get_level_values(KEY[0]).nunique(),
            "eligibility": "At least one observed outcome on a prepared key in each of fitting and validation.",
            "draw_method": "random.Random(seed).shuffle on lexicographically sorted eligible IDs",
            "seed": SEED, "eligible_participants": len(draw),
            "historical_median": "Published participant median of observed cravings through each forecast origin.",
            "aggregation": "Mean of the participant MAEs within each group, with equal participant weight.",
            "continuation_rule": "Strictly lower mean MAE and strictly lower MAE for at least 3 of the first 5.",
            "continued_to_next_10": continued,
            "shared_preprocessing": {field: shared_audit[field] for field in ("dropped_all_missing", "warnings")},
            "individual_preprocessing": {participant: audit for group in audits for participant, audit in group.items()},
            "versions": {"python": sys.version.split()[0], **{
                name: version(name) for name in ("numpy", "pandas", "scipy", "scikit-learn")}},
            "output_sha256": {name: digest(stage / name) for name in tables},
        }
        (stage / "run.json").write_text(json.dumps(record, indent=2, allow_nan=False) + "\n",
                                       encoding="utf-8", newline="\n")
        require(not destination.exists(), f"Choose a new run directory: {destination}")
        stage.rename(destination)

    print(tables["group_mae.csv"].to_string(index=False))
    print(f"Continued to next 10: {continued}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True, help="A new directory name under runs/")
    args = parser.parse_args()
    root = HERE / "runs"
    destination = (root / args.run_id).resolve()
    require(destination.parent == root, "The run directory must be directly under 06_experiments/runs")
    run(destination)
