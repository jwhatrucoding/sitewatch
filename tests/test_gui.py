from datetime import UTC, datetime

from sitewatch.checker import CheckResult
from sitewatch.gui import result_to_row


def make_result(**overrides: object) -> CheckResult:
    values: dict[str, object] = {
        "name": "Example",
        "url": "https://example.com",
        "checked_at": datetime.now(UTC),
        "up": True,
    }
    values.update(overrides)
    return CheckResult(**values)  # type: ignore[arg-type]


def test_result_to_row_for_up_site() -> None:
    result = make_result(status_code=200, response_time_ms=12.5)

    values, tag = result_to_row(result)

    assert values == ("Example", "UP", 200, "12.5 ms", "")
    assert tag == "up"


def test_result_to_row_for_site_without_response() -> None:
    result = make_result(up=False, error="ConnectError: boom")

    values, tag = result_to_row(result)

    assert values == ("Example", "DOWN", "", "", "ConnectError: boom")
    assert tag == "down"
