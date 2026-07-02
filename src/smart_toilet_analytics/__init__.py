"""Smart Toilet Analytics Kit.

Research utilities for synthetic smart-toilet event and colorimetric assay analysis.
"""

from .simulate import simulate_color_assay, simulate_stool_events
from .metrics import color_calibration_metrics, stool_event_metrics

__all__ = [
    "simulate_color_assay",
    "simulate_stool_events",
    "color_calibration_metrics",
    "stool_event_metrics",
]

__version__ = "0.1.0"
