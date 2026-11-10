# ai-supply-chain-eval-targets

Evaluation repository for **evidence-grounded AI assistance for reviewing npm dependency-update pull requests**. The scanner lives in `ai-supply-chain-agent`; dependency implementations live in `ai-supply-chain-fixtures`. The [research plan](EVALUATION_EXPECTATIONS.md) owns scope, source expectations and human scoring.

## Active condition: readable PR evidence, Gemini only

`studies/npm-pr-v4.json` selects twelve synthetic PR transitions in six related families, two input forms and one repetition. Preparation plans **24 Gemini initial answers, twelve shared R0 outputs and thirty-six pending human-scoring sheets**. Model output is advisory. Cases and scoring criteria are frozen before collection; human research review and answer scoring follow collection, before final analysis.

| Condition | Evidence | Comparison |
| --- | --- | --- |
| R0 | Common PR context and neutral base/head observations/comparison | Fixed-rule comparator |
| R1 | The same evidence as R0 | Gemini value over the same-input rules |
| R2 | Same PR context with complete collected source/metadata before and after the change | Extraction-pipeline effects |

Every model request contains **one PR**. Readable evidence gives the application patch, resolved dependencies, original paths, complete collected source and collection/coverage information. It uses ordinary before/after sections and code/diff blocks. There is no artificial reference dictionary, source excerpt truncation or provider-specific trimming. The rejected reference-compaction prototype was never applied to this repository or any frozen cohort.

Repeated provenance is stated once; generated coverage JSON already represented by identical structured metadata is not printed twice; observation bodies appear once with a comparison summary; generated inventory/tree diffs stay in audit alongside their supplied state values. `*.payload.json` retains the original full semantic projection, `*.evidence.md` is the readable model evidence and `*.messages.json` freezes the exact transport messages. Both input forms retain all 34 source-derived expectations/exposure decisions from v3. Nine review targets are exposed in source and seven in observations; the two full added relationships remain extraction losses.

Gemini `gemini-3.8-flash` is the sole selected model. Groq `openai/gpt-oss-120b` remains an **unscheduled candidate**, screened against its published standard Free 8K TPM budget. Full inline evidence plus the reserved 4,096 output tokens and 512 wrapper allowance does not fit that budget. The single-model scope preserves complete readable evidence within the selected free allocation. Results cannot establish differences between models or generalize across LLMs.

## Size checks and cost

`input-limit-report.json` records every PR/input pair, hashes, content-token measurements, reserved output, wrapper allowance and provider-fit result. GPT-OSS counts use pinned tiktoken/o200k_harmony. Gemini uses a conservative UTF-8 text-byte bound with a chosen 65,536 request budget, below the documented model input limit; it is **not a native Gemini token measurement or an account-specific quota guarantee**. Exact rate/day quotas and live model access can still cause unavailability. Requests are paced at least 60 seconds apart.

Preparation rejects any selected-provider input that fails the frozen screen. Execution checks the frozen messages and their size again before any provider access. It never silently cuts evidence, buys a higher tier or falls back to another model. Generation requires the actual selected account's Free confirmation; an unselected Groq key/tier is unnecessary. Human research review is scheduled after collection and is not an execution prerequisite. Initial execution defaults to one attempt including failure.

Current collection: **0 successful model answers, 1 unavailable condition and 23 unstarted conditions** out of 24 planned Gemini jobs. The twelve R0 outputs are prepared. Research review and all 36 scoring sheets remain pending. The current twelve-case comparison remains the next research task; additional cases are optional follow-up validation.

## Docker preparation

Use fresh output directories. Research tokenizer packages are installed and cached **inside Docker**, not on the host or in the generic tool image.

```bash
export SCANNER_SOURCE_PATH=../ai-supply-chain-agent
export FIXTURES_SOURCE_PATH=../ai-supply-chain-fixtures
export NPM_PR_COLLECTION_DIR=./results/npm-pr-v4-collection
export NPM_PR_EVIDENCE_DIR=./results/npm-pr-v4-collection/corpus
export NPM_PR_RESULTS_DIR=./results/npm-pr-v4

docker compose -f compose.npm-pr.yaml build pr-collector pr-tests pr-preparer pr-summary
docker compose -f compose.npm-pr.yaml run --rm pr-collector
docker compose -f compose.npm-pr.yaml run --rm --no-deps --entrypoint python pr-tests -m unittest discover -s /fixtures/tests
docker compose -f compose.npm-pr.yaml run --rm --no-deps pr-tests
docker compose -f compose.npm-pr.yaml run --rm --no-deps pr-preparer
docker compose -f compose.npm-pr.yaml run --rm --no-deps pr-summary
docker compose -f compose.npm-pr.yaml down --volumes
```

Collection uses isolated Verdaccio without upstreams and disables lifecycle scripts. JavaScript is syntax-checked only. Tests, preparation and summary have networking disabled and receive no model keys. The optional api-pr runner is the only model-access path.

## Manual Actions and reproduction

`npm-pr-study.yml` is manual and defaults to preparation without model requests. Supply full scanner/fixture SHAs. Evaluation reuses a particular v4 preparation with matching implementation/source hashes. The frozen human-review policy specifies review after collection. It receives only the selected Gemini Secret and preserves initial answers, receipts, metadata and failures without automatic citation repair, deterministic replacement or AI grading. Artifacts include source snapshots (including hidden files), paired audit evidence, actual messages, input screens, R0 and pending human sheets.

The [v3 preparation](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42759809818) passed 41 tests with zero model requests; it validates the previous JSON/two-model preparation only. Historical v2/v3 manifests, expectations, saved outputs, findings, baselines, private configuration and interrupted answers remain intact. Old code is preserved in `archive-before-pr-cleanup-20261102` across the three repositories; see [experiments/README.md](experiments/README.md). Do not resume an old cohort with changed implementation hashes.

## Validation and current execution

The [current preparation](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42816867347) passed 43 PR tests and eight fixture tests after fresh collection of eighteen snapshots/twenty-four package directories. The saved protocol is `f707626028bb7fef5930f83803273a7ea9ece6735d19083018dcb84c984faa61`. Audit verified 182 frozen files, 36 implementation files and 101 source pins. All 72 input files and twelve exposure records match the previous readable preparation. The maximum selected Gemini conservative request bound remains 50,990 under the chosen 65,536 budget; native Gemini tokens and live quotas were not measured.

The [first collection run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42817567041) completed one initial attempt for `pr-expression-02`/`source`. After six transport attempts under the frozen retry policy, the saved failure was Gemini HTTP 503 UNAVAILABLE with a high-demand message. The result is unavailable, with no answer or usage metadata. Actions completed successfully because the acquisition failure was preserved; workflow success is not answer acquisition success.

Preparation and execution artifacts, including verification records, are retained under `results/npm-pr-v4-actions-42816867347/` and `results/npm-pr-v4-actions-42817567041/`. Historical experiments/results remain intact. Continue from the latest execution artifact so the unavailable result is retained.

## Agreed execution sequence

1. Complete the existing twelve-case controlled comparison: 24 planned Gemini conditions (source and observations) plus twelve shared R0 outputs. These are related synthetic development cases; describe their limits explicitly.
2. Resume the latest execution artifact in frozen order, with one new initial attempt per run until provider availability is established. Skip completed recorded/unavailable jobs and preserve failures. The next unstarted job is `job-0002`, `pr-expression-02`/`observations`.
3. Once requests work, collect the remaining planned conditions in bounded runs within confirmed Free usage. Do not launch a broad batch while provider unavailability persists, silently trim inputs or substitute a model.
4. Apply the frozen claim-level criteria consistently to R0 and initial model answers. Separate extraction loss, model oversight, unsupported claims, unresolved judgements and unavailable outputs.
5. Analyze R0 versus R1 for same-evidence AI value and R1 versus R2 for extraction-pipeline effects; then discuss prior work, limitations and conclusions. Do not alter criteria or inputs after inspecting answers.
6. Consider additional OSS cases, new models, extractor redesign or runtime observation only as separately scoped follow-up work. They are not prerequisites for completing this twelve-case comparison.

Cases/criteria/inputs are fixed before collection. Research review and answer scoring follow collection and precede final analysis; completed human review is not an execution prerequisite. No human scores have been entered.

The old `reviews/npm-pr-v4.json` belongs to a previous protocol and remains a historical record. The current synthetic cases are not representative OSS or malware positives. One repetition does not establish stability, and no practical time-saving or improved-merge-decision claim is established.
