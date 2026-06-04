# Evaluation Cases

This directory contains controlled software supply chain risk cases for the MSc research evaluation.

The cases are intentionally safe. They do not execute malware, contact attacker infrastructure, exfiltrate data, or modify the host system. Suspicious strings such as `curl | bash` use `example.invalid` and are included only as research evidence.

## Case Tiers

- `synthetic`: small fixtures for checking scanner behavior.
- `realistic`: sanitized simulations of plausible software supply chain attack patterns, including registry-resolved transitive dependencies for npm, PyPI, and Docker-local fixture registries.
- `historical-sanitized`: placeholders for case studies derived from public incident write-ups. Add sourced notes before using them as empirical evidence.

## Evaluation Use

Run the OSS baseline workflow and the AI advisory workflow against the same repository state. Compare:

- what OSS tools detect,
- what the AI advisory scanner reasons from raw artifacts,
- whether the AI adds useful context without seeing OSS findings,
- whether the recommendation is actionable and proportionate.
