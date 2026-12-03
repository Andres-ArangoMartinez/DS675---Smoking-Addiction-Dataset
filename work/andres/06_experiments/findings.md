# Development findings for group review

Run `development_v1` uses the prepared development data from `main` at `e760fc41cc5af59039f5cbead0b845b01cb41a43`. The numerical comparisons below concern validation target days **21–25** and the **4,932** participant–day keys with observed outcomes. The script generated all 5,000 forecasts before joining to outcomes. [Run settings and fingerprints](runs/development_v1/run.json) · [Independent verification](runs/development_v1/verification.json)

## Compare the model families

| Family | Configuration selected in the three inner folds | Pooled inner MAE | MAE on days 21–25 |
| --- | --- | ---: | ---: |
| Ridge | `alpha=1` | 0.527363 | **0.520618** |
| Random Forest | `n_estimators=100`, `max_depth=5`, `min_samples_leaf=5`, `max_features=1.0` | 0.529538 | 0.521596 |
| XGBoost | `n_estimators=100`, `max_depth=2`, `learning_rate=0.1`, `reg_lambda=1` | 0.529405 | 0.522159 |

Ridge was selected for the predictor comparisons in this individual run. The differences between families on days 21–25 were small. A training–validation diagnostic illustrates why model selection uses held-out predictions. Random Forest candidate 4 had a fitting MAE of about **0.357** when averaged across folds with the validation counts as weights. Its pooled validation MAE was about **0.536**, larger than the selected forest's **0.530**. The apparent gain on fitting rows failed to carry forward. [Candidate-fold metrics](runs/development_v1/candidate_folds.csv) · [Family validation](runs/development_v1/family_validation.csv)

## What the added inputs contributed

| Method | MAE | Change from Ridge profile + history |
| --- | ---: | ---: |
| Ridge with profile + history | 0.520618 | 0.000000 |
| Ridge with psychological measurements added | 0.521384 | −0.000765 |
| Ridge with daily habits added | 0.520586 | +0.000032 |
| Ridge with both groups added | 0.521455 | −0.000836 |
| Training mean | 1.354771 | −0.834152 |
| Last observed craving | 0.697405 | −0.176786 |
| Participant's historical median | **0.502332** | **+0.018287** |

The change is reference MAE minus method MAE. A positive value indicates lower error than Ridge with profile and history. Psychological measurements and the combined group increased MAE slightly. Habits alone reduced MAE by about three hundred-thousandths of a craving-score point, and their RMSE was slightly higher. The changes varied by validation day. The present development data show little incremental gain from either group under this procedure. [Overall results, including RMSE and R²](runs/development_v1/feature_validation.csv) · [Feature differences by day](runs/development_v1/validation_by_day.csv)

The participant's **historical median** had the lowest MAE in the overall comparison. Its MAE was lower than the Ridge reference on each of the five validation days. The median uses only the participant's scores observed through the forecast origin. This result highlights the value of estimating a participant's typical level and makes the historical median an important benchmark for the team evaluation. The source audit discusses the distinction between differences across participants and variation within a participant. [Cutoff and baseline definitions](../04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence) · [Dataset audit](../02_dataset_description/dataset_description.md)

## Scope and checks

- The run completed 87 candidate-fold fits without recorded warnings and matched the three fold 1 MAEs from the preliminary local trial. The independent checker recomputed the pooled and held-out scores from saved forecasts and checked common scoring keys.
- The comparisons are individual development evidence. They describe this simulation and validation period. The team can reproduce the run and review the results before freezing the final settings and the matched Kaggle comparison. Target days 26–30 remain reserved for that group evaluation.
