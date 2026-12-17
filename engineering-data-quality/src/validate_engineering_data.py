"""Reusable structural validation and visualization for engineering CSV extracts."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "sample_parameters.csv"
OUTPUT = ROOT / "outputs" / "validation_report.csv"
REQUIRED = ["record_id", "flight_cycle", "egt_c", "oil_pressure_psi", "vibration_mm_s"]
NUMERIC = ["flight_cycle", "egt_c", "oil_pressure_psi", "vibration_mm_s"]


def validate_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Return PASS/FAIL rows for structural checks; does not mutate input."""
    findings = []
    missing_cols = [c for c in REQUIRED if c not in df.columns]
    for col in REQUIRED:
        findings.append({"check":f"required_column:{col}","status":"FAIL" if col in missing_cols else "PASS",
                         "details":"Column missing" if col in missing_cols else "Column present"})
    if missing_cols:
        return pd.DataFrame(findings)
    missing_count = int(df[REQUIRED].isna().sum().sum())
    findings.append({"check":"missing_values","status":"PASS" if missing_count == 0 else "FAIL",
                     "details":f"{missing_count} missing required-field values"})
    duplicate_count = int(df["record_id"].duplicated().sum())
    findings.append({"check":"duplicate_record_id","status":"PASS" if duplicate_count == 0 else "FAIL",
                     "details":f"{duplicate_count} duplicate record IDs"})
    for col in NUMERIC:
        invalid = int(pd.to_numeric(df[col],errors="coerce").isna().sum())
        findings.append({"check":f"numeric:{col}","status":"PASS" if invalid == 0 else "FAIL",
                         "details":f"{invalid} values cannot be parsed as numeric"})
    return pd.DataFrame(findings)


def save_visualization(report: pd.DataFrame, path: Path):
    counts = report["status"].value_counts().reindex(["PASS","FAIL"],fill_value=0)
    fig,ax=plt.subplots(figsize=(6,4))
    counts.plot(kind="bar",ax=ax)
    ax.set_title("Structural data-quality checks")
    ax.set_ylabel("Number of checks")
    ax.set_xlabel("Result")
    ax.tick_params(axis="x",rotation=0)
    ax.grid(axis="y",alpha=.25)
    fig.tight_layout()
    fig.savefig(path,dpi=150)
    plt.close(fig)


def main():
    df = pd.read_csv(INPUT)
    report = validate_dataframe(df)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    report.to_csv(OUTPUT, index=False)
    save_visualization(report, OUTPUT.parent / "validation_summary.png")
    print(report.to_string(index=False))
    print(f"\nReport saved to: {OUTPUT}")
    print(f"Chart saved to: {OUTPUT.parent / 'validation_summary.png'}")
    if (report.status == "FAIL").any():
        raise SystemExit("Data-quality checks failed; inspect the report.")


if __name__ == "__main__":
    main()
