import httpx
import respx

from sitewatch.checker import check_site


def test_check_site_returns_up_for_expected_status(
    respx_mock: respx.MockRouter,
) -> None:
    respx_mock.get("https://example.org").mock(return_value=httpx.Response(200))

    result = check_site(name="Example", url="https://example.org")

    assert result.up is True
    assert result.status_code == 200
    assert result.error is None


def test_check_site_returns_down_for_unexpected_status(
    respx_mock: respx.MockRouter,
) -> None:

    respx_mock.get("https://example.org").mock(return_value=httpx.Response(404))

    result = check_site(name="Example", url="https://example.org")

    assert result.up is False
    assert result.status_code == 404
    assert result.error is None


def test_check_site_returns_down_for_connection_error(
    respx_mock: respx.MockRouter,
) -> None:
    respx_mock.get("https://example.org").mock(
        side_effect=httpx.ConnectError("Connection failed")
    )

    result = check_site(name="Example", url="https://example.org")

    assert result.up is False
    assert result.status_code is None
    assert result.response_time_ms is None
    assert result.error is not None
    assert result.error.startswith("ConnectError")


def test_check_site_returns_up_for_custom_expected_status(
    respx_mock: respx.MockRouter,
) -> None:
    respx_mock.get("https://example.org").mock(return_value=httpx.Response(401))

    result = check_site(expected_status=401, name="Example", url="https://example.org")

    assert result.up is True
    assert result.status_code == 401
    assert result.error is None
