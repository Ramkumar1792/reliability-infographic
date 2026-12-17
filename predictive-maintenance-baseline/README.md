# Predictive Maintenance — Baseline ML Workflow

A transparent machine-learning starter project using a synthetic equipment dataset. It demonstrates a baseline classification workflow, not a deployable aircraft-engine prediction system.

## Current scope
- Synthetic labelled dataset.
- Train/test split with stratification.
- Baseline Random Forest classifier.
- Precision, recall, F1 and confusion-matrix reporting.
- Explicit separation between model demonstration and engineering decision-making.

## Run
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows Git Bash:
source .venv/Scripts/activate
pip install -r requirements.txt
python src/train_baseline.py
```

## Engineering and ML limitations
The data is synthetic and the target label is artificially generated for learning. Performance metrics do not indicate real-world predictive capability. This model must not be used for aircraft dispatch, maintenance planning, safety decisions or diagnosis. A real application requires representative validated data, leakage controls, temporal validation, class-imbalance analysis, calibration, explainability, monitoring and domain approval.
