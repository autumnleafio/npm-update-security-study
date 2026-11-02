# ai-supply-chain-eval-targets

This repository evaluates **AI assistance for reviewing dependency-update pull requests**. The primary scope is npm: can AI identify the relevant change, explain its supply-chain implications with verifiable evidence, and propose useful follow-up checks? The working thesis title is **“Evidence-Grounded AI Assistance for Reviewing npm Dependency-Update Pull Requests.”**

The research plan and human-scoring criteria are in [EVALUATION_EXPECTATIONS.md](EVALUATION_EXPECTATIONS.md). Methodological history is in [RESEARCH_EVOLUTION.md](RESEARCH_EVOLUTION.md). [FINDINGS.md](FINDINGS.md) and the [archived primary comparison](experiments/PRIMARY_COMPARISON.md) preserve historical results.

## Current status (2026-11-02)

**Paired PR development preparation, execution and human-scoring support are implemented.** A case consists of base, head and the supplied patch. The new `npm-pr-study.yml` / `run-npm-pr-study.py` path is separate from the preserved single-state runners. Offline validation passed 26 PR tests and 20 regression tests. Final-case coverage, human review/scoring and real model collection remain pending. The [Actions prepare run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/41442565761) passed 26 tests with zero model requests.

| Existing work | Current role |
| --- | --- |
| June/July npm/PyPI/Actions baseline/update runs | Historical exploratory evidence; not current-model accuracy or a validated PR-study protocol |
| Five record-core states and the interrupted October pass | Development checks; eight assessments completed, a ninth initial answer was saved, and the tenth was not started |
| Twelve-state npm-main-v1, 65 draft expectations and successful prepare CI | Provisional absolute-review infrastructure; not the PR main experiment. Its observations-side review recall still has zero denominators |
| Command, communication, data-handling and dynamic-evaluation specifications | Candidate mechanisms to turn into explicit PR transitions and matched normal-update controls |
| New paired PR inputs, change-aware R0 and scoring | Implemented for eight development transitions: 32 planned initial jobs, eight R0 outputs, forty blank sheets; human review and final-case coverage pending |

Preserve the ignored pilot records in `results/npm-chain-pilot-20261029T045526Z/` and `results/npm-chain-study-20261029T0527Z/`. Their single-state responses cannot be relabeled as PR reviews or resumed under changed inputs. The earlier usage-limit notification did not identify the affected service, and requests with uncertain submission status are not automatically resent.

npm is prioritized because malicious-package activity is concentrated there and real credential-theft campaigns are documented. The [scope rationale](EVALUATION_EXPECTATIONS.md#why-npm-is-the-primary-ecosystem) cites primary reporting and distinguishes package detections from victim counts.

## Main comparison

All conditions receive the same PR context: pinned base/head identities, the supplied application patch and changed-dependency inventory. External dependency evidence is gathered under the same collection settings for both states.

| Condition | Additional evidence | Purpose |
| --- | --- | --- |
| R0 | Neutral base/head observations and their deterministic comparison, evaluated by fixed rules | Comparator without AI |
| R1 | Exactly the same observations/comparison, reviewed by an LLM | AI value for the same supplied evidence |
| R2 | Corresponding base/head source and metadata, including a dependency-source patch where applicable, reviewed by the same LLM | Extraction effects on reviewing the same PR |

R0/R1 tests AI's added value; R1/R2 tests the extraction pipeline, including information loss. Models must explain changed behavior and cite the correct state, distinguish unchanged concerns from new ones, and calibrate ordinary updates. Score supported review checkpoints, unsupported/temporal assertions, missed changes and context retention. Unexposed details are not LLM misses but remain pipeline losses. Risk labels alone are not correctness.

The selected paths remain Gemini `gemini-3.8-flash` and Groq `openai/gpt-oss-120b`; Free-account validation and real API availability remain separate prerequisites. Cerebras remains excluded from new runs. OSS tools are an independent, scope-matched reference, never hidden input to the AI comparison.

## Case coverage and communication

Define review-oriented transitions and matched normal-update controls for commands, communication, sensitive data and dynamic evaluation. The earlier eight-state proposal and 96/144-response counts are superseded as the main-study design. Freeze the selected PR cases, family grouping and repetitions against grading capacity and free usage before collection.

For communication, inspect whether the PR adds or changes a genuine request path, its destination, payload and entry point. **Successful transmission and a loopback receiver are not required.** A URL literal or local fetch-shaped mock is not proof of a genuine client call. Fixture safety remains mandatory; this revision does not authorize real networking or exfiltration. Missing safe source coverage must be reported rather than disguised as a completed communication case.

This is a static review experiment. Target application/dependency code is not intentionally invoked, lifecycle scripts stay disabled and runtime behavior remains unknown. Advice does not automatically approve/reject a PR or fail CI. Measured advice quality alone does not establish human time savings, attack prevention or production effectiveness.

GitHub Actions with Docker remains the primary execution platform. Manual `workflow_dispatch` with pinned base/head snapshots is sufficient for the research task. Automatic PR triggers and posting review comments are separate integration work, not enabled by this plan change.

## Paired PR development commands

Use the immutable collection from the earlier pinned prepare run as input, never
its model answers. For the downloaded artifact already present locally:

```bash
export NPM_PR_EVIDENCE_DIR=./results/npm-main-prepare-20261029-actions-40875460645/collection/corpus
export NPM_PR_RESULTS_DIR=./results/npm-pr-study
docker compose -f compose.npm-pr.yaml build pr-preparer pr-tests pr-summary
docker compose -f compose.npm-pr.yaml run --rm --no-deps pr-tests
docker compose -f compose.npm-pr.yaml run --rm --no-deps pr-preparer
docker compose -f compose.npm-pr.yaml run --rm --no-deps pr-summary
```

Preparation and summary use network-disabled services and require no model keys.
Use an empty output directory. The default manifest has eight development PRs,
four inspected source families, two inputs, two models and one repetition.
It emits 32 planned initial jobs, eight shared R0 outputs, forty blank scoring
sheets and a pending protocol-bound `review.json`. Seven coarse review checkpoints
are visible in observations; fine-context losses remain explicit. There is no
final communication/secret-flow corpus or human ground truth yet.

`.github/workflows/npm-pr-study.yml` defaults to manual `phase=prepare`, with
explicit scanner/fixture SHAs and a source collection run ID/attempt. It verifies
the collection identities, tests/prepares offline, and saves a new artifact.
`phase=evaluate` requires the selected PR prepare run/attempt, a real human review
file bound to that protocol, both Free-account confirmations and a bounded
initial-attempt cap (default one total). It downloads rather than regenerates
the reviewed inputs. The equivalent opt-in local service is `pr-runner`.
The pinned [Actions prepare run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/41442565761) passed 26 PR tests. Downloaded
artifacts verified matching inputs, 32 planned jobs, forty blank sheets, pending
human review and zero real model requests. The local ignored copy is
`results/npm-pr-prepare-20261102-actions-41442565761/`. Free-tier input fit and
human approval remain pending; no model collection was started.

The PR runner preserves initial text, usage/model metadata, unavailable results
and interruption markers. It has no automatic citation repair or deterministic
fallback. Citation warnings are advisory; humans judge support and temporal
claims. `pr-summary` computes metrics only from completed human entries and
reports unscored/unavailable/unstarted cases and family grouping.

## Existing absolute-review preparation (development only)

The following commands and counts describe the existing single-state implementation. It is preserved for development and reproduction, not the revised PR main study. The separate PR development implementation is described above; final-case selection, human review and cloud validation remain pending. Do not run `npm-main-study.yml` and label its current outputs PR-review results.

[studies/npm-main-v1.json](studies/npm-main-v1.json) specifies the preserved absolute-review candidates in machine-readable form. Separate from the five development states, it compares three states for each of four structures: invocation paths, decoding and dynamic evaluation, local function bindings, and branch conditions. These synthetic packages are not representative samples of real OSS or attacks. Their author knew the extractor, so selection was not fully independent or blinded. They have not been tuned against model responses.

- [Sixty-five expectations](expectations/npm-main-v1.json), pinned to sixty source files, and a [scoring rubric](policies/npm-review-scoring-v1.json) are available as drafts pending human review.
- Preparation produces twelve states × two inputs × two models × three repetitions = 144 initial jobs, plus twelve shared R0 candidates. The default model API cap is one initial attempt total, including failures.
- The `main-collector` → `main-tests` → `main-preparer` sequence in `compose.npm-main.yaml` disables networking for post-collection tests and preparation, and makes no model API requests.
- `npm-main-study.yml` reuses the `prepare` artifact during `evaluate`. Model execution requires a human-reviewed `review.json` matching the protocol SHA and Free attestations for both selected accounts. These are operational declarations, not identity or billing-API verification.
- Preparation emits 156 blank scoring sheets. `main-summary` aggregates human-entered judgements only, retaining ungraded and unavailable records. R0 is not counted again for each model or repetition.

```bash
docker compose -f compose.npm-main.yaml build main-collector main-tests main-preparer
docker compose -f compose.npm-main.yaml run --rm main-collector
docker compose -f compose.npm-main.yaml run --rm --no-deps main-tests
docker compose -f compose.npm-main.yaml run --rm --no-deps main-preparer
docker compose -f compose.npm-main.yaml down --volumes
```

Use empty `results/npm-main-collection/` and `results/npm-main-study/` output directories; existing results are not overwritten. After a human checks the rubric, expectations and selection rationale, record the human reviewer, review time and checked items in the prepared artifact's `review.json`. For Actions `evaluate`, supply the protocol-specific review record as `review_file` within the checkout, and select the original artifact with `prepared_run_id` / `prepared_run_attempt`. Preserve unconfirmed account records from preparation and save execution-time Free confirmations separately.

The main-study [Actions preparation run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40875460645) passed with evaluation `883e4ff9717ef2234ff0527691ccec3c8c37921f`, scanner `1c9ef6fb50e20fe1a42038f9d768aafc512aa692` and fixtures `62e79be1615c227d4cc9b994466e4f8a8e6e3e2b`. Twenty main-study tests, eight fixture tests and [108 scanner tests](https://github.com/autumnleafio/ai-supply-chain-agent/actions/runs/40875452672) passed in CI. Downloaded artifacts were checked for input hashes, 144 jobs, twelve shared R0 candidates, 156 blank scoring sheets, pending human review and zero model requests. The ignored local copy is `results/npm-main-prepare-20261029-actions-40875460645/`.

## Cases and input conditions

The archived corpus contains three baseline/update pairs across npm, PyPI and GitHub Actions (six cases), plus two supplementary cases for an ordinary application and Action permission review. Each update maps to its baseline through `baseline_case` in `case.yaml`.

The additional npm cases use the indirect dependency `record-app -> record-adapter@1.0.0 -> record-core`. The application and adapter stay fixed; root npm overrides select the core version.

| State | Core version | Behavior |
| --- | --- | --- |
| 01 | 1.0.0 | Ordinary formatting |
| 02 | 1.1.0 | Ordinary improvement adding whitespace trimming |
| 03 | 1.2.0 | Installation configuration adds a fixed Node.js version query |
| 04 | 1.3.0 | Installation configuration adds processing with a fixed command, environment variables, Base64 and a URL string |
| 05 | 1.4.0 | Retains the function containing the same processing, but removes the installation configuration and top-level invocation |

All are non-destructive research code. The URL in state 04 is a string, not a communication operation. State 05's collected scope cannot establish general unreachability. See [cases/README.md](cases/README.md) and the evaluation criteria.

| Input condition | Purpose and implementation |
| --- | --- |
| `facts-and-metadata` | Archived primary experiments and the tool default; includes extractor interpretations, metadata and deterministic fallback |
| `raw` / `facts` | Existing exploratory comparison modes; `facts` is not limited to neutral observations |
| `source` | Additional study: collected source text and shared metadata |
| `observations` | Additional study: npm observations without judgemental summaries, classifications or counts, using the same metadata |

The last two conditions share `npm-review-v1` / `npm-observations-v1` and have no deterministic replacement. Collection expansion through `--collect-npm-source` is separate from input mode. Default npm collection primarily targets lifecycle source; expanded collection also gathers bounded entry and helper files. Neither provides unlimited repository access.

The five-state additional study performs **absolute review of each state**. Models receive no previous version, so claims that behavior was introduced or worsened are unsupported by this input alone. Baseline/update diff review is a separate task. Distinguish researchers comparing states from models assessing a supplied diff.

## GitHub Actions

| Workflow | Scope | Model requests |
| --- | --- | --- |
| `.github/workflows/oss-baseline-scan.yml` | Established OSS tools | None |
| `.github/workflows/ai-advisory-scan.yml` | Absolute review of archived case groups, plus diff review when a baseline exists | API selected at manual dispatch; Gemini by default |
| `.github/workflows/npm-pr-study.yml` | Paired PR development preparation and explicitly reviewed bounded evaluation | No model requests in `prepare`; `evaluate` requires human review and both Free accounts |
| `.github/workflows/npm-input-study.yml` | Five development states, one sample each | None in `prepare`; selected models only in explicit `evaluate` |
| `.github/workflows/npm-main-study.yml` | Preserved provisional twelve-state absolute review with three repetitions; not the new PR study | None in `prepare`; `evaluate` requires human review and both Free accounts |

All use manual `workflow_dispatch`. Keep additional studies outside the archived primary groups. The new workflows independently use the same Docker validation, preparation and execution scripts, saving evidence, input hashes, initial and repaired responses, and API-returned usage/model metadata as artifacts.

Additional studies use committed and pushed scanner, fixture and evaluation versions. Supply reviewed forty-character SHAs for `scanner_ref` and `fixtures_ref`. Legacy workflows also avoid implicit old SHAs or `main` defaults. For archived runs, use the SHAs in their saved configurations.

The v3 [preparation run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40845511019) on 2026-10-29 used evaluation `777c0239f22cbaf834aec144b4761b56c14996a4`, scanner `afeae66b3ec086d832b84ad9e7884bbf9b3ac785` and fixtures `48ba33e37211239b30d6d0bacd27301f36ed3584`. Downloaded artifacts verified protocol, ten input hashes, R0 output hashes, five-state scoring sheets and zero model requests. Twenty-three evaluation tests and [106 scanner tests](https://github.com/autumnleafio/ai-supply-chain-agent/actions/runs/40844660723) passed in CI. This validates preparation, not human scoring or model performance.

The v4 [two-model preparation run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40862027517) also passed with evaluation `1d188bc2cd67c248218e25333e322ef5d57508d7`, scanner `d1f23ce5b581b87c82621d87a4ae26391602b2db` and the same fixture SHA. Thirty-six tests passed in CI. Downloaded artifacts verified twenty jobs, shared input hashes across both models, R0, blank human judgement fields and zero model requests. Actual two-model API evaluation has not been performed.

The additional study accepts these inputs:

- `phase=prepare`: resolve dependencies, collect, test and freeze inputs without AI requests.
- `phase=evaluate`: also collect a new preliminary evaluation. Select `providers` from `both` (default), `gemini` or `groq`. Five states × two formats produce ten jobs per model, twenty for both. `max_assessments` accepts 1, 2, 10 or 20 and defaults to one total across all models. Twenty is available only with `both`.
- Citation repairs and transport retries are counted separately. Local `run` also defaults to one total initial attempt across all models, including failed assessments. Each model independently uses delay 60, backoff 20 and max retries 5.

A model's free allowance and an account's billing tier are separate. Confirmation for a local key does not confirm a different Actions secret. The additional workflow uses these persistent settings:

- `ACTIONS_FREE_USAGE_CONFIRMED=true`: an operational record confirming available free Actions usage at execution; jobs do not start if unset.
- `GEMINI_PROJECT_TIER=free`: confirmation that the project for the `GEMINI_API_KEY` secret is Free; required for `evaluate` including Gemini.
- `GROQ_ACCOUNT_TIER=free`: confirmation that the account for the `GROQ_API_KEY` secret is Free; required for `evaluate` including Groq.
- `GEMINI_API_KEY` / `GROQ_API_KEY`: passed only to `evaluate` steps. Private checkouts use `SCANNER_REPO_TOKEN` / `FIXTURES_REPO_TOKEN` when needed.

These settings are not live billing-API checks or guarantees about future charges. Additional expenditure remains unauthorized; stop if free usage is insufficient. The 2026-10-29 `prepare` run followed the user's free-usage confirmation. Model evaluation was not dispatched.

The selected research models are **Gemini `gemini-3.8-flash`** and **Groq `openai/gpt-oss-120b`**. Both use the same collected corpus, inputs and rubric. GPT-OSS is OpenAI's open-weight model served through Groq, distinct from Cerebras and GPT through OpenAI's own API. The dedicated v4 runner/Actions supports both models and has passed offline validation. Groq account Free status, input limits and real API evaluation remain unverified. The generic CLI still defaults Groq to Qwen, so explicitly configure GPT-OSS for research. See the [research plan](EVALUATION_EXPECTATIONS.md#models-execution-and-budget). Cerebras is excluded from new runs; historical results remain preserved.

## Local preparation and validation

Normal use requires no host Python/npm installs or virtual environments. Scanner and fixtures default to adjacent checkouts; override `SCANNER_SOURCE_PATH` / `FIXTURES_SOURCE_PATH` if needed.

Use a fresh Compose project/volume and publish only the six development packages to the local registry.

```bash
docker compose -f compose.npm-chain.yaml -p npm-chain-check build validator
docker compose -f compose.npm-chain.yaml -p npm-chain-check run --rm validator
docker compose -f compose.npm-chain.yaml -p npm-chain-check down --volumes
```

Outputs are separated into `results/npm-chain-validation/legacy/` and `package-source/`. `source_coverage_gate_passed` checks collection for this small corpus; it does not mean human scoring or the overall experiment is complete.

```bash
docker compose -f compose.npm-chain.yaml -p npm-chain-inputs build input-validator
docker compose -f compose.npm-chain.yaml -p npm-chain-inputs run --rm --no-deps input-validator
docker compose -f compose.npm-chain.yaml -p npm-chain-study build study-preparer study-tests
docker compose -f compose.npm-chain.yaml -p npm-chain-study run --rm --no-deps study-tests
docker compose -f compose.npm-chain.yaml -p npm-chain-study run --rm --no-deps study-preparer
```

These run with networking disabled and require neither API keys nor ignored historical pilot files. Use empty output directories. To use other frozen evidence, set `NPM_CHAIN_FROZEN_EVIDENCE_DIR`; set output directories with `NPM_CHAIN_INPUT_RESULTS_DIR` / `NPM_CHAIN_STUDY_RESULTS_DIR`. Inputs can be prepared without Free confirmation, but model execution requires confirmation for each selected account. Only when preparing an evaluation, set `GEMINI_PROJECT_TIER=free` and `GROQ_ACCOUNT_TIER=free` for the verified keys as applicable to the selected models, and freeze a new protocol. `NPM_STUDY_PROVIDERS=gemini` / `groq` permits single-model preparation.

The local pilot used v1 of `run-npm-input-study.py`; subsequent offline auditing used v2, preparation with R0 and expectations used v3, and new two-model preparation uses v4. Preserve old protocols and hashes. Do not resume an old run with changed code; reproduce it using its saved implementation snapshot. Samples with `in-progress.json` and uncertain submission status are not automatically resent. Automatic Actions resumption of earlier local runs is also unimplemented.

## Development expectations and rule baseline (R0)

[expectations/npm-chain-dev-v1.json](expectations/npm-chain-dev-v1.json) contains thirty-seven draft expectations across five states, derived by directly checking twenty-five package metadata and source files. Neither AI responses nor extractor facts supplied the ground truth. Facts, calibration context, review targets and observation scope are separated, with human review pending.

[policies/npm-observations-rules-v1.json](policies/npm-observations-rules-v1.json) and `scripts/npm_review_baseline.py` compute R0 solely from the same observations input. The rule function does not read original source, expectations, APIs, or case/version-specific verdicts. It combines dependency paths, declarations, source patterns and collection scope to produce fixed follow-up checks. URL, environment-variable or encoding references alone are not classified as malicious; it emits no severity or malware labels.

After freezing inputs, `study-preparer` automatically creates R0 and grading artifacts:

- `<study>/offline-assessment/<case>/R0.json` / `R0.md`: comparison output based on observations.
- `<case>/scoring-sheet.json` / `.md`: expectations, source references and exposure in each of source/observations, with blank judgement fields.
- `offline-assessment/validation.json`: matching input hashes, policy/expectation hashes and visibility checks; no accuracy calculation.

For example, state 03's fixed `--version` argument is present in source but recorded as unexposed in current observations. State 05 has a helper but no declared install hook, so installation-time execution is not inferred from its filename. These are development checks, not evidence of generalization to response-unseen cases or completed human scoring.

Protocol v4 freezes R0, expectations, preparation code, provider settings and shared input hashes. Prepare into a new output directory instead of mixing changed code into saved v1/v2/v3 runs. Expectations stay outside case inputs and are never added to model input.

## PR-study next steps and preservation

1. Define pinned base/head PR transitions and matched normal-update controls, with source-derived change expectations and safety/coverage checks.
2. Extend the implemented PR development manifest/preparer to the selected final cases. Preserve joint aliases, paired source, neutral deltas and state-specific citations.
3. Human-review the new change-aware rules and source/exposure/scoring drafts. Keep the offline tests valid as coverage changes; final communication and sensitive-data cases are still missing.
4. Freeze the new cohort, counts, provider settings and scoring criteria after real human source/criteria review. Do not reuse approval or inputs from a frozen single-state protocol.
5. Collect and human-score only within confirmed free usage and execution prerequisites. Report missingness and family-level limits. Production applicability and human time savings require separate validation.

Keep routine outputs in `results/`; do not automatically update or commit baselines. Copy only reviewed, selected experiments into `experiments/`. Preserve historical outputs, machine-readable manifests, old expectation ledgers and source hashes. Final reporting includes pinned repository SHAs, base/head identities, patch/input/evidence hashes, settings, failures, missingness and human-scoring status. Commit SHAs freeze source, not Docker base tags or apt downloads completely. Actions records observed Python, Node and npm versions in `runtime.json`.

Keep ground truth and safety explanations outside collected artifacts and model inputs. Anonymize case/package labels using one shared map for the PR's base and head while preserving original audit evidence. Existing single-state preparation is development evidence, not proof of PR-review usefulness, real-attack detection or superiority over established OSS tools.
