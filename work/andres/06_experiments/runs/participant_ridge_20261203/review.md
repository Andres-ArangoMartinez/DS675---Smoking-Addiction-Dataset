# Shared versus individual Ridge for next-day craving

The shared Ridge averaged **0.5722 MAE** and the individual Ridge models averaged **0.9163 MAE** across the first five participants. The individual models increased average error by **0.3442 craving-score points** and improved MAE for **1 of 5** participants. The historical median had the lowest group mean at **0.5160**.

## First five participants

MAE is in craving-score points. Each row compares all three methods against the same five observed outcomes on target days 21–25.

| Draw order | Participant | Training rows | Shared MAE | Individual MAE | Historical-median MAE |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | P0777 | 19 | 0.8615 | 1.0941 | 0.7200 |
| 2 | P0508 | 17 | 0.4196 | 0.8480 | 0.3600 |
| 3 | P0896 | 18 | 0.5162 | 0.4865 | 0.4800 |
| 4 | P0923 | 19 | 0.6319 | 0.9663 | 0.6500 |
| 5 | P0034 | 19 | 0.4316 | 1.1867 | 0.3700 |
| | **Equal-weight mean** | | **0.5722** | **0.9163** | **0.5160** |

## Next ten participants

The continuation rule required both a lower group mean MAE and improvement for at least three of the first five participants. The experiment stopped after the first group. Target days 26–30 remain reserved for the team's final test.

## Method and checks

Eligibility required at least one observed outcome on a prepared key in each period. All 1,000 participants qualified. Python's `random.Random(42).shuffle` ordered the sorted IDs without replacement.

Both approaches used the same 23 profile-and-history predictors and fixed `Ridge(alpha=1)`. The shared model trained on 18,789 observed outcomes from all 1,000 participants on target days 2–20. Each individual model trained on that participant's observed outcomes from the same days. Each model fit its own preprocessing on its training rows. The historical median used the participant's observed cravings through the day before each validation target.

An independent calculation reconstructed the draw, refit the Ridge forecasts using the normal equations, recomputed the cutoff medians, and checked the per-person and group MAEs and the stop decision. A second run under the pinned dependencies reproduced all four generated files byte for byte.

This is an exploratory result for five participants. [Per-participant MAEs](participant_mae.csv) · [Group MAEs](group_mae.csv) · [Predictions and outcomes](validation_predictions.csv) · [Run record](run.json) · [Runner](../../run_participant_ridge.py)
