# Dataset Description and Learning Objective

## Dataset

For Milestone 4, our team uses version 1 of the *Smoking Addiction Dataset*, published on Kaggle by DataSciKhan. It simulates daily nicotine pouch use, craving, psychological states, and habits. Each row represents one simulated participant on one day. The repeated daily measurements let us use each participant's earlier observations to forecast a later score. [Dataset source and provenance](../data/README.md)

## Data characteristics

The source CSV contains **30,000 rows and 35 columns**, with one record for each of **1,000 simulated participants on each of 30 indexed days**. The pair `Participant_ID` and `Day_Number` identifies each row and has no duplicates. The columns include categorical characteristics, such as age group and occupation, as well as numeric measurements, such as pouches used, anxiety score, and hours of sleep.

The target, `Overall_Craving_Score`, records the intensity of the desire to use nicotine on an observed scale of **0 to 10**. The raw file contains **29,651 observed scores and 349 missing scores (1.16%)**. We use the numeric score as the outcome and evaluate predictions only where the target score is observed. [Dataset audit and complete column inventory](../work/andres/02_dataset_description/dataset_description.md)

## Learning objective

**How much does prediction error change when we add today's psychological measurements, daily habits, or both to a model that already uses the participant's profile and recent craving and nicotine-use history?**

We use **supervised regression** to predict `Overall_Craving_Score` **one day ahead**. At the end of day *t*, the model predicts the score on day *t + 1* for a simulated participant with previous observations. Each prediction uses only information available by the end of day *t*. The participant ID groups records into histories.

We compare models using profile and recent history alone with versions that add psychological measurements, habits, or both. All versions are evaluated on the same participant–day observations so that the comparison measures how predictive performance changes when we add those inputs. This task retains Kate Sazonova's target and feature-group comparison and specifies the forecast horizon, the information available at prediction time, and the population being evaluated. [Kate Sazonova's Milestone 2, pp. 13–14](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13)

This section addresses the dataset description, data characteristics, and precise task definition required under *Objectives*. [Milestone 4 rubric](Rubric.md)
