PYTHON := python
PACKAGE := user_action_abuse_scoring

.PHONY: help setup lint format test train serve

help:
	@echo "Common targets:"
	@echo "  setup   - install package in editable mode with dev deps"
	@echo "  lint    - run ruff (lint)"
	@echo "  format  - run black"
	@echo "  test    - run pytest"
	@echo "  train   - run example training pipeline"
	@echo "  serve   - run inference service stub"

setup:
	$(PYTHON) -m pip install -e .[dev]

lint:
	ruff check src tests

format:
	black src tests

test:
	pytest

train:
	$(PYTHON) pipelines/example_pipeline.py --config configs/training.yaml

serve:
	$(PYTHON) -m $(PACKAGE).services.api --config configs/inference.yaml
