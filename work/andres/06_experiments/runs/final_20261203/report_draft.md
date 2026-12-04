# Held-out next-day craving forecasts

We evaluated next-day forecasts of `Overall_Craving_Score` on Kaggle dataset version 1, a 30-day panel of 1,000 simulated nicotine-pouch users. Development used three expanding-window folds within days 2–20 and selected Ridge with `alpha=1` by the profile-and-history reference MAE on days 21–25. For the final comparison, we refit the four Ridge variants independently on the same 23,721 eligible observed outcomes from days 2–25, with a separate fitting-only preprocessor for each. The adapted Kaggle Ridge used the same keys. All eight methods forecast 5,000 participant–days on days 26–30 from information available through the preceding day. We scored the same 4,930 observed outcomes for every method, weighting each participant–day equally. [Approved methodology](../../../../../docs/methodology.md) · [Frozen configuration](frozen_config.json) · [Test export manifest](test_manifest.json)

| Period | Target days | Candidate keys | Forecastable keys | Observed outcomes on forecastable keys |
| --- | ---: | ---: | ---: | ---: |
| Development training | 2–20 | 19,000 | 18,990 | 18,789 |
| Development validation | 21–25 | 5,000 | 5,000 | 4,932 |
| Final refit | 2–25 | 24,000 | 23,990 | 23,721 |
| Held-out test | 26–30 | 5,000 | 5,000 | 4,930 |

## Held-out performance

| Forecast method | MAE | RMSE | R² |
| --- | ---: | ---: | ---: |
| Ridge, profile + recent history | 0.531967 | 0.678204 | 0.838833 |
| Ridge, add psychological measurements | 0.531773 | 0.677983 | 0.838938 |
| Ridge, add daily habits | 0.532124 | 0.678522 | 0.838682 |
| Ridge, add both groups | 0.531743 | 0.677970 | 0.838944 |
| Adapted Kaggle Ridge | 0.524710 | 0.670719 | 0.842371 |
| Training mean | 1.359607 | 1.689387 | −0.000031 |
| Persistence | 0.699290 | 0.894204 | 0.719826 |
| Participant’s historical median | **0.508347** | **0.656576** | **0.848948** |

MAE and RMSE are in craving-score points on a 0–10 scale. R² is unitless. Each method issued 1,000 forecasts per test day. The 70 unobserved test outcomes were excluded from scoring. [Overall metrics](test_metrics.csv) · [Metrics by day](test_metrics_by_day.csv) · [Independent verification](verification.json)

## Incremental value of the added predictor groups

| Test target day | Shared scored outcomes | Add psychology | Add habits | Add both |
| --- | ---: | ---: | ---: | ---: |
| 26 | 987 | +0.000300 | +0.000100 | −0.000243 |
| 27 | 987 | +0.001275 | −0.000961 | +0.001483 |
| 28 | 985 | −0.000436 | +0.001622 | +0.000521 |
| 29 | 992 | +0.000003 | −0.000018 | +0.000462 |
| 30 | 979 | −0.000176 | −0.001534 | −0.001116 |
| **Overall** | **4,930** | **+0.000194** | **−0.000156** | **+0.000224** |
| Pointwise 95% interval | | [−0.001270, +0.001664] | [−0.000872, +0.000582] | [−0.001320, +0.001741] |

Each difference is reference MAE minus variant MAE in craving-score points. Positive values favor adding the predictors. The overall percentile intervals use 2,000 paired participant-bootstrap draws with seed 42. Each draw sampled 1,000 participants with replacement, kept every scored row for each sampled copy, and used the same draw across all three comparisons. These intervals describe participant-to-participant uncertainty conditional on the fitted models and the five test days for this previously observed simulated cohort. [Full-precision differences and intervals](paired_mae_differences.csv)

## Interpretation and comparison with Kaggle

Adding habits lowered development MAE by 0.000032 points and raised test MAE by 0.000156. Adding psychology or both groups slightly raised development MAE and slightly lowered test MAE. All three test intervals included zero, and the direction varied across days. The results give little evidence that adding these measurements consistently improves forecasts over profile and recent history in this simulated panel. [Verified development comparison](../feature_comparison_20261203/review.md) · [Test contrasts](paired_mae_differences.csv)

The adapted Kaggle Ridge reduced MAE by 0.007258 points relative to the team’s reference and had lower MAE than every team variant on each test day. It retained `Ridge(alpha=1)` and 49 inputs from the same predictor families as Rizki Surya Nugroho’s notebook. We used 31 daily inputs at the forecast origin, 14 craving and anxiety histories computed within each participant, and four origin-day engineered inputs. We learned preprocessing from the common fitting rows and applied it unchanged across test days. The matched result compares complete forecasting pipelines, while the three differences above measure the incremental value of the specified predictor groups. [Benchmark specification](../../../../../docs/methodology.md#comparison-with-kaggle-work) · [Daily metrics](test_metrics_by_day.csv)

The participant’s historical median had the lowest MAE on every test day. Its pooled MAE of 0.508347 was 0.016363 points below the adapted Kaggle Ridge. Every fitted Ridge model also improved on the training mean and persistence. For these previously observed simulated participants, a participant’s typical craving score provided the most accurate forecast among the methods evaluated. [Daily metrics](test_metrics_by_day.csv)

Nugroho’s published craving Ridge reported MAE **0.2566**, RMSE **0.3272**, and R² **0.9625** in version 1 of *Time-Series Forecasting*, cell 29 using zero-based numbering. It fitted on days 1–20 and evaluated on days 26–30 using daily measurements from the target day. Some rolling windows could cross participant boundaries. Those figures describe the notebook’s original task and input timing. The matched comparison above uses measurements available before the outcome day. [Nugroho’s versioned Kaggle notebook, cells 16, 18, 20–21, 23, and 29](https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888)
