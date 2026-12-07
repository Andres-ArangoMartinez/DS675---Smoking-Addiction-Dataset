# Milestone 4 report

[Read the report (PDF)](main.pdf) or open its [LaTeX source](main.tex). The report covers the approved experiment, held-out results from Andres and Kate, and the complementary studies on development data. The [evidence review](../docs/evidence_review.md) maps the report to the rubric. The [AI-assistance archive](../work/andres/evidence%20_%20AI_assistance/README.md) and [student intervention record](../work/andres/evidence%20_%20AI_assistance/student_intervention.md) trace Andres's instructions and review to the report and its supporting artifacts.

The [final group presentation video (MP4, 7:30)](../presentation/DS675-Milestone4-Video.mp4) accompanies this report and includes narration from all three team members.

## Evidence by section

| Report section | Source evidence |
| --- | --- |
| [Learning objective](sections/01_introduction.tex) | [Agreed objective](../docs/learning_objective.md) and [Milestone 2 proposal](../Smoking%20Addiction%20Dataset%20Sazonova_Milestone%202.pdf#page=13) |
| [Data and preparation](sections/02_data.tex) | [Dataset audit](../work/andres/02_dataset_description/dataset_description.md), [provenance](../data/README.md), and [preparation and verification](../work/andres/05_data_preparation/README.md) |
| [Methodology](sections/03_methodology.tex) | [Approved protocol](../docs/methodology.md), [inner tuning](../work/andres/06_experiments/runs/inner_tuning_20261203/verification.json), and [frozen configuration](../work/andres/06_experiments/runs/final_20261203/frozen_config.json) and [Kate's training settings](../work/kate/training/frozen_configuration.json) |
| [Results](sections/04_results.tex) | [Verified development comparison](../work/andres/06_experiments/runs/feature_comparison_20261203/review.md), [final run](../work/andres/06_experiments/runs/final_20261203/README.md), and [independent numerical verification](../work/andres/06_experiments/runs/final_20261203/verification.json) and [Kate's experimental summary](../work/kate/reporting/results.md) |
| [Discussion](sections/05_discussion.tex) | [Kaggle comparison](../docs/methodology.md#comparison-with-kaggle-work), [Nahreg’s development experiment](../work/nahreg/experiments/README.md), [exploratory sweep](../work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md), and [individual Ridge pilot](../work/andres/06_experiments/runs/participant_ridge_20261203/review.md) |
| [Conclusions and contributions](sections/06_conclusions_contributions.tex) | [Contribution record](../docs/contributions.md), [experiment index](../work/andres/06_experiments/README.md), and [report asset code](../src/build_milestone4_assets.py) |
| Fold diagram and tuning comparison in Methodology | [Fold manifest](../data/processed/next_day/development/manifest.json), [Andres's candidate plan](../work/andres/06_experiments/runs/inner_tuning_20261203/candidate_plan.json), and [Nahreg's selected settings](../work/nahreg/experiments/best_per_cell.csv) |
| Exploratory training checks in Results | [Team sweep settings and validation](../work/andres/06_experiments/runs/exploratory_sweep_20261203/review.md) |

## Regenerate the figures and tables

From the repository root, use Python 3.14.4 and install the [report dependencies](../src/requirements-report.txt) in a local environment.

~~~powershell
py -3.14 -m venv report/.venv
$reportPython = 'report/.venv/Scripts/python.exe'
& $reportPython -m pip install -r src/requirements-report.txt
& $reportPython src/build_milestone4_assets.py
~~~

The generator checks the primary inputs against their recorded SHA-256 fingerprints. It regenerates the two vector figures, the side-by-side test metrics and pooled contrasts used in the report, and two individual-run tables. It checks the method sets, cohort counts, and interval ordering. The fold diagram and tuning table compile directly from LaTeX. [Source tables and figures](../results/README.md#report-assets)

Use the current checkout to build the integrated report from the recorded outputs, including [Andres's original forecasts](../work/andres/06_experiments/runs/final_20261203/forecasts.csv). Regenerate his [frozen run](../work/andres/06_experiments/runs/final_20261203/README.md#reproduce-locally) from the [pinned reproduction checkout](../docs/evidence_review.md#repeat-the-checks). Kate's [training notebook](../work/kate/training/train_nicotine_forecasting.ipynb) reads the [development manifest](../data/processed/next_day/development/manifest.json) and writes the frozen configuration and five pipelines to `model_results/`. Her [evaluation notebook](../work/kate/evaluation/evaluation_nicotine_final.ipynb) reads those artifacts and the same development inputs, then writes the separate [test manifest](../work/kate/evaluation/manifest.json). The [training guide](../work/kate/training/README.md), [evaluation guide](../work/kate/evaluation/README.md), and [published forecasts](../work/kate/evaluation/test_forecasts_before_outcomes.csv) document the second implementation.

Run the numerical regression checks in the same environment.

~~~powershell
& $reportPython -B -m unittest discover -s src -p test_milestone4_assets.py -v
~~~

For a fresh notebook run, place the original CSV and all files from the development export in the same workspace. Run the training notebook before the evaluation notebook and keep its `model_results/` directory in that workspace. The evaluation notebook creates `test_export/` and `final_results/`. Use the three package versions documented in Kate's training notebook for the verified setup. To execute her Python scripts from the current checkout, follow the [portable runner instructions](../work/kate/training/README.md#reproduce). The [evidence review](../docs/evidence_review.md#final-integration-on-december-6-2026) records the additional local versions and numerical comparison.

## Compile and review

Run the following from the repository root with MiKTeX or TeX Live.

~~~powershell
Push-Location report
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
Pop-Location
~~~

Review the PDF page by page and check the final log and the external links. The [rubric](../docs/Rubric.md) specifies a 5–8-page report. Coordinate one editor per section as described in [CONTRIBUTING.md](../CONTRIBUTING.md). The root README links to the tracked PDF, **report/main.pdf**. Rebuild that file after editing the source. Local review copies belong under **report/build/**.
