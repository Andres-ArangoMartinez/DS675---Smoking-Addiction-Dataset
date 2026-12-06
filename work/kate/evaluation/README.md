**Overview of the files in this directory:**

bootstrap_replicates.csv - Individual bootstrap replicate results.

evaluation_nicotine_final.ipynb - Google Colab notebook implementing final refitting, test evaluation and bootstrap analysis.

final_evaluation.py - Python script implementing the final evaluation workflow.

final_fit_log.csv - Final model fitting errors, observation counts and training diagnostics.

manifest.json - Test export metadata, file hashes and dataset specifications.

scored_predictions.csv - Test forecasts joined with observed craving scores for evaluation.

test_bootstrap.csv - Overall MAE differences and 95% paired participant bootstrap confidence intervals.

test_differences.csv - Overall and daily MAE differences between the reference model and feature-group variants.

test_forecasts_before_outcomes.csv - The 5,000 keyed test forecasts per method saved before joining observed outcomes.

test_metrics.csv - Overall and daily MAE, RMSE and R² for all eight forecasting methods on days 26–30.
