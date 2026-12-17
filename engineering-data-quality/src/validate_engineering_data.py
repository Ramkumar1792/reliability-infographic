"""Generic data-quality checks for a synthetic engineering CSV."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "sample_parameters.csv"
OUTPUT = ROOT / "outputs" / "validation_report.csv"

REQUIRED = ["record_id", "flight_cycle", "egt_c", "oil_pressure_psi", "vibration_mm_s"]
NUMERIC = ["flight_cycle", "egt_c", "oil_pressure_psi", "vibration_mm_s"]


def main():
    df = pd.read_csv(INPUT)
    findings = []

    for col in REQUIRED:
        findings.append({
            "check": f"required_column:{col}",
            "status": "PASS" if col in df.columns else "FAIL",
            "details": "Column present" if col in df.columns else "Column missing",
        })

    missing_cols = [c for c in REQUIRED if c not in df.columns]
    if missing_cols:
        report = pd.DataFrame(findings)
        OUTPUT.parent.mkdir(exist_ok=True)
        report.to_csv(OUTPUT, index=False)
        print(report.to_string(index=False))
        raise SystemExit("Validation stopped: required columns are missing")

    findings.append({
        "check": "missing_values",
        "status": "PASS" if not df[REQUIRED].isna().any().any() else "FAIL",
        "details": f"{int(df[REQUIRED].isna().sum().sum())} missing required-field values",
    })
    duplicate_count = int(df.duplicated(subset=["record_id"]).sum())
    findings.append({
        "check": "duplicate_record_id",
        "status": "PASS" if duplicate_count == 0 else "FAIL",
        "details": f"{duplicate_count} duplicate record IDs",
    })

    for col in NUMERIC:
        converted = pd.to_numeric(df[col], errors="coerce")
        invalid = int(converted.isna().sum())
        findings.append({
            "check": f"numeric:{col}",
            "status": "PASS" if invalid == 0 else "FAIL",
            "details": f"{invalid} values cannot be parsed as numeric",
        })

    report = pd.DataFrame(findings)
    OUTPUT.parent.mkdir(exist_ok=True)
    report.to_csv(OUTPUT, index=False)
    print(report.to_string(index=False))
    print(f"\nReport saved to: {OUTPUT}")


if __name__ == "__main__":
    main()
