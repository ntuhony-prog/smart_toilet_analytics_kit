# Smart Toilet Analytics Kit

Open-source utilities for **smart toilet research workflows**, focused on synthetic stool-event analytics and colorimetric biomarker assay evaluation.

This repository is designed for researchers building non-invasive gastrointestinal health monitoring systems, including automated toilet-based sampling, stool-event detection, and paper- or image-based colorimetric assays such as gFOBT/TMB-style readouts.

> **Important:** This project uses synthetic data only. It does not include patient data, human subject videos, unpublished grant materials, clinical decision logic, or medical-device instructions. It is for research prototyping and reproducible analysis examples, not for diagnosis.

## Why this project exists

Smart toilet studies often combine computer vision, event timing, sample collection, and biochemical readouts. However, early-stage analysis scripts are frequently private, fragile, and difficult to reuse across labs. This project turns common smart-toilet analysis tasks into a small public toolkit with clear data-safety boundaries.

The initial release includes:

- Synthetic stool-event datasets for testing analysis pipelines
- Event-level error metrics for smart-toilet sensing prototypes
- Synthetic RGB/colorimetric assay datasets for paper-based biomarker evaluation
- Calibration metrics for image-derived color readouts
- Manuscript-style figure templates
- Markdown report generation
- Tests and continuous integration template

## Example use cases

- Evaluate stool-event timing accuracy from a smart toilet prototype
- Compare predicted vs reference defecation-event duration
- Test colorimetric biomarker calibration using synthetic RGB readouts
- Generate reproducible example figures without exposing real research data
- Build public issue/PR workflows around smart-toilet analytics code

## Installation

```bash
python -m pip install -e .
```

## Quick start

Generate synthetic example data:

```bash
smart-toilet-analytics simulate --out examples
```

Analyze the example datasets:

```bash
smart-toilet-analytics analyze \
  --events examples/synthetic_stool_events.csv \
  --assay examples/synthetic_color_assay.csv \
  --out examples/report.md
```

Generate figures:

```bash
smart-toilet-analytics plot \
  --events examples/synthetic_stool_events.csv \
  --assay examples/synthetic_color_assay.csv \
  --figdir examples/figures
```

## Data policy

Do not upload:

- Human subject videos or images
- Identifiable bathroom-use metadata
- IRB/consent documents
- Unpublished grant materials
- Vendor quotes or confidential partner information
- Raw clinical biomarker data

Allowed examples:

- Synthetic tabular data
- Public-domain toy examples
- Fully anonymized benchmark data with clear permission
- Reproducible plotting and analysis templates

## Project status

Early-stage public release. The current goal is to provide a safe, reusable foundation for smart-toilet analytics rather than a complete medical-device software stack.

See [ROADMAP.md](ROADMAP.md) for planned features.

## License

MIT License.
