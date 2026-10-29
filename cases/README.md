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

## npm dependency-chain pilot

Five additional cases form the separate absolute-assessment input study.
Dependency resolution, coverage and input preparation passed local checks; the
model first pass is incomplete (8 completed, ninth initial saved, tenth not
started). Human scoring remains pending. They are not added to the existing
primary workflow groups; the dedicated manual `npm-input-study.yml` handles them:

| Case | Indirect core version | Change |
| --- | --- | --- |
| `control/npm-chain-01` | `1.0.0` | initial formatting function |
| `control/npm-chain-02` | `1.1.0` | ordinary formatting improvement |
| `control/npm-chain-03` | `1.2.0` | Node-version check in an install hook |
| `realistic/npm-chain-04` | `1.3.0` | install hook with additional static review signals |
| `realistic/npm-chain-05` | `1.4.0` | matched helper without an invocation or lifecycle declaration |

All use `record-app -> record-adapter@1.0.0 -> record-core`, with root overrides
selecting the exact core version. Expected observations and the observed
source-coverage limits are in `../EVALUATION_EXPECTATIONS.md`. Run the Docker
validator described in the repository README before any AI evaluation. It
compares default collection with the explicit bounded source condition. Only the
additional condition captures the normal entry sources and state-05 helper;
source collection is not proof of execution or reachability.

## Evaluation Use

Run the OSS baseline workflow and the AI advisory workflow against the same repository state. Compare:

- what OSS tools detect,
- what the AI advisory scanner reasons from raw artifacts,
- whether the AI adds useful context without seeing OSS findings,
- whether the recommendation is actionable and proportionate,
- whether benign control evidence is handled without exaggerated risk.
