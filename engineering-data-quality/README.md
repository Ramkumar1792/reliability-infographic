# Engineering Data Quality Checks

A reusable starter utility for validating tabular engineering data before analysis.

## Current scope
- Required-column checks.
- Missing-value and duplicate-row checks.
- Numeric conversion and range checks.
- A machine-readable validation report.
- A synthetic sample dataset.

## Run
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows Git Bash:
source .venv/Scripts/activate
pip install -r requirements.txt
python src/validate_engineering_data.py
```

## Outputs
The script writes `outputs/validation_report.csv` and prints a concise summary.

## Important
The sample schema and range checks are generic examples only. Replace them with requirements approved for the specific data source and engineering application. Do not use these checks as OEM acceptance limits or maintenance criteria.
