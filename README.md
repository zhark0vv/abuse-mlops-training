# User Action Abuse Scoring Platform

Production-lean ML project to learn MLOps by building a user action abuse scoring system. Focus on reproducible training, versioned models, and a clean path to deployment.

## Repository Structure
- `src/` – Python package code (data, features, models, training, inference, services, utils).
- `configs/` – YAML configs for data, training, inference, logging.
- `pipelines/` – Orchestrated flows/CLIs (e.g., training entrypoints).
- `scripts/` – Operational scripts (data sync, maintenance).
- `notebooks/` – Exploration only; keep outputs out of git.
- `tests/` – Unit/integration tests.
- `data/`, `mlruns/` – Local data and MLflow artifacts (gitignored).
- `docker/` – Dockerfiles for training/inference images.
- `infra/` – IaC placeholders.
- `docs/` – ADRs, architecture notes, runbooks.
- `Makefile` – Common developer tasks.

## Getting Started
1. Python 3.11 recommended. Create a virtualenv and install:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -e .[dev]
   ```
2. Run linting/tests:
   ```bash
   make lint
   make test
   ```
3. Run sample training:
   ```bash
   make train
   # or
   python pipelines/example_pipeline.py --config configs/training.yaml
   ```
4. Run inference stub:
   ```bash
   make serve
   # or
   python -m user_action_abuse_scoring.services.api --config configs/inference.yaml
   ```

## Experiment Tracking
- MLflow configured for local runs with `./mlruns` (gitignored). Swap `tracking_uri` to point to remote server later.

## Data Handling
- Place raw/interim/processed data under `data/` (gitignored). Do **not** commit datasets or model artifacts.
- Add DVC or object storage sync when ready.

## Conventions
- Style: `ruff` + `black`.
- Tests: `pytest` with smoke tests under `tests/`.
- Config: YAML loaded via `user_action_abuse_scoring.utils.config.load_config` (base + env-specific files).

## Roadmap / TODO
- CI pipeline (lint/test) via GitHub Actions.
- Add real feature engineering and model training logic.
- Wire MLflow model registry and remote tracking.
- Add DVC or storage-backed data syncing.
- Replace inference stub with FastAPI service + Docker Compose.
- Monitoring/alerting for production inference.
