# AGENTS.md

Guidance for AI coding agents working in this repository.

## Repository Role

This is the evaluation target repository for `ai-supply-chain-agent`. It contains safe supply chain evaluation cases, baseline evidence, and GitHub Actions workflows used for research comparison.

Scanner implementation changes belong in `autumnleafio/ai-supply-chain-agent`. Fixture package and GitHub Action implementation changes belong in `autumnleafio/ai-supply-chain-fixtures`.

## Research Tracks

Keep the two research tracks independent:

- OSS baseline scan: established OSS scanners such as `zizmor` and OpenSSF Scorecard.
- AI advisory scan: scanner image built from `autumnleafio/ai-supply-chain-agent`, using deterministic evidence extraction followed by advisory model reasoning.

Do not feed OSS scanner findings into the AI scan unless the experiment explicitly requires that setup.

## AI Runtime Policy

The primary execution platform is manual API-first GitHub Actions with Docker. Local Docker runs are preliminary checks, not evidence of a successful CI run. Use `npm-input-study.yml` for development, `npm-main-study.yml` for the manifest-driven main study, and the legacy advisory workflow for archived cases. Do not mix absolute state review with baseline/update diff review.

| Comparison Label | Workflow Provider ID | Provider / Runtime | Default Model |
| --- | --- | --- | --- |
| Gemini API | `gemini` | Google Gemini API | `gemini-3.8-flash` |
| Groq Qwen3 | `groq` | Groq API | `qwen/qwen3-32b` |
| All API models | `all-api` | Gemini + Groq | configured API models |
| Local Qwen | `ollama` | Ollama | `qwen2.5-coder` |

The table above describes existing tool defaults. The approved research models are Gemini `gemini-3.8-flash` and Groq `openai/gpt-oss-120b`; Qwen is not a selected research model. The v4 development runner/Actions supports Gemini, Groq GPT-OSS, or both (default), planning ten initial jobs per selected model with shared evidence and input hashes. Offline adapter/HTTP tests are implemented; actual Groq generation and account validation remain pending. Preserve frozen historical protocols and require the Groq account Free status and input limits to be verified before generation.

Cerebras is retired from new runs at the user’s request because it is paid. `all-api` includes only Gemini and Groq. Keep historical results unchanged.

Use self-hosted runners only for explicit local Qwen/Ollama experiments. Do not make the default AI advisory workflow depend on a local runner.

Use provider IDs for routing only. Use configured model names for report suffixes and research result labels.

## Evidence and Baseline Rules

- Baseline evidence must be promoted by a human after reviewing workflow artifacts; do not add workflow logic that automatically commits AI scan results back to the repository.
- Single-case baseline resolution order is: explicit `baseline_evidence_path`, `baseline_case` from `<target_path>/case.yaml` mapped to `baselines/<baseline_case>/evidence.json`, then `baselines/<target_path>/evidence.json`. Predefined group workflow runs must leave `baseline_evidence_path` empty so each selected case resolves its own baseline.
- `target_path` may contain one case or a predefined `group:*` value. For group runs, compare each emitted case `<artifact-group>/evidence/evidence.json` independently against `baselines/<artifact-group>/evidence.json` or the case's `baseline_case` mapping.
- Whole-repository AI runs are scoped to `cases/` outputs; do not treat repository-level workflow evidence as a research case unless explicitly adding that case.
- Store selected research outputs under `experiments/`; keep routine timestamped `results/` output disposable unless it is copied into a documented experiment.
- Use `ai-supply-chain-agent compare` for relative evidence analysis between two `evidence.json` files. Keep this separate from single-scan absolute risk interpretation.
- Relative comparison should first create provider-independent `evidence-diff.json` and `evidence-diff-report.md` from deterministic evidence deltas only.
- Treat the primary experiment as pre-execution shift-left review. `collector_invoked_target_code=false` records collector behavior, not a dynamically verified absence of execution. `runtime_observation_performed=false` means runtime behavior was not monitored and remains unknown. Static risk must still be assessed from the supplied capabilities and calls.
- Do not treat differences in provider advisory prose as supply chain evidence.
- Provider/model comparison experiments must keep fixture services, dependency resolution, target path, collectors, and evidence extraction identical. Change only provider, model, and provider reliability controls.
- Final reported experiments must use commit-pinned scanner and fixture refs. Keep `experiment-config.json` with the resolved evaluation, scanner, and fixture SHAs plus provider/model/input-mode settings in uploaded results.
- For API rate-limit or transient service errors, prefer single-case reruns or conservative delay/backoff settings rather than changing evidence extraction.
- Keep each active provider’s retry/backoff/delay settings separate; do not use shared API reliability controls for new workflow logic.
- Keep manual `workflow_dispatch` inputs below GitHub's 25-input limit. Prefer fixed workflow constants for API base URLs and evidence collection timeouts.

## Research Evolution Record

Maintain `RESEARCH_EVOLUTION.md` as the methodological history of the
evaluation. Update it whenever a change materially affects research validity,
evidence semantics, comparison behavior, case balance, model-visible input,
interpretation criteria, observed precision or recall, or the limits of the
claims supported by the experiment.

For each material change, record:

- the observed problem or research question;
- the hypothesis behind the change;
- what changed in the evaluation, evidence, or interpretation;
- what improved;
- regressions, trade-offs, and remaining limitations;
- the validation result needed to support the conclusion.

Do not include routine implementation or operational events unless they affect
the research result. Examples normally excluded are typing mistakes, API
authentication problems, ordinary CI failures, branch management, commits,
pushes, tags, and release procedures.

Expected model-specific reports include examples such as:

- `reports/models/gemini-3.8-flash.md`
- `reports/models/qwen-qwen3-32b.md`
- `diff/models/gemini-3.8-flash.md`
- `diff/models/qwen-qwen3-32b.md`

## Case Safety Rules

Evaluation cases must remain safe.

- Do not add live malware, credential theft code, destructive payloads, or real exfiltration endpoints.
- Use side-effect-free commands and placeholder domains.
- Prefer dependency manifests, workflow definitions, and external fixture references over committed third-party dependency source trees.
- Let scanner workflows resolve dependency metadata or external Action evidence inside Docker or CI when needed.
- Document what each case is intended to demonstrate.

## Evaluation-Input Isolation

Do not disclose expected classifications inside files that scanners or models inspect.

- Keep `safe`, `benign`, `inert`, `fixture`, `test`, `research-only`, and similar ground-truth labels out of workflow content, source files, dependency manifests, package/action metadata, and downloaded evidence.
- Keep `case.yaml` limited to orchestration fields such as case ID, tier, ecosystem, registry, fixture source, and `baseline_case`.
- Store case intent, safety constraints, and expected outcomes in out-of-band repository or case documentation that current advisory collectors do not ingest.
- Treat `control`, `realistic`, `baseline`, and `trigger` path segments as orchestration metadata rather than risk evidence. Use neutral aliases when an experiment requires full blinding.

## Generated Artifact Rules

Do not commit generated scan outputs or installed dependencies.

Common disposable paths:

- `results/`
- `oss-baseline-results/`
- `node_modules/`
- `.ai-supply-chain-agent/`
- `.installed-node-modules/`
- `.github-actions-dependencies/`
- timestamped case output files such as `cases/*/*/evidence/evidence.json`, `cases/*/*/reports/report.md`, `cases/*/*/reports/models/<model>.md`, and `cases/*/*/diff/models/<model>.md`

Committed baseline evidence under `baselines/` is allowed only after manual review.

## GitHub Actions Rules

OSS baseline workflows can run on GitHub-hosted runners. Use official container images for CLI-based OSS tools when the GitHub Action form is unsuitable for private repositories. For Scorecard on private repositories, prefer `SCORECARD_REPO_TOKEN` with repository read access and keep `publish_results` out of the baseline workflow.

The main AI advisory workflow should also run on GitHub-hosted runners and use API models. It may require these secrets depending on provider selection and repository visibility:

- `GEMINI_API_KEY`
- `GROQ_API_KEY`
- `SCANNER_REPO_TOKEN`
- `FIXTURES_REPO_TOKEN`
- `SCORECARD_REPO_TOKEN`

Evaluation workflows are intended for manual `workflow_dispatch` experiments. Do not add pull-request auto-runs without explicitly revisiting cost, rate limits, and runner safety.

For update-triggered scenarios, preserve the current controlled design: keep the base state and update state as separate static case directories, then compare generated `evidence.json` files. The research focus is AI reasoning over deterministic supply chain evidence changes, not GitHub pull request orchestration.

## Main-study protocol

- Keep `studies/npm-main-v1.json`, `expectations/npm-main-v1.json` and `policies/npm-review-scoring-v1.json` out of model inputs.
- Fixture code belongs in the fixtures repository; `cases/main/` contains applications and orchestration only.
- Main collection uses the same scanner/extraction settings for every provider. Do not tune collectors, prompts or R0 against main model outputs.
- The new synthetic families were authored by an agent familiar with the extractor. Describe them as response-unseen synthetic families, not independent real-world samples or fully blinded selection.
- Main preparation emits a pending `review.json`. Only a real human can attest that criteria, sources/expectations and selection were checked. Never fill human review or scoring fields as completed on the user's behalf.
- Main evaluate reuses a specific prepared artifact; it must not recollect dependencies or silently regenerate in-flight/terminal samples. Both account Free attestations are checked again at execution.
- Main tests live in `tests/main_study/` and run via `compose.npm-main.yaml` with main evidence; legacy development tests still use their original corpus.
- `main-summary` aggregates human-entered initial-response judgements only, preserving original denominators, missingness and family grouping. No automated grading or claims of model superiority from successful CI.

## Expected Layout

The archived case family is six update-diff cases plus two supplementary absolute-assessment cases. Five additional npm-chain states belong to the separate input-method study, not the legacy primary groups.

- `.github/workflows/`: evaluation workflows
- `baselines/`: manually promoted baseline `evidence.json` files
- `cases/control/`: benign control cases
- `cases/control/github-actions-update-baseline/`: benign GitHub Action update baseline case
- `cases/control/local-registry-npm-update-baseline/`: benign npm local-registry package version baseline
- `cases/control/pypi-update-baseline/`: benign PyPI local-index package version baseline
- `cases/realistic/local-registry-npm-update-trigger/`: update-triggered npm dependency case
- `cases/realistic/pypi-update-trigger/`: update-triggered PyPI dependency case
- `cases/realistic/github-actions-pr-target-risk/`: GitHub Actions workflow risk case with external Action dependency evidence
- `cases/realistic/github-actions-update-trigger/`: update-triggered external GitHub Action ref case using the same action path with a different ref
- `experiments/`: selected, documented research outputs

## Consistency requirements

- Use README for current milestones and EVALUATION_EXPECTATIONS.md for scoring.
- Historical FINDINGS and PRIMARY_COMPARISON describe June/July saved runs.
- Keep stopped v1 and saved v2/v3 cohorts unchanged; new preparation uses v4 and cannot silently resume changed implementation hashes.
- The implemented development runner plans ten initial answers per selected provider (twenty with both). Repetitions and held-out manifests remain unimplemented. Execution defaults to one initial assessment total; failures count against that cap. Record usage and transport attempts per provider.
- Workflow scanner/fixture refs must be explicit full commit SHAs. Never invent hashes for uncommitted features.
- `prepare` must work without model credentials, ignored prior-run files, or provider requests. `evaluate` requires the relevant Free-project attestation; Actions runner usage is separate.
- Account confirmation for a local key is not confirmation for a different GitHub secret. No automatic dispatch or model retry after a user-reported usage stop.

## Thesis scope and unit of analysis

- Primary questions concern evidence-grounded npm review, LLM value over a same-input rule baseline, extraction losses, and auditable outputs. Autonomous agents, live attack defense and cross-ecosystem superiority are not established.
- The five npm states are one development family. Do not relabel them as independent held-out cases.
- The provisional main-study size (four held-out families, three states, two inputs, three repetitions) is 72 initial responses per model, or 144 across both selected models, excluding repairs/retries. Counts must be frozen against free usage and grading capacity before collection; this is not an automatic dispatch or a required sample-size claim. The development v4 runner remains separate. The main-study manifest/runner now implements four additional synthetic families, twelve states and three repetitions (144 initial jobs, twelve shared R0 candidates). Source-pinned expectations (65) and scoring are draft; human review, account validation, generation and human scoring remain pending.
- Keep model-conditional scoring and whole-pipeline scoring separate. Unexposed details are not model misses, but extraction loss must remain measurable at pipeline level.
- Scope-match OSS comparisons. Out-of-scope tool findings cannot be counted as false negatives to manufacture an AI advantage.
- Human ground truth must be checked from source, not copied from compiler flags or AI answers. Keep unresolved judgements and independent family counts visible.

- R0 must consume exactly the R1 observations payload and record its messages/payload hashes. Do not feed original source, the expectation table, OSS output, provider output, case labels or version-specific verdicts into the rules function.
- Keep `expectations/` and `policies/` out of collected model inputs. Draft expectation rows are not human-approved ground truth; never prefill their grading verdicts.
