# Predictive Maintenance — Baseline ML Workflow

A transparent machine-learning starter project using a synthetic equipment dataset. It demonstrates a baseline classification workflow, not a deployable aircraft-engine prediction system.

## Capabilities
- Synthetic labelled dataset.
- Stratified train/test split.
- Random Forest baseline pipeline.
- Accuracy, precision, recall and F1 metrics.
- Classification report CSV, metrics JSON and confusion-matrix chart.
- Automated test for the reusable model/evaluation helper.

## Run

```bash
python -m venv .venv
# Windows Git Bash:
source .venv/Scripts/activate
pip install -r requirements.txt
python src/train_baseline.py
pytest -q
```

## Outputs
- `outputs/metrics.json`
- `outputs/classification_report.csv`
- `outputs/confusion_matrix.png`

See [model evaluation notes](docs/evaluation.md). The labels are artificially generated and performance metrics do not indicate real-world predictive capability. Random splitting is used only for this starter demonstration; time-dependent real data generally requires time-ordered or asset-grouped validation. Never use this model for dispatch, maintenance planning, safety decisions or diagnosis.
