# Methodology proposal for Milestone 4

This proposal specifies how to test the team's agreed objective. We will predict tomorrow's `Overall_Craving_Score` for previously observed simulated participants and measure how the error changes when today's psychological measurements and daily habits are added to the participant's profile and recent craving and nicotine-use history. It builds on Kate Sazonova's feature-group comparison and her proposed models and metrics. [Team learning objective](../../../docs/learning_objective.md) · [Kate's Milestone 2, pp. 13–14](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

## 1. Data preparation and predictor groups

Start from the verified Kaggle version 1 CSV. The dataset audit documents the score range, missing values, and the complete set of participant–day keys. For any exploratory check that can influence model or feature choices, use training days only. Review the distribution of the craving score, missingness by variable and day, and how earlier scores vary within each participant. Record the data version and SHA-256 with the experiment. [Dataset and provenance](../../../data/README.md) · [Dataset audit](../02_dataset_description/dataset_description.md)

For each participant, align measurements available through day *t* with `Overall_Craving_Score` on day *t + 1*. Start with day 1 as history. Include a participant–day in evaluation when the target score is observed and at least one craving score was observed by the end of day *t*. This makes the persistence baseline available on every evaluated row. Use the same eligible keys for every model, even when an added predictor is missing. `Participant_ID` groups histories and `Day_Number` orders and splits observations.

| Predictor group | Proposed inputs available by the end of day *t* |
| --- | --- |
| **Profile** | Age group, gender, occupation, and months of nicotine use (`Age_Group`, `Gender`, `Occupation_Status`, `Nicotine_Use_Duration_Months`). Use the most recent available profile value. |
| **Recent history** | Craving (`Overall_Craving_Score`) and number of pouches (`Pouches_Per_Day`) on days *t*, *t − 1*, and *t − 2*. For each series, add the mean, population standard deviation, and number of observed values over the last 3 and 7 indexed days ending on day *t*. Add pouch strength (`Pouch_Strength_mg`) on day *t*. |
| **Psychological measurements** | Day-*t* anxiety, stress, mood, irritability, and restlessness (`Daily_Anxiety_Score`, `Perceived_Stress_Score`, `Mood_Score`, `Irritability_Score`, `Restlessness_Score`). |
| **Daily habits** | Day-*t* sleep duration and quality, caffeine intake, exercise, screen time, and social interaction (`Sleep_Duration_Hours`, `Sleep_Quality_Score`, `Caffeine_Intake_mg`, `Exercise_Minutes`, `Screen_Time_Hours`, `Social_Interaction_Hours`). |

Build day-specific lags within each participant. A missing measurement stays missing at its own day index. Each rolling summary uses the observations available in its window. With one observation, the mean equals that value and the population standard deviation is zero. With none, the count is zero and the mean and standard deviation are missing. This lets predictions start as soon as a participant has an observed craving score, with no fixed seven-day waiting period.

Within each training fold, fit median imputation for numeric inputs and add missing-value indicators for columns with missing training values. Fill categorical values with their training mode and one-hot encode the categories. Encode an unseen category as zeros for that field's indicator columns. Standardize numeric inputs for Ridge using the training mean and standard deviation. Apply the fitted transformations to the later days. Missing target scores are excluded from fitting and scoring.

## 2. Comparisons that answer the learning objective

Within each model family, compare four versions on the same participant–day keys. Fit and tune every version using the same folds and candidate settings for that family.

| Version | What the comparison with profile + history measures |
| --- | --- |
| Profile + history | Main reference for the feature comparisons |
| Profile + history + psychological measurements | Change in error when we add psychological measurements |
| Profile + history + daily habits | Change in error when we add daily habits |
| Profile + history + psychological measurements + daily habits | Change in error when we add both groups |

Use two simple benchmarks on the same rows. The **training mean** predicts the mean score in the fitting period. **Persistence** predicts the participant's last observed craving score through day *t*. These provide context for the main reference. If time permits, three secondary comparisons can show performance with profile plus psychology, habits, or both without the history group. The four primary versions answer the learning objective on their own.

## 3. Training, tuning, and testing

Split by the day of the **score being predicted**, keeping the day boundaries from Kate's chronological plan. Training covers target days **2–20**, validation **21–25**, and final testing **26–30**. Day 1 supplies history. The same simulated participants can appear across periods because the task estimates performance on their future days. [Kate's proposed day ranges, p. 14](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=14)

| Training target days | Inner validation target days |
| --- | --- |
| 2–10 | 11–13 |
| 2–13 | 14–16 |
| 2–16 | 17–20 |

Fit the model and preprocessing from scratch in each fold. Select the settings with the lowest mean fold MAE, giving each fold equal weight. Break ties in the recorded candidate order. Refit each combination on days 2–20 and report its validation scores on days 21–25. Use the validation MAE of the **profile + history** version to select one model family for all four final comparisons. If families tie, prefer Ridge, then Random Forest, then XGBoost. This keeps the algorithm fixed when measuring the change from adding variables.

| Model | Role and proposed tuning |
| --- | --- |
| **Ridge regression** | Regularized linear reference. Try `alpha` in `{0.01, 0.1, 1, 10, 100}`. Run the four Ridge comparisons first. |
| **Random Forest regression** | Tests nonlinear relationships. Sample 12 distinct configurations from `n_estimators` `{100, 200}`, `max_depth` `{5, 10, 20}`, `min_samples_leaf` `{1, 5, 10}` and `max_features` `{0.6, 1.0}`. |
| **XGBoost regression** | Tests boosting as a second nonlinear model. Sample 12 distinct configurations from `n_estimators` `{100, 200}`, `max_depth` `{2, 4, 6}`, `learning_rate` `{0.03, 0.1}`, and `reg_lambda` `{1, 10}`. Use squared-error regression with fixed boosting rounds for each candidate. |

Record candidate lists before training. Use seed `42` for candidate sampling and stochastic models and reuse each family's list across feature versions. Once the family, inputs, and settings are fixed, fit the four versions and the adapted Kaggle model using days 2–25. Compute the training-mean benchmark from those days as well. Evaluate all models and benchmarks on days 26–30. Forecast one day at a time. For example, once day 26 is complete, its observed measurements may enter the forecast for day 27. Model parameters and preprocessing stay fixed throughout the final evaluation.

Report **mean absolute error (MAE)** as the primary metric, in craving-score points, with RMSE and R² as secondary metrics. For each primary comparison, report `MAE(reference) − MAE(added inputs)`. Positive values mean lower error after adding inputs. Report the result on the same keys and give the number of observations and participants for each split. If feasible, estimate a paired 95% interval for each final MAE difference by resampling complete participant histories from the evaluation period with replacement. The paired interval accounts for repeated days within a participant and refers to the simulation studied here.

## 4. Fair comparison with the Kaggle notebook

The direct reference is Rizki Surya Nugroho's *Time-Series Forecasting*, Kaggle notebook version 1 (`351856888`). Its fitted models use variables from the row whose outcome they estimate. Its lag-1 persistence baseline is separate. We will describe the original scores as context because the fitted models used a different information cutoff. The repository's related-work review documents the version identification and code comparison. [Kaggle notebook v1](https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888) · [Version and code comparison](../01_related_work_sources/README.md#1-work-using-our-exact-dataset)

For a **matched comparison**, fit an adapted version of the notebook's fixed `Ridge(alpha=1)` using its lag and rolling-summary concept for craving and anxiety. Use the same three exact-day lags and 3- and 7-day mean and standard-deviation definitions as above, ending at day *t*. Include the common profile. Use the same target, forecast cutoff, eligible rows, preprocessing rules, fitting and scoring days, and metrics as the team models. This adaptation changes the inputs and timing explicitly. It serves as a numerical reference on our next-day task. [Pinned notebook code, feature engineering and Ridge](https://github.com/NumiKun/Smoking-Addiction/blob/aa3faf512362f941721a85793e65baf5c3c7d760/Model/time_series_forecasting.ipynb)

For each reported comparison, show the source version, target, input cutoff, feature set, split, metric, and whether the score comes from the notebook or a team run. The primary evidence for the added value of psychology and habits comes from the four versions in Section 2, where the model family and evaluation conditions are held common.

## 5. Evidence for the Methodology criterion

| What the rubric evaluates | Evidence to produce |
| --- | --- |
| Clear preparation, models, training, testing, and tuning | Document the data version, feature definitions, handling of missing values, chronological splits, model settings, and selection rules. |
| Sound methods | Record checks for unique keys, inputs available by the forecast cutoff, training-only preprocessing, and identical evaluation keys. Save predictions keyed by participant and target day so the metrics and paired differences can be recomputed. |
| Fair comparison with Kaggle | Cite the pinned notebook and report the adapted reference under the shared next-day protocol. Identify the distinct conditions of any scores quoted from the notebook. |

Record the code revision, input hash, environment, seed, candidates, fold scores, and commands for each eventual run. Use the [experiment record template](../../../docs/experiment_template.md). The review decisions for this proposal are the feature definitions, the model and tuning budget, and the matched Kaggle adaptation. [Milestone 4 rubric](../../../docs/Rubric.md)
