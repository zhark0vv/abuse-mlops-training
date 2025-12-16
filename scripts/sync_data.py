"""Placeholder for data synchronization scripts."""

from __future__ import annotations

import logging
from pathlib import Path

import typer

app = typer.Typer(help="Data synchronization utilities.")

logger = logging.getLogger(__name__)


@app.command()
def fetch(destination: Path = typer.Option(Path("data/raw"), help="Where to place downloaded data.")) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    logger.info("Fetching data into %s (stub)", destination)
    sample_file = destination / "sample.csv"
    sample_file.write_text("user_id,action,label\n1,login,0\n2,password_reset,0\n3,create_account,1\n")
    typer.echo(f"Wrote sample data to {sample_file}")


if __name__ == "__main__":
    app()
