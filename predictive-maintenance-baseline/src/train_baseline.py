"""Synthetic predictive-maintenance classification demonstration."""
from pathlib import Path
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "synthetic_condition_data.csv"
FEATURES = ["cycle", "temperature_c", "pressure_psi", "vibration_mm_s", "load_pct"]
TARGET = "inspection_flag"


def main():
    df = pd.read_csv(DATA)
    required = FEATURES + [TARGET]
    missing = set(required) - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if df[required].isna().any().any():
        raise ValueError("This starter example expects complete data")
    if not set(df[TARGET].unique()).issubset({0, 1}):
        raise ValueError("Target must be binary (0/1)")

    X_train, X_test, y_train, y_test = train_test_split(
        df[FEATURES], df[TARGET], test_size=0.30,
        random_state=42, stratify=df[TARGET]
    )
    model = make_pipeline(
        SimpleImputer(strategy="median"),
        RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")
    )
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print("Classification report (synthetic demonstration only):")
    print(classification_report(y_test, predictions, zero_division=0))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, predictions))


if __name__ == "__main__":
    main()
