from pathlib import Path

from user_action_abuse_scoring.training.pipeline import run_training


def test_training_pipeline_writes_model(tmp_path: Path) -> None:
    cfg = {
        "paths": {
            "artifacts_dir": tmp_path / "artifacts",
            "models_dir": tmp_path / "models",
        },
        "mlflow": {
            "tracking_uri": tmp_path.as_posix(),
            "experiment_name": "test",
            "run_name": "smoke",
        },
        "training": {
            "max_iter": 10,
        },
    }

    model_path = run_training(cfg)

    assert model_path.exists()
    assert "stub model" in model_path.read_text()
