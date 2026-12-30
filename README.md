# Workforce exits

Which departments show the largest difference in exit rates by overtime status?

![Desktop preview](preview.png)

## Run locally

Open index.html for the saved report. To regenerate, use Python 3.12 in a virtual environment and run these commands from this folder.

```sh
python -m pip install -r requirements.txt
python run.py
python test_report.py
```

The script uses NumPy seed 42 and synthetic data. results.csv contains the report rows and metrics.json contains the headline values. Run assertions are in run.py. Generated database files are local scratch. Editing the source and rerunning replaces the report.

## Implementation

Python, pandas, NumPy, SQLite

A fixed cohort of employees is followed for one year. Overtime is a synthetic flag measured at entry. Group differences are descriptive and cannot support personnel decisions.

## Reproduce the check

Run twice with identical input and verify the same CSV and metrics. Try the filter in the saved report.

## Recorded result

Cohort = 1200 | Exits = 148 | Exit rate = 12.3%. Synthetic example only.

[Mobile capture](mobile.png) · [راهنمای فارسی](GUIDE.fa.md)

This independent portfolio sample was generated with AI assistance. It is not a commissioned client project. See LICENSE for usage terms.
