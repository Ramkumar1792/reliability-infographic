# Engineering Reliability Toolkit

A Python learning project for common reliability-engineering calculations using transparent, documented methods.

## Current scope
- Two-parameter Weibull reliability, unreliability and hazard functions.
- Weibull probability-plot coordinates for exploratory life-data review.
- Mean time to failure (MTTF) for a two-parameter Weibull distribution.
- Input validation and a small synthetic example.

## Run
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows Git Bash:
source .venv/Scripts/activate
pip install -r requirements.txt
python src/reliability_analysis.py
```

## Interpretation and limitations
This is an educational calculation toolkit, not an approved reliability assessment or maintenance decision tool. Real analyses require justified population assumptions, censoring treatment, data-quality review, confidence bounds and engineering context. The sample values are synthetic.

## Structure
```text
engineering-reliability-toolkit/
├── src/reliability_analysis.py
├── data/sample_lifetimes.csv
├── requirements.txt
└── README.md
```
