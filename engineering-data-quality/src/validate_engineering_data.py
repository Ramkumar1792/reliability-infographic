"""Reusable structural validation for engineering CSV extracts."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "sample_parameters.csv"
OUTPUT = ROOT / "outputs" / "validation_report.csv"
REQUIRED = ["record_id", "flight_cycle", "egt_c", "oil_pressure_psi", "vibration_mm_s"]
NUMERIC = ["flight_cycle", "egt_c", "oil_pressure_psi", "vibration_mm_s"]


def validate_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Return one PASS/FAIL row per structural check; never changes input."""
    findings = []
    missing_cols = [c for c in REQUIRED if c not in df.columns]
    for col in REQUIRED:
        findings.append({"check": f"required_column:{col}", "status": "FAIL" if col in missing_cols else "PASS",
                         "details": "Column missing" if col in missing_cols else "Column present"})
    if missing_cols:
        return pd.DataFrame(findings)

    missing_count = int(df[REQUIRED].isna().sum().sum())
    findings.append({"check":"missing_values","status":"PASS" if missing_count == 0 else "FAIL",
                     "details":f"{missing_count} missing required-field values"})
    duplicate_count = int(df["record_id"].duplicated().sum())
    findings.append({"check":"duplicate_record_id","status":"PASS" if duplicate_count == 0 else "FAIL",
                     "details":f"{duplicate_count} duplicate record IDs"})
    for col in NUMERIC:
        converted = pd.to_numeric(df[col], errors="coerce")
        invalid = int(converted.isna().sum())
        findings.append({"check":f"numeric:{col}","status":"PASS" if invalid == 0 else "FAIL",
                         "details":f"{invalid} values cannot be parsed as numeric"})
    return pd.DataFrame(findings)


def main():
    df = pd.read_csv(INPUT)
    report = validate_dataframe(df)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    report.to_csv(OUTPUT, index=False)
    print(report.to_string(index=False))
    print(f"\nReport saved to: {OUTPUT}")
    if (report.status == "FAIL").any():
        raise SystemExit("Data-quality checks failed; inspect the report.")


if __name__ == "__main__":
    main()
