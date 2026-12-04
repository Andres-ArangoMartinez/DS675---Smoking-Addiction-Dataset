# Milestone 4 evidence review

The report uses the frozen next-day test and Andres's two complementary development studies. The [approved protocol](methodology.md) defines the comparisons. The [work plan and execution record](work_plan.md) shows their order, and the [contribution record](contributions.md) identifies the documented work and AI assistance.

## Traceability of the report

| Claim or visual | Provenance and reproduction |
| --- | --- |
| Dataset identity, structure, and missing values | The [source record](../data/README.md) pins Kaggle v1 and its CSV hash. The [AI-assisted audit](../work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md) provides the code, notebook, and independent arithmetic behind the descriptive claims. |
| Figure 1 and training-period correlation | The [asset generator](../src/build_milestone4_assets.py) reconstructs the same 18,600 adjacent-day pairs from raw days 1–20 and computes pooled and participant-centered correlations. The full-panel correlations in the [dataset description](../work/andres/02_dataset_description/dataset_description.md#161-temporal-structure-within--and-between-participant-variation) use all 30 days. |
| Original Kaggle result | Nugroho's scores come from cell 29 of [notebook version 351856888](https://www.kaggle.com/code/rizkisuryanugroho/time-series-forecasting?scriptVersionId=351856888). The [related-work review](../work/andres/01_related_work_sources/README.md#1-work-using-our-exact-dataset) records the source, contemporaneous inputs, and comparison limits. |
| Matched Kaggle and team results, Tables 2–3 and Figure 2(a–b) | The [frozen test run](../work/andres/06_experiments/runs/final_20261203/README.md) adapts Ridge to the common cutoff, fits the five regressors, and scores all eight methods. The [independent scorer](../work/andres/06_experiments/verify_final.py) reads keyed forecasts and checks metrics, paired differences, and interval endpoints. |
| Complementary development scores, Figure 2(c–d) | The [AI-assisted sweep](../work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md) and [five-participant pilot](../work/andres/06_experiments/runs/participant_ridge_20261203/review.md) report their own days 21–25 scores. The [asset generator](../src/build_milestone4_assets.py) checks the fingerprints of both score files before plotting representative comparisons. |

The figures are project computations from the linked data and score records. The report attributes the benchmark design to its source and the analysis and implementation to their documented contributors. The [bibliography](../report/references.bib) identifies the modeling methods and software.

## Coverage of the Milestone 4 rubric

| Criterion | Report and repository evidence |
| --- | --- |
| Objectives (3 points) | Sections 1–2 name the numeric target, forecast horizon, simulation setting, panel size, predictor types, and outcome availability. [Task](../report/sections/01_introduction.tex) · [Data](../report/sections/02_data.tex) |
| Methodology (5 points) | Sections 2–4 explain the forecast cutoff, keyed data preparation, fitting-only preprocessing, chronological selection, common scoring cohort, and comparison with a cutoff-aligned Kaggle Ridge. [Methods](../report/sections/03_methodology.tex) · [Independent final verification](../work/andres/06_experiments/runs/final_20261203/verification.json) |
| Contributions and originality (4 points) | Sections 4–6 quantify the incremental value of the predictor groups, compare with the adapted Kaggle model and historical median, and place exploratory findings in development. Section 6 credits the documented member contributions and AI assistance. [Results](../report/sections/04_results.tex) · [Discussion](../report/sections/05_discussion.tex) · [Contributions](contributions.md) |
| Presentation (3 points) | The report uses numbered figures and tables with traceable inputs, links the original proposal and code, and names the members. The course also evaluates the group video and its complement to the report. [Build guide](../report/README.md) · [Video requirements](Rubric.md#submitting-your-work) · [Presentation guide](../presentation/README.md) |

## Repeat the checks

1. Use the [provenance](../data/provenance_AI_assisted/README.md) and [statistical audit](../work/andres/02_dataset_description/dataset_audit_AI_assisted/README.md#reproduce-without-replacing-recorded-results) commands to verify the source snapshot and dataset description.
2. Use the [final run commands](../work/andres/06_experiments/runs/final_20261203/README.md#reproduce-locally) with a fresh run ID. Compare the forecast SHA-256 and scoring output hashes against the [score record](../work/andres/06_experiments/runs/final_20261203/score_record.json). Compare the independent metrics, 18 changes, and six interval endpoints with [verification.json](../work/andres/06_experiments/runs/final_20261203/verification.json).
3. Use the [pinned report environment and build commands](../report/README.md#regenerate-the-figures-and-tables) to rebuild the two figures and two results tables. Open the compiled report, verify its page count and links, and compare the displayed values with the [recorded outputs](../results/README.md#report-assets).

The scientific review covers the repository evidence and the report. The [course submission rules](Rubric.md#submitting-your-work) separately specify the public group video and Week 14 discussion post.

## Verification recorded on December 4, 2026

- The online provenance verifier passed 27 checks. The fresh statistical audit matched 299 reference assertions, passed 323 independent checks, and passed all five audit tests.
- A clean Git export of revision bf2d681 passed all seven preparation tests and reproduced the final forecast SHA-256 and three score CSVs. The test manifest and independent verification also matched byte for byte. The final checks cover 144 metric values, 18 MAE reductions, and six interval endpoints.
- The saved development forecasts reproduced the model-selection, feature-group, and AI-assisted sweep checks. The pilot means were independently recalculated from its 25 saved predictions and matched to the observed outcomes by participant and day.
- The figure generator reproduced both figures and both results tables byte for byte. The PDF compiled to seven pages without LaTeX warnings. All 18 external destinations and six PDF section anchors responded. The navigation audit checked 345 local references across 23 guide and evidence files.
