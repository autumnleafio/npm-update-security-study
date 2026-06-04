# Evaluation Cases

This directory contains the minimal controlled case set for the MSc research evaluation.

The cases are intentionally safe. They do not execute malware, contact attacker infrastructure, exfiltrate data, or modify the host system.

## Current Case Set

- `control/benign-node-app`: benign control for false-positive checking.
- `realistic/local-registry-npm-fixtures`: npm dependencies resolved from a Docker-local Verdaccio registry.
- `realistic/pypi-registry-resolution`: Python dependencies resolved through pip dry-run metadata reporting.
- `realistic/github-actions-pr-target-risk`: static GitHub Actions privilege-risk artifact.

## Evaluation Use

Run the OSS baseline workflow and the AI advisory workflow against the same repository state. Compare:

- what OSS tools detect,
- what the AI advisory scanner reasons from raw artifacts,
- whether the AI adds useful context without seeing OSS findings,
- whether the recommendation is actionable and proportionate,
- whether benign control evidence is handled without exaggerated risk.
