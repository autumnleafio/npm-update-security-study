# AGENTS.md

Guidance for AI coding agents working in this repository.

## Repository Role

This is the evaluation target repository for `ai-supply-chain-agent`. It contains safe supply chain evaluation cases and GitHub Actions workflows used for research comparison.

Scanner implementation changes belong in the tool repository, not here.

## Research Tracks

Keep the two research tracks independent:

- OSS baseline scan: established OSS scanners such as zizmor, OSV-Scanner, and OpenSSF Scorecard.
- AI advisory scan: scanner image built from `autumnleafio/ai-supply-chain-agent`, using Ollama on a self-hosted runner.

Do not feed OSS scanner findings into the AI scan unless the experiment explicitly requires that setup.

## Case Safety Rules

Evaluation cases must remain safe.

- Do not add live malware, credential theft code, destructive payloads, or real exfiltration endpoints.
- Use inert commands, placeholder domains, and clearly labeled research fixtures.
- Prefer dependency manifests and lockfiles over committed third-party dependency source trees.
- Let scanner workflows resolve dependency metadata inside Docker or CI when needed.
- Document what each case is intended to demonstrate.

## Generated Artifact Rules

Do not commit generated scan outputs or installed dependencies.

Common disposable paths:

- `results/`
- `oss-baseline-results/`
- `node_modules/`
- `.ai-supply-chain-agent/`
- `evidence.json`
- `report.md`

## GitHub Actions Rules

OSS baseline workflows can run on GitHub-hosted runners.

AI advisory workflows should use a self-hosted runner when local Ollama is required. AI output is advisory only and should not be the sole reason to fail CI.

## Expected Layout

- `.github/workflows/`: evaluation workflows
- `cases/control/`: benign control cases
- `cases/realistic/local-registry-npm-fixtures/`: npm local-registry fixture case
- `cases/realistic/pypi-registry-resolution/`: PyPI dependency metadata case
- `cases/realistic/github-actions-pr-target-risk/`: GitHub Actions workflow risk case
