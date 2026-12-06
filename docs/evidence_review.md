# Milestone 4 evidence review

The report presents Andres's and Kate's held-out results on the same 4,930 observed participant-days, Nahreg's development comparison, and two complementary development studies. Andres ran the individual-model pilot and led the team's exploration of AI-assisted model refinement. Nahreg compared three model families and measured the effect of adding predictors on the shared validation days. The [approved protocol](methodology.md) defines the primary comparisons. The [work plan and execution record](work_plan.md) shows their order, and the [contribution record](contributions.md) identifies the documented work and AI assistance.

## Traceability of the report

| Report item | Evidence |
| --- | --- |
| Dataset identity, structure, and missingness | [Source record](../data/README.md) and [independent data audit](../work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md). |
| Figure 1, adjacent-day correlations | The [asset generator](../src/build_milestone4_assets.py) reconstructs 18,600 pairs from days 1–20. The [full-panel audit](../work/andres/02_dataset_description/dataset_description.md#161-temporal-structure-within--and-between-participant-variation) uses all 30 days. |
| Figure 2 and Table 1, chronological windows and cohorts | [Development manifest](../data/processed/next_day/development/manifest.json) and [test manifest](../work/andres/06_experiments/runs/final_20261203/test_manifest.json). |
| Tables 2–3, search spaces and family selection | [Andres's candidate plan](../work/andres/06_experiments/runs/inner_tuning_20261203/candidate_plan.json), [Nahreg's grid results](../work/nahreg/experiments/grid_results.csv), [Kate's frozen grid](../work/kate/training/frozen_configuration.json), and [Kate's family selection](../work/kate/training/family_selection.csv). |
| Table 4, development feature groups | [Andres's validation](../work/andres/06_experiments/runs/development_v1/feature_validation.csv), [Kate's validation](../work/kate/training/outer_metrics.csv), and [Nahreg's validation](../work/nahreg/experiments/holdout_summary.csv). |
| Tables 5–6, common test metrics and paired intervals | [Andres's original forecasts](../work/andres/06_experiments/runs/final_20261203/forecasts.csv), [fit records](../work/andres/06_experiments/runs/final_20261203/forecast_record.json), and [frozen-run verification](../work/andres/06_experiments/runs/final_20261203/verification.json). Kate's [pre-scoring forecasts](../work/kate/evaluation/test_forecasts_before_outcomes.csv), [test metrics](../work/kate/evaluation/test_metrics.csv), and [paired intervals](../work/kate/evaluation/test_bootstrap.csv) support her implementation. |
| Figure 3, test and development comparisons | Panels (a–b) plot [Andres's daily test errors](../work/andres/06_experiments/runs/final_20261203/test_metrics_by_day.csv) and [paired intervals](../work/andres/06_experiments/runs/final_20261203/paired_mae_differences.csv). Panels (c–d) show the [AI-assisted sweep](../work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md) and [five-participant pilot](../work/andres/06_experiments/runs/participant_ridge_20261203/review.md) on development days 21–25. |
| Original Kaggle result | The project verified the three Ridge values in cell 29 (zero-based) of Nugroho's Kaggle notebook v1, script version 351856888. The [separate author revision](https://github.com/NumiKun/Smoking-Addiction/blob/aa3faf512362f941721a85793e65baf5c3c7d760/Model/time_series_forecasting.ipynb) shows the same values. The [comparison record](../work/andres/01_related_work_sources/README.md#1-work-using-our-exact-dataset) documents the different information cutoffs. |

Kate's current materials are the [training notebook and guide](../work/kate/training/README.md) and the [evaluation notebook and guide](../work/kate/evaluation/README.md). Andres's forecast CSV has SHA-256 `57aefab7880a3940d84aef2687a5297d79edcf100203fe079eb02d5ee824e2bd`.

The development comparison uses [Andres's validation scores](../work/andres/06_experiments/runs/development_v1/feature_validation.csv) and [Nahreg’s validation scores](../work/nahreg/experiments/holdout_summary.csv). Kate's [validation scores](../work/kate/training/outer_metrics.csv) use the same 4,932 observed participant-days as Andres and Nahreg. The [Nahreg notebook](../work/nahreg/experiments/experiment_notebook.ipynb) and [paired comparisons](../work/nahreg/experiments/holdout_comparisons.csv) document uncertainty for his implementation.

The figures are project computations from the linked data and score records. The report attributes the benchmark design to its source and the analysis and implementation to their documented contributors. The [bibliography](../report/references.bib) identifies the modeling methods and software.

## Coverage of the Milestone 4 rubric

| Criterion | Report and repository evidence |
| --- | --- |
| Objectives (3 points) | Sections 1–2 name the numeric target, forecast horizon, simulation setting, panel size, predictor types, and outcome availability. [Task](../report/sections/01_introduction.tex) · [Data](../report/sections/02_data.tex) |
| Methodology (5 points) | Sections 2–4 explain the forecast cutoff, keyed data preparation, fitting-only preprocessing, chronological selection, common scoring cohort, and comparison with a cutoff-aligned Kaggle Ridge. [Methods](../report/sections/03_methodology.tex) · [Independent final verification](../work/andres/06_experiments/runs/final_20261203/verification.json) |
| Contributions and originality (4 points) | Sections 4–6 quantify the incremental value of the predictor groups, compare with the adapted Kaggle model and historical median, and place exploratory findings in development. Section 6 credits the documented member contributions and AI assistance. [Results](../report/sections/04_results.tex) · [Discussion](../report/sections/05_discussion.tex) · [Contributions](contributions.md) |
| Presentation (3 points) | The report uses numbered figures and tables with traceable inputs, links the original proposal and code, and names the team. [Build guide](../report/README.md) |

## Repeat the checks

1. Use the [provenance](../data/provenance_AI_assisted/README.md) and [statistical audit](../work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md#reproduce-without-replacing-recorded-results) commands to verify the source snapshot and dataset description.
2. Use the [final run commands](../work/andres/06_experiments/runs/final_20261203/README.md#reproduce-locally) with a fresh run ID. Compare the forecast SHA-256 and scoring output hashes against the [score record](../work/andres/06_experiments/runs/final_20261203/score_record.json). Compare the independent metrics, 18 changes, and six interval endpoints with [verification.json](../work/andres/06_experiments/runs/final_20261203/verification.json).
3. Use the [pinned report environment and build commands](../report/README.md#regenerate-the-figures-and-tables) to rebuild the two figures and four results tables. Open the compiled report, verify its page count and links, and compare the displayed values with the [recorded outputs](../results/README.md#report-assets).

## Report review on December 6, 2026

The independent final scorer reproduced 144 metric values, 18 paired MAE changes, and six bootstrap bounds on the common 4,930 observed test outcomes. Joining Nahreg's 5,000 saved forecasts to the shared development targets by participant and day reproduced all seven validation MAEs on 4,932 observed outcomes. The 18 method-specific sweep winners matched the displayed validation scores. Both empirical figures reproduced byte for byte and both generated test tables matched their recorded text.

The earlier December 6 PDF had eight pages. Its six main sections cover the learning objective, data, methods, results, interpretation, and contributions. The 18 repository links to files or directories resolved in Git, including the referenced Markdown headings.

## Integration of Kate's published results on December 6, 2026

The report uses the [experimental summary](../work/kate/reporting/results.md) and the training and evaluation artifacts at revision `162bff287fb887292052d6fbed17eba7471afe17`. The checks below distinguish recalculation from a fresh fit.

- Joined [5,000 validation forecasts](../work/kate/training/outer_predictions.csv) to the 4,932 shared observed outcomes. Recalculated all 24 validation metrics. Kate's and Nahreg's four predictor variants differed by at most `1.82e-13` across the matching forecast keys. Their adapted Kaggle forecasts differed, with penalties of 1 and 10 respectively.
- Joined [5,000 forecasts per method](../work/kate/evaluation/test_forecasts_before_outcomes.csv) to 4,930 outcomes extracted from the raw CSV by participant and target day. Reproduced [144 overall and daily metrics](../work/kate/evaluation/test_metrics.csv), [18 paired differences](../work/kate/evaluation/test_differences.csv), and [all 6,000 bootstrap values](../work/kate/evaluation/bootstrap_replicates.csv) and six interval bounds within `1e-12`. Each day had 1,000 forecasts per method. Kate's scored keys and observed values matched the primary test export exactly.
- Recomputed the 20 published pooled tuning MAEs by weighting each [fold MAE](../work/kate/training/candidate_fold_metrics.csv) by its observed count. Verified the raw source and frozen configuration hashes against the [test manifest](../work/kate/evaluation/manifest.json), which was later renamed.
- Executed Kate's published training and evaluation scripts using a temporary directory staged with the manifest-verified development export and raw CSV. Only the hard-coded Colab input/output root was redirected in memory. With Python 3.14, NumPy 2.4.4, pandas 3.0.6, scikit-learn 1.9.1, and XGBoost CPU 3.4.1, the validation predictions matched as parsed and the final metrics, paired changes, and intervals matched to the reported six decimal places. The maximum test forecast difference was `1.56e-9` in the adapted Ridge. Random Forest and XGBoost scores differed. The local XGBoost winner was candidate 4 (250 rounds, depth 2, learning rate 0.03), versus published candidate 1 (100 rounds, depth 2, learning rate 0.10). Ridge with alpha 1 still won. The report used Kate's published tree scores. The original upload did not record the training environment.

## Independent verification from revision `0836098`

A clean Git export passed all seven preparation tests. The refit reproduced the original forecast SHA-256, the test manifest, the overall and daily metric CSVs, the paired contrasts, and the independent verification record. The latter recomputes 144 metrics, 18 MAE changes, and six interval limits. The [original pre-scoring forecast export](../work/andres/06_experiments/runs/final_20261203/forecasts.csv) has 5,000 distinct keys and matches the frozen record byte for byte.

An independent join to the raw targets verified Kate's 144 metrics, 18 contrasts, 6,000 bootstrap values, and six limits within `1e-12`. It also verified all 21 of Nahreg's published validation MAE, RMSE, and bias values. Replaying his outer-validation notebook cell with the archived selections reproduced its 5,000 keyed forecasts within `5.87e-13` and matched the saved metrics and paired comparisons. Reweighting the archived fold metrics verified all 145 pooled MAEs and all 13 family-and-predictor-set selections. Kate and Nahreg's four team variants differed by at most `1.82e-13` on the 5,000 common validation keys. The adjacent-day diagnostic used 18,600 raw pairs. Its pooled and participant-centered correlations were 0.859 and -0.054.

## Kate's reproduction comparison

The [archived training grid](../work/kate/training/frozen_configuration.json) and [training script](../work/kate/training/train.py) show seed 42, four worker threads, and CPU histogram boosting. The rerun used Python 3.14.4, NumPy 2.4.4, pandas 3.0.6, scikit-learn 1.9.1, and XGBoost CPU 3.4.1. The archived configuration does not record the complete environment. Kate's later [formatted training notebook](../work/kate/training/train_nicotine_forecasting.ipynb) identifies scikit-learn 1.8.0, XGBoost 3.1.3, and pandas 2.2.3 as versions used in her completed run. The full Python, NumPy, and hardware details are unspecified. The comparisons do not establish the cause of the differences.

| Family | Archived candidate | Rerun candidate | Archived inner MAE | Rerun inner MAE | Archived outer MAE | Rerun outer MAE | Absolute outer change |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Ridge | alpha 1 | alpha 1 | 0.527313236 | 0.527313236 | 0.520544884 | 0.520544884 | 0 |
| Random Forest | 60 trees, depth 6, leaf minimum 5 | Same | 0.528845376 | 0.528859418 | 0.521811437 | 0.521816210 | 0.000004773 |
| XGBoost | 100 rounds, depth 2, rate 0.10 | 250 rounds, depth 2, rate 0.03 | 0.530019286 | 0.529191908 | 0.523242150 | 0.522619219 | 0.000622931 |

Ridge remained the selected family. The largest difference across the 40,000 held-out forecasts was `1.56e-9` craving-score points, in the adapted Ridge. The daily and pooled metrics, contrasts, and interval limits matched to six decimal places. The report uses the member-authored tree-model scores. The [portable runner](../src/reproduce_kate.py) can run both archived scripts in a new workspace, using the packages installed in the active Python environment.

## Final integration on December 6, 2026

Integration used `2a5c90c065e07034af8d6ce506bdd20d3c5c3909` as the published base. The public CSV for Andres's original forecasts matched the frozen SHA-256 byte for byte. An independent join to the raw outcomes verified both sets of 5,000 forecast keys, 48 pooled metrics, 240 daily metrics, 36 MAE contrasts, and all six bootstrap intervals. All three baselines agreed across the two runs on the forecast keys.

The [formatted training notebook](../work/kate/training/train_nicotine_forecasting.ipynb) and [formatted evaluation notebook](../work/kate/evaluation/evaluation_nicotine_final.ipynb) were executed in order in a new workspace. Only the workspace root was redirected in the temporary copies. The checked-in notebooks retain their formatted sources. The rerun used Windows and Python 3.12.13, pandas 2.2.3, scikit-learn 1.8.0, XGBoost 3.1.3, NumPy 2.5.5, SciPy 1.18.1, joblib 1.6.0, and threadpoolctl 3.8.0.

| Model | Archived validation MAE | Notebook rerun MAE | Absolute difference |
| --- | ---: | ---: | ---: |
| Ridge | 0.520544884 | 0.520544884 | 0 |
| Random Forest | 0.521811437 | 0.521811437 | 0 |
| XGBoost | 0.523242150 | 0.523628138 | 0.000385988 |

All three winning configurations matched the archive. XGBoost selected candidate 1 (100 rounds, depth 2, learning rate 0.10) and its pooled inner MAE was 0.529785439 versus 0.530019286 archived. The exact XGBoost score difference remains unexplained. Ridge remained the selected family. All parsed forecasts, reported test metrics, contrasts, and interval bounds from the notebook run matched the published files exactly.

The integrated PDF compiled to eight pages. The clean build reproduced its text and links. The numerical audit matched 100 displayed values in Tables 3–6, and both figures regenerated byte for byte. The public link check verified 42 unique PDF destinations and six internal section destinations. The repository navigation audit checked 330 relative links across the principal guides.

## Verification recorded on December 4, 2026


- The online provenance verifier passed 27 checks. The fresh statistical audit matched 299 reference assertions, passed 323 independent checks, and passed all five audit tests.
- A clean Git export of revision bf2d681 passed all seven preparation tests and reproduced the final forecast SHA-256 and three score CSVs. The test manifest and independent verification also matched byte for byte. The final checks cover 144 metric values, 18 MAE reductions, and six interval endpoints.
- The saved development forecasts reproduced the model-selection, feature-group, and AI-assisted sweep checks. The pilot means were independently recalculated from its 25 saved predictions and matched to the observed outcomes by participant and day.
- The figure generator reproduced both figures and both results tables byte for byte. The PDF compiled to seven pages without LaTeX warnings. All 18 external destinations and six PDF section anchors responded. The navigation audit checked 345 local references across 23 guide and evidence files.

## Submission review against public revision `d1df7ad`

The [published report](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/d1df7ad7b508e2e5af2148c0911480c090d2dfa8/report/main.pdf) opened without authentication. Its text matched a clean LaTeX build. The [report PDF in this checkout](../report/main.pdf) clarifies the earlier full-panel audit, the interpretation of the metrics, and the population covered by the test.

| Review question | Evidence and judgment |
| --- | --- |
| Do the methods address the course objective? | The target is numeric, the horizon is one day, and the forecast population is previously observed participants. The [course crosswalk](../work/andres/06_experiments/course_review.md) identifies the DS675 lessons on feature engineering, fitting-only transformations, regularization, validation, attribute selection, and ensembles. Figure 2(c) illustrates the distinction between retaining input variance with PCA and reducing validation error. |
| Can a reader reproduce the result from GitHub? | A fresh Windows clone reproduced the frozen forecast SHA-256, all 144 metrics, 18 differences, and six interval bounds. The five fits used the same 23,721 training keys. All eight methods scored the same 4,930 outcomes. Both vector figures and both LaTeX tables matched their Git blobs. The published and revised reports each have seven pages. The revised PDF resolved 22 distinct external links across 18 addresses, including six section anchors. |
| What did the group contribution record establish at that revision? | Section 6 credited Kate’s original proposal and Kaggle review, Nahreg’s review of the refined objective, and Andres’s documented analysis and report integration. It also disclosed AI assistance. Nahreg subsequently published the experiment linked above. The current [contribution record](contributions.md) includes his implementation and analysis. |

The review covered active report and repository navigation. Six historical local path references in archived AI conversations depend on the original workspace. The [development comparison](../work/andres/06_experiments/runs/feature_comparison_20261203/review.md#reproduction-commands) now directs a fresh checkout to regenerate its working forecast file before running the independent scorer.
