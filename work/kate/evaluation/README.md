# Kate's held-out evaluation

The [evaluation notebook](evaluation_nicotine_final.ipynb) and [Python script](final_evaluation.py) refit the five Ridge pipelines on observed outcomes from days 2–25. They save eight sets of 5,000 forecasts for days 26–30 before joining the 4,930 observed outcomes.

| Artifact | Contents |
| --- | --- |
| [Test manifest](manifest.json) | Metadata and hashes for the test export. The [development manifest](../../../data/processed/next_day/development/manifest.json) supplies the inputs to training and refitting. |
| [Fit log](final_fit_log.csv), [pre-scoring forecasts](test_forecasts_before_outcomes.csv), and [scored predictions](scored_predictions.csv) | Final fits, keyed forecasts, and the observed outcomes attached for scoring. |
| [Test metrics](test_metrics.csv) | Pooled and daily MAE, RMSE, and R² for all eight methods. |
| [MAE contrasts](test_differences.csv), [intervals](test_bootstrap.csv), and [bootstrap replicates](bootstrap_replicates.csv) | Reference MAE minus variant MAE. Positive values favor the variant. See the [sign conventions](../../../results/README.md#mae-contrast-conventions) for comparison with Nahreg's development results. |

## Reproduce

Keep the development inputs and the `model_results/` artifacts created by training in the same workspace. The evaluation code creates separate `test_export/` and `final_results/` folders. The [portable runner](../../../src/reproduce_kate.py) runs training and evaluation in sequence in a new directory. Use the [training setup and commands](../training/README.md#reproduce) and compare generated outputs with the published CSVs. [Experiment summary](../reporting/results.md)
