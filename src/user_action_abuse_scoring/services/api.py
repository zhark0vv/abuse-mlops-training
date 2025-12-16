"""Inference service stub."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional

import typer

from user_action_abuse_scoring.utils.config import load_config

app = typer.Typer(help="Inference service CLI")

logger = logging.getLogger(__name__)


@app.callback()
def main(config: Path = typer.Option(Path("configs/inference.yaml"), help="Path to inference config.")) -> None:
    cfg = load_config(config, base_path=None)
    logging.basicConfig(level=cfg.get("logging", {}).get("level", "INFO"))
    model_path = cfg.get("model", {}).get("path", "models/latest/model.pkl")
    service_cfg = cfg.get("service", {})

    logger.info("Starting inference service stub")
    logger.info("Model path: %s", model_path)
    logger.info("Service config: %s", service_cfg)
    typer.echo("Inference service stub running (replace with FastAPI/Flask later)")


if __name__ == "__main__":
    app()
