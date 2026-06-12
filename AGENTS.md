# AGENTS.md

Guidance for AI coding agents working in this repository.

## Repository Role

This is the evaluation target repository for `ai-supply-chain-agent`. It contains safe supply chain evaluation cases and GitHub Actions workflows used for research comparison.

Scanner implementation changes belong in the tool repository, not here. Fixture package and GitHub Action implementation changes belong in `autumnleafio/ai-supply-chain-fixtures`.

## Research Tracks

Keep the two research tracks independent:

- OSS baseline scan: established OSS scanners such as zizmor, OSV-Scanner, and OpenSSF Scorecard.
- AI advisory scan: scanner image built from `autumnleafio/ai-supply-chain-agent`, using selected provider/runtime paths such as Qwen via Ollama on a self-hosted runner or Gemini API.

Do not feed OSS scanner findings into the AI scan unless the experiment explicitly requires that setup.
- Baseline evidence must be promoted by a human after reviewing workflow artifacts; do not add workflow logic that automatically commits AI scan results back to the repository.
- Default baseline evidence paths follow `baselines/<target_path>/evidence.json`. For `target_path=.`, compare each emitted case `<artifact-group>/evidence.json` against `baselines/<artifact-group>/evidence.json` when that baseline exists. Whole-repository AI runs are scoped to `cases/` outputs; do not treat repository-level workflow evidence as a research case unless explicitly adding that case.
- Store selected research outputs under `experiments/`; keep routine timestamped `results/` output disposable unless it is copied into a documented experiment.
- Use `ai-supply-chain-agent compare` for relative evidence analysis between two `evidence.json` files. Keep this separate from single-scan absolute risk interpretation.
- Relative comparison should first create provider-independent `evidence-diff.json` and `evidence-diff-report.md` from deterministic evidence deltas only; do not treat differences in provider advisory prose as supply chain evidence.
- Provider/model comparison experiments must keep fixture services, dependency resolution, target path, and evidence extraction identical; change only the provider/runtime path, model, and provider reliability controls such as Gemini retry/backoff/request-delay. For Gemini API rate-limit errors, prefer single-case scans first; for all-case scans, keep `gemini_request_delay=60` and `gemini_retry_backoff=20` rather than changing evidence extraction. For `ai_provider=both`, expect two absolute model reports such as `report-qwen2.5-coder.md` and `report-gemini-3.5-flash.md`, plus two relative model reports such as `evidence-diff-report-qwen2.5-coder.md` and `evidence-diff-report-gemini-3.5-flash.md`.

- Local evidence comparison should be run through the tool repository Docker Compose compare service, not host Python, unless explicitly debugging the tool implementation.

Research comparison terminology:

| Comparison Label | Workflow Provider ID | Provider / Runtime | Model |
| --- | --- | --- | --- |
| Local Qwen | `ollama` | Ollama | `qwen2.5-coder` |
| Gemini API | `gemini` | Google Gemini API | configured `gemini_model` |

Use `ollama` for workflow inputs, use the configured model name for report suffixes, and describe model behavior as Qwen via Ollama in research notes.

## Case Safety Rules

Evaluation cases must remain safe.

- Do not add live malware, credential theft code, destructive payloads, or real exfiltration endpoints.
- Use inert commands, placeholder domains, and clearly labeled research fixtures.
- Prefer dependency manifests, workflow definitions, and external fixture references over committed third-party dependency source trees.
- Let scanner workflows resolve dependency metadata or external Action evidence inside Docker or CI when needed.
- Document what each case is intended to demonstrate.

## Generated Artifact Rules

Do not commit generated scan outputs or installed dependencies.

Common disposable paths:

- `results/`
- `oss-baseline-results/`
- `node_modules/`
- `.ai-supply-chain-agent/`
- `.installed-node-modules/`
- `.github-actions-dependencies/`
- `results/` case output directories such as `cases/*/*/evidence.json`, `cases/*/*/report.md`, `cases/*/*/report-<model>.md`, and `cases/*/*/evidence-diff-report-<model>.md`

## GitHub Actions Rules

OSS baseline workflows can run on GitHub-hosted runners.

AI advisory workflows should use a self-hosted runner when local Qwen via Ollama is required. AI output is advisory only and should not be the sole reason to fail CI.

Evaluation workflows are currently intended for manual `workflow_dispatch` experiments. Do not add pull-request auto-runs for the self-hosted AI workflow without explicitly revisiting runner safety.

## Expected Layout

- `.github/workflows/`: evaluation workflows
- `cases/control/`: benign control cases
- `cases/realistic/local-registry-npm-fixtures/`: npm local-registry fixture case
- `cases/realistic/pypi-registry-resolution/`: local PyPI fixture wheel resolution case
- `cases/realistic/github-actions-pr-target-risk/`: GitHub Actions workflow risk case with external Action dependency evidence
