import pandas as pd

from smart_toilet_analytics import simulate_color_assay, simulate_stool_events


def test_simulate_stool_events_columns():
    df = simulate_stool_events(n_events=5, seed=1)
    assert len(df) == 5
    assert {
        "event_id",
        "true_onset_s",
        "predicted_onset_s",
        "true_duration_s",
        "predicted_duration_s",
        "true_mass_g",
        "estimated_mass_g",
        "image_quality_score",
    }.issubset(df.columns)


def test_simulate_color_assay_columns():
    df = simulate_color_assay(n_samples=10, seed=1)
    assert len(df) == 10
    assert {
        "sample_id",
        "reference_concentration_ug_ml",
        "red",
        "green",
        "blue",
        "color_index",
        "reference_positive",
    }.issubset(df.columns)
