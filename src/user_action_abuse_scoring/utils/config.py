"""Simple configuration loader for YAML files."""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any, Dict

import yaml


def _deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    """Recursively merge two dictionaries, values in override take precedence."""
    result = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def load_config(config_path: str | Path, base_path: str | Path | None = "configs/base.yaml") -> Dict[str, Any]:
    """Load YAML config and optionally merge with a base file."""
    config_path = Path(config_path)
    with config_path.open("r") as f:
        config = yaml.safe_load(f) or {}

    if base_path:
        base_file = Path(base_path)
        if base_file.exists():
            with base_file.open("r") as f:
                base_config = yaml.safe_load(f) or {}
            return _deep_merge(base_config, config)

    return config
