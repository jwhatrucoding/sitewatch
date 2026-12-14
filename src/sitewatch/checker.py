from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

import httpx

DEFAULT_TIMEOUT = 10.0
DEFAULT_EXPECTED_STATUS = 200


@dataclass(frozen=True)
class CheckResult:
    """Result of a single website check."""

    name: str
    url: str
    checked_at: datetime
    up: bool
    status_code: int | None = None
    response_time_ms: float | None = None
    error: str | None = None


def check_site(
    name: str,
    url: str,
    expected_status: int = DEFAULT_EXPECTED_STATUS,
    timeout: float = DEFAULT_TIMEOUT,
) -> CheckResult:
    """Send a GET request to url and return the result of the check."""
    checked_at = datetime.now(UTC)

    try:
        response = httpx.get(url, timeout=timeout)
    except httpx.RequestError as exc:
        return CheckResult(
            name=name,
            url=url,
            checked_at=checked_at,
            up=False,
            error=f"{type(exc).__name__}: {exc}",
        )

    up = response.status_code == expected_status
    return CheckResult(
        name=name,
        url=url,
        checked_at=checked_at,
        up=up,
        status_code=response.status_code,
        response_time_ms=round(response.elapsed.total_seconds() * 1000, 1),
        error=None
        if up
        else f"Unexpected status {response.status_code} (expected {expected_status})",
    )


def check_all(config: dict[str, Any]) -> list[CheckResult]:
    """Check every site in the config and return the results in config order."""
    defaults = config.get("defaults", {})
    default_timeout = defaults.get("timeout", DEFAULT_TIMEOUT)
    default_status = defaults.get("expected_status", DEFAULT_EXPECTED_STATUS)

    results: list[CheckResult] = []
    for site in config["sites"]:
        result = check_site(
            name=site["name"],
            url=site["url"],
            expected_status=site.get("expected_status", default_status),
            timeout=site.get("timeout", default_timeout),
        )
        results.append(result)

    return results
