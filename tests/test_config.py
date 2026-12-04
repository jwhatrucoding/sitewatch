from pathlib import Path

import pytest

from sitewatch.config import load_config


def test_load_config_returns_dict_for_valid_file(tmp_path: Path) -> None:
    file = tmp_path / "load_config.yaml"

    file.write_text(
        """\
sites: 
    - name: Example
      url: https://example.com
""",
        encoding="utf-8",
    )

    result = load_config(file)

    assert result == {"sites": [{"name": "Example", "url": "https://example.com"}]}


def test_load_config_raises_file_not_found_for_missing_file(tmp_path: Path) -> None:
    file = tmp_path / "missing.yaml"

    with pytest.raises(FileNotFoundError):
        load_config(file)


def test_load_config_raises_type_error_for_empty_file(tmp_path: Path) -> None:
    file = tmp_path / "empty.yaml"

    file.write_text("", encoding="utf-8")

    with pytest.raises(TypeError):
        load_config(file)


@pytest.mark.parametrize("extension", [".yaml", ".yml", ".YML"])
def test_load_config_accepts_supported_suffix(tmp_path: Path, extension: str) -> None:
    file = tmp_path / f"config_load{extension}"

    file.write_text("a: 1", encoding="utf-8")

    result = load_config(file)

    assert result == {"a": 1}


@pytest.mark.parametrize("extension", [".txt", ".json", ".yxaml"])
def test_load_config_rejects_unsupported_suffix(tmp_path: Path, extension: str) -> None:
    file = tmp_path / f"config_load{extension}"

    file.write_text("a: 1", encoding="utf-8")

    with pytest.raises(ValueError):
        load_config(file)
