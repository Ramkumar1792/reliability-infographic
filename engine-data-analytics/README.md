# Engine Health Monitoring — Python Data Analytics

A portfolio project demonstrating an end-to-end analysis workflow for synthetic turbofan engine sensor data.

## What this project demonstrates

- Loading and validating structured engine-parameter data with Pandas.
- Reviewing EGT, oil pressure and vibration trends across sample flight cycles.
- Applying transparent, rule-based demonstration flags.
- Calculating rolling averages to make gradual trends easier to inspect.
- Exporting a review CSV and a multi-parameter trend chart.

## Dataset

`data/sample_engine_data.csv` is entirely synthetic and was created for this portfolio exercise. It does not represent any specific engine model, customer, operator, event, or real operating condition.

## Important engineering limitation

The thresholds in `src/analyze_engine_data.py` are **illustrative demonstration values only**. They are not OEM limits, approved maintenance thresholds, operating limits, dispatch criteria, or airworthiness instructions. This script is an educational analytics example, not an engine health diagnostic or maintenance decision tool.

## Project structure

```text
engine-data-analytics/
├── data/
│   └── sample_engine_data.csv
├── src/
│   └── analyze_engine_data.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Run locally

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
python src/analyze_engine_data.py
```

To use another compatible CSV:

```bash
python src/analyze_engine_data.py --input path/to/your_sample.csv --output-dir outputs
```

## Outputs

The script generates:

- `outputs/engine_health_analysis.csv` — original samples, rolling means, flags and demonstration status.
- `outputs/engine_parameter_trends.png` — EGT, oil pressure and vibration trend plots.

## Suggested investigation workflow

1. Confirm source, units, completeness and data quality.
2. Establish operating context before comparing parameter values.
3. Review trends and co-occurring parameter changes.
4. Check flagged records against approved technical references and qualified engineering review.
5. Document assumptions, limitations and evidence before drawing conclusions.

## Future enhancements

- Add exploratory correlation analysis and operating-condition segmentation.
- Add unit tests and a reproducible notebook.
- Compare simple statistical baselines with an ML anomaly-detection model.
- Add a Streamlit dashboard after the analysis logic is validated.

## Author

Ramkumar Subramaniyan — aerospace engineering, engine investigations, data analytics and Python learning portfolio.
