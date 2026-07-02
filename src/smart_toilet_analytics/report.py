"""Markdown report generation."""

from __future__ import annotations

from pathlib import Path


def write_report(stool_metrics: dict, assay_metrics: dict, outpath: str | Path) -> Path:
    """Write a small Markdown report from metrics dictionaries."""
    outpath = Path(outpath)
    outpath.parent.mkdir(parents=True, exist_ok=True)

    def table_rows(metrics: dict) -> str:
        return "\n".join(f"| {key} | {value} |" for key, value in metrics.items())

    content = f"""# Smart Toilet Analytics Report

This report was generated from synthetic example data. It is intended for software testing and reproducible analysis demonstrations only.

## Stool-event metrics

| Metric | Value |
|---|---:|
{table_rows(stool_metrics)}

## Colorimetric assay metrics

| Metric | Value |
|---|---:|
{table_rows(assay_metrics)}

## Interpretation note

These values should not be interpreted as clinical performance. Replace the synthetic inputs only with data that are properly anonymized and approved for public analysis.
"""
    outpath.write_text(content, encoding="utf-8")
    return outpath
