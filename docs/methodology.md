# Milestone 4 methodology

Forecast next-day `Overall_Craving_Score` for previously observed simulated participants using measurements through the end of the preceding day. The question is whether psychology, habits, or both improve on a shared model fitted with profile and recent craving and nicotine-use history. The protocol was approved at the revision recorded in the decision log. [Learning objective](learning_objective.md) · [Decision log](decisions.md) · [Pinned protocol](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/cd2f1c55c356ebd809c86c8aacb233efb3e3ed03/work/andres/04_methodology/propose_methodology.md)

## Forecast cohort and inputs

Kaggle v1 contains 30,000 rows and 35 columns for 1,000 simulated participants over 30 days. Day 1 supplies initial history. A participant is eligible for a forecast after at least one craving score has been observed through the origin day. Fitting and scoring use observed target-day outcomes, including valid zeros. Measurements from a day with a missing craving score can still inform later forecasts. [Data provenance](../data/README.md) · [Preparation guide](../work/andres/05_data_preparation/README.md)

| Use | Target days | Candidate rows | Forecastable rows | Observed outcomes on forecastable rows |
| --- | --- | ---: | ---: | ---: |
| Training and inner tuning | 2–20 | 19,000 | 18,990 | 18,789 |
| Outer development validation | 21–25 | 5,000 | 5,000 | 4,932 |
| Final refit | 2–25 | 24,000 | 23,990 | 23,721 |
| Held-out evaluation | 26–30 | 5,000 | 5,000 | 4,930 |

Features, outcomes, and predictions are joined by `(Participant_ID, target_day)`. The participant ID groups observations into histories and serves as a join key. For target day `t + 1`, the origin is day `t`. Models and fitted transformations stay fixed within each evaluation block. Newly observed measurements enter the history for the following day's forecast. [Development manifest](../data/processed/next_day/development/manifest.json) · [Test manifest](../work/andres/06_experiments/runs/final_20261203/test_manifest.json)

| Predictor group | Inputs through the forecast origin | Count |
| --- | --- | ---: |
| Profile | Latest observed age group, gender, occupation, and duration of nicotine use. | 4 |
| Recent history | Craving and pouch count on days *t*, *t − 1*, and *t − 2*. For both series, the mean, population standard deviation, and observed count over 3- and 7-day windows. Pouch strength on day *t*. | 19 |
| Psychology | Day-*t* anxiety, perceived stress, mood, irritability, and restlessness. | 5 |
| Habits | Day-*t* sleep duration and quality, caffeine, exercise, screen time, and social interaction. | 6 |

The reference has 23 inputs. Adding psychology, habits, or both yields 28, 29, or 34 inputs, respectively. Lags refer to exact days and preserve missing values. Windows end at the origin day and summarize observed values within the window, including partial windows at the start. Empty windows have zero count and missing mean and standard deviation. A single observation gives a standard deviation of zero. The training-period descriptive check used raw days 1–20. Its within-person centering was a diagnostic and stayed outside the feature pipeline. [Predictor construction](../work/andres/04_methodology/propose_methodology.md#predictor-groups) · [Training-period diagnostic](../data/processed/next_day/development/training_quality.json)

## Approved training and selection

Preprocessing is fitted separately for each fitting window and predictor set. The approved processor drops all-missing predictors, imputes numeric medians, adds indicators for numeric columns missing during fitting, and imputes categorical modes with lexicographic tie-breaking. One-hot encoding uses the fitted categories and encodes unseen values as zeros. Ridge standardizes the imputed numeric inputs using fitting statistics and leaves binary indicators unscaled. The tree models use unscaled inputs. [Preprocessing specification](../work/andres/04_methodology/propose_methodology.md#fold-specific-preprocessing) · [Andres's implementation](../work/andres/06_experiments/run_development.py)

| Inner fold | Fitting target days (rows) | Validation target days (scored rows) |
| --- | --- | --- |
| 1 | 2–10 (8,901) | 11–13 (2,964) |
| 2 | 2–13 (11,865) | 14–16 (2,960) |
| 3 | 2–16 (14,825) | 17–20 (3,964) |

The approved search tuned 29 configurations on the reference inputs: five Ridge penalties, 12 sampled Random Forest settings, and 12 sampled XGBoost settings. Candidate ranking used pooled MAE across the 9,888 inner-validation keys, with ties broken by candidate order. Sampling and stochastic fits used seed 42. The best setting in each family was refitted on days 2–20, and the lowest reference MAE on days 21–25 selected the family, with ties resolved in the order Ridge, Random Forest, XGBoost. The four variants then used the same selected settings and validation keys. The trial and full runs recorded fit and validation error, warnings, and key and preprocessing checks. [Approved selection rules](../work/andres/04_methodology/propose_methodology.md#models-and-hyperparameter-selection) · [Candidate plan](../work/andres/06_experiments/runs/inner_tuning_20261203/candidate_plan.json) · [Development verification](../work/andres/06_experiments/runs/development_v1/verification.json)

## Implementation differences

| Implementation | Relationship to the approved protocol |
| --- | --- |
| Andres | Used the approved preprocessing, reference search, and family-selection rule. All four variants used `Ridge(alpha=1)` and the cutoff-aligned Kaggle Ridge retained `alpha=1`. [Development run](../work/andres/06_experiments/README.md) · [Frozen configuration](../work/andres/06_experiments/runs/final_20261203/frozen_config.json) |
| Kate | Retained the reference-only tuning and outer family-selection rule with a compact grid of 20 settings (6 Ridge, 6 Random Forest, 8 XGBoost). Used numeric median imputation without numeric missingness indicators and a dedicated categorical missing-value category in place of mode imputation. All four variants and the adapted Kaggle model used `Ridge(alpha=1)`. [Training script](../work/kate/training/train.py) · [Frozen configuration](../work/kate/training/frozen_configuration.json) |
| Nahreg | Tuned 35 settings per team predictor set and five Ridge penalties for the Kaggle inputs. Selected by pooled inner-fold MAE for each predictor set. Used numeric median imputation without numeric missingness indicators and a dedicated categorical missing-value category. All four team sets selected `Ridge(alpha=1)` and the Kaggle inputs selected `alpha=10`. Scored seven methods on days 21–25, with persistence and historical median as baselines. His paired contrasts use variant MAE minus reference MAE for additions. [Executed notebook](../work/nahreg/experiments/experiment_notebook.ipynb) · [Selections](../work/nahreg/experiments/best_per_cell.csv) · [Paired comparisons](../work/nahreg/experiments/holdout_comparisons.csv) |

The three implementations share the forecast cutoff, inner folds, and outer validation keys. The report's family rankings apply to the grids each member evaluated. Nahreg's “outer holdout” is development validation. Andres and Kate each evaluated their chosen pipelines on days 26–30. The sweep and five-participant pilot used development data through day 25. [Execution record](work_plan.md) · [Report methods](../report/sections/03_methodology.tex)

## Comparison with Kaggle work

Rizki Surya Nugroho's *Time-Series Forecasting* notebook uses the same data and target. Its published Ridge used target-day inputs, fitted on days 1–20, and scored on days 26–30. Some rolling windows could cross participant boundaries. Kate also reviewed *Smoking Addiction Insights*, which predicts `Craving_Intensity_Peak`. [Versioned Time-Series Forecasting notebook, cells 16, 18, 20–21, 23, and 29](https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888) · [Source review](../work/andres/01_related_work_sources/README.md#1-work-using-our-exact-dataset)

The held-out adaptation keeps `Ridge(alpha=1)` and 49 inputs: 31 daily inputs including first-pouch time in minutes, 14 within-participant craving and anxiety lags and rolling summaries, and four origin-day composites. It uses the preceding-day cutoff and the same fitting, forecast, and scoring keys as the team variants. This compares complete pipelines. Within each implementation, the four variants use the same Ridge procedure to measure the added value of the predictor groups. [Exact benchmark fields and formulas](../work/andres/04_methodology/propose_methodology.md#4-kaggle-comparison-under-the-same-forecast-protocol)

## Held-out evaluation

Andres and Kate froze the selected settings and scoring procedures and refitted the four variants and adapted Ridge on the 23,721 observed outcomes from days 2–25. Three baselines use the fitting mean, the participant's last observed score, and the participant's history median through the forecast origin, respectively. Each pipeline saved 5,000 forecasts per method before joining the common 4,930 observed outcomes. [Andres's freeze and scoring records](../work/andres/06_experiments/runs/final_20261203/README.md) · [Kate's evaluation workflow](../work/kate/evaluation/evaluation_nicotine_final.ipynb)

Scores use full-precision predictions and equal weight per participant-day. Both pipelines report overall and daily MAE, RMSE, R², and `MAE(reference) − MAE(variant)`. A positive difference favors the added inputs. Pointwise 95% percentile intervals use 2,000 paired bootstrap draws with seed 42. Each draw samples 1,000 participants with replacement and retains all scored rows for each sampled copy. The contrasts share the draws and remain row-weighted. The intervals apply to the fixed fits and five test days for these simulated participants. [Approved scoring procedure](../work/andres/04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence) · [Evidence and reproduction](evidence_review.md)
