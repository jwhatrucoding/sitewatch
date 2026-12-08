# sitewatch

[![CI](https://github.com/jwhatrucoding/sitewatch/actions/workflows/ci.yml/badge.svg)](https://github.com/jwhatrucoding/sitewatch/actions/workflows/ci.yml)

Lightweight website monitoring tool in Python. It checks whether configured
websites are reachable and return the expected HTTP status code.

## Status

Work in progress.
- Currently implemented: loading and validating the YAML configuration.
- Checking a single site via HTTP (status code, response time, errors)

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

## Development

Install the git hooks once per clone:

    uv run pre-commit install

Run the checks locally:

    uv run ruff check .
    uv run ruff format .
    uv run pytest

The same checks run automatically on every push and pull request via GitHub Actions.
