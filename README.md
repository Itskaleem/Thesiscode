# Thesis Experiments Workspace

This repository contains notebooks and utilities for experiments on document recapture detection. It now includes a small, reusable Python application layer for configuration, logging, and common paths so that experiments can be run with consistent settings across machines.

## Repository layout

```
Evaluations/                # Experiment notebooks
  Deep Learning Based/
  Machine Learning Based/

dataset/                    # Data collection utilities and dataset helpers
src/thesis_app/             # Application utilities (config, logging, CLI)
logs/                       # Default log output (generated)
```

## Quick start

1. **Create your environment file**

   ```bash
   cp .env.example .env
   ```

   Update paths inside `.env` if your data lives outside the repo.

2. **Install the local package (optional but recommended)**

   ```bash
   pip install -e .
   ```

3. **Run the CLI**

   ```bash
   python -m thesis_app info
   python -m thesis_app list-notebooks
   ```

4. **Open notebooks**

   The notebooks now expect relative paths and will read the `.env` file automatically. See the notebook headers for the configuration block.

## Logging

Logging uses the standard Python `logging` module with a rotating file handler. Logs are written to the directory configured by `LOG_DIR` (default: `logs/`).

## Environment variables

See `.env.example` for the full list. The key settings are:

- `THESIS_ROOT`: root of the repository (optional).
- `DATASET_DIR`: dataset path (relative to root or absolute).
- `EVALUATIONS_DIR`: evaluations path (relative to root or absolute).
- `LOG_DIR`: directory for log output.
- `LOG_LEVEL`: logging level (e.g., `INFO`).

## Notebooks

Notebook details and dataset usage are documented in `Evaluations/README.md`.
