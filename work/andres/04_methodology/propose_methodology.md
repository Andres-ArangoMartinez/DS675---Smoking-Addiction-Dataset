# Methodology proposal for Milestone 4

We will use supervised regression to predict a simulated participant's `Overall_Craving_Score` one day ahead. At the end of day *t*, the model will predict the score for day *t + 1* using information available through day *t*. The study asks whether today's psychological measurements, daily habits, or both improve forecasts beyond the participant's profile and recent craving and nicotine-use history. [Team learning objective](../../../docs/learning_objective.md) · [Kate Sazonova's Milestone 2, pp. 13–14](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

## 1. Forecast cohort and chronological split

The verified Kaggle version 1 CSV contains 30,000 records and 35 columns, with one record per simulated participant on each of days 1–30. The data audit records the SHA-256, unique participant–day keys, day coverage, predictor types, and observed target range of 0–10. The modeling analysis will use days 1–20 for descriptive checks that inform preparation and will reserve the later periods for validation and final evaluation. [Dataset provenance](../../../data/README.md) · [Dataset audit](../02_dataset_description/dataset_description.md)

A training-period check of the 20,000 raw rows found 211 missing craving scores. Among the added predictors, mood, exercise, screen time, and social interaction have 228, 241, 251, and 217 missing values, respectively. These counts support retaining rows with missing predictors and distinguishing their treatment from the eligibility rule for missing outcomes. Report the distribution of each numeric predictor, its quartiles and observed bounds, and missingness by day before fitting. In the current data, the observed bounds of caffeine intake (0–600 mg) and sleep duration (3.5–11 hours) illustrate why the numeric inputs to Ridge need a common scale.

On the 18,600 adjacent-day pairs with both craving scores observed in days 1–20, the pooled Pearson correlation is 0.859. It is −0.054 on the same pairs after subtracting each participant's mean over their available days 1–20. The contrast shows how much a pooled summary can reflect differences between participants. A history-based reference lets the experiment ask whether today's measurements add predictive information beyond that existing history. These correlations describe the training records. Participant centering is used here for diagnosis, and the forecasting features use each origin's observed history.

We will construct each participant's history in `Day_Number` order and pair the predictors available at the end of day *t* with the score for the same `Participant_ID` on day *t + 1*. A row is eligible for fitting and scoring if the target is observed and the participant has at least one observed craving score through day *t*. The history requirement lets the persistence baseline forecast every eligible row. We will apply these rules after building the histories and retain rows with missing predictors, so all comparisons use the same observations.

We will split by **target day**, following the chronological boundaries in Kate's proposal. Day 1 supplies the first history. Participants can appear in all three periods because the task is to predict their later observations. The following counts apply the eligibility rules to the verified CSV. [Kate's chronological split, p. 14](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=14)

| Period | Target days | Candidate rows | Missing target | Observed target with no prior craving score | Eligible rows | Participants |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Training | 2–20 | 19,000 | 201 | 10 | 18,789 | 1,000 |
| Validation | 21–25 | 5,000 | 68 | 0 | 4,932 | 1,000 |
| Final test | 26–30 | 5,000 | 70 | 0 | 4,930 | 1,000 |

## 2. Data organization, predictors, and preprocessing

### Working tables

The raw CSV remains the source of record. Build histories from the full sequence of daily rows within each participant before filtering for a missing target. For example, the forecast for target day 9 uses an origin on day 8, lags from days 8, 7, and 6, and rolling windows ending on day 8. If day 7 has a missing craving score, its lag stays missing and the window uses the scores that were observed. The outcome for day 9 is joined separately.

Use `(Participant_ID, target_day)` as the common key. Materialize the development data for target days 2–25 from raw days 1–25. Prepare the test data for days 26–30 when the model family, settings, and preprocessing rules are fixed. Within each period, use the same eligible keys for features and outcomes.

| Planned output under `data/processed/next_day/` | Contents |
| --- | --- |
| `development/features.csv`, `test/features.csv` | One row per eligible key, with `origin_day` and the predictor columns before imputation, encoding, or scaling. |
| `development/targets.csv`, `test/targets.csv` | One observed `Overall_Craving_Score` per eligible key. Zero is a valid observed value. |
| `development/fold_memberships.csv` | One entry per fold, role, and eligible key for target days 2–20. Each entry refers to a row in the common tables. |

Join predictors and outcomes one-to-one by key. Use a fixed list of predictor columns for each variant so that identifiers, days, outcomes, and fold roles stay outside the model matrix. Store the raw CSV hash, column lists, date ranges, and key counts with the generated data to make the assembly reproducible. [Data storage](../../../data/README.md)

### Predictor groups

The profile and recent history form the reference predictor set. Rolling means describe recent levels, standard deviations describe variation, and counts show how many observations contribute to each summary. Psychological measurements and habits form two additional groups available on the forecast-origin day.

| Group | Inputs available at the end of day *t* |
| --- | --- |
| Profile | Latest observed values of `Age_Group`, `Gender`, `Occupation_Status`, and `Nicotine_Use_Duration_Months`. |
| Recent history | `Overall_Craving_Score` and `Pouches_Per_Day` on days *t*, *t − 1*, and *t − 2*. For each series, calculate the mean, population standard deviation, and number of observed values over the 3- and 7-day windows ending on day *t*. Include `Pouch_Strength_mg` on day *t*. |
| Psychological measurements | Day-*t* `Daily_Anxiety_Score`, `Perceived_Stress_Score`, `Mood_Score`, `Irritability_Score`, and `Restlessness_Score`. |
| Daily habits | Day-*t* `Sleep_Duration_Hours`, `Sleep_Quality_Score`, `Caffeine_Intake_mg`, `Exercise_Minutes`, `Screen_Time_Hours`, and `Social_Interaction_Hours`. |

Each lag refers to its exact day within the participant's history. A missing value stays at that day index. Rolling summaries use available values within the specified window, including partial windows at the start of the series. A window with one observed value has a standard deviation of zero. An empty window has a count of zero and a missing mean and standard deviation.

### Fold-specific preprocessing

The preparation will check documented types, ranges, and panel keys before engineering features. We will preserve valid extreme values and observed zeros. The audit flags some cross-field inconsistencies whose interpretation depends on the undocumented simulation rules. We will document those flags and retain the original measurements for the defined predictors. [Dataset quality and limitations](../02_dataset_description/dataset_description.md)

After creating lags and rolling summaries, we will fit preprocessing and the regressor as one pipeline in each fold. Numeric predictors will use fitting-set median imputation, which is less sensitive to extreme values than the mean. A binary indicator will mark a missing value for each numeric column with missing values in the fitting rows. Categorical predictors will use the fitting-set mode, with lexicographic tie-breaking, followed by one-hot encoding so category labels have no artificial distances. An unseen category will be represented by zeros for that field's indicators. A predictor that is entirely missing in the fitting rows will be dropped for that fit.

For Ridge, the pipeline will subtract the fitting-set mean and divide by the fitting-set standard deviation after imputation, using a scale of one for a constant column. A common numeric scale helps make the L2 penalty comparable across inputs measured in different units. Trees split on predictor thresholds, so they will use unscaled predictors. The one-hot and missingness indicators will stay binary. Each fitted transformation will be applied unchanged to the corresponding validation or test rows.

## 3. Model selection and feature comparisons

We will use mean absolute error (**MAE**) to select the model and quantify the difference between predictor sets. MAE measures the average size of a forecast error in craving-score points. To keep the three comparisons focused on the predictors, we will select the model family and its hyperparameters using the **profile + recent history** reference and carry that configuration into all four variants. Each variant will be fitted separately on its own predictors.

| Variant | Predictor set |
| --- | --- |
| Reference | Profile + recent history |
| Add psychological measurements | Profile + recent history + psychological measurements |
| Add daily habits | Profile + recent history + daily habits |
| Add both groups | Profile + recent history + psychological measurements + daily habits |

We will tune each candidate on three **expanding-window folds** ordered by target day. Each fold fits on earlier days and scores on a later block. For example, days 11–13 serve as validation in fold 1 and become part of the fitting window in fold 2. Each target day in a validation block is scored with information through the preceding day, using the fold's fixed fitted pipeline. The table gives the verified counts after applying the same eligibility rules to every fold.

| Inner fitting target days | Eligible fitting rows | Inner validation target days | Eligible validation rows |
| --- | ---: | --- | ---: |
| 2–10 | 8,901 | 11–13 | 2,964 |
| 2–13 | 11,865 | 14–16 | 2,960 |
| 2–16 | 14,825 | 17–20 | 3,964 |

### Building the fold memberships

This example builds the fit and validation keys directly from the verified CSV using Python's standard library. The `folds` dictionary can be used to select rows from the working tables or to export the membership table. The seed for model tuning does not affect the membership.

```python
import csv
from collections import defaultdict
from pathlib import Path

csv_path = Path("data/raw/Nicotine_Craving_Anxiety_Dynamics_30Days.csv")
observations = {}
with csv_path.open(encoding="utf-8", newline="") as source:
    for row in csv.DictReader(source):
        day = int(row["Day_Number"])
        if day > 20:
            continue
        key = (row["Participant_ID"], day)
        if key in observations:
            raise ValueError(f"Duplicate participant-day key: {key}")
        observations[key] = bool(row["Overall_Craving_Score"].strip())

with_observed_history = set()
eligible_by_day = defaultdict(list)
for (participant, day), observed in sorted(
    observations.items(), key=lambda item: (item[0][1], item[0][0])
):
    if day >= 2 and observed and participant in with_observed_history:
        eligible_by_day[day].append((participant, day))
    if observed:
        with_observed_history.add(participant)

folds = {}
for number, (fit_end, validation_end) in enumerate(
    [(10, 13), (13, 16), (16, 20)], start=1
):
    folds[number] = {
        "fit": [key for day in range(2, fit_end + 1) for key in eligible_by_day[day]],
        "validation": [
            key for day in range(fit_end + 1, validation_end + 1)
            for key in eligible_by_day[day]
        ],
    }

for number, membership in folds.items():
    print(f"Fold {number}: {len(membership['fit']):,} fit, "
          f"{len(membership['validation']):,} validation")
```

Days **21–25** remain a separate validation block for comparing model families. Days **26–30** are reserved for the final test. The final refit uses days 2–25 as its fitting period.

### Models and hyperparameter selection

| Implementation | Why include it | Candidates |
| --- | --- | --- |
| `sklearn.linear_model.Ridge` | Shrinks coefficients with a squared L2 penalty. This helps control a linear fit with correlated inputs such as lags and rolling means. | Evaluate the full `alpha` grid `{0.01, 0.1, 1, 10, 100}`. |
| `sklearn.ensemble.RandomForestRegressor` | Averages randomized regression trees to model nonlinear relationships and interactions. Depth and minimum leaf size control individual tree complexity. | Sample 12 distinct combinations of `n_estimators` `{100, 200}`, `max_depth` `{5, 10, 20}`, `min_samples_leaf` `{1, 5, 10}`, and `max_features` `{0.6, 1.0}`. |
| `xgboost.XGBRegressor` | Adds trees sequentially to model remaining prediction error. Depth, learning rate, and regularization control the complexity of the ensemble. | Sample 12 distinct combinations of `n_estimators` `{100, 200}`, `max_depth` `{2, 4, 6}`, `learning_rate` `{0.03, 0.1}`, and `reg_lambda` `{1, 10}`. Use squared-error loss (`reg:squarederror`) and the specified number of rounds. |

We will use seed `42` to sample candidates and fit stochastic models. We will record the ordered candidate lists before fitting. For each candidate, we will fit preprocessing and the model anew in each fold. The lowest mean MAE across the three equally weighted folds determines the selected settings for each family, with exact ties resolved by the recorded candidate order.

We will then refit each family's selected reference model on days 2–20 and score it on days 21–25. The lowest reference MAE on days 21–25 determines the family, with exact ties resolved in the order Ridge, Random Forest, XGBoost. We will report the three families' reference scores and the four variants' validation scores for the selected family. The four variants will share the selected settings and use the same days 2–20 for fitting and days 21–25 for scoring.

## 4. Kaggle comparison under the same forecast protocol

Rizki Surya Nugroho's *Time-Series Forecasting* uses the same dataset and includes `Overall_Craving_Score` as an outcome. Its fitted models retain predictors from the target day (cells 18 and 21), and its persistence benchmark fills missing lag-1 values with the mean of the test targets (cell 27). These conditions affect the interpretation of its reported scores even though its test days are also 26–30. The second notebook reviewed by Kate, *Smoking Addiction Insights*, provides context for the dataset and models. Its regression target is `Craving_Intensity_Peak`. [Nugroho's Kaggle notebook v1, script version 351856888](https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888) · [Notebook source comparison](../01_related_work_sources/README.md#1-work-using-our-exact-dataset) · [Kate's Milestone 2, p. 9](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=9)

For a direct numerical comparison, we will adapt Nugroho's fixed `Ridge(alpha=1)` and its lag and rolling-summary approach (cells 18 and 29). The inputs will be the common profile and, for each of `Overall_Craving_Score` and `Daily_Anxiety_Score`, the values on days *t*, *t − 1*, and *t − 2* and the 3- and 7-day rolling means and population standard deviations. Day *t* is lag 1 relative to the target on day *t + 1*. The adapted reference will use the within-participant window rules and Ridge preprocessing in Section 2. [Pinned notebook code](https://github.com/NumiKun/Smoking-Addiction/blob/aa3faf512362f941721a85793e65baf5c3c7d760/Model/time_series_forecasting.ipynb)

The adaptation will use the same target, timing, eligible fitting and scoring rows, and metrics as the team's variants. Its score provides a benchmark for the team's complete forecasting pipelines, which can differ from the adaptation in predictors, model family, or settings. The three comparisons against the team's own reference answer the question about added predictors because those variants share a modeling procedure. Any published Kaggle scores included in the report will be labeled with their original evaluation conditions.

## 5. Final evaluation and report evidence

Once the modeling and scoring rules are fixed, we will fit the four variants and adapted Kaggle Ridge on eligible rows from days 2–25. We will also score two simple baselines on the same evaluation rows. The **training mean** uses the mean outcome from the eligible fitting rows, and **persistence** uses the participant's latest observed craving score through day *t*. Days 2–20 provide the mean for validation and days 2–25 provide the mean for final testing.

We will score test days 26–30 in order, keeping the model parameters and preprocessing fixed. Each forecast will use the observations available at its cutoff. For example, day 26 measurements can inform the day 27 forecast once day 26 is complete. The same one-day update rule applies during validation.

We will score the four variants, the adapted Kaggle reference, and the two baselines on the same rows, using raw predictions at full precision and equal weight per participant–day. **RMSE** emphasizes large errors and expresses their size in craving-score points. **R²** compares squared error with a constant prediction equal to the evaluation period's observed mean. MAE guides model selection and quantifies the effect of adding predictors through `MAE(reference) − MAE(variant)`. A positive difference means the addition improved forecast accuracy.

We will report a pointwise 95% percentile interval for each test difference from 2,000 paired bootstrap replicates with seed `42`. Each replicate will sample participants with replacement and retain all test rows for each sampled participant. We will apply the same draws to the four variants so the intervals preserve both the pairing and the repeated observations within participants. The results will describe performance for these simulated participants over the observed test days.

To support the **Excellent (5/5)** methodology criterion, the report will link the data and modeling choices above to three types of evidence.

- **Reproducible preparation and selection.** Record split and fold counts, the data hash, code and library versions, seeds, commands, ordered candidates, fold MAEs, and final settings.
- **Sound evaluation.** Check a participant's exact-day lags and partial windows by hand, then verify that changing later records leaves earlier predictors unchanged. Record which fitting rows produced the medians, categories, and scale statistics in each fold. Compare the scoring keys across variants and save keyed outcomes and predictions so a teammate can recompute the metrics and paired differences.
- **Fair Kaggle comparison.** Cite the notebook version and cells, document how its method was adapted, and report the matched reference score alongside the team variants and baselines.

Use the experiment record to link each reported result to its run. [Milestone 4 rubric](../../../docs/Rubric.md) · [Experiment record template](../../../docs/experiment_template.md)
