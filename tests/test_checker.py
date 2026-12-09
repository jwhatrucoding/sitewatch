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
