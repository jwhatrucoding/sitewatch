from pathlib import Path
import pytest
from sitewatch.config import load_config

def test_load_config_returns_dict_for_valid_file(tmp_path: Path):
    file = tmp_path / "load_config.yaml"

    file.write_text("""\
sites: 
    - name: Example
      url: https://example.com
""", encoding="utf-8")

    result = load_config(file)

    assert result == {"sites": [{"name": "Example", "url": "https://example.com"}]}


def test_load_config_raises_file_not_found_for_missing_file(tmp_path: Path):
    file = tmp_path / "missing.yaml"

    with pytest.raises(FileNotFoundError):
        load_config(file)


def test_load_config_raises_type_error_for_empty_file (tmp_path: Path):
    file = tmp_path / "empty.yaml"

    file.write_text("")

    with pytest.raises(TypeError):
        load_config(file)