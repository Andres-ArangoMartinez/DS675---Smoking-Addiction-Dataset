# Milestone 4 report

[Read the report (PDF)](main.pdf) or open its [LaTeX source](main.tex). The report covers the approved experiment, held-out results from Andres and Kate, and the complementary studies on development data. The [evidence review](../docs/evidence_review.md) maps the report to the rubric and distinguishes source results from project computations.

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

The generator checks the raw CSV's byte hash and checks the verified test, sweep, and pilot score tables after normalizing line endings to LF. It regenerates the two [vector figures](../results/figures/) and two [LaTeX tables](../results/tables/) from those inputs. The report uses the generated primary test contrasts. The fold diagram, tuning tables, side-by-side test metrics, and Kate's test contrasts compile directly from LaTeX. The side-by-side table transcribes the two published metric CSVs to six decimal places. To reproduce the forecasts and their scores, follow the [final evaluation commands](../work/andres/06_experiments/runs/final_20261203/README.md#reproduce-locally).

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

Review the PDF page by page and check the final log and the external links. The [rubric](../docs/Rubric.md) calls for one 5--8 page report and one 5--10 minute team video. Coordinate one editor per section as described in [CONTRIBUTING.md](../CONTRIBUTING.md). The root README links to the tracked PDF, **report/main.pdf**. Rebuild that file after editing the source. Local review copies belong under **report/build/**.
