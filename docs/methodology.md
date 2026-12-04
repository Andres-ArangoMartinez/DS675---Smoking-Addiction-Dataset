# Milestone 4 methodology

## Agreed prediction task

At the end of day *t*, predict the numerical `Overall_Craving_Score` for day *t + 1* for a previously observed simulated participant. Measure the change in forecast error when today's psychological measurements, daily habits, or both are added to a model using the participant's profile and recent craving and nicotine-use history. The group fits one shared model across participants for each predictor variant. Each forecast uses the history of the participant being scored. [Learning objective](learning_objective.md) · [Milestone 2, pp. 13–14](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

## Approved experimental protocol

This document consolidates the detailed methodology approved at commit `cd2f1c5`. The pinned text also contains an example for reproducing the fold memberships from the source CSV. [Decision log](decisions.md) · [Approved protocol](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/cd2f1c55c356ebd809c86c8aacb233efb3e3ed03/work/andres/04_methodology/propose_methodology.md)

### Forecast cohort and chronological split

Kaggle dataset version 1 contains 30,000 rows and 35 columns, with one row per day for each of 1,000 simulated participants over 30 days. Observed craving scores range from 0 to 10. Day 1 supplies the first history. A participant is eligible for a forecast after at least one craving score has been observed through the origin day. Fitting and scoring also require an observed outcome on the target day. Keep valid zeros and retain available measurements from days with missing craving scores when constructing future histories. [Data provenance](../data/README.md) · [Dataset audit](../work/andres/02_dataset_description/dataset_description.md)

| Use | Target days | Candidate rows | Forecastable rows | Missing outcomes among forecastable rows | Fitting or scoring rows |
| --- | --- | ---: | ---: | ---: | ---: |
| Training and inner tuning | 2–20 | 19,000 | 18,990 | 201 | 18,789 |
| Model-family and predictor-group validation | 21–25 | 5,000 | 5,000 | 68 | 4,932 |
| Final test | 26–30 | 5,000 | 5,000 | 70 | 4,930 |

All 1,000 participants contribute fitting or scoring rows in each period. The split by **target day** reflects the task of forecasting later days for known participants. Within a validation or test block, the fitted model and preprocessing stay fixed. Once a day is complete, its observed measurements can enter the history used for the following day's forecast. [Approved split](../work/andres/04_methodology/propose_methodology.md#1-forecast-cohort-and-chronological-split)

### Shared data and predictor construction

Use the verified CSV as the source of record. Run descriptive checks on raw days 1–20 to summarize distributions, ranges, and missingness before fitting. In this period, the pooled adjacent-day craving correlation of 0.859 drops to −0.054 after subtracting each participant's mean. This motivates comparing models with both the most recent observed score and the participant's historical median. The means calculated for this diagnostic stay outside the model inputs. [Approved data checks](../work/andres/04_methodology/propose_methodology.md#1-forecast-cohort-and-chronological-split) · [Training-period diagnostics](../data/processed/next_day/development/training_quality.json)

Start with the seven files in the shared development export. Use `features.csv` for forecast inputs, `targets.csv` for observed outcomes, and `fold_memberships.csv` for the fit and validation keys of each inner fold. Use `history_baselines.csv` for persistence and historical median, and `kaggle_features.csv` for the adapted benchmark. Record the source and file hashes, column lists, and cohort counts from `manifest.json` with each run. [Development tables](../data/processed/next_day/development/) · [Manifest](../data/processed/next_day/development/manifest.json) · [Preparation and verification guide](../work/andres/05_data_preparation/README.md)

Sort and build history within each participant from all source days, using only measurements through the origin day. Join inputs, outcomes, and saved predictions by `(Participant_ID, target_day)`. Read the participant ID as text and the day fields as integers. Check that `origin_day = target_day - 1`. The key and day fields organize the records. Use the ordered predictor list for the chosen variant as model inputs and the observed target-day score as the outcome.

| Predictor group | Inputs available at the end of day *t* | Count |
| --- | --- | ---: |
| Profile | Latest observed `Age_Group`, `Gender`, `Occupation_Status`, and `Nicotine_Use_Duration_Months` through day *t*. | 4 |
| Recent history | `Overall_Craving_Score` and `Pouches_Per_Day` on days *t*, *t − 1*, and *t − 2*. For each series, use the mean, population standard deviation, and observation count in the 3- and 7-day windows ending on day *t*. Include day-*t* `Pouch_Strength_mg`. | 19 |
| Psychological measurements | Day-*t* `Daily_Anxiety_Score`, `Perceived_Stress_Score`, `Mood_Score`, `Irritability_Score`, and `Restlessness_Score`. | 5 |
| Daily habits | Day-*t* `Sleep_Duration_Hours`, `Sleep_Quality_Score`, `Caffeine_Intake_mg`, `Exercise_Minutes`, `Screen_Time_Hours`, and `Social_Interaction_Hours`. | 6 |

Lags refer to exact days. A missing value stays missing in its lag column. Rolling statistics use the observed values in the specified calendar-day window, including partial windows at the start. One observation gives a standard deviation of zero. An empty window gives a count of zero and a missing mean and standard deviation. This preserves the timing of observations while summarizing recent levels and variation. [Predictor rules](../work/andres/04_methodology/propose_methodology.md#predictor-groups)

### Preprocessing within each fit

1. Check source types, ranges, and keys. Preserve valid extreme values and observed zeros. Record the cross-field issues identified in the data audit.
2. Drop and log predictors that are entirely missing in the fitting rows. For the remaining numeric predictors, impute the fitting median and add a missing-value indicator for each numeric column with missing values in the fitting rows.
3. Impute categorical predictors using the fitting mode, breaking ties lexicographically. One-hot encode them with the fitted categories. Encode an unseen category as zeros for that field.
4. For Ridge, center and scale the imputed numeric values using the fitting mean and population standard deviation. Use a scale of one for constant columns. Keep binary indicators unscaled. Random Forest and XGBoost use unscaled inputs. Supply a dense matrix to each estimator.
5. Apply the fitted transformations unchanged to evaluation rows. Verify column order and finite transformed values. Fit the preprocessing again whenever the fitting rows or predictor set change. [Preprocessing specification](../work/andres/04_methodology/propose_methodology.md#fold-specific-preprocessing) · [Preparation notebook](../work/andres/05_data_preparation/prepare_development.ipynb)

### Training, tuning, and model selection

Tune all three model families using **profile + recent history**. Ridge controls the size of the coefficients in a linear model with correlated inputs. Random Forest and XGBoost allow nonlinear relationships and interactions. Use the three expanding-window folds below. Every inner validation day lies within the training period.

| Fold | Fitting target days | Fitting rows | Validation target days | Scored rows |
| --- | --- | ---: | --- | ---: |
| 1 | 2–10 | 8,901 | 11–13 | 2,964 |
| 2 | 2–13 | 11,865 | 14–16 | 2,960 |
| 3 | 2–16 | 14,825 | 17–20 | 3,964 |

| Family | Candidates in grid order |
| --- | --- |
| Ridge | All five `alpha` values [0.01, 0.1, 1, 10, 100]. |
| Random Forest | Sample 12 distinct combinations of `n_estimators` [100, 200], `max_depth` [5, 10, 20], `min_samples_leaf` [1, 5, 10], and `max_features` [0.6, 1.0]. |
| XGBoost | Sample 12 distinct combinations of `n_estimators` [100, 200], `max_depth` [2, 4, 6], `learning_rate` [0.03, 0.1], and `reg_lambda` [1, 10]. Use `reg:squarederror` and the specified number of boosting rounds. |

Enumerate each ensemble grid in the displayed parameter and value order, then sample it with a fresh `random.Random(42).sample`. Use seed `42` for stochastic model fits. Record the candidate order, library versions, and effective settings.

1. Fit each candidate separately in each fold. Rank valid candidates within their family by **pooled MAE** across the 9,888 distinct scoring keys. Divide the sum of absolute errors by 9,888 so each participant–day has equal weight. Break exact ties by recorded candidate order.
2. Refit the selected candidate from each family on target days 2–20. Select the family with the lowest **reference MAE** on the 4,932 shared scoring keys from days 21–25. Break exact ties in the order Ridge, Random Forest, XGBoost.
3. Fit the four variants separately with that family's selected settings. Use the same days 2–20 for fitting and the same days 21–25 keys for scoring. This keeps the modeling procedure fixed when measuring what each group adds. [Approved model selection](../work/andres/04_methodology/propose_methodology.md#models-and-hyperparameter-selection)

| Variant | Predictors | Inputs before preprocessing |
| --- | --- | ---: |
| Reference | Profile + recent history | 23 |
| Add psychology | Reference + psychological measurements | 28 |
| Add habits | Reference + daily habits | 29 |
| Add both | Reference + psychological measurements + daily habits | 34 |

### Training and validation checks

- Verify the source hash, one row per key in each input table, the forecast cutoff, and the expected counts. Hand-check a lag and rolling window across a missing value and at a participant boundary. Changing observations after a forecast's origin must leave that forecast's inputs and history baselines unchanged.
- Verify that each fitting window precedes its validation block, fit and validation keys are disjoint within a fold, and scoring keys are distinct across inner folds. Recalculate a fitting median, a category list, and a Ridge scaling statistic independently. Changing validation inputs while holding fitting rows fixed must leave the fitted preprocessing unchanged.
- Before tuning, trial one configuration per family on the reference inputs in fold 1. Check 8,901 fitting rows, 3,000 finite forecasts, and 2,964 scored keys. Recalculate MAE by joining saved predictions to outcomes by key.
- Record training and validation MAE, fit failures, and unresolved convergence warnings for every candidate and fold. Use training-to-validation gaps to diagnose overfitting. Require valid results across all 9,888 scoring keys for a ranked candidate and recalculate its pooled MAE from the saved predictions. [Approved training checks](../work/andres/04_methodology/propose_methodology.md#training-checks)

## Comparison with Kaggle work

Rizki Surya Nugroho's versioned *Time-Series Forecasting* notebook uses the same dataset and craving outcome. Its original Ridge uses daily measurements from the target day, fits on days 1–20, and scores on days 26–30. Some rolling statistics can cross participant boundaries. Present its published scores with their original setup. For the matched comparison, keep its `Ridge(alpha=1)` and predictor families, align every input to the end of the preceding day, and compute histories within participants. Fit preprocessing on the fitting rows and use the same fitting keys, forecast keys, scoring keys, and metrics as the team variants. Kate's other reference, *Smoking Addiction Insights*, predicts `Craving_Intensity_Peak` and provides background. [Kaggle notebook v1, cells 16, 18, 20–21, 23, and 29](https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888) · [Approved benchmark specification](../work/andres/04_methodology/propose_methodology.md#4-kaggle-comparison-under-the-same-forecast-protocol) · [Source review](../work/andres/01_related_work_sources/README.md#1-work-using-our-exact-dataset)

| Benchmark inputs | Cutoff-aligned construction |
| --- | --- |
| 31 daily inputs | Use day-*t* raw columns except `Participant_ID`, `Day_Number`, `Overall_Craving_Score`, and `Daily_Anxiety_Score`. Convert `First_Pouch_Time` to minutes after midnight. Treat `Age_Group`, `Gender`, `Occupation_Status`, `Craving_Triggers`, `Attempted_To_Resist_Craving`, `Successfully_Resisted`, and `Major_Stress_Event_Today` as categorical. |
| 14 historical inputs | For craving and anxiety, use values on days *t*, *t − 1*, and *t − 2*, and the means and population standard deviations over the 3- and 7-day windows ending on day *t*. |
| 4 engineered inputs | Use the morning-to-evening craving and anxiety ratios, adding `1e-6` to each denominator. Add `Perceived_Stress_Score × Craving_Intensity_Peak` and `Sleep_Quality_Score × Sleep_Duration_Hours`. Compute all four from day-*t* values and keep the result missing if an input is missing. |

The 49-input benchmark compares complete forecasting pipelines. The three comparisons against the team's reference measure the added value of specific predictor groups under one procedure.

## Final evaluation and reporting

1. Freeze the feature lists, selected family and settings, preprocessing, and scoring rules before generating the separate test export. Refit the four team variants and adapted Ridge on eligible target days 2–25.
2. Generate **5,000 finite keyed forecasts per method** for days 26–30 before joining outcomes. Include three baselines on those keys. The **training mean** uses the mean outcome across eligible fitting rows (days 2–20 for validation, days 2–25 for test). **Persistence** uses the participant's latest observed craving through the origin day. The **historical median** uses the median of that participant's observed craving through the origin day.
3. Score the five fitted models and three baselines on the same **4,930 observed outcomes**, using full-precision predictions and equal weight per participant–day. Report counts by period and test day, MAE in craving-score points, RMSE, and R². Report `MAE(reference) − MAE(variant)` overall and by test day. A positive difference means the added predictors lowered error.
4. For each overall MAE difference, report a pointwise 95% percentile interval from 2,000 paired participant bootstrap replicates with seed `42`. Sample as many participants as appear in the scoring set, with replacement, and retain all scored rows for each draw, including repeats. Use the same draws across variants and recompute the row-weighted difference. Interpret the intervals for the fixed models and test days of these previously observed simulated participants. [Approved final evaluation](../work/andres/04_methodology/propose_methodology.md#5-final-evaluation-and-report-evidence)

## Implementation and evidence

Save the data manifest, run commands, code revision, environment, fitted settings, candidate order, per-fold scores, predictions, and validation checks. Link the report's scores and conclusions to the reviewed run, including the exact Kaggle source and the adaptations that make the comparison fair. The work plan records development evidence and the remaining steps for group review and integration. [Experiment template](experiment_template.md) · [Work plan](work_plan.md) · [Milestone 4 rubric](Rubric.md)
