# Exploratory sweep for next-day craving prediction

**Ridge with the nine craving-history predictors had the lowest MAE among the learned models on days 21–25**. It reduced MAE from 0.520618 to **0.519596**, a gain of 0.001022 craving-score points over the current 23-feature Ridge. The participant’s historical median remained the strongest method at **0.502332**, ahead of the best Ridge by 0.017264 points. [Validation results](validation.csv)

The sweep ranked 208 configurations on the same 9,888 observed outcomes across three chronological folds. It then evaluated 22 configurations selected from that ranking, plus the historical median, on the same 4,932 observed outcomes on days 21–25. The three current-model scores reproduced. [Full ranking](rankings.csv) · [Independent verification](verification.json)

## Best configuration per family by pooled inner MAE

| Model and retained inputs | Pooled inner MAE | Current MAE, days 21–25 | Sweep MAE, days 21–25 | MAE gain |
| --- | ---: | ---: | ---: | ---: |
| Ridge, 9 craving-history predictors | 0.526604 | 0.520618 | **0.519596** | +0.001022 |
| Random Forest, 16 predictors by backward elimination | 0.528464 | 0.521596 | 0.521284 | +0.000312 |
| XGBoost, 8 predictors by backward elimination | 0.528471 | 0.522159 | 0.521477 | +0.000683 |
| Lasso, 23 inputs with 13 active raw predictors | 0.527179 | 0.520618 | 0.520131 | +0.000488 |
| Elastic Net, 23 inputs with 13 active raw predictors | 0.527219 | 0.520618 | 0.520248 | +0.000371 |
| Historical median | **0.514179** |  | **0.502332** |  |

MAE gain is the current same-family model’s MAE minus the sweep configuration’s MAE. Lasso and Elastic Net use the current Ridge as their comparator. The historical median was lower than each family winner on all five validation days. [Daily results](validation_by_day.csv)

## Settings and retained predictors

- **Ridge (`c125`)** used `alpha=3`. It retained craving lags 0, 1, and 2 and the 3- and 7-day craving means, standard deviations, and observation counts.
- **Random Forest (`c157`)** used 100 trees, `max_depth=6`, `min_samples_leaf=5`, and `max_features=1.0`. The days 21–25 refit retained `Gender`, `Occupation_Status`, and `Pouch_Strength_mg`. It also retained craving lags 0, 1, and 2, craving 3-day standard deviation, craving 7-day mean, standard deviation, and count, pouch-usage lags 1 and 2, pouch-usage 3-day standard deviation and count, and pouch-usage 7-day mean and count.
- **XGBoost (`c188`)** used 200 rounds, `max_depth=2`, `learning_rate=0.06`, `reg_lambda=10`, and `min_child_weight=15`. The refit retained craving lags 0, 1, and 2, craving 7-day mean, standard deviation, and count, `Pouches_Per_Day_mean_7d`, and `Pouch_Strength_mg`.
- **Lasso (`c092`) and Elastic Net (`c107`)** used `alpha=0.003`, with `l1_ratio=0.9` for Elastic Net. Both refits kept nonzero coefficients for the same 13 raw predictors. Those were `Gender`, `Nicotine_Use_Duration_Months`, and `Pouch_Strength_mg`, craving lags 0, 1, and 2, craving 3-day standard deviation and count, craving 7-day mean, standard deviation, and count, and pouch-usage lag 1 and 3-day count.

Lag 0 means the day before the target. The exact source names and the predictors chosen in each fold are available by candidate ID. [Fitted features and components](candidate_details.json)

## What changed across strategies

Each cell gives **pooled inner MAE / days 21–25 MAE** for the best configuration of that strategy by pooled inner MAE.

| Strategy | Ridge | Random Forest | XGBoost |
| --- | ---: | ---: | ---: |
| Published 23-feature model | 0.527363 / 0.520618 | 0.529538 / 0.521596 | 0.529405 / 0.522159 |
| Refined grid on the 23 features | 0.527356 / 0.520647 | 0.528779 / 0.521413 | 0.529127 / 0.522567 |
| Group comparison | 0.526604 / 0.519596 | 0.528499 / 0.521707 | 0.528580 / 0.522397 |
| Greedy backward elimination | 0.527138 / 0.520439 | 0.528464 / 0.521284 | 0.528471 / 0.521477 |
| Permutation-ranked features | 0.526714 / 0.520147 | 0.529090 / 0.521218 | 0.528647 / 0.521749 |
| PCA | 0.552618 / 0.552949 | 0.572859 / 0.568484 | 0.562968 / 0.560444 |
| Early stopping |  |  | 0.529309 / 0.522683 |

- **Feature selection produced the strongest gains.** The best group configuration kept craving history for Ridge and XGBoost and added habits for Random Forest. Only Ridge’s group winner improved on its published model on days 21–25. Backward elimination retained 22, 16, and 8 features for Ridge, Random Forest, and XGBoost. The permutation winners retained 16, 20, and 8, respectively. The permutation-ranked forest had the lowest forest MAE on days 21–25 by 0.000066 points over its inner-fold winner. The family selection in the main table follows the inner ranking.
- **PCA increased MAE for all three families.** The selected settings were 24 components for Ridge and 12 each for Random Forest and XGBoost. The days 2–20 refits captured 97.83% and 73.11% of standardized variance, respectively.
- **Early stopping produced a better XGBoost fit than the 500-round control.** The best rule used a two-day stopping slice and patience of 15 rounds. It selected 125, 168, and 124 rounds in the folds and 225 rounds for the days 21–25 refit. It reduced MAE from 0.523681 to 0.522683 against the matched 500-round control on days 21–25. The current XGBoost scored 0.522159 and the eight-feature backward configuration scored 0.521477. [Stopping curves and selected rounds](candidate_details.json)

## How the sweep was run

- The [published development manifest](../../../../../data/processed/next_day/development/manifest.json) supplies the original 23 features and the three expanding folds. Target days 2–10, 2–13, and 2–16 fit models scored on days 11–13, 14–16, and 17–20. Pooled MAE gives each of the 9,888 observed participant–day keys equal weight. The days 21–25 comparison generated 5,000 forecasts from models refitted on days 2–20 and scored the same 4,932 observed outcomes for every method. Forecasts use measurements available through the preceding day.
- The sweep replayed the three published models on the same rows before testing new settings. The current model or the best refined-grid variant, whichever achieved lower pooled MAE on the 23 predictors, supplied the settings for that family's feature experiments. The shortlist was fixed from the inner ranking before evaluation on days 21–25. It included the best configuration per family and strategy, the published references, and the fixed XGBoost stopping control.
- The reference groups are profile (4), craving history (9), pouch history (9), and pouch strength (1). Group comparisons dropped each group in turn, tested history-only and craving-history-only variants, and added the existing psychology, habit, and combined groups. The craving and pouch history blocks each contain three lags and 3- and 7-day means, standard deviations, and observation counts.
- Backward elimination and permutation ranking used the last two days of each training window as an internal scoring slice. Backward elimination tested every single-feature removal at each step down to five raw predictors. To limit computation, the selector used at most 20 forest trees or 100 boosting rounds. Checkpoint subsets used the original tuned model size when refitted. Permutation ranking used eight within-day shuffles of each raw feature's transformed columns as a block and ranked the increases in MAE. Both methods then refit on the full fitting window. Subsets could vary across folds.
- PCA used the 23-feature reference after fold-fitted imputation, encoding, and missingness indicators. It standardized every transformed column inside the fold before fitting PCA and tested 3, 5, 8, 12, 16, 20, and 24 components. Ridge, Lasso, and Elastic Net used the original numeric scaling outside PCA. For Lasso and Elastic Net, a raw predictor counted as active if at least one of its encoded coefficients exceeded `1e-10` in absolute value.
- XGBoost early stopping monitored MAE for up to 500 rounds on the last one or two days of the fitting window, using patience of 15 or 35 rounds. The provisional fit and its preprocessor used only the earlier days. After choosing the round count, the pipeline refit its preprocessor and model on the full fitting window. The paired control used the same tree settings and 500 fixed rounds.
- The runner pinned the CPU environment, seed 42, and one thread per estimator. The verifier recomputed the MAEs from predictions, checked shared scoring keys and selection records, and reconstructed the historical median from the development inputs. Days 26–30 were kept outside the sweep. [Run record](run.json) · [Verification](verification.json)

## Grid settings

| Family | Search |
| --- | --- |
| Ridge | `alpha` 0.03, 0.1, 0.3, 0.6, 1, 2, 3, 5, 8, 12, 20, 40, 100 |
| Random Forest | 100 trees, depths 3/5/7, leaves of at least 5/20/60/120, `max_features` 0.6/1.0. On the best grid setting, adjusted one parameter at a time to 200/400 trees, depths 2/4/6, or `max_features=0.8`. |
| XGBoost | 100/200 rounds, depths 1/2/3, learning rates 0.03/0.06/0.1, `reg_lambda` 1/10. On the best grid setting, tested `min_child_weight` 5/15 crossed with `reg_lambda` 1/10, plus fixed 300/500-round runs. |
| Lasso and Elastic Net | `alpha` 0.0001/0.0003/0.001/0.003/0.01/0.03/0.1, crossed with `l1_ratio` 0.1/0.5/0.9 for Elastic Net. Both used cyclic updates, a tolerance of `1e-5`, and a 30,000-iteration cap. |

Every fitted setting and feature list is recorded in the [candidate details](candidate_details.json) and [run record](run.json). The [full ranking](rankings.csv), [fold MAEs](fold_scores.csv), [validation comparison](validation.csv), [daily MAEs](validation_by_day.csv), and [selection traces](selection_traces.json) support the tables above.
