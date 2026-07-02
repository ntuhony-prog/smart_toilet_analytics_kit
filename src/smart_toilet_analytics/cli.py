"""Command-line interface for Smart Toilet Analytics Kit."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from .metrics import color_calibration_metrics, stool_event_metrics
from .plots import plot_color_calibration, plot_event_errors, plot_event_timeline
from .report import write_report
from .simulate import simulate_color_assay, simulate_stool_events


def _simulate(args: argparse.Namespace) -> None:
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    events = simulate_stool_events(n_events=args.events, seed=args.seed)
    assay = simulate_color_assay(n_samples=args.samples, seed=args.seed + 1)
    events.to_csv(outdir / "synthetic_stool_events.csv", index=False)
    assay.to_csv(outdir / "synthetic_color_assay.csv", index=False)
    print(f"Wrote synthetic data to {outdir}")


def _analyze(args: argparse.Namespace) -> None:
    events = pd.read_csv(args.events)
    assay = pd.read_csv(args.assay)
    stool_metrics = stool_event_metrics(events, onset_tolerance_s=args.onset_tolerance)
    assay_metrics = color_calibration_metrics(assay, positive_threshold_ug_ml=args.positive_threshold)
    out = write_report(stool_metrics, assay_metrics, args.out)
    print(f"Wrote report to {out}")


def _plot(args: argparse.Namespace) -> None:
    figdir = Path(args.figdir)
    figdir.mkdir(parents=True, exist_ok=True)
    events = pd.read_csv(args.events)
    assay = pd.read_csv(args.assay)
    plot_event_errors(events, figdir / "event_errors.png")
    plot_event_timeline(events, figdir / "event_timeline.png")
    plot_color_calibration(assay, figdir / "color_calibration.png")
    print(f"Wrote figures to {figdir}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Synthetic smart-toilet analytics utilities")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_sim = subparsers.add_parser("simulate", help="Generate synthetic example data")
    p_sim.add_argument("--out", default="examples", help="Output directory")
    p_sim.add_argument("--events", type=int, default=40, help="Number of stool events")
    p_sim.add_argument("--samples", type=int, default=72, help="Number of assay samples")
    p_sim.add_argument("--seed", type=int, default=7, help="Random seed")
    p_sim.set_defaults(func=_simulate)

    p_analyze = subparsers.add_parser("analyze", help="Analyze synthetic event and assay CSV files")
    p_analyze.add_argument("--events", required=True, help="Path to synthetic_stool_events.csv")
    p_analyze.add_argument("--assay", required=True, help="Path to synthetic_color_assay.csv")
    p_analyze.add_argument("--out", default="examples/report.md", help="Markdown report output path")
    p_analyze.add_argument("--onset-tolerance", type=float, default=0.75, help="Onset tolerance in seconds")
    p_analyze.add_argument("--positive-threshold", type=float, default=20.0, help="Positive threshold in µg/mL")
    p_analyze.set_defaults(func=_analyze)

    p_plot = subparsers.add_parser("plot", help="Generate example figures")
    p_plot.add_argument("--events", required=True, help="Path to synthetic_stool_events.csv")
    p_plot.add_argument("--assay", required=True, help="Path to synthetic_color_assay.csv")
    p_plot.add_argument("--figdir", default="examples/figures", help="Figure output directory")
    p_plot.set_defaults(func=_plot)
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
