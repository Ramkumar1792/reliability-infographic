# Aerospace Engineering & Data Analytics Portfolio

<div align="center">

### Aerospace engineering · Reliability methods · Python · Data analytics · Machine learning

A public portfolio of reproducible learning projects using synthetic datasets and documented assumptions.

</div>

## Project catalogue

| # | Project | Focus | Contents |
|---|---|---|---|
| 1 | [Engine Health Monitoring](./engine-data-analytics/) | Engine parameter analytics | Python analysis, optional Streamlit dashboard, CSV/chart outputs, tests |
| 2 | [Engineering Reliability Toolkit](./engineering-reliability-toolkit/) | Life-data methods | Weibull reliability/hazard functions, sample fit, plot and tests |
| 3 | [Engineering Data Quality](./engineering-data-quality/) | Data validation | Schema/missing/duplicate/numeric checks, reports and tests |
| 4 | [Predictive Maintenance Baseline](./predictive-maintenance-baseline/) | Applied ML learning | Synthetic classification, evaluation metrics, confusion matrix and tests |
| 5 | [Reliability Engineering Knowledge](./reliability-engineering-knowledge/) | Technical documentation | FMEA, FTA, Weibull, Crow-AMSAA and investigation workflow notes |
| 6 | [Engineering Data Automation](https://github.com/Ramkumar1792/Automation) | Reconciliation automation | Private repository with CSV comparison utility, examples, tests and CI |

## Run a Python project

Each code project has its own `requirements.txt`, README and tests. Example:

```bash
cd engine-data-analytics
python -m venv .venv
# Windows Git Bash:
source .venv/Scripts/activate
pip install -r requirements.txt
python src/analyze_engine_data.py
pytest -q
```

For the optional interactive dashboard:

```bash
pip install -r requirements-dashboard.txt
streamlit run app.py
```

## Automated checks

GitHub Actions runs the test suites for the four public Python projects on pushes and pull requests. The private Automation repository has its own test workflow.

## Data governance and limitations

All datasets in the public examples are synthetic. Demonstration thresholds and model labels are not OEM limits, approved maintenance criteria, dispatch criteria or airworthiness instructions. These projects are educational examples, not production diagnostic or maintenance decision tools.

Never publish employer-confidential information, customer records, investigation reports, internal screenshots, credentials or proprietary engineering data.

## Maintainer

**Ramkumar Subramaniyan** · Aerospace engineering · Engine investigations · Data analytics · Python

[GitHub profile](https://github.com/Ramkumar1792)
