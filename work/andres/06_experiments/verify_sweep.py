"""Independently verify a completed craving sweep from its saved predictions."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd


HERE = Path(__file__).resolve().parent
DATA = HERE.parents[2] / "data/processed/next_day/development"
KEY = ["Participant_ID", "target_day"]
TARGET = "Overall_Craving_Score"


def require(check, message):
    if not check:
        raise ValueError(message)


def load_csv(path, index=False):
    frame = pd.read_csv(path, dtype={"Participant_ID": str}, float_precision="round_trip")
    return frame.set_index(KEY) if index else frame


def file_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def equal(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-12)


def lookup_days(index, lo, hi):
    day = index.get_level_values("target_day")
    return index[(day >= lo) & (day <= hi)].sort_values()


def verify(folder):
    record = json.loads((folder / "run.json").read_bytes())
    require(not record["test_evaluation_performed"], "Final evaluation must remain reserved")
    for name, sha in record["output_sha256"].items():
        require(file_sha(folder / name) == sha, f"Output hash mismatch: {name}")
    for name, sha in record["development_input_sha256"].items():
        require(file_sha(DATA / name) == sha, f"Development input hash mismatch: {name}")
    require(file_sha(DATA / "manifest.json") == record["manifest_sha256"], "Development manifest hash mismatch")
    for name, sha in record["source_runners_sha256"].items():
        content = (HERE / name).read_text(encoding="utf-8").encode()
        require(hashlib.sha256(content).hexdigest() == sha, f"Source hash mismatch: {name}")

    truth = load_csv(DATA / "targets.csv", index=True)[TARGET]
    features = load_csv(DATA / "features.csv", index=True)
    history = load_csv(DATA / "history_baselines.csv", index=True)["historical_median"]
    membership = load_csv(DATA / "fold_memberships.csv")
    require(truth.index.is_unique and features.index.is_unique and truth.index.isin(features.index).all(),
            "Invalid development keys")
    require(features.index.get_level_values("target_day").max() == 25, "Unexpected target days")
    require(np.array_equal(features.origin_day + 1, features.index.get_level_values("target_day")),
            "A forecast origin is misaligned")
    lag0 = features["Overall_Craving_Score_lag0"].unstack("target_day").sort_index(axis=1)
    rebuilt_median = lag0.T.expanding().median().T.stack()
    equal(history, rebuilt_median.loc[history.index])
    inner = load_csv(folder / "tmp/inner_predictions.csv", index=True)
    outer = load_csv(folder / "tmp/validation_predictions.csv", index=True)
    ranking = load_csv(folder / "rankings.csv").set_index("candidate")
    fold_metrics = load_csv(folder / "fold_scores.csv").set_index(["fold", "candidate"])
    validation = load_csv(folder / "validation.csv").set_index("candidate")
    by_day = load_csv(folder / "validation_by_day.csv").set_index(["target_day", "candidate"])
    details = json.loads((folder / "candidate_details.json").read_bytes())
    selections = json.loads((folder / "selection_traces.json").read_bytes())
    reference = record["variants"]["reference"]
    ids = set(record["candidates"])
    require(ids == set(ranking.index) == set(inner.columns) == set(details)
            and len(ids) == record["n_candidates"] == len(ranking), "Mismatch in candidate IDs")
    require(np.isfinite(inner.to_numpy()).all() and np.isfinite(outer.to_numpy()).all(), "Nonfinite forecasts")
    require(len(fold_metrics) == 3 * len(ids), "Incomplete fold metrics")
    score_keys, fit_days = [], {}
    for fold in record["folds"]:
        number = fold["fold"]
        rows = membership[membership.fold == number]
        fit = pd.MultiIndex.from_frame(rows.loc[rows.role == "fit", KEY]).sort_values()
        score = pd.MultiIndex.from_frame(rows.loc[rows.role == "validation", KEY]).sort_values()
        start, end = fold["fit_target_days"]
        fit_days[str(number)] = (start, end)
        require(fit.equals(lookup_days(truth.index, start, end)), f"Incorrect fitting keys for fold {number}")
        require(score.equals(lookup_days(truth.index, *fold["validation_target_days"])),
                f"Incorrect scoring keys for fold {number}")
        require(end < min(score.get_level_values("target_day")) and not fit.isin(score).any(),
                f"Fold {number} is not chronological")
        score_keys.append(score)
        err = inner.loc[score].sub(truth.loc[score], axis=0).abs()
        metrics = fold_metrics.loc[number].reindex(err.columns)
        require(metrics.scored_rows.eq(len(score)).all(), f"Scoring counts differ for fold {number}")
        equal(metrics.mae, np.mean(err, axis=0))
        equal(metrics.absolute_error_sum, np.sum(err, axis=0))

    combined = score_keys[0].append(score_keys[1:])
    require(len(combined) == 9888 and combined.is_unique and combined.equals(inner.index),
            "Inner score rows differ from the published folds")
    pooled = inner.sub(truth.loc[inner.index], axis=0).abs().mean()
    equal(ranking.pooled_mae, pooled.loc[ranking.index])
    ordered = sorted(pooled.index, key=lambda cid: (ranking.at[cid, "pooled_mae"], cid))
    require(ordered == list(ranking.index) and list(ranking["rank"]) == list(range(1, len(ordered) + 1)),
            "Ranking order is inconsistent")
    require(ranking.scored_rows.eq(9888).all(), "Candidates used different scoring counts")

    fit_days["outer"] = (2, 20)
    expected_outer = lookup_days(features.index, 21, 25)
    observed_outer = lookup_days(truth.index, 21, 25)
    require(expected_outer.equals(outer.index) and len(expected_outer) == 5000 and len(observed_outer) == 4932,
            "Days 21–25 keys or counts differ from the established cohort")
    require(set(outer.columns) == set(validation.index) == set(record["outer_candidate_ids"]) | {"historical_median"},
            "Validation methods disagree")
    equal(outer["historical_median"], history.loc[outer.index])
    err = outer.loc[observed_outer].sub(truth.loc[observed_outer], axis=0).abs()
    equal(validation.validation_mae, err.mean().loc[validation.index])
    require(validation.scored_rows.eq(len(observed_outer)).all(), "Validation scoring counts differ")
    for day, day_errors in err.groupby(level="target_day"):
        daily = by_day.loc[day].reindex(day_errors.columns)
        equal(daily.mae, day_errors.mean())
        require(daily.scored_rows.eq(len(day_errors)).all(), f"Incorrect scoring count on day {day}")
    for family, cid in record["winners_by_family"].items():
        require(cid == next(i for i in ordered if ranking.at[i, "family"] == family), "Family winner differs from ranking")
    for name, cid in record["winners_by_method"].items():
        family, method = name.split("/")
        require(cid == next(i for i in ordered if (ranking.at[i, "family"], ranking.at[i, "method"]) ==
                            (family, method)), "Method winner differs from ranking")
    median_mae = float(err["historical_median"].mean())
    published = load_csv(HERE / "runs/development_v1/family_validation.csv").set_index("family")
    for family, cid in record["current_ids"].items():
        equal(err[cid].mean(), published.at[family, "mae"])
    for cid in validation.index:
        mae = float(err[cid].mean())
        reference_id = record["current_ids"].get(validation.at[cid, "family"], record["current_ids"]["ridge"])
        equal([validation.at[cid, "gain_vs_current"], validation.at[cid, "gain_vs_historical_median"]],
              [float(err[reference_id].mean()) - mae, median_mae - mae])

    def check_internal(split, start, end, tail):
        require(split["fit_target_days"] == [start, end - tail]
                and split["score_target_days"] == [end - tail + 1, end], "Incorrect internal chronology")
        for role in ("fit", "score"):
            keys = lookup_days(truth.index, *split[f"{role}_target_days"])
            require(len(keys) == split[f"{role}_rows"], f"Wrong internal {role} count")

    for block, traces in selections.items():
        period = "outer" if block == "0" else block
        start, end = fit_days[period]
        for name, trace in traces.items():
            check_internal(trace["selection_window"], start, end, record["selector_tail_days"])
            if name.endswith("/backward"):
                remaining = reference.copy()
                for step in trace["steps"]:
                    trials = step["trial_mae_by_removed"]
                    require(set(trials) == set(remaining), "Incomplete backward elimination step")
                    removed = min(remaining, key=trials.get)
                    require(step["removed"] == removed, "Backward step failed to minimize internal MAE")
                    equal(step["selection_mae"], trials[removed])
                    remaining.remove(removed)
                    require(remaining == step["retained"], "Invalid backward subset")
            else:
                trials = trace["repeat_mae_increases"]
                require(set(trials) == set(reference)
                        and all(len(v) == record["permutation_repeats"] for v in trials.values()),
                        "Incomplete permutation repeats")
                require(trace["ranking"] == sorted(reference, key=lambda c: -np.mean(trials[c])),
                        "Permutation ranking disagrees with the recorded repeats")

    for cid, spec in record["candidates"].items():
        fit_records = details[cid]
        expected_fits = {"1", "2", "3"} | ({"outer"} if cid in outer.columns else set())
        require(set(fit_records) == expected_fits, "Incorrect fit audit coverage")
        for period, fit in fit_records.items():
            start, end = fit_days[period]
            forecast = [21, 25] if period == "outer" else record["folds"][int(period) - 1]["validation_target_days"]
            require(fit["fit_target_days"] == [start, end] and fit["prediction_target_days"] == forecast,
                    "Fit or prediction chronology disagrees with the protocol")
            if spec["method"] == "early_stopping":
                check_internal(fit["stopping_window"], start, end, spec["stop_days"])
                curve = fit["stopping_mae_curve"]
                require(fit["selected_rounds"] == int(np.argmin(curve)) + 1
                        and len(curve) == fit["tested_rounds"] <= 500, "Early stopping rounds are inconsistent")
            elif spec["method"] == "pca":
                require(len(fit["explained_variance_ratio"]) == spec["size"] == fit["components"],
                        "PCA component count differs")
                equal(fit["cumulative_explained_variance"], sum(fit["explained_variance_ratio"]))
            if spec["method"] in ("backward", "permutation"):
                trace = selections["0" if period == "outer" else period][f"{spec['family']}/{spec['method']}"]
                if spec["method"] == "backward":
                    retained = next(s["retained"] for s in trace["steps"] if len(s["retained"]) == spec["size"])
                else:
                    retained = [c for c in reference if c in trace["ranking"][:spec["size"]]]
            else:
                retained = record["variants"][spec["variant"]]
            require(fit["retained_features"] == retained, "Recorded retained features disagree with the candidate")
    return {"status": "passed", "candidates": len(ids), "fold_fits": len(fold_metrics),
            "inner_scored_keys_per_candidate": len(combined), "validation_forecast_keys": len(expected_outer),
            "validation_scored_keys": len(observed_outer), "validation_methods": len(validation),
            "verified": ["input and output hashes", "identical chronological keys", "pooled and daily MAEs",
                         "historical median reconstructed from origin-day craving values",
                         "reference deltas", "candidate ordering and winners", "selection traces and stopping windows"],
            "test_evaluation_performed": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    require(Path(args.run_id).name == args.run_id and args.run_id not in (".", ".."), "Invalid run ID")
    folder = HERE / "runs" / args.run_id
    result = json.dumps(verify(folder), indent=2) + "\n"
    (folder / "verification.json").write_text(result, encoding="utf-8", newline="\n")
    print(result, end="")
