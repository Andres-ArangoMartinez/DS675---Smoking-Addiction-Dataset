# Individual experiment record for team review

Andres Arango Martinez · December 3, 2026 · Development validation

## Individual conclusion

Adding daily habits reduced MAE by **0.000032 craving-score points** from the profile-and-history reference of **0.520618**. It helped on three of five days, with the largest reduction of **0.000725** on day 23. Adding psychology increased overall MAE by **0.000765**. Adding both groups increased it by **0.000836**. Both of those variants improved on just one day, day 24. The four Ridge variants outperformed the training mean (**1.354771** MAE) and persistence (**0.697405**), while the participant’s historical median had the lowest MAE (**0.502332**) and beat the Ridge variants on every validation day. On these simulated validation days, the participant’s typical craving level gave a larger improvement than any added predictor group. [Overall results](feature_validation.csv) · [Daily results](validation_by_day.csv)

## Settings and evidence

- The four feature sets used the previously selected `Ridge(alpha=1)` (`ridge_03`). Each preprocessor learned from the predictors on the **18,789 fitting rows with observed outcomes on target days 2–20**. Each method generated **5,000 forecasts** for days 21–25 and used the same **4,932 scored participant–day keys**. The fitting code applies numerical median imputation and scaling, categorical mode imputation and one-hot encoding, and numerical missingness indicators. [Exact run settings and output hashes](run.json) · [Inner-fold rankings](../inner_tuning_20261203/candidate_rankings.csv) · [Family selection](../development_v1/family_validation.csv) · [Pinned environment](../../requirements.txt) · [Preprocessing code](../../run_development.py)
- The training mean comes from days 2–20. Persistence uses the participant’s last observed score through the forecast origin. The historical median uses the participant’s observed scores through that same cutoff. [Approved protocol](../../../04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence) · [Benchmark reconstruction from raw data](verification.json)
- The standard-library verifier joined the local forecast CSV to the published outcomes by `Participant_ID` and `target_day`. It recalculated MAE, RMSE, R², and the MAE change relative to the reference for each method overall and on each of the five days. All 42 method-by-period results matched within `1e-12` in absolute difference. MAE and RMSE are in craving-score points. A positive MAE change means the method lowered error. [Independent values and input hashes](metrics_verification.json) · [Forecast regeneration commands](#reproduction-commands) · [Keyed outcomes](../../../../../data/processed/next_day/development/targets.csv) · [Data manifest](../../../../../data/processed/next_day/development/manifest.json)

## Reproduction commands

Run these commands from `work\andres`. The forecast CSV stays in the run’s local `tmp/` directory. With the original forecasts present, recalculate the metrics with Python 3.14.4.

```powershell
py -3.14 -B 06_experiments/verify_feature_comparison.py --run-id feature_comparison_20261203
```

In a fresh checkout, use the pinned environment and recorded model selection to regenerate the forecasts and verify their scores in a new run directory.

```powershell
py -3.14 -m venv 06_experiments/.venv
$expPython = '06_experiments/.venv/Scripts/python.exe'
& $expPython -m pip install -r 06_experiments/requirements.txt
& $expPython -B 06_experiments/run_feature_comparison.py --run-id feature_comparison_reproduction --selection-run-id development_v1
& $expPython -B 06_experiments/verify_feature_comparison.py --run-id feature_comparison_reproduction
```

## Attribution

Andres directed the comparison under the team’s approved protocol. OpenAI Codex helped implement and execute the comparison and verification code, checked the saved metrics, and drafted this individual conclusion for Andres and the team to review. The model uses scikit-learn Ridge, and the preprocessing workflow adapts the cited DS675 course examples. [Course sources and prior AI attribution](../../course_review.md)
