# Methodology proposal for Milestone 4

We will use supervised regression to predict a simulated participant's `Overall_Craving_Score` one day ahead. At the end of day *t*, the model will predict the score for day *t + 1* using information available through day *t*. The study asks whether today's psychological measurements, daily habits, or both improve forecasts beyond the participant's profile and recent craving and nicotine-use history. [Team learning objective](../../../docs/learning_objective.md) · [Kate Sazonova's Milestone 2, pp. 13–14](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

## 1. Forecast cohort and chronological split

The verified Kaggle version 1 CSV contains 30,000 records and 35 columns, with one record per simulated participant on each of days 1–30. We will confirm the CSV's SHA-256, unique participant–day keys, day coverage, predictor types, and observed target range of 0–10. Descriptive analysis will use days 1–20 to summarize the target's distribution and daily trends, within-participant variation, and missingness by variable and day. These summaries will document the data used to build the predictors and explain the missing-data rules. [Dataset provenance](../../../data/README.md) · [Dataset audit](../02_dataset_description/dataset_description.md)

We will construct each participant's history in `Day_Number` order and pair the predictors available at the end of day *t* with the score for the same `Participant_ID` on day *t + 1*. A row is eligible for fitting and scoring if the target is observed and the participant has at least one observed craving score through day *t*. The history requirement lets the persistence baseline forecast every eligible row. We will apply these rules after building the histories and retain rows with missing predictors, so all comparisons use the same observations.

We will split by **target day**, following the chronological boundaries in Kate's proposal. Day 1 supplies the first history. Participants can appear in all three periods because the task is to predict their later observations. The following counts apply the eligibility rules to the verified CSV. [Kate's chronological split, p. 14](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=14)

| Period | Target days | Candidate rows | Missing target | Observed target with no prior craving score | Eligible rows | Participants |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Training | 2–20 | 19,000 | 201 | 10 | 18,789 | 1,000 |
| Validation | 21–25 | 5,000 | 68 | 0 | 4,932 | 1,000 |
| Final test | 26–30 | 5,000 | 70 | 0 | 4,930 | 1,000 |

## 2. Predictors and preprocessing

The profile and recent history form the reference predictor set. The psychological and habit measurements are two additional groups, both measured on the day the forecast is issued.

| Group | Inputs available at the end of day *t* |
| --- | --- |
| Profile | Latest observed values of `Age_Group`, `Gender`, `Occupation_Status`, and `Nicotine_Use_Duration_Months`. |
| Recent history | `Overall_Craving_Score` and `Pouches_Per_Day` on days *t*, *t − 1*, and *t − 2*. For each series, calculate the mean, population standard deviation, and number of observed values over the 3- and 7-day windows ending on day *t*. Include `Pouch_Strength_mg` on day *t*. |
| Psychological measurements | Day-*t* `Daily_Anxiety_Score`, `Perceived_Stress_Score`, `Mood_Score`, `Irritability_Score`, and `Restlessness_Score`. |
| Daily habits | Day-*t* `Sleep_Duration_Hours`, `Sleep_Quality_Score`, `Caffeine_Intake_mg`, `Exercise_Minutes`, `Screen_Time_Hours`, and `Social_Interaction_Hours`. |

Each lag refers to its exact day within the participant's history. A missing value stays at that day index. Rolling summaries use available values within the specified window, including partial windows at the start of the series. A window with one observed value has a standard deviation of zero. An empty window has a count of zero and a missing mean and standard deviation.

For each fit, we will estimate all preprocessing steps from its fitting rows. Numeric predictors will use median imputation, with a missingness indicator for each numeric column that contains missing values in those rows. Categorical predictors will use mode imputation, with lexicographic tie-breaking, followed by one-hot encoding. An unseen category will be represented by zeros for that field's indicators. A predictor that is entirely missing in the fitting rows will be dropped for that fit. Ridge will use standardized, imputed numeric values, with a scale of one for constant columns. The tree models will use unscaled predictors. One-hot and missingness indicators will remain binary in all models. Validation and test rows will receive the transformations already fitted for their model.

## 3. Model selection and feature comparisons

We will use mean absolute error (**MAE**) to select the model and quantify the difference between predictor sets. MAE measures the average size of a forecast error in craving-score points. To keep the three comparisons focused on the predictors, we will select the model family and its hyperparameters using the **profile + recent history** reference and carry that configuration into all four variants. Each variant will be fitted separately on its own predictors.

| Variant | Predictor set |
| --- | --- |
| Reference | Profile + recent history |
| Add psychological measurements | Profile + recent history + psychological measurements |
| Add daily habits | Profile + recent history + daily habits |
| Add both groups | Profile + recent history + psychological measurements + daily habits |

We will first tune each family within days 2–20. Each candidate will use the same three expanding-window folds, so each validation block follows its fitting block in time.

| Inner fitting target days | Inner validation target days |
| --- | --- |
| 2–10 | 11–13 |
| 2–13 | 14–16 |
| 2–16 | 17–20 |

| Implementation | Why include it | Candidates |
| --- | --- | --- |
| `sklearn.linear_model.Ridge` | Tests a linear relationship with L2 regularization. | `alpha` in `{0.01, 0.1, 1, 10, 100}`. |
| `sklearn.ensemble.RandomForestRegressor` | Tests nonlinear relationships and interactions by averaging trees. | 12 distinct combinations of `n_estimators` `{100, 200}`, `max_depth` `{5, 10, 20}`, `min_samples_leaf` `{1, 5, 10}`, and `max_features` `{0.6, 1.0}`. |
| `xgboost.XGBRegressor` | Tests the same nonlinear prediction problem with sequentially boosted trees. | 12 distinct combinations of `n_estimators` `{100, 200}`, `max_depth` `{2, 4, 6}`, `learning_rate` `{0.03, 0.1}`, and `reg_lambda` `{1, 10}`. Use squared-error loss (`reg:squarederror`) and the specified number of rounds. |

We will use seed `42` to sample candidates and fit stochastic models. We will record the ordered candidate lists before fitting. For each candidate, we will fit preprocessing and the model anew in each fold. The lowest mean MAE across the three equally weighted folds determines the selected settings for each family, with exact ties resolved by the recorded candidate order.

We will then refit each family's selected reference model on days 2–20 and score it on days 21–25. The lowest reference MAE on days 21–25 determines the family, with exact ties resolved in the order Ridge, Random Forest, XGBoost. We will report the three families' reference scores and the four variants' validation scores for the selected family. The four variants will share the selected settings and use the same days 2–20 for fitting and days 21–25 for scoring.

## 4. Kaggle comparison under the same forecast protocol

Rizki Surya Nugroho's *Time-Series Forecasting* uses the same dataset and includes `Overall_Craving_Score` as an outcome. Its fitted models retain predictors from the target day (cells 18 and 21), and its persistence benchmark fills missing lag-1 values with the mean of the test targets (cell 27). These conditions affect the interpretation of its reported scores even though its test days are also 26–30. The second notebook reviewed by Kate, *Smoking Addiction Insights*, provides context for the dataset and models. Its regression target is `Craving_Intensity_Peak`. [Nugroho's Kaggle notebook v1, script version 351856888](https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888) · [Notebook source comparison](../01_related_work_sources/README.md#1-work-using-our-exact-dataset) · [Kate's Milestone 2, p. 9](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=9)

For a direct numerical comparison, we will adapt Nugroho's fixed `Ridge(alpha=1)` and its lag and rolling-summary approach (cells 18 and 29). The inputs will be the common profile and, for each of `Overall_Craving_Score` and `Daily_Anxiety_Score`, the values on days *t*, *t − 1*, and *t − 2* and the 3- and 7-day rolling means and population standard deviations. Day *t* is lag 1 relative to the target on day *t + 1*. The adapted reference will use the within-participant window rules and Ridge preprocessing in Section 2. [Pinned notebook code](https://github.com/NumiKun/Smoking-Addiction/blob/aa3faf512362f941721a85793e65baf5c3c7d760/Model/time_series_forecasting.ipynb)

The adaptation will use the same target, timing, eligible fitting and scoring rows, and metrics as the team's variants. Its score provides a benchmark for the team's complete forecasting pipelines, which can differ from the adaptation in predictors, model family, or settings. The three comparisons against the team's own reference answer the question about added predictors because those variants share a modeling procedure. Any published Kaggle scores included in the report will be labeled with their original evaluation conditions.

## 5. Final evaluation and report evidence

Once the modeling and scoring rules are fixed, we will fit the four variants and adapted Kaggle Ridge on eligible rows from days 2–25. We will also score two simple baselines on the same evaluation rows. The **training mean** uses the mean outcome from the eligible fitting rows, and **persistence** uses the participant's latest observed craving score through day *t*. Days 2–20 provide the mean for validation and days 2–25 provide the mean for final testing.

We will score test days 26–30 in order, keeping the model parameters and preprocessing fixed. Each forecast will use the observations available at its cutoff. For example, day 26 measurements can inform the day 27 forecast once day 26 is complete. The same one-day update rule applies during validation.

We will score the four variants, the adapted Kaggle reference, and the two baselines on the same rows, using raw predictions at full precision and equal weight per participant–day. In addition to MAE, we will report **RMSE**, which gives more weight to large errors, and **R²**, which compares squared error with a constant prediction equal to the evaluation period's observed mean. For each added predictor set, we will report `MAE(reference) − MAE(variant)`. A positive difference means the addition improved forecast accuracy.

We will report a pointwise 95% percentile interval for each test difference from 2,000 paired bootstrap replicates with seed `42`. Each replicate will sample participants with replacement and retain all test rows for each sampled participant. We will apply the same draws to the four variants so the intervals preserve both the pairing and the repeated observations within participants. The results will describe performance for these simulated participants over the observed test days.

To support the **Excellent (5/5)** methodology criterion, the report will link the data and modeling choices above to three types of evidence.

- **Reproducible preparation and selection.** Record split and fold counts, the data hash, code and library versions, seeds, commands, ordered candidates, fold MAEs, and final settings.
- **Sound evaluation.** Check that histories stay within participants, that later observations cannot affect an earlier forecast's inputs, that preprocessing uses the prescribed fitting rows, and that comparisons use identical scoring keys. Save keyed outcomes and predictions so a teammate can recompute the metrics and paired differences.
- **Fair Kaggle comparison.** Cite the notebook version and cells, document how its method was adapted, and report the matched reference score alongside the team variants and baselines.

Use the experiment record to link each reported result to its run. [Milestone 4 rubric](../../../docs/Rubric.md) · [Experiment record template](../../../docs/experiment_template.md)
