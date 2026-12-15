# sitewatch

[![CI](https://github.com/jwhatrucoding/sitewatch/actions/workflows/ci.yml/badge.svg)](https://github.com/jwhatrucoding/sitewatch/actions/workflows/ci.yml)

Lightweight website monitoring tool in Python. It checks whether configured
websites are reachable and return the expected HTTP status code.

## Status

Work in progress.

Implemented:

- Loading and validating the YAML configuration
- HTTP check per site (status code, response time, errors)
- Per-site overrides for `timeout` and `expected_status`
- Console output of all results, grouped by success and failure

Planned: SSL certificate expiry, check history in SQLite, notifications on
status changes (e-mail), daily report, backup heartbeat, configurable redirect following, Docker.

## Requirements

- Python >=3.13
- [uv](https://docs.astral.sh/uv/)

## Installation

    git clone https://github.com/jwhatrucoding/sitewatch.git
    cd sitewatch
    uv sync

## Configuration

Copy the example configuration and adjust it to your sites:

    cp config.example.yaml config.yaml

`config.yaml` is listed in `.gitignore` and is never committed.
Do not put real customer domains or credentials into the repository;
use `config.example.yaml` only for placeholder values.

## Usage

Run from the project folder, where `config.yaml` is located:

    uv run sitewatch

By default an e-mail is sent only if at least one site is down (watchdog mode).
Add `--report` to receive the summary e-mail on every run, even if all sites
are up (e.g. for a daily report):

    uv run sitewatch --report

Example output:

    All sites that have succeeded:
    0 Example site True 200
    1 Example redirect True 301

    All sites that have failed:
    2 Example shop False None

## Development

Install the git hooks once per clone:

    uv run pre-commit install

Run the checks locally:

    uv run ruff check .
    uv run ruff format .
    uv run pytest

The same checks run automatically on every push and pull request via GitHub Actions.
