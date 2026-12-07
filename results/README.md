# Recorded outputs

The [final evaluation](../work/andres/06_experiments/runs/final_20261203/README.md) records the frozen model specification, all eight held-out methods, the common 4,930 observed outcomes, and the independent verification. The [development findings](../work/andres/06_experiments/findings.md) document tuning and feature comparison. The [model and feature sweep](../work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md) and [participant-specific pilot](../work/andres/06_experiments/runs/participant_ridge_20261203/review.md) used development data.

The [development data manifest](../data/processed/next_day/development/manifest.json) records the source fingerprints and cohort sizes. The [preparation guide](../work/andres/05_data_preparation/README.md) explains how to reproduce the data exports. The [fold 1 trial](../work/andres/06_experiments/runs/fold1_trial_20261203/metrics.csv) checks a candidate from each family on the first validation fold.

The discussion also reports [Nahreg’s separate validation experiment](../work/nahreg/experiments/README.md). Its notebook records seven MAEs for days 21–25 and paired intervals for changes from the reference Ridge.

Kate's [held-out metrics](../work/kate/evaluation/test_metrics.csv) and [paired intervals](../work/kate/evaluation/test_bootstrap.csv) accompany the primary results. Andres's [original forecasts](../work/andres/06_experiments/runs/final_20261203/forecasts.csv) and Kate's [pre-scoring forecasts](../work/kate/evaluation/test_forecasts_before_outcomes.csv) support the independent score checks.

## MAE contrast conventions

The final tables use **reference MAE minus variant MAE** for [Andres](../work/andres/06_experiments/runs/final_20261203/paired_mae_differences.csv) and [Kate](../work/kate/evaluation/test_differences.csv). Positive values indicate a lower MAE for the variant. Table 6 displays these differences in thousandths of a craving-score point.

[Nahreg's development comparisons](../work/nahreg/experiments/holdout_comparisons.csv) use **first listed method minus second listed method**. Negative values favor the first method. When the first method is the variant and the second is the reference, negate the estimate and reverse and negate the interval endpoints to express the result using the final-table convention.

## Report assets

| Asset | Input evidence |
| --- | --- |
| [Adjacent-day training diagnostic](figures/milestone4_training_pairs.pdf) | Raw Kaggle v1 CSV restricted to days 1--20 |
| [Test and complementary development comparisons](figures/milestone4_heldout_comparison.pdf) | Verified daily test metrics and paired intervals, [AI-assisted exploratory sweep scores](../work/andres/06_experiments/runs/exploratory_sweep_20261203/validation.csv), and [pilot mean participant MAEs](../work/andres/06_experiments/runs/participant_ridge_20261203/group_mae.csv) |
| [Combined test metrics](tables/milestone4_paired_test_metrics.tex) and [combined bootstrap contrasts](tables/milestone4_paired_test_contrasts.tex) | Both implementations' published metrics, fitting records, and pooled intervals. Contrasts use thousandths of a craving-score point. |
| [Overall scores](tables/milestone4_test_metrics.tex) and [paired changes](tables/milestone4_test_differences.tex) | Full-precision test metrics and paired MAE differences |

[Regeneration commands](../report/README.md#regenerate-the-figures-and-tables) · [Asset generation code](../src/build_milestone4_assets.py)
