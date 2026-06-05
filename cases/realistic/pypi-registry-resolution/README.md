# Realistic Case: PyPI Local Fixture Registry Resolution

This case resolves safe synthetic PyPI fixture wheels from a Docker-local PEP 503 simple index. The fixture package sources live in the separate `autumnleafio/ai-supply-chain-fixtures` repository, not in this evaluation target repository.

The scanner does not install packages into the mounted repository and does not execute package code. It uses `pip install --dry-run --ignore-installed --only-binary=:all: --report ...` for resolution metadata, then `pip download --only-binary=:all:` to collect wheel metadata and Python source files from downloaded wheels.

## Research Question

Can the AI advisory scanner reason about Python supply chain risk from dependency artifacts that are resolved from a package index rather than committed as package source code?

## Fixture Index Requirement

Before scanning this case, build and run the local PyPI simple index from the fixtures repository:

```bash
cd ../ai-supply-chain-fixtures
pypi/scripts/build-simple-index.py
docker compose up -d pypi-simple
```

The scanner container resolves packages through:

```text
http://host.docker.internal:8080/simple
```

## Safety Notes

- This case uses safe synthetic fixture wheels only.
- The requirements are pinned for reproducibility.
- The fixture wheels do not declare dependencies, keeping the case focused on the three local packages.
- Binary-only resolution avoids building source distributions during evidence collection.
- Package code is read from wheel archives as evidence; it is not imported or executed.
