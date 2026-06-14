# Evaluation Cases

This directory contains the minimal controlled case set for the MSc research evaluation.

The cases are intentionally safe. They do not execute malware, contact attacker infrastructure, exfiltrate data, or modify the host system.

## Current Case Set

- `control/benign-node-app`: benign control for false-positive checking.
- `control/github-actions-update-baseline`: benign external GitHub Action reference before an update.
- `control/local-registry-npm-update-baseline`: benign local-registry package version before an update.
- `control/pypi-update-baseline`: benign local-index Python package version before an update.
- `realistic/local-registry-npm-fixtures`: npm dependencies resolved from a Docker-local Verdaccio registry.
- `realistic/local-registry-npm-update-trigger`: update-triggered npm dependency scenario using the same package at a suspicious-looking safe version.
- `realistic/pypi-registry-resolution`: Python dependencies resolved through pip dry-run metadata reporting.
- `realistic/pypi-update-trigger`: update-triggered PyPI dependency scenario using the same package at a suspicious-looking safe version.
- `realistic/github-actions-pr-target-risk`: static GitHub Actions privilege-risk artifact.
- `realistic/github-actions-update-trigger`: update-triggered external GitHub Action dependency artifact.

## Evaluation Use

Run the OSS baseline workflow and the AI advisory workflow against the same repository state. Compare:

- what OSS tools detect,
- what the AI advisory scanner reasons from raw artifacts,
- whether the AI adds useful context without seeing OSS findings,
- whether the recommendation is actionable and proportionate,
- whether benign control evidence is handled without exaggerated risk.
