from sitewatch.config import load_config
from pathlib import Path

def test_load_config_returns_dict_for_valid_file(tmp_path: Path):
    file = tmp_path / "load_config.yaml"

    file.write_text("""\
sites: 
    - name: Example
      url: https://example.com
""", encoding="utf-8")

    result = load_config(file)

    assert result == {"sites": [{"name": "Example", "url": "https://example.com"}]}