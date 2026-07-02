"""Metrics for synthetic smart-toilet event and assay analysis."""

from __future__ import annotations

import math
from dataclasses import dataclass, asdict

import numpy as np
import pandas as pd


_REQUIRED_EVENT_COLUMNS = {
    "true_onset_s",
    "predicted_onset_s",
    "true_duration_s",
    "predicted_duration_s",
    "true_mass_g",
    "estimated_mass_g",
}

_REQUIRED_ASSAY_COLUMNS = {
    "reference_concentration_ug_ml",
    "color_index",
    "reference_positive",
}


@dataclass(frozen=True)
class StoolEventMetrics:
    n_events: int
    onset_mae_s: float
    duration_mae_s: float
    mass_mae_g: float
    onset_within_tolerance_pct: float
    duration_rmse_s: float


@dataclass(frozen=True)
class ColorCalibrationMetrics:
    n_samples: int
    calibration_slope: float
    calibration_intercept: float
    r_squared: float
    concentration_rmse_ug_ml: float
    positive_accuracy: float
    positive_precision: float
    positive_recall: float


def _require_columns(df: pd.DataFrame, required: set[str]) -> None:
    missing = sorted(required.difference(df.columns))
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def stool_event_metrics(df: pd.DataFrame, onset_tolerance_s: float = 0.75) -> dict[str, float]:
    """Calculate event-level errors for synthetic smart-toilet events."""
    _require_columns(df, _REQUIRED_EVENT_COLUMNS)
    if len(df) == 0:
        raise ValueError("Input dataframe is empty.")

    onset_abs = (df["predicted_onset_s"] - df["true_onset_s"]).abs()
    duration_abs = (df["predicted_duration_s"] - df["true_duration_s"]).abs()
    mass_abs = (df["estimated_mass_g"] - df["true_mass_g"]).abs()
    duration_err = df["predicted_duration_s"] - df["true_duration_s"]

    metrics = StoolEventMetrics(
        n_events=int(len(df)),
        onset_mae_s=float(onset_abs.mean()),
        duration_mae_s=float(duration_abs.mean()),
        mass_mae_g=float(mass_abs.mean()),
        onset_within_tolerance_pct=float((onset_abs <= onset_tolerance_s).mean() * 100),
        duration_rmse_s=float(math.sqrt(np.mean(np.square(duration_err)))),
    )
    return {k: round(v, 4) if isinstance(v, float) else v for k, v in asdict(metrics).items()}


def color_calibration_metrics(df: pd.DataFrame, positive_threshold_ug_ml: float = 20.0) -> dict[str, float]:
    """Fit a simple color-index calibration and report synthetic assay metrics."""
    _require_columns(df, _REQUIRED_ASSAY_COLUMNS)
    if len(df) < 3:
        raise ValueError("At least three samples are required for calibration.")

    x = df["color_index"].to_numpy(dtype=float)
    y = df["reference_concentration_ug_ml"].to_numpy(dtype=float)

    slope, intercept = np.polyfit(x, y, deg=1)
    predicted = slope * x + intercept
    residual = y - predicted
    ss_res = float(np.sum(residual**2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    r_squared = 1.0 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    rmse = float(math.sqrt(np.mean(residual**2)))

    reference_positive = df["reference_positive"].to_numpy(dtype=int) == 1
    predicted_positive = predicted >= positive_threshold_ug_ml
    tp = int(np.sum(reference_positive & predicted_positive))
    tn = int(np.sum(~reference_positive & ~predicted_positive))
    fp = int(np.sum(~reference_positive & predicted_positive))
    fn = int(np.sum(reference_positive & ~predicted_positive))

    accuracy = (tp + tn) / len(df)
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0

    metrics = ColorCalibrationMetrics(
        n_samples=int(len(df)),
        calibration_slope=float(slope),
        calibration_intercept=float(intercept),
        r_squared=float(r_squared),
        concentration_rmse_ug_ml=rmse,
        positive_accuracy=float(accuracy),
        positive_precision=float(precision),
        positive_recall=float(recall),
    )
    return {k: round(v, 4) if isinstance(v, float) else v for k, v in asdict(metrics).items()}
