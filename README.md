# sitewatch

Monitoring tool for websites: checks availability, response time,
SSL certificate expiry and backup heartbeats, and notifies on status changes.

## Status

Work in progress. Currently implemented: loading and validating the
YAML configuration.

## Development

    uv sync
    uv run pytest
    uv run ruff check .
