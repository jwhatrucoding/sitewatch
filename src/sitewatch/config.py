from pathlib import Path
from typing import Any

import yaml

YAML_SUFFIXES = {".yaml", ".yml"}


def load_config(path: Path) -> dict[str, Any]:
    """Load a YAML config file and return its content as a dictionary."""
    if path.suffix.lower() not in YAML_SUFFIXES:
        raise ValueError(f"Expected a .yaml or .yml file, got {path.suffix!r}: {path}")

    with open(path, encoding="utf-8") as f:
        converted_data = yaml.safe_load(f)

    if not isinstance(converted_data, dict):
        raise TypeError(f"Data is not a dict! {path}")

    return converted_data
