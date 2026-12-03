# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Repository scaffold: src layout, uv-managed `pyproject.toml`, pre-commit hooks
  (ruff, ruff-format, nbstripout, check-added-large-files, gitleaks), GitHub Actions
  CI (ruff, mypy, pytest with coverage on Python 3.11 and 3.14).
- Makefile pipeline targets (`data`, `build`, `evaluate`, `figures`, `all`, `test`)
  calling stub CLI stages.
- MIT licence for code, CC BY 4.0 for data products (subject to upstream terms),
  `CITATION.cff` stub.
- Placeholder test.
