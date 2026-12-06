# **Nicotine Craving Forecasting - Experimental Results Summary**

## **1. Research objective**

The main objective of the project is to investigate the incremental predictive value of different feature groups for forecasting overall nicotine craving scores (`Overall_Craving_Score`).

The experiment investigates whether psychological measurements and lifestyle information improve predictive performance when added to a reference feature configuration consisting of participant profile and recent historical information about nicotine consumption and craving.

Three regression families were considered: Ridge Regression, Random Forest and XGBoost. The best-performing family was selected through chronological validation and subsequently used across four feature configurations to ensure a controlled comparison.

An adapted Ridge model based on Rizki Surya Nugroho's *Time-Series Forecasting* Kaggle project and three statistical baselines were also implemented for comparison.

## **2. Dataset and experimental design**

The original synthetic dataset contains 30,000 daily observations of 1,000 participants over 30 days, with 35 variables describing demographic characteristics, nicotine consumption, craving dynamics, psychological states and lifestyle habits.

The prediction task was formulated as one-day-ahead forecasting. All predictors used to forecast a target day's overall craving score were restricted to information available by the end of the preceding day.

### **Chronological data split**

| Period | Target days | Forecastable observations | Observed eligible outcomes |
| --- | --- | --- | --- |
| Initial history | 1 | — | — |
| Training | 2–20 | 18,990 | 18,789 |
| Outer validation | 21–25 | 5,000 | 4,932 |
| Final test | 26–30 | 5,000 | 4,930 |
| Final fitting | 2–25 | 23,990 | 23,721 |

Ten potential forecasts were excluded on day 2 because the participants had no observed craving history. Observations with missing target values were excluded from fitting and scoring but retained for forecast generation where eligible.

The chronological split evaluates predictive performance on future observations of previously observed participants.

### **Inner cross-validation**

Three expanding-window chronological folds were used for hyperparameter optimization.

| Fold | Fitting days | Fitting observations | Validation days | Scored observations |
| --- | --- | --- | --- | --- |
| 1 | 2–10 | 8,901 | 11–13 | 2,964 |
| 2 | 2–13 | 11,865 | 14–16 | 2,960 |
| 3 | 2–16 | 14,825 | 17–20 | 3,964 |
| Total validation | — | — | 11–20 | 9,888 |

Hyperparameter candidates were ranked using pooled MAE across all 9,888 inner validation scoring observations.

## **3. Feature configurations**

Four main feature configurations were evaluated.

| Configuration | Feature groups | Predictors before preprocessing |
| --- | --- | --- |
| Reference | Participant profile and recent history | 23 |
| Add psychology | Reference + psychological measurements | 28 |
| Add habits | Reference + daily lifestyle habits | 29 |
| Add both | Reference + psychology + habits | 34 |
| Adapted Kaggle Ridge | Extended daily, historical and engineered predictors | 49 |

### **Reference features**

The reference configuration includes participant age group, gender, occupation, nicotine-use duration, pouch strength and historical measurements of overall craving and daily pouch consumption.

For both craving and pouch consumption, historical features include observations from the origin day and two preceding days, rolling means, population standard deviations and observed-value counts over three-day and seven-day windows.

### **Psychological features**

The psychological feature group consists of daily anxiety score, perceived stress score, mood score, irritability score and restlessness score.

### **Lifestyle features**

The lifestyle feature group consists of sleep duration, sleep quality, caffeine intake, exercise duration, screen time and social interaction duration.

### **Adapted Kaggle Ridge**

The adapted benchmark uses 49 predictors, including 31 daily measurements, 14 historical craving and anxiety measurements, and four engineered ratios and interactions.

The original Kaggle model was adapted to enforce a strict one-day-ahead forecasting cutoff and participant-specific historical calculations. Its original Ridge regularization parameter, `alpha=1`, was retained.

The adapted benchmark compares complete forecasting pipelines, whereas the four main configurations isolate the incremental value of specific feature groups under a fixed modeling procedure.

## **4. Data preprocessing and implementation decisions**

The following preprocessing and model-training choices were implemented where the methodology did not prescribe exact parameters.

| Component | Implementation |
| --- | --- |
| Numerical missing values | Median imputation |
| Categorical missing values | Dedicated missing-value category |
| Categorical encoding | Full one-hot encoding |
| Unknown categorical levels | Ignored during transformation |
| Ridge numerical feature scaling | StandardScaler |
| Random Forest and XGBoost scaling | None |
| Missing target values | Excluded from fitting and scoring |
| Random Forest random seed | 42 |
| XGBoost random seed | 42 |
| Prediction clipping | None |
| Observation weighting | Equal participant-day weighting |
| Early stopping | Disabled |
| Model selection metric | MAE |

Median imputation was selected because of its relative robustness to extreme observations. One-hot encoding was used to avoid introducing artificial ordinal relationships between categorical values. Numerical standardization was applied to Ridge Regression to ensure that regularization was not disproportionately influenced by predictor measurement scales.

All preprocessing parameters were fitted exclusively on the eligible fitting observations of each respective fold or training window.

The extreme values in the adapted benchmark's `Anxiety_Diurnal_Ratio` feature were retained because they resulted from the explicitly prescribed denominator adjustment of \(10^{-6}\). Altering these values would change the benchmark specification.

## **5. Hyperparameter optimization**

A compact, predetermined hyperparameter search was conducted to balance computational cost and model complexity.

### **Ridge Regression**

| Parameter | Search values |
| --- | --- |
| Alpha | 0.01, 0.1, 1, 10, 100, 1000 |

Total: 6 candidates.

### **Random Forest**

| Parameter | Search values |
| --- | --- |
| Number of trees | 60 |
| Maximum depth | 6, 12, unrestricted |
| Minimum samples per leaf | 5, 20 |
| Maximum feature proportion | 0.7 |

Total: 6 candidates.

### **XGBoost**

| Parameter | Search values |
| --- | --- |
| Number of trees | 100, 250 |
| Maximum depth | 2, 4 |
| Learning rate | 0.03, 0.1 |
| Minimum child weight | 5 |
| Subsample | 0.9 |
| Column subsample | 0.9 |

Total: 8 candidates.

In total, 20 hyperparameter configurations were evaluated across three chronological folds, resulting in 60 tuning fits. Three preliminary trial fits were also conducted before tuning.

All 63 trial and tuning fits completed without recorded fitting failures or unresolved convergence warnings.

### **Best inner cross-validation results**

| Model family | Best pooled validation MAE |
| --- | --- |
| **Ridge Regression** | **0.527313** |
| Random Forest | 0.528845 |
| XGBoost | 0.530019 |

### **Selected hyperparameters**

| Parameter | Ridge | Random Forest | XGBoost |
| --- | --- | --- | --- |
| Alpha | 1 | — | — |
| Number of trees | — | 60 | 100 |
| Maximum depth | — | 6 | 2 |
| Minimum samples per leaf | — | 5 | — |
| Maximum feature proportion | — | 0.7 | — |
| Learning rate | — | — | 0.1 |
| Minimum child weight | — | — | 5 |
| Subsample | — | — | 0.9 |
| Column subsample | — | — | 0.9 |

## **6. Model family selection**

The best candidate from each regression family was refitted using eligible observations from target days 2–20 and evaluated on the same 4,932 observed outcomes from days 21–25 using the reference feature configuration.

| Model | Training MAE | Validation MAE | Validation RMSE | Validation R² |
| --- | --- | --- | --- | --- |
| **Ridge Regression** | 0.542596 | **0.520545** | **0.669618** | **0.840290** |
| Random Forest | 0.534393 | 0.521811 | 0.671813 | 0.839241 |
| XGBoost | 0.539312 | 0.523242 | 0.673554 | 0.838407 |

Ridge Regression achieved the lowest MAE in both inner cross-validation and outer validation. Consequently, Ridge Regression with `alpha=1` was selected for the four main feature configurations.

The performance differences between the three regression families were relatively small. Nevertheless, Ridge achieved the highest predictive performance among the evaluated candidates while requiring considerably less computational complexity.

Some Random Forest configurations exhibited larger positive training-to-validation error gaps, suggesting greater susceptibility to overfitting.

## **7. Outer validation results**

All four feature configurations were fitted independently using the selected Ridge hyperparameters. The adapted Kaggle Ridge and three statistical baselines were evaluated on the same scoring population.

| Method | MAE | RMSE | R² |
| --- | --- | --- | --- |
| Reference | 0.520545 | 0.669618 | 0.840290 |
| Add psychology | 0.521334 | 0.670765 | 0.839742 |
| Add habits | 0.520244 | 0.669629 | 0.840285 |
| Add both | 0.521150 | 0.670668 | 0.839789 |
| Adapted Kaggle Ridge | 0.513284 | 0.660288 | 0.844709 |
| Training mean | 1.354771 | 1.675602 | −0.000047 |
| Persistence | 0.697405 | 0.894026 | 0.715306 |
| **Historical median** | **0.502332** | **0.650025** | **0.849499** |

The validation results indicated negligible differences between the four main feature configurations.

Adding psychological measurements slightly increased MAE, while adding lifestyle information slightly reduced it. Combining both feature groups did not improve upon the reference model.

The adapted Kaggle Ridge achieved the best performance among the fitted models, while the historical median baseline outperformed all regression models.

Following validation, the feature lists, model settings, preprocessing procedures and scoring rules were frozen before final testing.

## **8. Final held-out test results**

All five regression models were refitted using the 23,721 eligible observations from target days 2–25.

Each of the eight forecasting methods generated 5,000 finite forecasts for target days 26–30 before being joined with observed outcomes. All methods were evaluated on the same 4,930 observed participant-day outcomes.

### **Complete test performance table**

| Method | Predictors | MAE | RMSE | R² |
| --- | --- | --- | --- | --- |
| Reference | 23 | 0.531907 | 0.678168 | 0.838850 |
| Add psychology | 28 | 0.531679 | 0.677944 | 0.838956 |
| Add habits | 29 | 0.531925 | 0.678383 | 0.838748 |
| Add both | 34 | 0.531509 | 0.677828 | 0.839012 |
| Adapted Kaggle Ridge | 49 | 0.524142 | 0.670317 | 0.842560 |
| Training mean | — | 1.359607 | 1.689387 | −0.000031 |
| Persistence | — | 0.699290 | 0.894204 | 0.719826 |
| **Historical median** | — | **0.508347** | **0.656576** | **0.848948** |

### **Final test MAE comparison**

The reference configuration achieved an MAE of approximately 0.532 craving-score points and an R² of approximately 0.839. This demonstrates substantial predictive performance using participant profile and recent historical information alone.

The Add both configuration achieved the best performance among the four main variants, although its improvement over the reference configuration was negligible.

The adapted Kaggle Ridge achieved the best performance among all fitted regression models. However, the historical median remained the best-performing forecasting method overall.

## **9. Incremental predictive value of feature groups**

The primary comparison was calculated as:

\[ \Delta MAE=MAE_{\text{Reference}}-MAE_{\text{Variant}} \]

Positive differences indicate improved predictive accuracy, while negative differences indicate deterioration.

| Added feature group | MAE difference | Relative improvement |
| --- | --- | --- |
| Psychology | +0.000228 | +0.043% |
| Lifestyle habits | −0.000017 | −0.003% |
| Both | +0.000398 | +0.075% |

Adding five psychological predictors produced a very small improvement in predictive accuracy.

Adding six lifestyle predictors produced a negligible deterioration in performance.

Combining all eleven additional predictors produced the largest improvement among the three comparisons. However, increasing the number of predictors from 23 to 34, an increase of approximately 47.8%, reduced prediction error by only 0.075%.

These findings suggest that the additional information provides very limited incremental predictive utility under the selected forecasting procedure.

## **10. Statistical uncertainty analysis**

A paired participant-level bootstrap was performed to quantify uncertainty in the overall MAE differences.

The procedure used 2,000 bootstrap replicates with random seed 42. Participants were sampled with replacement, retaining all scored observations associated with each sampled participant, including repeated draws. Identical participant draws were used across the three feature-group comparisons.

Pointwise 95% percentile confidence intervals were calculated for each overall MAE difference.

| Comparison | MAE difference | 95% CI lower | 95% CI upper |
| --- | --- | --- | --- |
| Reference vs. Add psychology | +0.000228 | −0.001232 | +0.001687 |
| Reference vs. Add habits | −0.000017 | −0.000715 | +0.000727 |
| Reference vs. Add both | +0.000398 | −0.001147 | +0.001901 |

### **MAE differences and 95% confidence intervals**

All three confidence intervals include zero.

All three confidence intervals encompass zero. Therefore, none of the additional feature configurations demonstrates a statistically distinguishable improvement in predictive performance under the specified bootstrap procedure.

Furthermore, the estimated improvements and interval bounds are extremely small relative to the craving-score scale.

Although the results suggest negligible practical differences, formal statistical equivalence cannot be claimed because no equivalence margin was established before the experiment.

## **11. Daily test performance differences**

| Target day | Scored observations | Psychology ΔMAE | Habits ΔMAE | Both ΔMAE |
| --- | --- | --- | --- | --- |
| 26 | 987 | +0.000354 | +0.000606 | +0.000285 |
| 27 | 987 | +0.001333 | −0.000883 | +0.001661 |
| 28 | 985 | −0.000459 | +0.001941 | +0.000788 |
| 29 | 992 | +0.000049 | −0.000178 | +0.000375 |
| 30 | 979 | −0.000138 | −0.001579 | −0.001129 |
| **Overall** | **4,930** | **+0.000228** | **−0.000017** | **+0.000398** |

The incremental performance differences fluctuate across the five test days. No additional feature configuration consistently outperforms the reference model on every test day.

This further supports the finding that the contribution of the additional feature groups is small and inconsistent.

## **12. Statistical baseline comparison**

Three statistical baselines were included:

- **Training mean:** Mean craving outcome calculated across eligible fitting observations.
- **Persistence:** The participant's most recently observed craving score available at the forecast origin.
- **Historical median:** Median of all previously observed craving scores for the participant through the forecast origin.

The historical median was the strongest baseline and the best-performing method in both validation and testing.

| Method | Validation MAE | Test MAE |
| --- | --- | --- |
| Training mean | 1.354771 | 1.359607 |
| Persistence | 0.697405 | 0.699290 |
| Historical median | 0.502332 | 0.508347 |
| Reference Ridge | 0.520545 | 0.531907 |
| Adapted Kaggle Ridge | 0.513284 | 0.524142 |

The historical median achieved approximately 4.43% lower test MAE than the reference Ridge model and approximately 3.01% lower MAE than the adapted Kaggle Ridge.

This suggests that stable participant-specific historical craving patterns capture a substantial proportion of the predictable variation in the synthetic dataset.

The result also demonstrates the importance of including simple statistical baselines when evaluating machine learning approaches. High R² values and relatively low prediction errors do not necessarily establish that a fitted machine learning model provides additional value over simpler forecasting methods.

## **13. Generalization and overfitting**

The final training and test MAE values were as follows.

| Model | Final training MAE | Test MAE |
| --- | --- | --- |
| Reference | 0.537736 | 0.531907 |
| Add psychology | 0.536479 | 0.531679 |
| Add habits | 0.537368 | 0.531925 |
| Add both | 0.536295 | 0.531509 |
| Adapted Kaggle Ridge | 0.521612 | 0.524142 |

The final models exhibit relatively small training-to-test error differences, providing no substantial evidence of severe overfitting.

However, later observation periods may differ in predictive difficulty from earlier periods. Small or negative error gaps alone do not prove the absence of overfitting.

The overall rankings and conclusions obtained during outer validation remained largely consistent during final testing.

## **14. Experimental verification**

The following checks were completed during implementation:

- Source and processed development file hash verification.
- Forecast-key uniqueness and consistency.
- Chronological separation of fitting and validation observations.
- Verification of expected fitting, forecast and scoring counts.
- Independent reconstruction of historical lag and rolling features.
- Missing historical observation and participant-boundary checks.
- Future-observation perturbation checks using the independent feature reconstruction.
- Verification of fitting medians, categorical levels and Ridge scaling statistics.
- Verification that changing validation observations does not alter fitted preprocessing.
- Independent recalculation of MAE from saved keyed predictions.
- Verification of complete candidate scoring coverage.
- Freezing experimental configurations before final evaluation.
- Generation of all 40,000 test forecasts before joining outcomes.
- Verification of shared scoring populations and bootstrap resampling.

No fitting failures or unresolved convergence warnings were recorded during the final training stage.

## **15. Main findings and discussion points**

### **Finding 1: Ridge Regression was the strongest evaluated regression family**

Ridge Regression outperformed the evaluated Random Forest and XGBoost configurations during both inner cross-validation and outer validation.

This suggests that the forecasting relationships captured by the reference predictors can be modeled effectively using regularized linear regression.

The conclusion is limited to the evaluated hyperparameter configurations and does not establish that Ridge universally outperforms tree-based models for nicotine craving prediction.

### **Finding 2: Historical information provides substantial predictive value**

The reference model achieved an R² of approximately 0.839 and an MAE of approximately 0.532 points without requiring psychological or lifestyle measurements.

Recent historical craving measurements are likely to be particularly informative. Preliminary training-data analysis identified a Pearson correlation of approximately 0.91 between the seven-day historical craving mean and next-day craving scores.

### **Finding 3: Psychological information provides negligible incremental predictive value**

Adding psychological measurements reduced test MAE by approximately 0.043%. The associated confidence interval included zero.

The experiment therefore provides no convincing evidence of improved forecasting accuracy from adding these psychological measurements to the reference configuration.

This does not establish that psychological states are unrelated to nicotine cravings. Their predictive information may already be represented indirectly through historical craving measurements, or the selected features may not adequately capture temporally relevant psychological changes.

### **Finding 4: Lifestyle information does not meaningfully improve forecasting**

Adding daily lifestyle measurements resulted in effectively unchanged predictive performance, with a negligible increase in MAE.

This finding suggests limited incremental predictive value from the selected lifestyle measurements under the investigated forecasting procedure.

### **Finding 5: Combining feature groups offers little additional benefit**

The combined feature configuration produced a 0.075% reduction in test MAE despite using approximately 48% more predictors than the reference configuration.

The improvement was statistically indistinguishable from zero and extremely small in practical terms.

Consequently, the reference configuration appears sufficient to achieve comparable forecasting performance with fewer input requirements.

### **Finding 6: The adapted benchmark slightly improves predictive accuracy**

The adapted 49-input Kaggle Ridge achieved approximately 1.46% lower test MAE than the reference configuration.

However, because the adapted benchmark contains a broader range of daily and historical measurements and engineered interactions, this difference cannot be attributed to a specific feature group.

### **Finding 7: The historical median outperforms machine learning models**

The historical median achieved the lowest MAE, lowest RMSE and highest R² across all evaluated methods.

This is one of the most important findings of the experiment. It indicates that the additional complexity of the evaluated machine learning models did not translate into superior next-day forecasting performance relative to a simple participant-specific statistical approach.

## **16. Research limitations**

**Synthetic dataset.** The dataset contains simulated participant observations. Its predictive relationships may reflect the synthetic data-generation mechanism rather than actual human nicotine craving dynamics.

**Generalization to new participants.** The chronological split evaluates future observations of previously observed participants. Generalization to entirely unseen participants was not investigated.

**Conditional feature-group comparisons.** The main feature-group comparisons were conducted using the selected Ridge model with fixed hyperparameters. Other model families or alternative feature representations might capture different relationships.

**Limited hyperparameter search.** The compact search spaces were selected to balance computational cost and model complexity. More extensive optimization could potentially improve Random Forest or XGBoost performance.

**Short observation period.** The dataset covers only 30 days per participant, with five days allocated to final testing. Longer-term forecasting performance remains unknown.

**Predictive rather than causal analysis.** The experiment evaluates incremental predictive utility. It does not establish causal relationships between nicotine craving, psychological states or lifestyle habits.

**Statistical uncertainty.** Bootstrap confidence intervals are pointwise and conditional on the fixed fitted models and observed test days. They do not incorporate uncertainty from model selection or retraining.

**Statistical equivalence.** Confidence intervals including zero do not formally establish equivalence between feature configurations.

**Extreme engineered values.** The adapted Ridge benchmark contains extreme anxiety ratio values caused by near-zero denominators. These were retained to preserve the prescribed benchmark construction and may affect feature standardization.

**Measurement scope.** The dataset concerns nicotine pouch consumption. Findings should not automatically be generalized to cigarette smoking or other forms of nicotine consumption.

## **17. Overall conclusion**

The experimental results indicate that increasing the scope of predictors beyond participant profile and recent historical information provides negligible improvements in one-day-ahead nicotine craving forecasting within the investigated synthetic dataset.

Ridge Regression was selected as the best-performing regression family. The reference feature configuration achieved a test MAE of 0.531907, RMSE of 0.678168 and R² of 0.838850.

Adding psychological measurements, lifestyle information or both produced relative MAE improvements of 0.043%, −0.003% and 0.075%, respectively. All corresponding paired participant bootstrap confidence intervals encompassed zero.

The findings therefore support the conclusion that a restricted feature configuration can achieve forecasting performance comparable to more extensive configurations under the selected experimental procedure.

Furthermore, the historical median baseline outperformed all fitted regression models, highlighting the predictive importance of participant-specific historical craving patterns and the competitiveness of simple statistical forecasting approaches.

The main contribution of this research is demonstrating that increasing feature scope does not necessarily improve predictive performance and that additional data collection may provide limited benefits when sufficiently informative historical measurements are already available.
