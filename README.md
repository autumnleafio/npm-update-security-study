# ai-supply-chain-eval-targets

Evaluation repository for **evidence-grounded AI assistance for reviewing npm dependency-update pull requests**. The scanner lives in `ai-supply-chain-agent`; dependency implementations live in `ai-supply-chain-fixtures`.

The research plan, npm scope rationale and draft human criteria are in [EVALUATION_EXPECTATIONS.md](EVALUATION_EXPECTATIONS.md). Criteria remain pending human review. Successful preparation does not establish useful AI advice.

## Current implementation

The active path is `npm-pr-study-v3`: twelve proposed changes, six synthetic package families, two input conditions, two configured models and one repetition. Preparation creates 48 planned initial-answer jobs, twelve shared R0 outputs and sixty blank human-scoring sheets. It uses eighteen application snapshots and twenty-four external package directories. The original twelve snapshots and sixteen package directories remain unchanged.

| Condition | Input | Purpose |
| --- | --- | --- |
| R0 | Common PR context, neutral base/head observations and their delta | Fixed rules comparator |
| R1 | Exactly the same input as R0 | AI contribution for the same evidence |
| R2 | Same PR context with collected base/head source, metadata and source patch | Extraction-pipeline effects |

One case is a proposed change, not an isolated version. Versions and repetitions within one family are dependent. Seven coarse development review checkpoints are visible in observations. Detailed source context can be lost and is measured separately. These are inspected synthetic development cases, not a final held-out corpus or malicious positives. The added delivery/session families represent a genuine fixed-loopback HTTP call/entry and a fixed dummy authorization-to-console relationship. Their full relationships may be missing from observations; source-only exposure remains pipeline loss. External exfiltration, real credentials and representative OSS are outside this bounded corpus.

Configured paths are Gemini `gemini-3.8-flash` and Groq `openai/gpt-oss-120b`. Availability, actual account Free status and input fit are not established by configuration. Cerebras is retired. Initial answers are primary; the PR runner performs no automatic citation repair, deterministic replacement or AI grading.

## Docker preparation

Use fresh output directories; existing evidence and interrupted answers must not be overwritten. No host package installation is required.

```bash
export SCANNER_SOURCE_PATH=../ai-supply-chain-agent
export FIXTURES_SOURCE_PATH=../ai-supply-chain-fixtures
export NPM_PR_COLLECTION_DIR=./results/npm-pr-v3-collection
export NPM_PR_EVIDENCE_DIR=./results/npm-pr-v3-collection/corpus
export NPM_PR_RESULTS_DIR=./results/npm-pr-v3

docker compose -f compose.npm-pr.yaml build pr-collector pr-tests pr-preparer pr-summary
docker compose -f compose.npm-pr.yaml run --rm pr-collector
docker compose -f compose.npm-pr.yaml run --rm --no-deps --entrypoint python pr-tests -m unittest discover -s /fixtures/tests
docker compose -f compose.npm-pr.yaml run --rm --no-deps pr-tests
docker compose -f compose.npm-pr.yaml run --rm --no-deps pr-preparer
docker compose -f compose.npm-pr.yaml run --rm --no-deps pr-summary
docker compose -f compose.npm-pr.yaml down --volumes
```

Collection publishes only selected packages into an isolated Verdaccio registry with no upstream registry. Installation/publishing disable lifecycle scripts; JavaScript is syntax-checked only. The collector does not run application or package code. Post-collection tests, preparation and summary have networking disabled. Model credentials are absent from these services.

`studies/npm-snapshots-v2.json` describes resolution/source snapshots, not a second experiment. `studies/npm-pr-v3.json` selects the transitions. Common provider/receipt handling, evidence checks and human-scoring helpers live in `scripts/study_runtime.py`, `study_evidence.py`, `study_scoring.py` and `npm_registry.py`. The PR runner does not import archived runners.

## Manual GitHub Actions

`.github/workflows/npm-pr-study.yml` is the sole active evaluation workflow. Supply full reviewed scanner/fixture commit SHAs. Default `phase=prepare` freshly collects both states, tests and freezes inputs without model keys or requests. `ACTIONS_FREE_USAGE_CONFIRMED=true` is required; Actions usage is separate from model account billing.

`phase=evaluate` downloads a selected **v3** preparation, checks implementation/source hashes, requires a protocol-bound human review file inside the checkout and Free attestations for both actual provider accounts, and defaults to one initial attempt including failures. It does not recollect or regenerate completed/interrupted samples. Keep the recorded preparation snapshot when reproducing a frozen run; changed implementation hashes require a new cohort. The optional `api-pr` Compose profile is the only service receiving model keys.

Artifacts retain `collection/`, `experiment-config.json`, `source-snapshot/` (including hidden workflow files), and `npm-pr-study/` with paired audit evidence, inputs/hashes, R0, protocol, review status and human-scoring sheets. Human review/scoring fields must remain pending until a human completes them.

The earlier [v1 preparation run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/41442565761) passed 26 PR tests with zero model requests. It validates the archived v1 implementation; it must not be resumed with current code. Cleanup validation passed **29 paired PR/collection tests and four fixture tests** in Docker. Fresh collection resolved sixteen package directories across twelve states; preparation produced eight transitions, 32 planned model jobs, eight R0 candidates and forty pending scoring sheets. All sixteen model-message files, 32 job records, provider settings, sixty source pins and expectation-exposure records matched the archived v1 preparation byte for byte or structurally as appropriate. No model requests were made. Local evidence is retained at `results/npm-pr-cleanup-20261102-local/`. The [v2 Actions preparation](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/41458078876) also passed all 33 tests with fresh collection and zero model requests. Downloaded artifacts verified 105 frozen files, 33 implementation files, sixty source pins, the same sixteen v1 messages and forty blank pending scoring sheets. The saved copy is `results/npm-pr-cleanup-20261102-actions-41458078876/`.

## Preserved research and retired code

The historical experiments, findings, manually promoted baselines, evolution record and all ignored result directories remain intact. In particular, interrupted October model answers are retained, including the saved ninth initial response. Generated output is not automatically disposable research data.

Old absolute-study runners/workflows, five-state and multi-ecosystem cases, unused initial package samples and their instructions are preserved in the `archive-before-pr-cleanup-20261102` tag in all three repositories, then removed from the active tree. PyPI/Actions fixture implementations are archived; generic scanner collectors remain supported in the tool repository. No historical Action tag is removed.

See [experiments/README.md](experiments/README.md) for archive locations and reproduction boundaries. Repository-local npm caches and generated PyPI wheel/index output are removed; private configuration and saved reports are preserved.

## Coverage extension (2026-11-10)

Two added families each compare a normal formatting update with a review-oriented update. delivery-status 1.1.0 -> 1.2.0 adds postinstall -> install.js -> sendStatus -> node:http.request; the helper is unchanged and its only destination/body are fixed loopback/status values. session-report 1.1.0 -> 1.2.0 replaces authorization redaction with a fixed local dummy value in an existing console sink. Neither collection nor tests invoke target code or observe runtime behavior.

The v3 corpus retains source-derived entry/data-flow checkpoints even when neutral observations do not expose them. A hook/pattern flag cannot prove a complete relationship. R0, prompt/projection and configured models remain unchanged. A new scoring policy corrects one stale single-state sentence; v2 files/results stay untouched. Local Docker validation passed 33 PR/collection tests and eight fixture tests. All eighteen snapshots collected with complete configured source coverage; 101 source pins verified. Preparation produced 48 planned initial jobs, twelve R0 and sixty pending sheets with zero real model requests. The sixteen original message files, eight original exposure records and provider settings are unchanged. Nine review checkpoints are visible in source and seven in observations; the two new full relationships remain extraction losses. The [v3 Actions preparation](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42759809818) passed the same 41 tests with fresh collection and zero model requests. Downloaded artifacts verified 157 frozen files, 33 implementation files, 101 source pins, original input/exposure identity and sixty pending sheets. Results are retained at `results/npm-pr-coverage-20261110-local/` and `results/npm-pr-coverage-20261110-actions-42759809818/`. This extension does not complete human source adjudication or establish a final representative corpus.

## Next research step

Use the [human source review guide](EVALUATION_EXPECTATIONS.md#human-source-review-draft-decision-pending) to check the twelve source transitions, the four added changes and the scoring decisions against the saved v3 preparation. A read-only assistant audit verified the 101 source pins and 53 source checks. The researcher accepted all twelve presented judgement summaries and the four common scoring principles in three scoped replies. Full original-source/model-input and exposure review, the detailed rubric, final case/repetition selection and protocol approval remain pending; the prepared conditions are summarized in the guide. Then freeze the human-selected final corpus and repetitions. Model generation and human scoring follow when actual free accounts and usage permit. Current preparation is development evidence; no model performance or review-efficiency result is established.
