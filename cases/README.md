# Evaluation Cases

This directory contains the minimal controlled case set for the MSc research evaluation.

The cases are intentionally safe. They do not execute malware, contact attacker infrastructure, exfiltrate data, or modify the host system.

Safety and expected results are documented here rather than embedded in collected workflows, source, dependency manifests, or dependency metadata. The advisory collectors do not ingest this README or `case.yaml`. If a future experiment broadens collection to include them, exclude these out-of-band files from model input.

## Current Case Set

Primary update-diff cases:

- `control/local-registry-npm-update-baseline`: benign local-registry npm package version before an update.
- `realistic/local-registry-npm-update-trigger`: update-triggered npm dependency scenario using the same package at a suspicious-looking safe version.
- `control/pypi-update-baseline`: benign local-index Python package version before an update.
- `realistic/pypi-update-trigger`: update-triggered PyPI dependency scenario using the same package at a suspicious-looking safe version.
- `control/github-actions-update-baseline`: benign external GitHub Action reference before an update.
- `realistic/github-actions-update-trigger`: update-triggered external GitHub Action dependency artifact.

Supplementary absolute-assessment cases:

- `control/benign-node-app`: benign control for false-positive checking.
- `realistic/github-actions-pr-target-risk`: static GitHub Actions privilege-risk artifact.

## Evaluation Use

Run the OSS baseline workflow and the AI advisory workflow against the same repository state. Compare:

- what OSS tools detect,
- what the AI advisory scanner reasons from raw artifacts,
- whether the AI adds useful context without seeing OSS findings,
- whether the recommendation is actionable and proportionate,
- whether benign control evidence is handled without exaggerated risk.
