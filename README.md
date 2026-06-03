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

Run this manually from GitHub Actions on a self-hosted runner with Docker and Ollama available.

Inputs:

- `ollama_url`: Ollama endpoint reachable from the scanner container
- `ollama_model`: local model name, for example `qwen2.5-coder`
- `scanner_ref`: `ai-supply-chain-agent` Git ref to build

It uploads:

- `report.md`
- `evidence.json`

## Local Scanner Examples

The main research baseline runs in GitHub Actions, but local Docker runs are useful before triggering workflows.

### Prototype Deterministic Scanner

From the `ai-supply-chain-agent` repository, build the scanner image:

```bash
docker build -t ai-supply-chain-agent .
```

Then scan one target from this repository:

```bash
docker run --rm \
  -v /path/to/ai-supply-chain-eval-targets:/workspace \
  ai-supply-chain-agent \
  scan /workspace/malicious-npm-postinstall \
  --mode deterministic \
  --output /workspace/report.md
```

This runs the lightweight prototype scanner, not the OSS baseline workflow. The OSS baseline is provided by `.github/workflows/oss-baseline-scan.yml`.

### Local AI Advisory Scanner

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

This writes `report.md` and `evidence.json` into this evaluation repository.

