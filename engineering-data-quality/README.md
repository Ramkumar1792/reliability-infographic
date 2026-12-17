# Engineering Data Quality Checks

A reusable starter utility for validating tabular engineering data before analysis.

## Checks
- Required-column presence.
- Missing values.
- Duplicate record identifiers.
- Numeric-field parseability.
- Machine-readable validation report and summary chart.

## Run

```bash
python -m venv .venv
# Windows Git Bash:
source .venv/Scripts/activate
pip install -r requirements.txt
python src/validate_engineering_data.py
pytest -q
```

## Outputs
- `outputs/validation_report.csv`
- `outputs/validation_summary.png`

See [validation rules](docs/rules.md). The schema and checks are generic examples; PASS means only that the implemented structural check passed. It does not establish measurement accuracy, calibration validity, engineering acceptability or airworthiness. Use synthetic data for learning and define real checks from an approved source specification.
