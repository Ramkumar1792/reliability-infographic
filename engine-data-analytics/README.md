# Engine Health Monitoring — Python Data Analytics

A reproducible Python project for exploring a synthetic turbofan engine-parameter dataset.

## Capabilities
- Validate required fields, numeric values and flight-cycle ordering.
- Review EGT, oil-pressure and vibration trends.
- Calculate rolling averages and transparent demonstration flags.
- Export a CSV analysis report and a multi-parameter trend chart.
- Explore the data interactively with an optional Streamlit dashboard.
- Run automated tests with pytest.

## Setup and run
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows Git Bash:
source .venv/Scripts/activate
pip install -r requirements.txt
python src/analyze_engine_data.py
pytest -q
```

Optional dashboard:

```bash
pip install -r requirements-dashboard.txt
streamlit run app.py
```

## Outputs
- `outputs/engine_health_analysis.csv`
- `outputs/engine_parameter_trends.png`

## Documentation
See [methodology and interpretation](docs/methodology.md). The optional dashboard supports flight-cycle filtering, parameter selection and CSV download.

## Dataset and engineering limitations
The dataset is synthetic and does not represent a specific engine, customer, operator, event or real operating condition. Values in `DEMO_LIMITS` are illustrative software settings only, not OEM limits, maintenance instructions, operating limits, dispatch criteria or airworthiness criteria. A flagged row is not a diagnosis or a maintenance recommendation.

## Author
Ramkumar Subramaniyan — aerospace engineering, engine investigations, data analytics and Python learning portfolio.
