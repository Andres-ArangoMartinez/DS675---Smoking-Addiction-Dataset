# Milestone 4 execution record

The team used the same keyed development export and chronological split. The [methodology](methodology.md) defines the protocol and implementation differences. The [original work plan](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/e760fc41cc5af59039f5cbead0b845b01cb41a43/docs/work_plan.md) records the pre-experiment design.

## Development experiments

Training and inner tuning used target days 2–20. Outer validation scored 4,932 observed participant-days on days 21–25.

| Member | Completed work and evidence |
| --- | --- |
| Andres | Prepared and verified the shared inputs. Ran the first-fold trial, tuned and compared three families, and evaluated four predictor sets with the selected Ridge settings. [Preparation code and checks](../work/andres/05_data_preparation/README.md) · [Development runner](../work/andres/06_experiments/run_development.py) · [Run records](../work/andres/06_experiments/README.md) |
| Kate | Reconstructed and checked the keyed inputs, tuned three families on the reference predictors, and compared the four Ridge variants, the adapted Kaggle model, and baselines. [Training notebook](../work/kate/training/train_nicotine_forecasting.ipynb) · [Family selection](../work/kate/training/family_selection.csv) · [Validation metrics](../work/kate/training/outer_metrics.csv) |
| Nahreg | Tuned the families separately by predictor set and measured paired MAE differences on the outer validation days. The notebook and filenames label this period a holdout. [Executed notebook](../work/nahreg/experiments/experiment_notebook.ipynb) · [Validation metrics](../work/nahreg/experiments/holdout_summary.csv) · [Paired comparisons](../work/nahreg/experiments/holdout_comparisons.csv) |

## Held-out evaluations

Andres and Kate each froze the chosen settings, refit on target days 2–25, then issued 5,000 forecasts per method for days 26–30. Both scored eight methods on the same 4,930 observed outcomes.

| Member | Completed work and evidence |
| --- | --- |
| Andres | Executed the freeze, forecast, and score stages and independently checked the recorded metrics and bootstrap intervals. [Runner](../work/andres/06_experiments/run_final.py) · [Frozen run and reproduction](../work/andres/06_experiments/runs/final_20261203/README.md) |
| Kate | Reconstructed test inputs, refit the frozen pipelines, saved pre-scoring forecasts, and evaluated metrics and paired uncertainty. [Evaluation notebook](../work/kate/evaluation/evaluation_nicotine_final.ipynb) · [Evaluation files](../work/kate/evaluation/README.md) · [Results summary](../work/kate/reporting/results.md) |

## Complementary exploratory analyses

- Andres led the team's AI-assisted sweep of regularization, feature selection, PCA, and stopping rules. The shortlist was evaluated on days 21–25. [Runner](../work/andres/06_experiments/run_sweep.py) · [Sweep evidence](../work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md)
- Andres compared shared and individual Ridge fits for five participants on days 21–25. The pilot ended under its recorded continuation rule. [Runner](../work/andres/06_experiments/run_participant_ridge.py) · [Pilot evidence](../work/andres/06_experiments/runs/participant_ridge_20261203/review.md)

Andres integrated the completed analyses into the report and generated its figures and tables. [Report and build guide](../report/README.md) · [Asset inputs](../results/README.md#report-assets) · [Evidence review](evidence_review.md)
