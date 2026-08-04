# ai-supply-chain-eval-targets

Evaluation target repository for `ai-supply-chain-agent`.

This repository is intentionally separate from the scanner implementation repository. It contains controlled cases used to compare conventional OSS supply chain scanners with AI advisory model reasoning.

## Purpose

Use this repository to evaluate questions such as:

```text
What can existing OSS supply chain scanners detect without AI?
What contextual review guidance can AI models provide from deterministic supply chain evidence?
```

The cases are safe research fixtures. They must not contain operational malware, credential theft, destructive behavior, or real exfiltration.

### Evaluation-input isolation

Safety constraints and expected outcomes are ground truth for researchers, not evidence for scanners or models. Keep labels such as `safe`, `benign`, `inert`, `fixture`, `test`, and `research-only` out of workflow content, source files, dependency manifests, package metadata, action metadata, and downloaded dependency artifacts.

`case.yaml` is limited to orchestration and baseline-routing metadata. Case intent, safety rationale, and expected interpretation belong in repository-level or case README documentation, which the AI advisory collectors do not ingest. If an experiment adds a broader collector or scanner that reads those files, explicitly exclude the out-of-band documentation or move it outside the scanned target.

The directory names `control`, `realistic`, `baseline`, and `trigger` remain useful orchestration labels and can appear in evidence paths. They must not be treated as substantive evidence. A fully blinded experiment should provide neutral model-facing aliases for case groups and evidence paths.

Researcher ground truth, safety constraints, and case-specific expected interpretation are maintained in [`EVALUATION_EXPECTATIONS.md`](EVALUATION_EXPECTATIONS.md).

The methodological change history, observed failure modes, trade-offs, and
validated June 2026 runs are recorded in
[`RESEARCH_EVOLUTION.md`](RESEARCH_EVOLUTION.md).

The current research conclusions are summarized in
[`FINDINGS.md`](FINDINGS.md), with the primary cross-model comparison in
[`experiments/PRIMARY_COMPARISON.md`](experiments/PRIMARY_COMPARISON.md).

## Evaluation Cases

Current cases are organized into primary update-diff cases and supplementary absolute-assessment cases.

Primary update-diff cases:

- `cases/control/local-registry-npm-update-baseline`: benign local-registry npm package version before an update
- `cases/realistic/local-registry-npm-update-trigger`: npm update scenario comparing `update-helper@1.1.0` against the benign baseline `1.0.0`
- `cases/control/pypi-update-baseline`: benign local-index Python package version before an update
- `cases/realistic/pypi-update-trigger`: PyPI update scenario comparing `ai-supply-chain-pypi-update-helper==1.1.0` against the benign baseline `1.0.0`
- `cases/control/github-actions-update-baseline`: benign external GitHub Action reference before an update
- `cases/realistic/github-actions-update-trigger`: GitHub Action update scenario comparing `update-action@update-action-v3` against the benign baseline `update-action@update-action-v1`

Supplementary absolute-assessment cases:

- `cases/control/benign-node-app`: benign control for false-positive checking
- `cases/realistic/github-actions-pr-target-risk`: workflow fixture with `pull_request_target`, broad permissions, untrusted checkout, and external GitHub Action dependency evidence

These cases preserve suspicious evidence strings only where needed for scanner and model reasoning.

## Research Tracks

The repository keeps two tracks independent:

- **OSS baseline scan**: established tools such as `zizmor` and OpenSSF Scorecard.
- **AI advisory scan**: deterministic evidence extraction by `ai-supply-chain-agent`, followed by advisory model reasoning.

Do not feed OSS scanner findings into the AI advisory scan unless explicitly testing that condition.

### Pre-execution shift-left scope

The primary AI experiment is a pre-execution review intended for dependency
update and workflow review before target package or action code is intentionally
invoked. Evidence sent to the model distinguishes:

- the analysis phase;
- whether the collector invoked target code;
- whether runtime observation was performed.

No runtime observation currently takes place, so runtime behavior is unknown.
This does not make static lifecycle, network, environment-access, encoding, or
command-execution evidence low risk. The research asks whether AI can identify
those attack signals early enough to support review, update holds, immutable
pinning, or later sandbox analysis.

## AI Provider Design

The primary AI workflow uses API-hosted models on GitHub-hosted runners. Local Qwen via Ollama is optional and belongs to local Docker Compose or explicitly separate self-hosted experiments.

| Comparison Label | `ai_provider` | Provider / Runtime | Default Model | Runtime |
| --- | --- | --- | --- | --- |
| Gemini API | `gemini` | Google Gemini API | `gemini-3.5-flash` | GitHub-hosted Actions |
| Groq Qwen3 | `groq` | Groq API | `qwen/qwen3-32b` | GitHub-hosted Actions |
| Cerebras GPT-OSS | `cerebras` | Cerebras API | `gpt-oss-120b` | GitHub-hosted Actions |
| All API models | `all-api` | Gemini + Groq + Cerebras | configured API models | GitHub-hosted Actions |
| Local Qwen | `ollama` | Ollama | `qwen2.5-coder` | Local Docker Compose / optional self-hosted runner |

Report filenames use model names, for example:

- `reports/models/gemini-3.5-flash.md`
- `reports/models/qwen-qwen3-32b.md`
- `reports/models/gpt-oss-120b.md`
- `diff/models/qwen-qwen3-32b.md`

## Evaluation Workflows

The repository includes:

- `.github/workflows/oss-baseline-scan.yml`
- `.github/workflows/ai-advisory-scan.yml`

### OSS Baseline Scan

Run manually:

```text
Actions -> OSS supply chain baseline scan -> Run workflow
```

It uploads artifacts for:

- `zizmor` using the official `ghcr.io/zizmorcore/zizmor:latest` container
- OpenSSF Scorecard using the official `ghcr.io/ossf/scorecard:latest` CLI container

For private repositories, add `SCORECARD_REPO_TOKEN` as a repository secret if the default `GITHUB_TOKEN` cannot produce Scorecard JSON. Use a token with repository read access only. The workflow does not publish Scorecard results; it uploads JSON and runtime logs as artifacts.

### AI Advisory Scan

Run manually:

```text
Actions -> AI advisory supply chain scan -> Run workflow
```

The workflow runs on `ubuntu-latest`, not a local self-hosted runner. It checks out the scanner and fixture repositories, starts safe fixture registries inside the hosted runner, builds the scanner Docker image, runs evidence extraction, calls selected API model providers, and uploads `results/**`.

Required repository secrets:

- `GEMINI_API_KEY` for `ai_provider=gemini` or `all-api`
- `GROQ_API_KEY` for `ai_provider=groq` or `all-api`
- `CEREBRAS_API_KEY` for `ai_provider=cerebras` or `all-api`
- `SCANNER_REPO_TOKEN` while `autumnleafio/ai-supply-chain-agent` is private
- `FIXTURES_REPO_TOKEN` while `autumnleafio/ai-supply-chain-fixtures` is private
- `SCORECARD_REPO_TOKEN` for OSS baseline Scorecard scans on private repositories when `GITHUB_TOKEN` is insufficient

Main inputs:

- `target_path`: one case path or a predefined group such as `group:update-triggers`, `group:baseline-cases`, `group:primary-cases`, `group:supplementary-cases`, or `group:all-research-cases`
- `ai_provider`: `gemini`, `groq`, `cerebras`, or `all-api`
- `gemini_model`: default `gemini-3.5-flash`
- `groq_model`: default `qwen/qwen3-32b`
- `cerebras_model`: default `gpt-oss-120b`
- `ai_input_mode`: `facts-and-metadata`, `facts`, or `raw`
- `baseline_evidence_path`: optional baseline override for one single case only; leave blank for predefined group runs and update-trigger cases with `baseline_case` in `case.yaml`
- `scanner_ref`: scanner Git ref to build from `autumnleafio/ai-supply-chain-agent`; the current research default is pinned to scanner commit `d2ea40adbe160facbba37756f9e69ca25916aa01`
- `fixtures_ref`: fixture Git ref used to start registries from `autumnleafio/ai-supply-chain-fixtures`; the current research default is pinned to fixture commit `874dd00e9d21172a85496d44b7907b1d0001707a`
- API reliability controls are provider-specific: `gemini_*`, `groq_*`, and `cerebras_*` retry/backoff/delay inputs

The workflow intentionally keeps API base URLs and evidence collection timeouts fixed rather than exposing them as manual inputs. This keeps `workflow_dispatch` under GitHub's 25-input limit and avoids changing evidence collection conditions between research runs.

The scanner sends each artifact group to the model independently, so all-case scans do not put unrelated case evidence into the same AI request.

Each run also uploads `experiment-config.json` at the result root. It records
the resolved evaluation, scanner, and fixture commit SHAs together with the
selected provider, model names, input mode, target group, run ID, and runner
platform. This is the authoritative configuration record for a reported run.

### AI Input Mode Strategy

Use `facts-and-metadata` as the primary condition for the CI-oriented PoC.
It combines provider-independent deterministic facts with compact artifact,
version, dependency, and collection-provenance context. Compared with `raw`,
this reduces irrelevant text, token usage, label leakage, unsupported runtime
inference, and variation caused by how models interpret unstructured source.
It also supports strict citation validation and deterministic fallback.

This choice defines the scope of the primary claim: the experiment evaluates
whether an AI model can interpret normalized pre-execution supply chain evidence,
not whether an unconstrained model can discover every attack pattern directly
from complete repository source.

Use the other modes as comparison conditions:

- `facts`: ablation condition for measuring the contribution of artifact and
  provenance metadata;
- `raw`: exploratory condition for measuring whether unstructured source exposes
  signals omitted by deterministic extraction, together with its higher noise,
  token cost, and overinterpretation risk.

`facts-and-metadata` is not universally superior to `raw`. Its main limitation
is extractor dependence: evidence that collectors or fact extraction do not
preserve may be unavailable to the model. Report this recall trade-off when
interpreting results, and do not use primary-condition results to claim complete
malware or runtime attack detection.

For selected multi-case runs, choose a predefined `group:*` value. This keeps the GitHub Actions UI deterministic and avoids free-form path entry errors. Leave `baseline_evidence_path` empty for group runs so each case resolves its own baseline.

### Update-Triggered Scenarios

Use the control case to establish reviewed baseline evidence, then scan the matching realistic update-trigger case. For update-trigger cases, leave `baseline_evidence_path` blank; the workflow reads `baseline_case` from `case.yaml` and resolves `baselines/<baseline_case>/evidence.json` automatically. This models normal dependency usage followed by an update that introduces additional review signals.

The experiment keeps the base state and the update state as separate static case directories and compares the deterministic `evidence.json` files produced from each state. This makes the research setup reproducible and keeps the focus on whether AI can reason from supply chain evidence changes.

This is not intended to evaluate GitHub pull request orchestration. Future operational work can scan two actual repository revisions, branches, or release states and compare the generated evidence, but that is out of scope for the current controlled MSc evaluation.

| Ecosystem | Baseline case | Update-trigger case | Update signal |
| --- | --- | --- | --- |
| npm | `cases/control/local-registry-npm-update-baseline` | `cases/realistic/local-registry-npm-update-trigger` | package `@ai-supply-chain-fixtures/update-helper` changes from `1.0.0` to `1.1.0` with lifecycle/source evidence |
| PyPI | `cases/control/pypi-update-baseline` | `cases/realistic/pypi-update-trigger` | package `ai-supply-chain-pypi-update-helper` changes from `1.0.0` to `1.1.0` with suspicious-looking inert source evidence |
| GitHub Actions | `cases/control/github-actions-update-baseline` | `cases/realistic/github-actions-update-trigger` | same external action path changes ref from `update-action-v1` to `update-action-v3`, adding static `fetch()`, environment-access, base64-decoding, and `childProcess.exec()` evidence inside an uninvoked function |

## Fixture Registries

For local manual runs, start fixture services from `autumnleafio/ai-supply-chain-fixtures`:

```bash
cd ../ai-supply-chain-fixtures

docker compose up -d verdaccio
npm/scripts/login-local-registry.sh
npm/scripts/publish-fixtures.sh

pypi/scripts/build-simple-index.py
docker compose up -d pypi-simple
```

The hosted AI workflow performs equivalent setup automatically before scanning.

The npm case resolves fixture packages from:

```text
http://host.docker.internal:4873/
```

The PyPI case resolves fixture packages from:

```text
http://host.docker.internal:8080/simple
```

## Output Layout

Each artifact group writes evidence and reports together:

```text
results/ai-<timestamp>/<artifact-group>/evidence/evidence.json
results/ai-<timestamp>/<artifact-group>/reports/report.md
results/ai-<timestamp>/<artifact-group>/reports/models/<model>.md
results/ai-<timestamp>/<artifact-group>/diff/evidence-diff.json
results/ai-<timestamp>/<artifact-group>/diff/evidence-diff-report.md
results/ai-<timestamp>/<artifact-group>/diff/models/<model>.md
```

There is no combined top-level `report.md` or `evidence.json` for research runs, because combined outputs can make independent cases look mixed.

## Baseline Evidence

First run for a case:

1. Leave `baseline_evidence_path` empty.
2. Run the AI advisory workflow.
3. If no baseline exists, CI uploads absolute scan outputs only.
4. Download and review the relevant `<artifact-group>/evidence/evidence.json`, `reports/report.md`, and `reports/models/<model>.md` files.
5. If acceptable as a research control, copy only the selected `evidence.json` to `baselines/<target_path>/evidence.json` and commit it manually.

Subsequent runs:

1. Leave `baseline_evidence_path` empty. For update-trigger cases, CI uses `baseline_case` from `case.yaml`; otherwise it uses `baselines/<target_path>/evidence.json`.
2. CI runs deterministic comparison after scanning.
3. CI writes provider-independent `diff/evidence-diff.json` and `diff/evidence-diff-report.md`.
4. CI then asks the selected model provider(s) to review that same diff and writes `diff/models/<model>.md`.

For predefined group runs, the workflow scans each selected case into the same `results/ai-<timestamp>/` artifact root and compares each case independently.

Relative comparison intentionally uses deterministic evidence only. It does not compare absolute AI advisory prose, model risk labels, or provider conclusions.

## Experiment Result Storage

Use `results/` as disposable scanner output produced by local runs or CI.

Use `experiments/` only for selected research outputs that should be version controlled. Copy the relevant case directory outputs into a named experiment directory with a short README explaining target path, scanner ref, fixture ref, provider/model, input mode, and interpretation criteria.

## Local Scanner Runs

Local Docker Compose runs are optional and are driven from the tool repository:

```bash
cd ../ai-supply-chain-agent
cp .env.example .env
```

Set:

```env
TARGET_PATH=../ai-supply-chain-eval-targets
AI_PROVIDER=ollama
```

For local Qwen via Ollama:

```bash
docker compose up -d ollama
docker compose exec ollama ollama pull qwen2.5-coder
docker compose run --rm scanner
```

For API-only local checks, set `AI_PROVIDER=gemini`, `groq`, `cerebras`, or `all-api` plus the relevant API key in `.env`, then run:

```bash
docker compose run --rm scanner
```
