from smart_toilet_analytics import (
    color_calibration_metrics,
    simulate_color_assay,
    simulate_stool_events,
    stool_event_metrics,
)


def test_stool_event_metrics_are_numeric():
    df = simulate_stool_events(n_events=12, seed=2)
    metrics = stool_event_metrics(df)
    assert metrics["n_events"] == 12
    assert metrics["onset_mae_s"] >= 0
    assert 0 <= metrics["onset_within_tolerance_pct"] <= 100


def test_color_calibration_metrics_are_numeric():
    df = simulate_color_assay(n_samples=24, seed=3)
    metrics = color_calibration_metrics(df)
    assert metrics["n_samples"] == 24
    assert metrics["concentration_rmse_ug_ml"] >= 0
    assert 0 <= metrics["positive_accuracy"] <= 1
