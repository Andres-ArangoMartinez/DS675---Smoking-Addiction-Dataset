# Milestone 4 final held-out run

Andres Arango Martinez · December 3, 2026 · Published frozen run

This run follows the approved next-day evaluation for target days 26–30. It ties the rubric’s requirements for the learning objective, reproducible methodology, and fair Kaggle attribution to the saved evaluation. [Methodology](../../../../../docs/methodology.md) · [Rubric](../../../../../docs/Rubric.md) · [Historical run write-up](report_draft.md) · [Integrated report](../../../../../report/main.pdf)

## Evidence

| Evidence | Contents |
| --- | --- |
| [Frozen configuration](frozen_config.json) | Base Git revision `2238e933ee5a1ec9591b2a1d9be912228e40ac53`, source and code fingerprints, development verification fingerprints, ordered predictor lists, effective model settings, preprocessing, fit and test cohorts, scoring, and bootstrap rules. |
| [Development selection and verification](../development_v1/verification.json) | Verified family selection from the 4,932 observed outcomes on days 21–25. The tuning stage used 29 candidates, 87 candidate-fold fits, and 9,888 distinct inner validation keys per candidate. [Candidate order](../inner_tuning_20261203/candidate_plan.json) · [Per-fold scores](../inner_tuning_20261203/candidate_folds.csv) · [Rankings](../inner_tuning_20261203/candidate_rankings.csv) · [Family scores](../development_v1/family_validation.csv) · [Development feature comparison](../feature_comparison_20261203/metrics_verification.json) |
| [Development manifest](../../../../../data/processed/next_day/development/manifest.json) and [test manifest](test_manifest.json) | Source and export SHA-256 fingerprints, typed schemas, fold memberships by count, and period and daily counts. The source is the verified Kaggle v1 CSV. [Data provenance](../../../../../data/README.md) |
| [Forecast record](forecast_record.json) and [original forecast CSV](forecasts.csv) | Five independent model fits on the same 23,721 keys and three baselines. The record captures fitted preprocessing checks, fitting MAE, warnings, and the hash of all 5,000 forecasts per method. The wide forecast CSV carries the participant ID, target day, origin day, and eight full-precision predictions for each key. |
| [Preparation verification](preparation_verification.txt) and [score record](score_record.json) | The preparation verifier reconstructed the test export independently from the source. Scoring reopened the saved forecast file, verified its fingerprint, and joined by participant and target day. The score record identifies the outcome file and the common scored keys by SHA-256. |
| [Independent verification](verification.json) | Recomputed 144 MAE, RMSE, and R² values, 18 paired differences, and six interval endpoints from saved predictions and outcomes. All matched within an absolute tolerance of `1e-12`. The verifier independently checked cutoff alignment, common cohorts, baseline values, and stage fingerprints. |

The [original pre-scoring forecasts](forecasts.csv) preserve the exact bytes recorded in the forecast and verification manifests (SHA-256 `57aefab7880a3940d84aef2687a5297d79edcf100203fe079eb02d5ee824e2bd`). The file contains 5,000 simulated participant-day keys, the origin day, and eight forecast columns. The frozen configuration records the base revision and environment. The command below reproduces the artifact using a fresh run ID.

The working test export is generated in the Git-ignored `tmp/` directory during reproduction. The test manifest and score evidence are saved alongside the working files. The run used Python 3.14.4 and the versions in [requirements.txt](../../requirements.txt). Pandas 3.0.6 emitted a deprecation notice for the keyed CSV index check. The five estimator fits recorded zero warnings.

## Reproduce locally

Run from the root of the [pinned reproduction checkout](../../../../../docs/evidence_review.md#repeat-the-checks), revision `08360987a4e89385f8e7f2bbf1bcaecd28ea7f84`. It contains the protocol and methodology text expected by the archived fingerprints. Use the current checkout to browse the published forecast CSV, audit records, and report. Use a new run ID. The three evaluation stages are implemented in [run_final.py](../../run_final.py). [verify_final.py](../../verify_final.py) recalculates metrics using the standard library and uses NumPy only for the bootstrap random draws.

```powershell
py -3.14 -m venv work/andres/06_experiments/.venv
$finalPython = 'work/andres/06_experiments/.venv/Scripts/python.exe'
& $finalPython -m pip install -r work/andres/06_experiments/requirements.txt

$run = 'final_milestone4_reproduction'
$dir = "work/andres/06_experiments/runs/$run"
$revision = (git rev-parse HEAD).Trim()
& $finalPython -B work/andres/05_data_preparation/verify_preparation.py
& $finalPython -B -m unittest discover -s work/andres/05_data_preparation -v
& $finalPython -B work/andres/06_experiments/run_final.py freeze --run-id $run --revision $revision
& $finalPython -B work/andres/05_data_preparation/prepare.py --stage test --output-root "$dir/tmp/data"
& $finalPython -B work/andres/06_experiments/run_final.py forecast --run-id $run
& $finalPython -B work/andres/05_data_preparation/verify_preparation.py --stage test --directory "$dir/tmp/data/test"
& $finalPython -B work/andres/06_experiments/run_final.py score --run-id $run
& $finalPython -B work/andres/06_experiments/verify_final.py --run-id $run
```

On Linux, use Python 3.14 and the same commands with the activated
virtual environment's `python`. Set `run=final_milestone4_reproduction`,
`dir="work/andres/06_experiments/runs/$run"`, and
`revision=$(git rev-parse HEAD)` in your shell. Replace PowerShell's
`& $finalPython` with `python`.

The recorded run used `py -3.14` with the pinned packages already installed. The matching `python-dateutil`, `narwhals`, and `xgboost-cpu` packages were available through local dependency directories on `PYTHONPATH`. GitHub Desktop supplied Git. Development preparation verification, all seven preparation unit tests, and the independent development feature-metrics check passed before the freeze. The test preparation check ran after forecasts were saved and before scoring.

## Attribution

The matched benchmark adapts the predictor families and Ridge setting in Rizki Surya Nugroho’s *Time-Series Forecasting*, Kaggle notebook v1, script version `351856888`. The original scores in the draft were read from the saved output in cell 29 of the local copy of that exact notebook version, SHA-256 `198fc14db6f5b4a50d7b6cbc0673b339ed836f4cd5fdb2ea58e7dab6efe521dd`. The fit and prediction code uses scikit-learn Ridge and the repository’s approved development preprocessor. Andres directed the final evaluation, and OpenAI Codex implemented and executed the run, checked the saved metrics, and drafted the report evidence for team review. [Author's separate pinned GitHub notebook](https://github.com/NumiKun/Smoking-Addiction/blob/aa3faf512362f941721a85793e65baf5c3c7d760/Model/time_series_forecasting.ipynb) · [Prior work and attribution](../../../01_related_work_sources/README.md#1-work-using-our-exact-dataset) · [Team contribution record](../../../../../docs/contributions.md)
