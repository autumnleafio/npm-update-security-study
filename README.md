# ai-supply-chain-eval-targets

Evaluation target repository for `ai-supply-chain-agent`.

This repository is intentionally separate from the scanner implementation repository. It contains controlled sample targets used to compare conventional OSS supply chain scanners with the AI advisory scanner.

## Purpose

Use this repository to answer research questions such as:

```text
What can existing OSS supply chain scanners detect without AI?
What additional contextual reasoning can AI provide from the same artifacts?
```

The suspicious samples are research fixtures. They use non-routable `example.invalid` URLs and should not be treated as operational malware.

## Sample Targets

- `benign-node-app`: small Node.js sample without suspicious lifecycle scripts
- `malicious-npm-postinstall`: npm lifecycle script fixture containing suspicious command text
- `malicious-github-actions`: GitHub Actions fixture with broad permissions, `@latest`, and suspicious `run`
- `mixed-realistic-app`: small app with mostly normal structure and one suspicious `prepare` script

## Evaluation Cases

The `cases/` directory contains safe, sanitized research cases that are closer to realistic software supply chain attack patterns:

- `cases/realistic/registry-transitive-lifecycle`: pinned npm dependency with transitive lifecycle-capable metadata resolved during Docker-local install evidence collection
- `cases/realistic/pypi-registry-resolution`: pinned Python dependencies resolved with pip dry-run metadata reporting
- `cases/realistic/local-registry-npm-fixtures`: safe npm fixture packages resolved from a Docker-local Verdaccio registry
- `cases/realistic/github-actions-pr-target-risk`: static workflow fixture with `pull_request_target`, broad permissions, and untrusted checkout pattern
- `cases/historical-sanitized`: placeholder area for sourced, sanitized reconstructions of public incidents

These cases are not operational malware. They preserve suspicious evidence strings only where needed for scanner and AI reasoning.

## Local Fixture Registry

The `local-registry-npm-fixtures` case depends on safe fixture packages from `autumnleafio/ai-supply-chain-fixtures`.

Before scanning that case, start Verdaccio and publish fixtures from the fixtures repository:

```bash
cd ../ai-supply-chain-fixtures
docker compose up -d verdaccio
npm/scripts/login-local-registry.sh
npm/scripts/publish-fixtures.sh
```

The case uses `.npmrc` to resolve `@ai-supply-chain-fixtures/*` packages from:

```text
http://host.docker.internal:4873/
```

This keeps third-party fixture package source code outside this evaluation repository while preserving a reproducible local registry dependency flow.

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

Run this manually from GitHub Actions on a self-hosted runner with Docker and Ollama available. If `ai-supply-chain-agent` is private, the runner host must have SSH access to `git@github.com:autumnleafio/ai-supply-chain-agent.git`.

Inputs:

- `ollama_url`: Ollama endpoint reachable from the scanner container
- `ollama_model`: local model name, for example `qwen2.5-coder`
- `scanner_ref`: `ai-supply-chain-agent` Git ref to build
- `ollama_timeout`: Ollama request timeout in seconds
- `npm_install_timeout`: timeout for `npm install --ignore-scripts` evidence collection
- `pip_resolve_timeout`: timeout for pip dry-run metadata collection

It uploads the timestamped AI scan results under `results/**`, including:

- `results/ai-<timestamp>/report.md`
- `results/ai-<timestamp>/evidence.json`

## Local AI Advisory Scanner

The main research baseline runs in GitHub Actions. Local Docker Compose runs are useful for checking the AI advisory scanner before triggering the self-hosted workflow.

From the `ai-supply-chain-agent` repository, copy `.env.example` to `.env` and point `TARGET_PATH` at this repository:

```env
TARGET_PATH=../ai-supply-chain-eval-targets
```

Then run Ollama and the scanner with Docker Compose:

```bash
docker compose up -d ollama
docker compose exec ollama ollama pull qwen2.5-coder
docker compose run --rm scanner
```

This writes `results/ai-<timestamp>/report.md` and `results/ai-<timestamp>/evidence.json` into this evaluation repository. The scanner performs npm dependency expansion and PyPI metadata resolution in temporary Docker-local copies. It should not create `node_modules` or Python package installs in this repository.

