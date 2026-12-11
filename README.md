# Downstream analysis pipeline

Synthetic downstream differential-analysis summary demonstration.

> **Demonstration only.** This repository contains synthetic data and illustrative algorithms. It is not validated for clinical, diagnostic, research, or production use. No patient data or proprietary pipeline code is included.

## What it demonstrates

- validate normalised expression input
- calculate per-feature group means
- calculate simple fold-change summaries
- write a machine-readable analysis report

## Run locally

```bash
python -m pip install -r requirements.txt
python src/pipeline.py --input sample_data/input.csv --output output/result.json
```

## Run with Docker

```bash
docker build -t pipeline-2:local .
docker run --rm -v "$PWD/sample_data:/data" -v "$PWD/output:/output" pipeline-2:local --input /data/input.csv --output /output/result.json
```

## Tests

```bash
python -m pip install -r requirements.txt
pytest -q
```

## Container image

`ghcr.io/bioinformatics-hub-1/pipeline-2:latest`

Images are published by GitHub Actions after successful tests on pushes to `main` and version tags. Tag a release as `v1.0.0` to publish versioned image tags.

## Versioning

The `VERSION` file is the demonstration pipeline version. See [CHANGELOG.md](CHANGELOG.md) for changes.
