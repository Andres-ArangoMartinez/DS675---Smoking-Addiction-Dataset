README.md - Overview of the files in this directory.

candidate_fold_metrics.csv - Training and validation MAE, generalization gaps and fitting diagnostics for each candidate and chronological fold.

candidate_ranking.csv - Hyperparameter candidates ranked by pooled inner-validation MAE.

family_selection.csv - Outer-validation results used to select the best regression family.

frozen_configuration.json - Finalized model settings, predictor lists and preprocessing rules for final evaluation.

outer_metrics.csv - MAE, RMSE, and R² for the model variants and baselines on days 21–25.

outer_predictions.csv - Keyed forecasts generated during outer validation.

train.py - Python script implementing model training, hyperparameter tuning and validation.

train_nicotine_forecasting.ipynb - Google Colab notebook documenting and implementing the training and validation workflow.
