import httpx
import respx

from sitewatch.checker import check_all, check_site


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
    assert result.error is not None
    assert "404" in result.error
    assert "200" in result.error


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


def test_check_site_returns_down_for_timeout(
    respx_mock: respx.MockRouter,
) -> None:
    respx_mock.get("https://example.org").mock(
        side_effect=httpx.ConnectTimeout("Timed out")
    )

    result = check_site(name="Example", url="https://example.org")

    assert result.up is False
    assert result.status_code is None
    assert result.response_time_ms is None
    assert result.error is not None
    assert result.error.startswith("ConnectTimeout")


def test_check_site_returns_up_for_custom_expected_status(
    respx_mock: respx.MockRouter,
) -> None:
    respx_mock.get("https://example.org").mock(return_value=httpx.Response(401))

    result = check_site(expected_status=401, name="Example", url="https://example.org")

    assert result.up is True
    assert result.status_code == 401
    assert result.error is None


def test_check_all_applies_defaults_and_site_overrides(
    respx_mock: respx.MockRouter,
) -> None:
    config = {
        "defaults": {"timeout": 10, "expected_status": 200},
        "sites": [
            {"name": "plain", "url": "https://example.com"},
            {"name": "redirect", "url": "http://example.com", "expected_status": 301},
            {"name": "shop", "url": "https://shop.example.com", "timeout": 20},
            {
                "name": "admin",
                "url": "https://example.com/admin",
                "expected_status": 401,
            },
        ],
    }
    plain = respx_mock.get("https://example.com/").mock(
        return_value=httpx.Response(200)
    )
    redirect = respx_mock.get("http://example.com").mock(
        return_value=httpx.Response(301)
    )
    shop = respx_mock.get("https://shop.example.com").mock(
        return_value=httpx.Response(200)
    )
    admin = respx_mock.get("https://example.com/admin").mock(
        return_value=httpx.Response(401)
    )

    results = check_all(config)

    assert [r.name for r in results] == ["plain", "redirect", "shop", "admin"]
    assert [r.status_code for r in results] == [200, 301, 200, 401]
    assert all(r.up for r in results)
    assert plain.calls.last.request.extensions["timeout"]["read"] == 10
    assert redirect.calls.last.request.extensions["timeout"]["read"] == 10
    assert shop.calls.last.request.extensions["timeout"]["read"] == 20
    assert admin.calls.last.request.extensions["timeout"]["read"] == 10


def test_check_all_uses_built_in_defaults_without_defaults_section(
    respx_mock: respx.MockRouter,
) -> None:
    config = {"sites": [{"name": "plain", "url": "https://example.com"}]}
    route = respx_mock.get("https://example.com/").mock(
        return_value=httpx.Response(200)
    )

    results = check_all(config)

    assert results[0].up is True
    assert route.calls.last.request.extensions["timeout"]["read"] == 10
