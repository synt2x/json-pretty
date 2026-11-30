# Changelog

All notable changes to this project are documented here. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project follows [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-11-30

### Added

- Pretty-print JSON from a file or stdin with a configurable indent.
- `--sort` for recursive object key sorting.
- `--compact` for one-line output with `separators=(",", ":")`.
- `--version` and a descriptive `--help` with exit codes.
- Unicode output without `\uXXXX` escapes and UTF-8 BOM handling.
- pytest suite covering happy paths and edge cases.
