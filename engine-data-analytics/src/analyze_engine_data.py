"""Analyze a synthetic turbofan engine health-monitoring dataset.

All limits in this teaching example are illustrative software settings, not
OEM limits, maintenance instructions, or airworthiness criteria.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

REQUIRED = [
    "flight_cycle", "engine_hours", "ambient_temp_c", "fan_speed_rpm",
    "fuel_flow_kg_hr", "egt_c", "oil_pressure_psi", "vibration_mm_s",
]
# Illustrative demo thresholds only. Replace only with approved values for a
# properly authorized engineering application.
DEMO_LIMITS = {"egt_c": 700.0, "oil_pressure_psi": 35.0, "vibration_mm_s": 4.5}


def load_data(path: Path) -> pd.DataFrame:
    data = pd.read_csv(path)
    missing = sorted(set(REQUIRED) - set(data.columns))
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    if data.empty:
        raise ValueError("Dataset is empty.")
    for column in REQUIRED:
        data[column] = pd.to_numeric(data[column], errors="coerce")
    if data[REQUIRED].isna().any().any():
        raise ValueError("Required fields contain missing or non-numeric values.")
    if (data["flight_cycle"] <= 0).any():
        raise ValueError("flight_cycle must be positive.")
    return data.sort_values("flight_cycle").reset_index(drop=True)


def analyze(data: pd.DataFrame) -> pd.DataFrame:
    result = data.copy()
    result["egt_high_demo"] = result["egt_c"] > DEMO_LIMITS["egt_c"]
    result["oil_pressure_low_demo"] = result["oil_pressure_psi"] < DEMO_LIMITS["oil_pressure_psi"]
    result["vibration_high_demo"] = result["vibration_mm_s"] > DEMO_LIMITS["vibration_mm_s"]
    flags = ["egt_high_demo", "oil_pressure_low_demo", "vibration_high_demo"]
    result["demo_flag_count"] = result[flags].sum(axis=1)
    result["demo_status"] = result["demo_flag_count"].map(
        lambda count: "REVIEW" if count else "No demo threshold crossed"
    )
    result["egt_rolling_mean"] = result["egt_c"].rolling(10, min_periods=3).mean()
    result["vibration_rolling_mean"] = result["vibration_mm_s"].rolling(10, min_periods=3).mean()
    return result


def make_plot(data: pd.DataFrame, output: Path) -> None:
    fig, axes = plt.subplots(3, 1, figsize=(11, 10), sharex=True)
    series = [
        ("egt_c", "Exhaust gas temperature (°C)", DEMO_LIMITS["egt_c"]),
        ("oil_pressure_psi", "Oil pressure (psi)", DEMO_LIMITS["oil_pressure_psi"]),
        ("vibration_mm_s", "Vibration (mm/s)", DEMO_LIMITS["vibration_mm_s"]),
    ]
    for axis, (column, label, threshold) in zip(axes, series):
        axis.plot(data["flight_cycle"], data[column], marker=".", linewidth=1.4, label=label)
        axis.axhline(threshold, linestyle="--", label="Illustrative demo threshold")
        axis.set_ylabel(label)
        axis.grid(True, alpha=0.25)
        axis.legend(loc="best")
    axes[-1].set_xlabel("Sample flight cycle")
    fig.suptitle("Synthetic engine parameter trends — demonstration only")
    fig.tight_layout()
    fig.savefig(output, dpi=160)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/sample_engine_data.csv"))
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    args = parser.parse_args()

    data = load_data(args.input)
    analyzed = analyze(data)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report_path = args.output_dir / "engine_health_analysis.csv"
    chart_path = args.output_dir / "engine_parameter_trends.png"
    analyzed.to_csv(report_path, index=False)
    make_plot(analyzed, chart_path)

    flagged = analyzed[analyzed["demo_flag_count"] > 0]
    print("SYNTHETIC ENGINE HEALTH ANALYSIS")
    print(f"Samples analyzed: {len(analyzed)}")
    print(f"Samples flagged for review by demo rules: {len(flagged)}")
    print(f"Mean EGT: {analyzed['egt_c'].mean():.1f} °C")
    print(f"Mean oil pressure: {analyzed['oil_pressure_psi'].mean():.1f} psi")
    print(f"Mean vibration: {analyzed['vibration_mm_s'].mean():.2f} mm/s")
    print(f"CSV report: {report_path}")
    print(f"Trend chart: {chart_path}")
    print("\nInterpretation: flags identify records for demonstration review only;")
    print("they are not diagnoses, maintenance instructions, or dispatch criteria.")


if __name__ == "__main__":
    main()
