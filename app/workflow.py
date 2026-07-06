"""Workflow configuration loading utilities."""

from pathlib import Path
from typing import Any

import yaml


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_WORKFLOW_PATH = PROJECT_ROOT / "config" / "workflow.yaml"


def load_workflow(path: str | Path | None = None) -> dict[str, Any]:
    """Load workflow.yaml as a dictionary."""
    workflow_path = Path(path) if path is not None else DEFAULT_WORKFLOW_PATH

    try:
        with workflow_path.open("r", encoding="utf-8") as file:
            data = yaml.safe_load(file)
    except FileNotFoundError:
        raise FileNotFoundError(f"Workflow config not found: {workflow_path}") from None
    except yaml.YAMLError as exc:
        raise ValueError(f"Invalid workflow YAML: {workflow_path}") from exc

    if data is None:
        return {}

    if not isinstance(data, dict):
        raise ValueError("Workflow config must be a dictionary at the top level.")

    return data