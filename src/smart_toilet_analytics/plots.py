"""Plotting helpers for synthetic smart-toilet analysis."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def plot_event_errors(events: pd.DataFrame, outpath: str | Path) -> Path:
    """Plot event-level absolute errors."""
    outpath = Path(outpath)
    outpath.parent.mkdir(parents=True, exist_ok=True)

    metrics = pd.DataFrame(
        {
            "Onset error (s)": (events["predicted_onset_s"] - events["true_onset_s"]).abs(),
            "Duration error (s)": (events["predicted_duration_s"] - events["true_duration_s"]).abs(),
            "Mass error (g)": (events["estimated_mass_g"] - events["true_mass_g"]).abs(),
        }
    )

    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    ax.boxplot([metrics[col] for col in metrics.columns], labels=list(metrics.columns), showfliers=False)
    ax.set_ylabel("Absolute error")
    ax.set_title("Synthetic smart-toilet event errors")
    ax.tick_params(axis="x", rotation=20)
    fig.tight_layout()
    fig.savefig(outpath, dpi=200)
    plt.close(fig)
    return outpath


def plot_color_calibration(assay: pd.DataFrame, outpath: str | Path) -> Path:
    """Plot color index against reference concentration with a linear fit."""
    outpath = Path(outpath)
    outpath.parent.mkdir(parents=True, exist_ok=True)

    x = assay["color_index"].to_numpy(dtype=float)
    y = assay["reference_concentration_ug_ml"].to_numpy(dtype=float)
    slope, intercept = np.polyfit(x, y, deg=1)
    xx = np.linspace(x.min(), x.max(), 100)
    yy = slope * xx + intercept

    fig, ax = plt.subplots(figsize=(5.4, 4.0))
    ax.scatter(x, y, s=24, alpha=0.8)
    ax.plot(xx, yy, linewidth=1.8)
    ax.set_xlabel("Image-derived color index")
    ax.set_ylabel("Reference concentration (µg/mL)")
    ax.set_title("Synthetic colorimetric assay calibration")
    fig.tight_layout()
    fig.savefig(outpath, dpi=200)
    plt.close(fig)
    return outpath


def plot_event_timeline(events: pd.DataFrame, outpath: str | Path) -> Path:
    """Plot reference vs predicted event onset times."""
    outpath = Path(outpath)
    outpath.parent.mkdir(parents=True, exist_ok=True)

    idx = np.arange(len(events))
    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    ax.scatter(idx, events["true_onset_s"] / 60.0, marker="o", label="Reference")
    ax.scatter(idx, events["predicted_onset_s"] / 60.0, marker="x", label="Predicted")
    ax.set_xlabel("Synthetic event index")
    ax.set_ylabel("Onset time (min)")
    ax.set_title("Synthetic stool-event onset timeline")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(outpath, dpi=200)
    plt.close(fig)
    return outpath
