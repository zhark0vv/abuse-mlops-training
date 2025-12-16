"""Example end-to-end training pipeline entrypoint."""

from __future__ import annotations

import logging
from pathlib import Path

import typer

from user_action_abuse_scoring.training.pipeline import run_training
from user_action_abuse_scoring.utils.config import load_config

app = typer.Typer(help="Example training pipeline for local dev.")


@app.command()
def run(config: Path = typer.Option(Path("configs/training.yaml"), help="Path to training config.")) -> None:
    cfg = load_config(config)
    logging.basicConfig(level=cfg.get("logging", {}).get("level", "INFO"))
    model_path = run_training(cfg)
    typer.echo(f"Training finished. Model stored at {model_path}")


if __name__ == "__main__":
    app()
