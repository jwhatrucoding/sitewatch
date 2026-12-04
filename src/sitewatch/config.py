from pathlib import Path
from typing import Any

import yaml


def load_config(path: Path) -> dict[str, Any]:
    """Load a YAML config file and return its content as a dictionary."""
    path_suffix_lowered = path.suffix.lower()
    if not (path_suffix_lowered == ".yaml" or path_suffix_lowered == ".yml"):
        raise ValueError(
            f"Data type is not as expected. Required are .yaml or .yml! Your type and path: {path.suffix} - {path}"
        )

    with open(path, encoding="utf-8") as f:
        converted_data = yaml.safe_load(f)

    if not isinstance(converted_data, dict):
        raise TypeError(f"Data is not a dict! {path}")

    return converted_data
