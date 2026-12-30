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
- Reason for every failure (e.g. `Unexpected status 404 (expected 200)` or the
  connection error)
- E-mail summary via SMTP: only when a site is down (watchdog mode) or on every
  run with `--report` (report mode)
- Simple desktop window (tkinter) showing the results in a table

Planned: SSL certificate expiry, check history in SQLite, e-mail only on status
changes, backup heartbeat, configurable redirect following, Docker.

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

The SMTP credentials and the alert recipient are read from environment
variables. Copy the template and fill in your values:

    cp .env.example .env

`.env` is listed in `.gitignore` and is never committed.

## Usage

Run from the project folder, where `config.yaml` is located:

    uv run sitewatch

By default an e-mail is sent only if at least one site is down (watchdog mode).
Add `--report` to receive the summary e-mail on every run, even if all sites
are up (e.g. for a daily report):

    uv run sitewatch --report

Exit codes:

| Code | Meaning |
|------|---------|
| 0 | Run finished (sites that are down do not change the exit code) |
| 1 | The alert e-mail could not be sent (message goes to stderr) |
| 2 | Invalid command line arguments |

Example output:

    All sites that have succeeded:
    0 Example site True 200
    1 Example redirect True 301

    All sites that have failed:
    2 Example shop False 404 Unexpected status 404 (expected 200)

To see the results in a window instead, run:

    uv run sitewatch-gui

## Scheduling

sitewatch runs once and exits, so schedule it with cron. Cron does not start in
the project folder, so change into it first (the relative path `config.yaml`
and the `.env` file are read from there). Example crontab:

    # watchdog: every 15 minutes, mail only if a site is down
    */15 * * * * cd /path/to/sitewatch && uv run sitewatch >> watchdog.log 2>&1

    # report: every day at 08:00, mail even if all sites are up
    0 8 * * * cd /path/to/sitewatch && uv run sitewatch --report >> report.log 2>&1

Replace `/path/to/sitewatch` with the folder where you cloned the project.
Run the command once by hand before adding it to the crontab.

## Development

Install the git hooks once per clone:

    uv run pre-commit install

Run the checks locally:

    uv run ruff check .
    uv run ruff format .
    uv run pytest

The same checks run automatically on every push and pull request via GitHub Actions.
