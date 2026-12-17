"""Educational two-parameter Weibull calculations for synthetic life data."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.special import gamma
from scipy.stats import weibull_min

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sample_lifetimes.csv"
OUT = ROOT / "outputs"


def _parameters(shape, scale):
    if not np.isfinite(shape) or not np.isfinite(scale) or shape <= 0 or scale <= 0:
        raise ValueError("shape and scale must be finite and positive")


def weibull_reliability(time, shape, scale):
    """Return R(t) for t >= 0, shape > 0 and scale > 0."""
    _parameters(shape, scale)
    t = np.asarray(time, dtype=float)
    if np.any(~np.isfinite(t)) or np.any(t < 0):
        raise ValueError("time must contain finite non-negative values")
    return np.exp(-((t / scale) ** shape))


def weibull_hazard(time, shape, scale):
    """Return Weibull hazard rate h(t), in inverse time units."""
    _parameters(shape, scale)
    t = np.asarray(time, dtype=float)
    if np.any(~np.isfinite(t)) or np.any(t < 0):
        raise ValueError("time must contain finite non-negative values")
    with np.errstate(divide="ignore", invalid="ignore"):
        return (shape / scale) * ((t / scale) ** (shape - 1))


def weibull_mttf(shape, scale):
    """Mean time to failure for a two-parameter Weibull distribution."""
    _parameters(shape, scale)
    return float(scale * gamma(1 + 1 / shape))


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

    # Educational limitation: this fit uses observed events only and ignores
    # censored rows. It is not a censored-data maximum-likelihood fit.
    observed = df.loc[df["event_observed"] == 1, "time_to_event_hours"]
    if len(observed) < 3:
        raise ValueError("At least three observed events are required for this demo")
    shape, _, scale = weibull_min.fit(observed.to_numpy(), floc=0)
    mttf = weibull_mttf(shape, scale)

    OUT.mkdir(parents=True, exist_ok=True)
    grid = np.linspace(0, float(observed.max()) * 1.25, 200)
    result = pd.DataFrame({
        "time_hours": grid,
        "reliability": weibull_reliability(grid, shape, scale),
        "hazard_per_hour": weibull_hazard(grid, shape, scale),
    })
    result.to_csv(OUT / "weibull_curve.csv", index=False)
    fig, axes = plt.subplots(2, 1, figsize=(9, 8), sharex=True)
    axes[0].plot(grid, result["reliability"], label="R(t)")
    axes[0].set_ylabel("Reliability")
    axes[0].set_ylim(0, 1.05)
    axes[1].plot(grid, result["hazard_per_hour"], label="h(t)")
    axes[1].set_xlabel("Time (hours)")
    axes[1].set_ylabel("Hazard rate (1/hour)")
    for ax in axes:
        ax.grid(True, alpha=0.3)
        ax.legend()
    fig.suptitle("Illustrative two-parameter Weibull fit — synthetic data")
    fig.tight_layout()
    fig.savefig(OUT / "weibull_curves.png", dpi=150)
    plt.close(fig)
    print(f"Shape (beta): {shape:.3f}")
    print(f"Scale (eta): {scale:.1f} hours")
    print(f"MTTF (model-based): {mttf:.1f} hours")
    print("Outputs saved in:", OUT)


if __name__ == "__main__":
    main()
