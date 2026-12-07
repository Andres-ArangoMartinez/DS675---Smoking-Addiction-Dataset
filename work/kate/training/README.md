# Kate's chronological training and validation

The [training notebook](train_nicotine_forecasting.ipynb) and [Python script](train.py) compare Ridge, Random Forest, and XGBoost on the shared development export. Ridge with alpha 1 was selected on the reference predictors. Development validation uses days 21–25.

| Artifact | Contents |
| --- | --- |
| [Fold metrics](candidate_fold_metrics.csv), [candidate ranking](candidate_ranking.csv), and [family selection](family_selection.csv) | Fitting and validation diagnostics, inner-fold rankings, and the outer-validation model comparison. |
| [Outer metrics](outer_metrics.csv) and [forecasts](outer_predictions.csv) | Scores and keyed forecasts for the feature groups, adapted Kaggle Ridge, and baselines. |
| [Frozen configuration](frozen_configuration.json) | Selected model, predictor lists, and preprocessing for final refitting. |

## Reproduce

For Colab, use the CPU setup in the training notebook. Place the [raw CSV](../../../data/raw/Nicotine_Craving_Anxiety_Dynamics_30Days.csv) and all [development files](../../../data/processed/next_day/development/), including the development manifest, in the same workspace. Run training before the [evaluation notebook](../evaluation/evaluation_nicotine_final.ipynb) and keep the frozen configuration and five fitted pipelines in the workspace's `model_results/` directory.

The [portable runner](../../../src/reproduce_kate.py) stages the same inputs from the **current checkout** and executes the two Python scripts in sequence. Use a new output directory. Run these commands from the repository root in PowerShell.

~~~powershell
py -3.14 -m venv .venv
& .venv/Scripts/python.exe -m pip install -r work/andres/06_experiments/requirements.txt
& .venv/Scripts/python.exe -B src/reproduce_kate.py --output-dir tmp/kate-reproduction
~~~

On Linux, use `python3.14 -m venv .venv` and `.venv/bin/python`. The notebook and script reruns used different recorded environments. See the [verification notes](../../../docs/evidence_review.md#final-integration-on-december-6-2026) for what reproduced and the remaining XGBoost validation-score difference.
