"""Synthetic predictive-maintenance classification demonstration."""
from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score, precision_score, recall_score, ConfusionMatrixDisplay
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "synthetic_condition_data.csv"
OUT = ROOT / "outputs"
FEATURES = ["cycle", "temperature_c", "pressure_psi", "vibration_mm_s", "load_pct"]
TARGET = "inspection_flag"


def build_model():
    return make_pipeline(SimpleImputer(strategy="median"),
        RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced"))


def evaluate_model(model, X, y):
    """Fit/evaluate a supplied model on a fixed dataset; helper for tests."""
    model.fit(X, y)
    pred = model.predict(X)
    return {"accuracy":float(accuracy_score(y,pred)),
            "precision":float(precision_score(y,pred,zero_division=0)),
            "recall":float(recall_score(y,pred,zero_division=0)),
            "f1":float(f1_score(y,pred,zero_division=0))}


def main():
    df = pd.read_csv(DATA)
    required = FEATURES + [TARGET]
    missing = set(required) - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if df[required].isna().any().any():
        raise ValueError("This starter example expects complete data")
    if not set(df[TARGET].unique()).issubset({0,1}) or df[TARGET].nunique() < 2:
        raise ValueError("Target must contain both binary classes (0/1)")

    X_train, X_test, y_train, y_test = train_test_split(
        df[FEATURES], df[TARGET], test_size=0.30, random_state=42, stratify=df[TARGET])
    model = build_model()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    metrics = {"accuracy":float(accuracy_score(y_test,predictions)),
               "precision":float(precision_score(y_test,predictions,zero_division=0)),
               "recall":float(recall_score(y_test,predictions,zero_division=0)),
               "f1":float(f1_score(y_test,predictions,zero_division=0)),
               "test_samples":int(len(y_test))}
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/"metrics.json").write_text(json.dumps(metrics,indent=2))
    pd.DataFrame(classification_report(y_test,predictions,output_dict=True,zero_division=0)).T.to_csv(OUT/"classification_report.csv")
    fig,ax=plt.subplots(figsize=(5,4))
    ConfusionMatrixDisplay(confusion_matrix(y_test,predictions),display_labels=["No flag","Flag"]).plot(ax=ax,colorbar=False)
    ax.set_title("Synthetic demo — confusion matrix")
    fig.tight_layout(); fig.savefig(OUT/"confusion_matrix.png",dpi=150); plt.close(fig)
    print("Synthetic-data demonstration metrics:",json.dumps(metrics,indent=2))
    print("Outputs saved to:",OUT)
    print("WARNING: artificially generated labels; metrics do not represent real predictive capability.")


if __name__ == "__main__":
    main()
