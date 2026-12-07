# Nahreg Rastguelenian’s next-day craving experiment

The [executed notebook](experiment_notebook.ipynb) asks whether daily habits, psychological measurements, or both improve on a participant’s profile and recent craving and nicotine-use history when forecasting next-day `Overall_Craving_Score`. It uses the team’s [shared development data](../../../data/processed/next_day/development/), verifies all file hashes, schemas, and temporal boundaries against `manifest.json`, and compares Ridge, Random Forest, and XGBoost across the three chronological inner folds (days 2–20, $n = 9,888$ pooled validation rows).

Across all four standard predictor sets, **Ridge with $\alpha = 1$** achieved the lowest pooled inner-validation MAE, consistently outperforming Random Forest and XGBoost. A separate Ridge model using the 49 cutoff-aligned Kaggle-based inputs selected **$\alpha = 10$**.

## Validation on days 21–25

After refitting each selected model through day 20, the notebook generated 5,000 next-day forecasts and scored the same 4,932 observed participant-days for every method. Its output calls this period the “outer holdout.” The [team’s final test](../../andres/06_experiments/runs/final_20261203/README.md) covers days 26–30.

| Method | Inner Val MAE ($n = 9,888$) | Validation MAE ($n = 4,932$) | Validation RMSE | Validation Bias |
| --- | ---: | ---: | ---: | ---: |
| Participant’s historical median | 0.514179 | 0.502332 | 0.650025 | -0.042072 |
| Ridge with 49 Kaggle-based inputs ($\alpha = 10$) | 0.518892 | 0.513363 | 0.660377 | -0.010361 |
| Reference + daily habits ($\alpha = 1$) | 0.527581 | 0.520244 | 0.669629 | +0.003510 |
| Profile and history (reference Ridge, $\alpha = 1$) | 0.527313 | 0.520545 | 0.669618 | +0.004144 |
| Reference + both groups ($\alpha = 1$) | 0.529029 | 0.521150 | 0.670668 | +0.002709 |
| Reference + psychological measurements ($\alpha = 1$) | 0.528974 | 0.521334 | 0.670765 | +0.003130 |
| Persistence | 0.699900 | 0.697405 | 0.894026 | +0.003163 |

### Key findings

- **Added predictor groups:** Adding daily habits gave the largest improvement among the three additions, a reduction of $0.000301$ MAE points relative to the reference Ridge model (95% paired participant-bootstrap CI $[-0.001105, +0.000550]$, Wilcoxon $p = 0.777$). Adding psychological measurements ($+0.000789$, 95% CI $[-0.000860, +0.002545]$, $p = 0.349$) or both groups ($+0.000605$, 95% CI $[-0.001131, +0.002461]$, $p = 0.416$) slightly increased error. Because every 95% interval included zero, none of the additions yielded a statistically significant gain over the reference predictors.
- **Kaggle benchmark vs. reference:** The 49-input Kaggle Ridge model significantly outperformed the reference Ridge model by $0.007182$ MAE points (95% CI $[-0.011421, -0.003090]$, $p = 5.47 \times 10^{-4}$).
- **Historical median baseline:** The participant’s expanding historical median achieved the lowest MAE ($0.502332$) and RMSE ($0.650025$) of all seven methods, significantly outperforming both the Kaggle Ridge model ($\Delta\text{MAE} = +0.011032$, $p = 3.33 \times 10^{-7}$) and the reference Ridge model ($\Delta\text{MAE} = +0.018213$, $p = 7.73 \times 10^{-17}$).

## Saved evidence

[Model grid](grid_results.csv) · [Best settings](best_per_cell.csv) · [Inner-fold comparisons](inner_comparisons.csv) · [Baseline metrics](baselines.csv) · [Outer-validation forecasts](holdout_predictions.csv) · [Validation metrics](holdout_summary.csv) · [Paired comparisons](holdout_comparisons.csv)

The comparison label gives the order of subtraction. The reported interval for each comparison uses the same order. See the [sign conventions](../../../results/README.md#mae-contrast-conventions) for how these differences relate to the final tables.

## Reproduce the notebook

1. Copy `experiment_notebook.ipynb` and the contents of the [development export](../../../data/processed/next_day/development/) into the same empty working directory. The first cell reads `manifest.json` and verifies all input file hashes, schemas, and fold splits.
2. Open the copy in Jupyter with a Python kernel that has NumPy, pandas, SciPy, scikit-learn, and XGBoost installed. Run all cells in order with the copied files as the working directory.
3. Compare the generated `holdout_summary.csv` with the validation MAEs above. The file `holdout_comparisons.csv` reports each difference as the first method’s MAE minus the second’s (a negative difference favors the first method).
