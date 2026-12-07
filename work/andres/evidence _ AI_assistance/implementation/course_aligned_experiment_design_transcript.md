# Review DS675 experiment design

**Dates (New York)** 2026-12-03.  
**Original session** [Open in Codex](codex://threads/01a23cd6-ade5-7551-adbf-56eadbcbe3ac) · `01a23cd6-ade5-7551-adbf-56eadbcbe3ac`.  
**Recovery source** Codex rollout `sessions/2026/12/03/rollout-2026-12-03T11-57-11-01a23cd6-ade5-7551-adbf-56eadbcbe3ac.jsonl`.

**Available dialogue** 4 user messages, 2 assistant updates, and 3 assistant responses.
**Publication review** Marked redactions cover host path (21), internal memory metadata (1).

### Message 001

**Andres (user)** · source event `13`.

1. **Review the experiment design**
   > Review the approved methodology against the DS675 material on regression, regularization, validation, and ensembles in `TranscriptClasses/` and `Notebooks/`. Identify which techniques apply, cite the relevant lecture or notebook cells, and list the checks needed before fitting.

### Message 002

**Assistant update** · source event `16`.

I’ll locate the approved methodology and the DS675 materials, then trace each applicable technique to its source and build a pre-fit checklist.

### Message 003

**Assistant update** · source event `43`.

I found the team-approved next-day craving protocol and an existing course review. I’m checking the cited notebook cells against the protocol, especially where the course examples use ordinary cross-validation and the experiment needs chronological folds.

### Message 004

**Assistant response** · source event `64`.

The approved DS675 design fits the task. It forecasts the next day’s `Overall_Craving_Score` for previously observed simulated participants using information available at the close of the preceding day. The main comparison holds the model family, settings, and scoring rows fixed while adding psychological measurements, daily habits, or both to the profile-and-history reference. The key adaptation from the course is to use **expanding chronological folds** so that every validation forecast uses a model fitted on earlier days. [Approval record](../../../../docs/decisions.md) · [Approved protocol](../../../../work/andres/04_methodology/propose_methodology.md)

### Applicable DS675 techniques

Notebook cells are numbered from one.

| Technique | Application and course evidence |
|---|---|
| **Regression and feature engineering** | Predict a numeric score. Use exact-day lags and participant-specific 3- and 7-day summaries. Select by MAE in craving-score points and report RMSE and R² alongside it. [Linear regression notebook, cells 15–18](<[redacted host path]/Notebooks/3_Linear_regression,_feature_engineering.ipynb:401>) · [Regression lab, cell 28](<[redacted host path]/Notebooks/regression_lab.ipynb:788>) |
| **Ridge regularization** | Use L2 shrinkage to control coefficient size when lags and rolling summaries carry overlapping information. Standardize numeric inputs after imputation using fitting rows only. Tune `alpha` over `0.01, 0.1, 1, 10, 100`. [Week 4 regularized loss lecture](<[redacted host path]/TranscriptClasses/Week 4/2. Regularized loss functions.txt:29>) · [Regularization notebook, cells 3–4](<[redacted host path]/Notebooks/6_Regularization.ipynb:66>) |
| **Validation and hyperparameter selection** | Reuse the course’s pipeline and candidate-by-fold evaluation. Tune on three expanding folds within days 2–20, pool absolute errors over all 9,888 scoring keys, and use days 21–25 to select the family on the reference predictors. Reserve days 26–30 for final evaluation after settings are frozen. [Validation notebook, cells 2–7](<[redacted host path]/Notebooks/9_Hyperparameter_Tuning_and_Validation.ipynb:43>) · [Grid-search notebook, cells 12, 15 and 20](<[redacted host path]/Notebooks/gridsearch.ipynb:525>) |
| **Random Forest and gradient boosting** | Random Forest averages randomized regression trees and controls tree complexity through depth and minimum leaf size. XGBoost adds trees sequentially under squared-error loss, using the approved depth, learning rate, regularization, and round count. For each family, evaluate 12 seeded candidates and rank them by validation MAE. [Decision trees notebook, cells 9 and 12](<[redacted host path]/Notebooks/8_Decision_Trees.ipynb:205>) · [Ensembles notebook, cells 4 and 11](<[redacted host path]/Notebooks/11_Ensembles_and_Boosting.ipynb:87>) · [Week 7 gradient boosting lecture](<[redacted host path]/TranscriptClasses/Week 7/DS675.M11.V06. Gradient Boosting.txt:125>) |

### Checks before fitting

1. **Verify the data and joins.** Match the source and export hashes to the manifest. Assert unique `(Participant_ID, target_day)` keys, `origin_day = target_day - 1`, and one observed outcome per fitting or scoring key. Preserve observed zeros and valid extremes. Review predictor ranges and missingness by day. Keep forecastable rows with missing outcomes for forecast generation and exclude them from fitting and scoring.
2. **Test the forecast cutoff.** Hand-check exact-day lags, rolling means, population standard deviations, counts, persistence, and historical medians. For origin day 3 with scores `2, missing, 4`, expect lags `4, missing, 2`, a 3-day mean of `3`, standard deviation of `1`, count of `2`, persistence of `4`, and median of `3`. Change a later observation and confirm that earlier features and baselines stay identical. Check participant boundaries separately.
3. **Check fold membership and preprocessing isolation.** Confirm fit → validation windows of **2–10 → 11–13**, **2–13 → 14–16**, and **2–16 → 17–20**, with **2,964**, **2,960**, and **3,964** distinct scoring keys. Check the ordered predictor lists for the four variants (**23, 28, 29, 34** inputs) and exclude IDs, dates, outcomes, and baseline columns from `X`. Independently recalculate a fitting median, category vocabulary, and Ridge scaling statistic. Check that validation-only changes leave those values unchanged and that transformed matrices have matching column order and finite values.
4. **Lock the run and scoring rules.** Record the ordered 29 candidates, seed `42`, dependency versions, effective defaults, and tie rules. Before full tuning, confirm that one candidate per family in fold 1 uses **8,901** fitting outcomes and produces **3,000** finite forecasts, with MAE independently recomputed on **2,964** keyed outcomes. Record fit failures, warnings, and training and validation MAE for each candidate.
5. **Protect the final comparison.** Freeze the features, settings, and scoring rules before the days 2–25 refit. Save **5,000** forecasts per method before joining the **4,930** common observed outcomes for days 26–30. Include the cutoff-safe Kaggle `Ridge(alpha=1)` adaptation, training mean, persistence, and participant historical median. Report paired participant-bootstrap intervals for changes in MAE. [Approved training checks](../../../../work/andres/04_methodology/propose_methodology.md) · [Final evaluation protocol](../../../../work/andres/04_methodology/propose_methodology.md)

I reran the development export verifier and the independent scoring check on the saved individual run. The export matched **23,990 forecast keys**, **23,721 observed outcomes**, and **9,888 inner validation keys**. The saved run passed checks for **87 candidate-fold records** and **4,932 scoring keys** on days 21–25. I performed no new model fits or final-test evaluation. [Preparation verifier](../../../../work/andres/05_data_preparation/verify_preparation.py) · [Saved run verification](../../../../work/andres/06_experiments/runs/development_v1/verification.json)

### Message 005

**Andres (user)** · source event `73`.

redacta esto, en un formato de parrafos (no tabla) sin referenciar DS675 en su lugar puede ser curso de ML, se puede conservar las referencias a los notebooks

### Message 006

**Andres (user)** · source event `78`.

en ingles

### Message 007

**Assistant response** · source event `82`.

The approved experiment uses supervised regression to predict the next day’s `Overall_Craving_Score` for previously observed simulated participants. Each forecast uses measurements available by the end of the preceding day. The reference model uses participant profile and recent craving and nicotine-use history. Three additional variants add psychological measurements, daily habits, or both. Fitting all four variants with the same model family and settings, then scoring them on the same participant–day keys, shows how much each feature group changes forecast error.

The ML course’s regression and feature-engineering material supports using exact-day lags and participant-specific 3- and 7-day summaries. Ridge provides a linear model with L2 regularization, which helps control coefficient size when lags and rolling summaries contain overlapping information. The approved design tests five `alpha` values (`0.01`, `0.1`, `1`, `10`, and `100`). Numeric inputs are imputed and standardized using statistics learned from the fitting rows of each fold. MAE determines model selection and expresses the typical absolute error in craving-score points. RMSE and R² provide additional evaluation measures. [Linear regression notebook, cells 15–18](<[redacted host path]/Notebooks/3_Linear_regression,_feature_engineering.ipynb:401>) · [Regularization notebook, cells 3–4](<[redacted host path]/Notebooks/6_Regularization.ipynb:66>) · [Regression lab, cell 28](<[redacted host path]/Notebooks/regression_lab.ipynb:788>)

Random Forest and XGBoost test whether nonlinear relationships and interactions improve the forecasts. Random Forest averages randomized regression trees, with depth and minimum leaf size controlling the complexity of each tree. XGBoost adds trees sequentially under squared-error loss, with depth, learning rate, regularization, and the number of rounds set by the candidate configuration. The experiment evaluates 12 seeded configurations per ensemble and ranks them by validation MAE. [Decision trees notebook, cells 9 and 12](<[redacted host path]/Notebooks/8_Decision_Trees.ipynb:205>) · [Ensembles notebook, cells 4 and 11](<[redacted host path]/Notebooks/11_Ensembles_and_Boosting.ipynb:87>)

The validation design adapts the course’s cross-validation and grid-search workflow to the order in which observations become available. The three folds fit on target days 2–10, 2–13, and 2–16, then validate on days 11–13, 14–16, and 17–20, respectively. Candidate ranking pools absolute errors across all 9,888 validation keys, giving each participant–day equal weight. Days 21–25 are used to select the model family on the reference predictors and compare the four feature variants. Days 26–30 are reserved for final evaluation after the settings and scoring rules are frozen. [Validation notebook, cells 2–7](<[redacted host path]/Notebooks/9_Hyperparameter_Tuning_and_Validation.ipynb:43>) · [Grid-search notebook, cells 12, 15, and 20](<[redacted host path]/Notebooks/gridsearch.ipynb:525>)

Before fitting, verify the source and export hashes, confirm that each participant–day key is unique, and check that each target day follows its forecast origin by exactly one day. Review predictor ranges and missingness, preserving observed zeros and valid extreme values. Hand-check the lags, rolling summaries, persistence, and historical median for a participant with a missing observation. Confirm that histories stay within each participant and that changing a later observation leaves earlier forecasts’ inputs unchanged.

Check that fitting dates precede validation dates in every fold, that the four predictor lists have 23, 28, 29, and 34 inputs, and that validation-only changes leave fitted preprocessing statistics unchanged. Record the 29 candidate configurations, their order, seed `42`, dependency versions, and tie-breaking rules. Before full tuning, the first-fold trial should use 8,901 observed fitting outcomes and produce 3,000 finite forecasts per family, with MAE independently recalculated on 2,964 keyed outcomes.

For the final comparison, refit on days 2–25 and save 5,000 forecasts per method before joining the 4,930 common observed outcomes for days 26–30. Score the four variants, the adapted Kaggle Ridge model, and the training-mean, persistence, and historical-median baselines on those same outcomes. Use paired participant-bootstrap intervals to quantify uncertainty in the MAE differences. The development export and saved individual validation run passed their independent checks. The final-test evaluation remains pending.

### Message 008

**Andres (user)** · source event `90`.

redactalo en tono humano, reflexivo introducioendo la fase previa al inicio de los experimentos. en ingles.

### Message 009

**Assistant response** · source event `94`.

Before running the experiments, we went back to the ML course material to check whether our design would answer the question we care about. How much better can we predict tomorrow’s craving score if, alongside a participant’s profile and recent history, we also know how they felt and what they did today? That question gives us four versions of the same forecast: profile and history alone, then with psychological measurements, daily habits, or both. We’ll use the same model settings and score all four versions on the same participant-days so the comparison reflects the information added.

Ridge is a natural starting point. A participant’s latest craving score and their recent average can tell us some of the same things, and L2 regularization helps keep the coefficients in check when predictors overlap. Random Forest and XGBoost give us a way to see whether nonlinear relationships or interactions improve the forecast. We’ll compare five Ridge penalties and 12 configurations for each ensemble. Our main measure will be MAE because we can read it directly in craving-score points. We’ll also report RMSE and R². [Linear regression notebook, cells 15–18](<[redacted host path]/Notebooks/3_Linear_regression,_feature_engineering.ipynb:401>) · [Regularization notebook, cells 3–4](<[redacted host path]/Notebooks/6_Regularization.ipynb:66>) · [Ensembles notebook, cells 4 and 11](<[redacted host path]/Notebooks/11_Ensembles_and_Boosting.ipynb:87>)

The most important adjustment to the course examples is how we validate. Each fold has to reflect what we would have known when making the forecast. We’ll tune candidates on three expanding windows within days 2–20 and pool their absolute errors across 9,888 validation rows. We’ll then use days 21–25 to choose the model family using the reference predictors and compare the four feature sets. Days 26–30 will be used for final evaluation once those choices are fixed. [Validation notebook, cells 2–7](<[redacted host path]/Notebooks/9_Hyperparameter_Tuning_and_Validation.ipynb:43>) · [Grid-search notebook, cells 12, 15, and 20](<[redacted host path]/Notebooks/gridsearch.ipynb:525>)

Before the first fit, we’ll verify the data fingerprints, check for duplicate participant–day keys, and make sure each outcome is aligned with the preceding forecast day. We’ll check a few histories by hand, including one with a missing score, to confirm that a missing day stays in its correct lag position and that rolling summaries use only the participant’s available history. We’ll also check that changing a later observation leaves earlier predictors unchanged and that each fold learns its imputation, encoding, and scaling from its own fitting rows.

Once those checks pass, we’ll run one candidate from each family on the first fold. Each should use 8,901 fitting outcomes and produce 3,000 forecasts. We’ll independently recompute MAE on the 2,964 forecasts with observed outcomes before starting the full search. In the final evaluation, we’ll score all models and baselines on the same 4,930 observed outcomes. The participant’s historical median will be an especially useful benchmark. If a more complex model cannot improve on a forecast based on someone’s typical craving level, that result helps answer the original question.

## Selected execution records

Each entry provides the source event and the available project-relevant command, selected output, or paths. Selected outputs may omit intervening lines. Tool payloads and system records remain in the source session.

<details>
<summary>Shell call · source event 49</summary>

Source event `49` · after [message 003](#message-003).

~~~text
$p='work/andres/05_data_preparation/verify_preparation.py'; $a=Get-Content -Encoding UTF8 -LiteralPath $p; $a[0..28]; $a[238..($a.Length-1)]; Get-ChildItem -Name -LiteralPath 'data\raw'; py -3.14 -c "import pandas; print(pandas.__version__)"

Recorded exit code(s): 0, 0, 0
~~~

</details>

<details>
<summary>Shell call · source event 53</summary>

Source event `53` · after [message 003](#message-003).

~~~text
py -3.14 -B work/andres/05_data_preparation/verify_preparation.py

Recorded exit code(s): 0, 0, 0
~~~

</details>
