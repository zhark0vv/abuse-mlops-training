"""Minimal training pipeline stub."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any, Dict

import mlflow

logger = logging.getLogger(__name__)


def run_training(config: Dict[str, Any]) -> Path:
    """Run a placeholder training routine and log to MLflow."""
    paths = config.get("paths", {})
    artifacts_dir = Path(paths.get("artifacts_dir", "artifacts"))
    models_dir = Path(paths.get("models_dir", "models"))
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    models_dir.mkdir(parents=True, exist_ok=True)

    mlflow.set_tracking_uri(config.get("mlflow", {}).get("tracking_uri", "./mlruns"))
    mlflow.set_experiment(config.get("mlflow", {}).get("experiment_name", "default"))

    with mlflow.start_run(run_name=config.get("mlflow", {}).get("run_name", "training_run")):
        logger.info("Starting training with config: %s", config)

        # Placeholder for model training; replace with real pipeline.
        metrics = {"accuracy": 0.0}
        params = config.get("training", {})

        model_path = models_dir / "latest" / "model.pkl"
        model_path.parent.mkdir(parents=True, exist_ok=True)
        model_path.write_text("stub model")

        mlflow.log_params(params)
        mlflow.log_metrics(metrics)
        mlflow.log_artifact(str(model_path))
        mlflow.log_param("model_path", str(model_path))

        logger.info("Finished training; model saved to %s", model_path)

    return model_path
