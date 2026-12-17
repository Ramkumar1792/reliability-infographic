# Engineering Reliability Toolkit

A Python learning project for transparent two-parameter Weibull calculations using synthetic life data.

## Capabilities
- Reliability and hazard functions.
- Model-based mean time to failure (MTTF).
- Maximum-likelihood fit to observed sample events.
- CSV curve output and combined reliability/hazard visualization.
- Automated mathematical unit tests.

## Run

```bash
python -m venv .venv
# Windows Git Bash:
source .venv/Scripts/activate
pip install -r requirements.txt
python src/reliability_analysis.py
pytest -q
```

## Outputs
- `outputs/weibull_curve.csv`
- `outputs/weibull_curves.png`

See [methodology](docs/methodology.md) for equations and interpretation.

## Limitations
The current fit uses observed events only and does not incorporate right-censored records. It is not suitable for real censored life-data analysis, approved reliability assessment or maintenance decisions. Real analyses need population justification, censoring treatment, confidence bounds, data-quality review and engineering context. All included data is synthetic.
