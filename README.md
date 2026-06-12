# ai-supply-chain-eval-targets

Evaluation target repository for `ai-supply-chain-agent`.

This repository is intentionally separate from the scanner implementation repository. It contains a minimal set of controlled cases used to compare conventional OSS supply chain scanners with the AI advisory scanner.

## Purpose

Use this repository to answer research questions such as:

```text
What can existing OSS supply chain scanners detect without AI?
What additional contextual reasoning can AI provide from the same artifacts?
```

The cases are safe research fixtures. They must not contain operational malware, credential theft, destructive behavior, or real exfiltration.

## Evaluation Cases

The repository keeps only the cases needed for the current experiment design:

- `cases/control/benign-node-app`: benign control for false-positive checking
- `cases/realistic/local-registry-npm-fixtures`: safe npm fixture packages resolved from a Docker-local Verdaccio registry
- `cases/realistic/pypi-registry-resolution`: safe PyPI fixture wheels resolved from a Docker-local simple index
- `cases/realistic/github-actions-pr-target-risk`: static workflow fixture with `pull_request_target`, broad permissions, untrusted checkout, and an external GitHub Action dependency

These cases are not operational malware. They preserve suspicious evidence strings only where needed for scanner and AI reasoning.

## Local Fixture Registries

The realistic npm and PyPI dependency cases depend on safe fixture packages from `autumnleafio/ai-supply-chain-fixtures`.

Before scanning those cases, start the local fixture services from the fixtures repository:

```bash
cd ../ai-supply-chain-fixtures

# npm fixtures
docker compose up -d verdaccio
npm/scripts/login-local-registry.sh
npm/scripts/publish-fixtures.sh

# PyPI fixtures
pypi/scripts/build-simple-index.py
docker compose up -d pypi-simple
```

The npm case resolves `@ai-supply-chain-fixtures/*` packages from:

```text
http://host.docker.internal:4873/
```

The PyPI case resolves `ai-supply-chain-pypi-*` packages from:

```text
http://host.docker.internal:8080/simple
```

This keeps fixture package source code outside this evaluation repository while preserving reproducible local registry dependency flows.

## Evaluation Workflows

The repository includes two evaluation workflows:

- `.github/workflows/oss-baseline-scan.yml`
- `.github/workflows/ai-advisory-scan.yml`

### OSS Baseline Scan

Run this manually from GitHub Actions:

```text
Actions -> OSS supply chain baseline scan -> Run workflow
```

It runs established OSS tools:

- `zizmor`
- `OSV-Scanner`
- `OpenSSF Scorecard`

It uploads these artifacts:

- `oss-baseline-zizmor`
- `oss-baseline-osv-scanner`
- `oss-baseline-scorecard`

### AI Advisory Scan

Run this manually from GitHub Actions on a self-hosted runner with Docker and the selected provider/runtime available. If `ai-supply-chain-agent` is private, the runner host must have SSH access to `git@github.com:autumnleafio/ai-supply-chain-agent.git`.

Provider/runtime/model terminology for research comparison:

| Comparison Label | `ai_provider` | Provider / Runtime | Model Input |
| --- | --- | --- | --- |
| Local Qwen | `ollama` | Ollama | `ollama_model`, usually `qwen2.5-coder` |
| Gemini API | `gemini` | Google Gemini API | `gemini_model`, default `gemini-3.5-flash` |

`ollama` is the workflow provider ID and report filename suffix. In experiment writeups, describe that path as Qwen running via Ollama.

Inputs:

- `target_path`: repository-relative directory to scan, selected from `.` or one of the predefined evaluation case paths
- `ai_provider`: `ollama`, `gemini`, or `both`. This changes only advisory reasoning after evidence extraction; `ollama` means the local Qwen-via-Ollama runtime path.
- `ollama_url`: Ollama endpoint reachable from the scanner container
- `ollama_model`: local model name, for example `qwen2.5-coder`
- `gemini_model`: Gemini API model name, for example `gemini-3.5-flash`
- `gemini_url`: Gemini API base URL
- `gemini_timeout`: Gemini request timeout in seconds
- `gemini_max_retries`: maximum retry attempts for transient Gemini API failures
- `gemini_retry_backoff`: initial Gemini retry backoff in seconds; doubles after each retry
- `gemini_request_delay`: minimum delay before each Gemini API request; increase this for slower but more reliable all-case scans
- `ai_input_mode`: AI input strategy for A/B/C research comparison: `raw`, `facts`, or `facts-and-metadata`
- `baseline_evidence_path`: optional override baseline evidence file for single-case targets. When blank, CI looks for `baselines/<target_path>/evidence.json`. For `target_path=.`, CI compares each emitted artifact group against `baselines/<artifact-group>/evidence.json` when present.
- `scanner_ref`: `ai-supply-chain-agent` Git ref to build
- `ollama_timeout`: Ollama request timeout in seconds
- `npm_install_timeout`: timeout for `npm install --ignore-scripts` evidence collection
- `pip_resolve_timeout`: timeout for pip dry-run metadata collection
- `github_actions_download_timeout`: timeout for referenced GitHub Action archive downloads

It uploads the timestamped AI scan results under `results/**`, including:

- `results/ai-<timestamp>/<artifact-group>/evidence.json`
- `results/ai-<timestamp>/<artifact-group>/report.md` as the provider-independent absolute evidence report
- `results/ai-<timestamp>/<artifact-group>/report-ollama.md` and/or `report-gemini.md` as provider-specific absolute evaluation reports
- `results/ai-<timestamp>/<artifact-group>/advisory-ollama.md` and/or `advisory-gemini.md` as compatibility advisory-only extracts

Recommended research workflow:

1. Select `target_path=.` to scan all cases and compare every emitted artifact group with its committed baseline when available.
2. Select one case at a time for focused evaluation, for example:
   - `cases/control/benign-node-app`
   - `cases/realistic/local-registry-npm-fixtures`
   - `cases/realistic/pypi-registry-resolution`
   - `cases/realistic/github-actions-pr-target-risk`

The scanner sends each artifact group to the model independently, so all-case scans do not put unrelated case evidence into the same AI request. Single-case scans are still useful for focused debugging and for reducing Gemini API rate-limit pressure. Gemini API mode requires the `GEMINI_API_KEY` repository secret. If Gemini returns HTTP 429/503, rerun a single case or keep `gemini_request_delay=60` with `gemini_retry_backoff=20`. For strict provider/model comparison, keep fixture services, dependency resolution, target path, and `ai_input_mode` identical; change only `ai_provider`, model settings, and provider reliability controls.

AI input comparison modes:

- `raw`: raw collected artifact excerpts only.
- `facts`: deterministic evidence facts only.
- `facts-and-metadata`: default guarded mode with facts, source artifact metadata, and fallback.

For the primary experiment, run each case with `facts-and-metadata`. For comparison, rerun the same case with `raw` and `facts` and compare unsupported citation rate, risk ranking, execution-distinction correctness, and human-review usefulness.


## Relative Evidence Comparison

For relative evaluation, compare a new scan against a reviewed baseline `evidence.json`. Whole-repository runs are scoped to `cases/` outputs, so repository-level workflow files such as this repository's own CI workflow are not emitted as research case reports.

First run for a case:

1. Leave `baseline_evidence_path` empty.
2. Run the AI advisory workflow. CI automatically checks the default baseline path for the selected target.
3. If no default baseline exists, the workflow runs absolute scan only and uploads one directory per artifact group containing `evidence.json`, provider-independent `report.md`, and provider-specific `report-<provider>.md` files.
4. Download the uploaded artifact and review the relevant `results/ai-<timestamp>/<artifact-group>/evidence.json`, `report.md`, and `report-<provider>.md` files manually.
5. If the result is acceptable as a research baseline, copy it to the default baseline path and commit it manually.

Do not let the self-hosted AI workflow automatically commit baseline files back to the repository. Baselines are research controls and must be reviewed before they are version controlled.


Default baseline paths:

```text
target_path=cases/realistic/github-actions-pr-target-risk
  baselines/cases/realistic/github-actions-pr-target-risk/evidence.json
```

Subsequent runs:

1. Leave `baseline_evidence_path` empty to use the default `baselines/<target_path>/evidence.json`, or set it to an override baseline file.
2. Run the AI advisory workflow.
3. The workflow runs `ai-supply-chain-agent compare` after scanning when baselines are found. For `target_path=.`, comparison output is written beside each case output as `<artifact-group>/evidence-diff.json` and `<artifact-group>/evidence-diff-report.md` for each matched baseline.
4. The workflow then runs provider-specific relative AI reviews over the same `evidence-diff.json`, producing `evidence-diff-report-ollama.md` and/or `evidence-diff-report-gemini.md`.
5. Missing default baselines are logged and skipped.
6. The uploaded artifact includes deterministic diff files and provider-specific relative reports alongside the new absolute scan outputs when comparisons run.

Manual equivalent:

```bash
ai-supply-chain-agent compare \
  --base base-evidence.json \
  --head head-evidence.json \
  --output evidence-diff-report.md \
  --json-output evidence-diff.json

ai-supply-chain-agent review-diff \
  --diff evidence-diff.json \
  --ai-provider both
```

Use this when the research question is about what changed between two scans rather than whether one repository state looks risky in isolation. This is especially useful for dependency resolution changes, transitive dependency changes, and GitHub Action reference changes because the comparison runs on normalized scanner evidence rather than only raw Git diffs.

Keep absolute and relative interpretation separate:

- absolute scan: what risks exist in this case now
- relative comparison: what supply chain evidence appeared, disappeared, or changed between scans

Relative comparison operates on deterministic evidence fields from the two absolute scans, primarily ai_input_artifacts and ai_input_facts. It intentionally does not compare provider advisory text or AI risk conclusions, so absolute AI advisory overreach does not become relative-diff evidence. Provider-specific relative reports are generated only after the shared deterministic diff exists, so Ollama and Gemini receive the same `evidence-diff.json` input.


## Experiment Result Storage

Use `results/` as disposable scanner output produced by local runs or CI. Do not commit every timestamped run.

Use `experiments/` for selected research outputs that should be version controlled. Copy the relevant `<artifact-group>/evidence.json`, `<artifact-group>/report.md`, provider-specific absolute reports, `<artifact-group>/evidence-diff.json`, `<artifact-group>/evidence-diff-report.md`, and provider-specific relative reports into a named experiment directory with a short README explaining the case, scanner ref, AI input mode, model, and interpretation criteria.

This keeps routine CI artifacts separate from curated MSc research evidence.

## Local AI Advisory Scanner

The main research baseline runs in GitHub Actions. Local Docker Compose runs are useful for checking the AI advisory scanner before triggering the self-hosted workflow.

From the `ai-supply-chain-agent` repository, copy `.env.example` to `.env` and point `TARGET_PATH` at this repository:

```env
TARGET_PATH=../ai-supply-chain-eval-targets
```

Then run Qwen via Ollama and the scanner with Docker Compose:

```bash
docker compose up -d ollama
docker compose exec ollama ollama pull qwen2.5-coder
docker compose run --rm scanner
```

This writes artifact-group outputs under `results/ai-<timestamp>/<artifact-group>/` into this evaluation repository. The scanner performs npm dependency expansion, PyPI metadata resolution, and optional GitHub Action dependency archive inspection in temporary Docker-local copies. It should not create `node_modules` or Python package installs in this repository.
