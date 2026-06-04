# Realistic Case: PyPI Registry Resolution Metadata

This case uses a pinned public PyPI dependency graph in `requirements.txt`. The scanner resolves dependency metadata with pip dry-run reporting in a temporary Docker-local copy.

The scanner does not install packages into the mounted repository and does not execute package code. It uses `pip install --dry-run --ignore-installed --only-binary=:all: --report ...` to collect dependency metadata suitable for AI advisory reasoning.

## Research Question

Can the AI advisory scanner reason about Python supply chain risk from dependency metadata that is resolved from PyPI rather than committed as package source code?

## Safety Notes

- This case does not include malicious package source code.
- The direct and transitive dependencies are pinned for reproducibility.
- Binary-only dry-run resolution avoids building source distributions during evidence collection.
