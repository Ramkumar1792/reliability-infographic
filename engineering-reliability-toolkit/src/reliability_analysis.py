"""Educational two-parameter Weibull calculations for synthetic life data."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sample_lifetimes.csv"
OUT = ROOT / "outputs"


def weibull_reliability(time, shape, scale):
    """Return R(t) for t >= 0, shape > 0 and scale > 0."""
    if shape <= 0 or scale <= 0:
        raise ValueError("shape and scale must be positive")
    t = np.asarray(time, dtype=float)
    if np.any(t < 0):
        raise ValueError("time cannot be negative")
    return np.exp(-((t / scale) ** shape))


def weibull_hazard(time, shape, scale):
    """Return the Weibull hazard rate h(t)."""
    if shape <= 0 or scale <= 0:
        raise ValueError("shape and scale must be positive")
    t = np.asarray(time, dtype=float)
    if np.any(t < 0):
        raise ValueError("time cannot be negative")
    with np.errstate(divide="ignore", invalid="ignore"):
        return (shape / scale) * ((t / scale) ** (shape - 1))


def main():
    df = pd.read_csv(DATA)
    required = {"component_id", "time_to_event_hours", "event_observed"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if df.empty or df["time_to_event_hours"].isna().any():
        raise ValueError("Dataset is empty or contains missing time values")
    if (df["time_to_event_hours"] <= 0).any():
        raise ValueError("Time values must be positive")
    if not df["event_observed"].isin([0, 1]).all():
        raise ValueError("event_observed must contain only 0 or 1")

    # This starter example uses observed events only; it does not fit censored data.
    observed = df.loc[df["event_observed"] == 1, "time_to_event_hours"]
    if len(observed) < 3:
        raise ValueError("At least three observed events are required for this demo")

    # Fit a simple two-parameter Weibull to observed event times.
    from scipy.stats import weibull_min
    shape, _, scale = weibull_min.fit(observed.to_numpy(), floc=0)

    OUT.mkdir(exist_ok=True)
    grid = np.linspace(0, float(observed.max()) * 1.25, 200)
    result = pd.DataFrame({
        "time_hours": grid,
        "reliability": weibull_reliability(grid, shape, scale),
        "hazard_per_hour": weibull_hazard(grid, shape, scale),
    })
    result.to_csv(OUT / "weibull_curve.csv", index=False)

    plt.figure(figsize=(9, 5))
    plt.plot(grid, result["reliability"], label="R(t)")
    plt.xlabel("Time (hours)")
    plt.ylabel("Reliability")
    plt.title("Illustrative Weibull reliability curve")
    plt.ylim(0, 1.05)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT / "weibull_reliability.png", dpi=150)
    print(f"Illustrative fit: shape={shape:.3f}, scale={scale:.1f} hours")
    print("Outputs saved in:", OUT)


if __name__ == "__main__":
    main()
