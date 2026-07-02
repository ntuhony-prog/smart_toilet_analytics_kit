# GitHub Publishing Guide

## 1. Create a public repository

Suggested name:

```text
smart-toilet-analytics-kit
```

Suggested description:

```text
Synthetic data, metrics, and figure templates for smart toilet research workflows.
```

Set visibility to **Public** and add the MIT license if GitHub asks.

## 2. Upload this folder

From Terminal:

```bash
cd smart-toilet-analytics-kit
git init
git add .
git commit -m "Initial open-source release"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/smart-toilet-analytics-kit.git
git push -u origin main
```

## 3. Create a few starter issues

Suggested issues:

1. Add smartphone color-correction example
2. Add synthetic frame-level stool detection benchmark
3. Add notebook tutorial for colorimetric assay calibration
4. Add R plotting examples for manuscript figures

## 4. After publishing

- Confirm the repository is public
- Confirm README renders correctly
- Confirm GitHub Actions CI passes
- Add a short profile README or GitHub bio mentioning smart-toilet analytics research
- Use the public repository URL in the Codex for Open Source application
