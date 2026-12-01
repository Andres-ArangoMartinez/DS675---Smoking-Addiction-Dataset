# Methodology proposal for Milestone 4

We will use supervised regression to predict a simulated participant's `Overall_Craving_Score` one day ahead. At the end of day *t*, the model will predict the score for day *t + 1* using information available through day *t*. The study asks whether today's psychological measurements, daily habits, or both improve forecasts beyond the participant's profile and recent craving and nicotine-use history. [Team learning objective](../../../docs/learning_objective.md) · [Kate Sazonova's Milestone 2, pp. 13–14](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

## 1. Forecast cohort and chronological split

The verified Kaggle version 1 CSV contains 30,000 records and 35 columns, with one record per simulated participant on each of days 1–30. The data audit records the SHA-256, unique participant–day keys, day coverage, predictor types, and observed target range of 0–10. The modeling analysis will use days 1–20 for descriptive checks that inform preparation and will reserve the later periods for validation and final evaluation. [Dataset provenance](../../../data/README.md) · [Dataset audit](../02_dataset_description/dataset_description.md)

A training-period check of the 20,000 raw rows found 211 missing craving scores. Among the added predictors, mood, exercise, screen time, and social interaction have 228, 241, 251, and 217 missing values, respectively. These counts support retaining rows with missing predictors and distinguishing their treatment from the eligibility rule for missing outcomes. Report the distribution of each numeric predictor, its quartiles and observed bounds, and missingness by day before fitting. In the current data, the observed bounds of caffeine intake (0–600 mg) and sleep duration (3.5–11 hours) illustrate why the numeric inputs to Ridge need a common scale.

On the 18,600 adjacent-day pairs with both craving scores observed in days 1–20, the pooled Pearson correlation is 0.859. It is −0.054 on the same pairs after subtracting each participant's mean over their available days 1–20. Similarity in participants' overall craving levels can account for much of the pooled association. This supports including a history-based reference and a simple persistence benchmark. The correlations are descriptive, and the participant means used for this check stay outside the forecasting pipeline.

We will construct each participant's history in `Day_Number` order. At the end of day *t*, a forecast can be issued if the participant has at least one observed craving score through that day. This makes persistence available for every forecast. The study treats the measurements recorded for day *t* as available at its close, consistent with the dataset's daily resolution. After building the histories, join the observed score for the same `Participant_ID` on day *t + 1*. A forecastable row with an observed outcome can be used for fitting or scoring, depending on the partition. A missing outcome affects scoring coverage, while missing predictors stay in the pipeline.

We will split by **target day**, following the chronological boundaries in Kate's proposal. Day 1 supplies the first history. Participants can appear in all three periods because the task is to predict their later observations. The following counts apply the eligibility rules to the verified CSV. [Kate's chronological split, p. 14](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=14)

| Period | Target days | Candidate rows | Without prior craving | Forecastable rows | Forecastable rows with missing outcome | Fitting or scoring rows |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Training | 2–20 | 19,000 | 10 | 18,990 | 201 | 18,789 |
| Model-family validation | 21–25 | 5,000 | 0 | 5,000 | 68 | 4,932 |
| Final test | 26–30 | 5,000 | 0 | 5,000 | 70 | 4,930 |

All 1,000 participants contribute fitting or scoring rows in every period. Report counts by period and test day so outcome availability is visible when interpreting the errors.

## 2. Data organization, predictors, and preprocessing

### Working tables

The raw CSV remains the source of record. Build histories from the unfiltered daily records within each participant, using each forecast's cutoff. For example, the forecast for target day 9 uses an origin on day 8, lags from days 8, 7, and 6, and rolling windows ending on day 8. If day 7 has a missing craving score, its lag stays missing and the window uses the scores that were observed. The outcome for day 9 is joined separately.

Use `(Participant_ID, target_day)` as the common key. Materialize the development data for target days 2–25 from raw days 1–25. Prepare the test data for days 26–30 after freezing the model family, settings, and preprocessing rules. The observed-outcome table contains a subset of the forecastable keys.

| Planned output under `data/processed/next_day/` | Contents |
| --- | --- |
| `development/features.csv`, `test/features.csv` | One row per forecastable key, with `origin_day` and the predictor columns before imputation, encoding, or scaling. |
| `development/targets.csv`, `test/targets.csv` | One observed `Overall_Craving_Score` per forecastable key with an observed outcome. Zero is a valid observed value. |
| `development/fold_memberships.csv` | Columns `fold`, `role`, `Participant_ID`, and `target_day`. Each row assigns an observed-outcome key to `fit` or `validation` in one fold. |
| `development/kaggle_features.csv`, `test/kaggle_features.csv` | The adapted Kaggle predictors from Section 4 on the same forecastable keys. These columns are reserved for the adapted Ridge model. |

For fitting, join the selected keys to predictors and their observed outcomes one-to-one. For validation and test, generate predictions on forecastable keys in the corresponding date block, then join outcomes for scoring. Each inner fold's scored keys must match its validation membership. Use a fixed list of predictor columns for each variant so that identifiers, days, outcomes, and fold roles stay outside the model matrix. Store the raw CSV hash, column lists, date ranges, and distinct key counts with the generated data. Require every membership key to resolve to one feature row and one observed outcome. [Data storage](../../../data/README.md)

### Predictor groups

The profile and recent history form the reference predictor set. Rolling means describe recent levels, standard deviations describe variation, and counts show how many observations contribute to each summary. Psychological measurements and habits form two additional groups available on the forecast-origin day.

| Group | Inputs available at the end of day *t* |
| --- | --- |
| Profile | Latest observed values of `Age_Group`, `Gender`, `Occupation_Status`, and `Nicotine_Use_Duration_Months`. |
| Recent history | `Overall_Craving_Score` and `Pouches_Per_Day` on days *t*, *t − 1*, and *t − 2*. For each series, calculate the mean, population standard deviation, and number of observed values over the 3- and 7-day windows ending on day *t*. Include `Pouch_Strength_mg` on day *t*. |
| Psychological measurements | Day-*t* `Daily_Anxiety_Score`, `Perceived_Stress_Score`, `Mood_Score`, `Irritability_Score`, and `Restlessness_Score`. |
| Daily habits | Day-*t* `Sleep_Duration_Hours`, `Sleep_Quality_Score`, `Caffeine_Intake_mg`, `Exercise_Minutes`, `Screen_Time_Hours`, and `Social_Interaction_Hours`. |

The most recent lags retain day-to-day detail, and the 3- and 7-day windows summarize shorter and longer recent patterns. These windows are fixed for the experiment. Each lag refers to its exact day within the participant's history. A missing value stays at that index. Rolling summaries use available values within the specified window, including partial windows at the start of the series. A window with one observed value has a standard deviation of zero. An empty window has a count of zero and a missing mean and standard deviation. The four variants contain 23, 28, 29, and 34 predictors before preprocessing. Keeping the groups identifiable lets each MAE difference refer to a specific set of measurements.

### Fold-specific preprocessing

The preparation will check documented types, ranges, and panel keys before engineering features. We will preserve valid extreme values and observed zeros. The audit flags some cross-field inconsistencies whose interpretation depends on the undocumented simulation rules. We will document those flags and retain the original measurements for the defined predictors. [Dataset quality and limitations](../02_dataset_description/dataset_description.md)

After creating lags and rolling summaries, we will fit preprocessing and the regressor as one pipeline in each fold. First drop any predictor that is entirely missing in the fitting rows and record the dropped column. For the remaining numeric predictors, use fitting-set median imputation and retain a binary indicator for each column with missing values in the fitting rows. The median limits the influence of extreme values and the indicator preserves whether a value was observed. Fill categorical predictors with the fitting-set mode, with lexicographic tie-breaking, then one-hot encode them to avoid imposing numerical distances. An unseen category is represented by zeros for that field's indicators.

For Ridge, subtract the fitting-set mean and divide by the fitting-set population standard deviation after imputation. Use a scale of one for a constant column. This makes the L2 penalty comparable across numeric inputs measured in different units. The tree models use thresholds on unscaled predictors. Keep binary indicators unscaled and pass a dense matrix to each estimator so zeros remain explicit values. Apply each fitted transformation unchanged to the corresponding validation or test rows.

## 3. Model selection and feature comparisons

We will use mean absolute error (**MAE**) to select the model and quantify the difference between predictor sets in craving-score points. Select the model family and its hyperparameters using the **profile + recent history** reference, then carry that configuration into all four variants. Fit each variant separately on its own predictors. The comparison estimates the value of the added measurements for this fixed modeling procedure. It answers what changes when the same procedure receives more inputs.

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

This example builds the fit and scoring keys for the inner folds from the verified CSV. Run it from the repository root. The `folds` dictionary provides the keys for the membership table. Membership depends on eligible keys and target days, so it is deterministic across models and runs.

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

Sample ensemble candidates uniformly without replacement from the Cartesian product of the listed values. Use seed `42` for sampling and stochastic model fitting. Record the ordered candidate lists, library versions, and effective defaults before fitting. Refit preprocessing and the model in each fold. For each candidate, pool the held-out absolute errors across the **9,888** distinct validation rows and divide by 9,888. Each participant–day therefore has the same weight, including in the four-day fold. Select the lowest pooled MAE within each family, resolving exact ties by the recorded candidate order. Retain each fold's MAE as a check on performance across time blocks.

We will then refit each family's selected reference model on days 2–20 and score it on days 21–25. The lowest reference MAE on days 21–25 determines the family, with exact ties resolved in the order Ridge, Random Forest, XGBoost. We will report the three families' reference scores and the four variants' validation scores for the selected family. The four variants will share the selected settings and use the same days 2–20 for fitting and days 21–25 for scoring.

## 4. Kaggle comparison under the same forecast protocol

Rizki Surya Nugroho's *Time-Series Forecasting* uses the same dataset and includes `Overall_Craving_Score` as an outcome. The fixed Ridge in the notebook fits on days 1–20 and retains predictors measured on the day of the outcome (cells 18, 20, 21, and 29). Its separate persistence benchmark fills missing lag-1 values with the test-target mean (cell 27). The notebook's scores describe those original conditions. Kate's second reference, *Smoking Addiction Insights*, provides background on the dataset and models through a regression on `Craving_Intensity_Peak`. [Nugroho's Kaggle notebook v1, script version 351856888](https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888) · [Notebook source comparison](../01_related_work_sources/README.md#1-work-using-our-exact-dataset) · [Kate's Milestone 2, p. 9](../../../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=9)

For the matched benchmark, keep the notebook's fixed `Ridge(alpha=1)` and its predictor families, and align them to the next-day forecast. This preserves the original model's access to the range of measurements recorded by the cutoff. Build the following **49 inputs before preprocessing** for the adapted Ridge only. [Pinned notebook code, cells 16, 18, 21, 23, and 29](https://github.com/NumiKun/Smoking-Addiction/blob/aa3faf512362f941721a85793e65baf5c3c7d760/Model/time_series_forecasting.ipynb)

| Predictor block | Adaptation to the end of day *t* |
| --- | --- |
| 31 daily measurements | Take all raw columns from day *t* except `Participant_ID`, `Day_Number`, `Overall_Craving_Score`, and `Daily_Anxiety_Score`, following the notebook's exclusions for the daily feature block. Convert `First_Pouch_Time` to minutes after midnight. Treat `Age_Group`, `Gender`, `Occupation_Status`, `Craving_Triggers`, `Attempted_To_Resist_Craving`, `Successfully_Resisted`, and `Major_Stress_Event_Today` as categorical. |
| 14 historical predictors | For each of `Overall_Craving_Score` and `Daily_Anxiety_Score`, use the values at *t*, *t − 1*, and *t − 2* and the rolling means and population standard deviations over 3 and 7 days ending at *t*. Day *t* is lag 1 relative to the forecast target. Use the participant-specific windows and missing-data rules in Section 2. |
| 4 engineered predictors | Use `Morning_Cravings_Score / (Evening_Cravings_Score + 1e-6)`, `Morning_Anxiety_Score / (Evening_Anxiety_Score + 1e-6)`, `Perceived_Stress_Score * Craving_Intensity_Peak`, and `Sleep_Quality_Score * Sleep_Duration_Hours` on day *t*. A missing input yields a missing derived value. |

Use the same Ridge preprocessing rules as the team, with categories learned from fitting rows and scaling fitted after imputation. Like the four team variants, refit the adapted Ridge on fitting keys from days 2–25 and score the common test keys on days 26–30 using the same cutoff and metrics. Report the original results with their protocol and the adapted result with the matched protocol. The matched result compares complete forecasting pipelines. The three comparisons with the team's own reference estimate the added value of the selected measurements under a fixed modeling procedure.

## 5. Final evaluation and report evidence

Once the modeling and scoring rules are fixed, we will fit the four variants and adapted Kaggle Ridge on eligible rows from days 2–25. We will also score two simple baselines on the same evaluation rows. The **training mean** uses the mean outcome from the eligible fitting rows, and **persistence** uses the participant's latest observed craving score through day *t*. Days 2–20 provide the mean for validation and days 2–25 provide the mean for final testing.

We will freeze the feature lists, candidate selection, and scoring rules before final evaluation. Generate and save predictions for test days 26–30 in order, keeping the model parameters and preprocessing fixed, then join the observed outcomes for scoring. Once day 26 is complete, its observed measurements can inform the day 27 forecast. Apply the same one-day update rule during validation.

We will score the four variants, the adapted Kaggle reference, and the two baselines on the same rows using raw predictions at full precision and equal weight per participant–day. **RMSE** emphasizes large errors and expresses their size in craving-score points. **R²** compares squared error with a constant prediction equal to the evaluation period's observed mean. Report each added group's `MAE(reference) − MAE(variant)` overall and by test day. A positive difference means lower error with the additional predictors. Interpret each difference alongside performance against persistence so the added group's gain and the model's performance against a simple forecast are both visible.

We will report a pointwise 95% percentile interval for each overall test difference from 2,000 paired bootstrap replicates with seed `42`. Each replicate samples as many participants as appear in the test scoring set, with replacement. Retain all scored rows for each draw, including repeats, and recompute the row-weighted difference. Use the same draws across variants to preserve pairing. The intervals describe participant-to-participant uncertainty conditional on these fitted models and test days. The results concern future days for previously observed simulated participants with scorable outcomes.

To support the **Excellent (5/5)** methodology criterion, the report will link the data and modeling choices above to three types of evidence.

- **Reproducible preparation and selection.** Record split and fold counts, the data hash, code and library versions, seeds, commands, ordered candidates, fold MAEs, and final settings.
- **Sound evaluation.** Check exact-day lags, partial windows, and participant boundaries. Changing later observations or their missingness must leave earlier predictors and forecastable keys unchanged. Record which fitting rows produced the medians, categories, and scale statistics in each fold. Compare the scoring keys across all variants and benchmarks and save keyed predictions and outcomes so the metrics can be recalculated.
- **Fair Kaggle comparison.** Cite the notebook version and cells, publish the original and adapted protocol details, and report the matched reference score alongside the team variants and baselines.

Use the experiment record to link each reported result to its run. [Milestone 4 rubric](../../../docs/Rubric.md) · [Experiment record template](../../../docs/experiment_template.md)
