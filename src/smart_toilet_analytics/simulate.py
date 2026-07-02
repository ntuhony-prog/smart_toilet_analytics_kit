"""Synthetic datasets for smart-toilet research workflows.

The generated data are intentionally simple and synthetic. They are useful for
building and testing analysis pipelines without exposing human-subject data.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def simulate_stool_events(n_events: int = 40, seed: int = 7) -> pd.DataFrame:
    """Create a synthetic stool-event dataset.

    Parameters
    ----------
    n_events:
        Number of synthetic defecation events.
    seed:
        Random seed for reproducibility.

    Returns
    -------
    pandas.DataFrame
        One row per event with reference and predicted event-level quantities.
    """
    rng = np.random.default_rng(seed)

    event_id = [f"event_{i:04d}" for i in range(1, n_events + 1)]
    true_onset_s = np.cumsum(rng.uniform(300, 1800, size=n_events)).round(2)
    true_duration_s = np.clip(rng.lognormal(mean=np.log(2.8), sigma=0.35, size=n_events), 0.6, 9.0)
    true_mass_g = np.clip(rng.normal(loc=1.7, scale=0.45, size=n_events), 0.4, 3.5)
    image_quality = np.clip(rng.normal(loc=0.86, scale=0.08, size=n_events), 0.55, 1.0)

    onset_noise = rng.normal(loc=0.0, scale=0.42 + (1.0 - image_quality) * 1.1, size=n_events)
    duration_noise = rng.normal(loc=0.0, scale=0.35 + (1.0 - image_quality) * 0.9, size=n_events)
    mass_noise = rng.normal(loc=0.0, scale=0.18 + (1.0 - image_quality) * 0.35, size=n_events)

    predicted_onset_s = true_onset_s + onset_noise
    predicted_duration_s = np.clip(true_duration_s + duration_noise, 0.2, None)
    estimated_mass_g = np.clip(true_mass_g + mass_noise, 0.1, None)

    return pd.DataFrame(
        {
            "event_id": event_id,
            "true_onset_s": true_onset_s.round(2),
            "predicted_onset_s": predicted_onset_s.round(2),
            "true_duration_s": true_duration_s.round(2),
            "predicted_duration_s": predicted_duration_s.round(2),
            "true_mass_g": true_mass_g.round(2),
            "estimated_mass_g": estimated_mass_g.round(2),
            "image_quality_score": image_quality.round(3),
        }
    )


def simulate_color_assay(n_samples: int = 72, seed: int = 11) -> pd.DataFrame:
    """Create a synthetic colorimetric stool biomarker assay dataset.

    The readout mimics a paper- or image-based colorimetric assay where higher
    analyte concentration shifts the observed color index. It does not represent
    a validated clinical assay.
    """
    rng = np.random.default_rng(seed)

    concentration = np.concatenate(
        [
            np.zeros(max(4, n_samples // 12)),
            rng.gamma(shape=2.0, scale=18.0, size=n_samples - max(4, n_samples // 12)),
        ]
    )
    rng.shuffle(concentration)
    concentration = np.clip(concentration, 0, 120)

    # Synthetic blue-dominant color response. Values are intentionally bounded
    # to mimic camera RGB channels without requiring real images.
    response = 0.18 + 0.62 * (1 - np.exp(-concentration / 38.0))
    response += rng.normal(0, 0.035, size=n_samples)
    response = np.clip(response, 0.05, 0.92)

    red = np.clip(210 - 95 * response + rng.normal(0, 4, size=n_samples), 0, 255)
    green = np.clip(205 - 35 * response + rng.normal(0, 4, size=n_samples), 0, 255)
    blue = np.clip(160 + 80 * response + rng.normal(0, 5, size=n_samples), 0, 255)

    return pd.DataFrame(
        {
            "sample_id": [f"sample_{i:04d}" for i in range(1, n_samples + 1)],
            "reference_concentration_ug_ml": concentration.round(2),
            "red": red.round(1),
            "green": green.round(1),
            "blue": blue.round(1),
            "color_index": response.round(4),
            "reference_positive": (concentration >= 20).astype(int),
        }
    )
