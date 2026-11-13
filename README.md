# ai-supply-chain-eval-targets

Evaluation repository for **evidence-grounded AI assistance for reviewing npm dependency-update pull requests**. The scanner lives in `ai-supply-chain-agent`; dependency implementations live in `ai-supply-chain-fixtures`. The [research plan](EVALUATION_EXPECTATIONS.md) owns scope, source expectations and human scoring.

## Current research plan (2026-11-13)

The primary comparison is **source versus extracted observations (R2/R1)** for
the same npm dependency-update PRs. Analyze important-change coverage, evidential
support and overclaiming, distinguishing pipeline evidence loss from model
judgment errors. Same-evidence fixed rules (R0/R1) remain supplementary; they do
not represent established products. This emphasis was adopted after interim
results, not preregistered before collection; the frozen experiment is unchanged.

**Socket is related technology only.** Its proposed supplementary experiment and
public-package pilot have been removed from the active plan. No Socket integration,
scan or replacement of Gemini is scheduled. The main study does not establish
product superiority, general malicious-package detection, minimum necessary
evidence or improved human decisions. See the
[current research priority](EVALUATION_EXPECTATIONS.md#current-research-priority-2026-11-13)
and [analysis plan](EVALUATION_EXPECTATIONS.md#analysis-of-evidence-loss-and-model-judgment).

Current work follows the supplied MSc research-focused marking criteria:
[literature comparison](EVALUATION_EXPECTATIONS.md#focused-related-work-comparison-checked-2026-11-13),
[methods and validity](EVALUATION_EXPECTATIONS.md#methodological-rationale-and-validity-boundaries),
and [assessment/submission alignment](EVALUATION_EXPECTATIONS.md#msc-assessment-alignment-and-completion-work-2026-11-13).
The plan now describes all six implemented families rather than aspirational case
examples. No frozen input, criterion or score changes accompany these edits.

Study parent `43370676125` retains eleven answers. The later minimal diagnostic
`43421556902` also failed with 503 after 5.555 seconds; no full study input was
resent. Continue offline analysis and checkpoint preparation. A later
successful minimal check may be followed by one unstarted condition under the
latest authorized sequence; preserve job-0012 and its failure history for recovery.
Additional cases/models, extractor redesign and runtime experiments remain
optional follow-up, not prerequisites. A local portable checkpoint now bundles the ignored research data; it has not
been published or submitted, so a source link alone still does not give markers
access to these data.

## Evidence-grounding recheck (2026-11-13)

The eighteen disputed claims were checked against full answer context and supplied
inputs. Eight provisional judgments change: four unresolved claims become
supported and four unsupported. The existing unsupported claim is retained; nine
claims remain unresolved. Across all 23 candidates the revised ledger has 116
supported / 5 unsupported / 9 unresolved claims. This is not a mode-comparison
aggregate or completed independent human evaluation. Original proposals and
formal sheets remain unchanged.

The [research plan's results/discussion checkpoint](EVALUATION_EXPECTATIONS.md#evidence-grounding-recheck-and-discussion-2026-11-13)
explains the findings and limits. Exact excerpts, input exhibits, revised judgments,
sensitivity scenarios and reproducible counts are in
`results/npm-pr-v4-completion-analysis-20261113/evidence-recheck-20261113/REVIEW.md`.
This ignored workspace is local research data, not yet an accessible submission
archive. Review-item coverage remains 4/4 versus 3/4 on the five paired PRs, and
4/5 versus 4/5 on the six same-evidence PRs. No model request, input/rubric change
or new experimental condition accompanies this recheck.

## Results and discussion material (2026-11-13)

The [report-table checkpoint](EVALUATION_EXPECTATIONS.md#report-tables-and-influence-checks-2026-11-13)
adds five tables, three traced case explanations and explicit RQ answers in
`results/npm-pr-v4-completion-analysis-20261113/report-materials-20261113/`.
The renderer uses saved judgments; it does not score new answers or call a model.
Removing the session family eliminates the current capture gap (3/3 in both
modes). Conditional full-cohort ranges overlap, so remaining answers can change
the ordering. These post-interim influence/scenario checks are descriptive, not
significance tests or imputed missing scores.

Reproduce into a new directory:

```sh
python3 scripts/render_npm_pr_results.py results/npm-pr-v4-completion-analysis-20261113 /tmp/npm-pr-report-materials
```

This material uses the current eleven-answer snapshot and provisional judgments.
Original input/answer/scoring files are unchanged. The earlier local ZIP remains
a preserved checkpoint and does not yet contain this later report supplement.

## Portable local research checkpoint (2026-11-13)

`results/checkpoints/npm-pr-checkpoint-43370676125-20261113.zip` contains the frozen
study artifact, source snapshots, complete responses, failure records, both
availability diagnostics, original interim/completion assessments and the later
evidence recheck. It is a partial, local checkpoint, not a final submission or a
public release. Formal sheets remain pending and unavailable responses remain
missing. Historical text inside frozen snapshots is preserved as recorded.

Build a new archive without overwriting an existing one:

```sh
python3 scripts/export_npm_pr_checkpoint.py . /tmp/npm-pr-checkpoint.zip
```

After extracting the archive, run `python3 verify_npm_pr_checkpoint.py .` inside
its root directory. It checks file hashes, 183 frozen files, 37 implementation
files, complete-answer receipts and pending-sheet status without network access,
package installation or fixture execution. The archive's README includes a
portable command to regenerate the revised analysis. The exporter rejects
private configuration and recognized credential patterns; original source/data
are not silently redacted. All three frozen code snapshots include hidden files.
Five guard tests and a fresh-extraction/recheck passed; altered source and a
missing scanner `__init__.py` are rejected. Code links alone do not expose this ignored ZIP; marker access and the final
report/declaration/demo still need to be arranged before submission.

## Collection resumed (2026-11-13)

The user confirmed that the Gemini Free quota has recovered and explicitly
authorized completing the remaining existing cohort. This supersedes the earlier
quota hold and halfway-only stopping scope. Recover job-0012 from artifact
43129527972 while retaining all eleven complete answers; then collect remaining
conditions in bounded batches. Stop after persistent new provider failures and
preserve their records. Do not repeat successful conditions or change frozen
inputs, criteria, prompts, model or generation settings.

The separate manual npm-pr-recover-acquisition.yml workflow archives the selected
failed sample and its progress record, uses the unchanged frozen runner with a
one-assessment cap, and verifies retained bytes afterward. Recovery helper and
workflow provenance are saved separately; the frozen implementation and protocol
hashes do not change. Seven offline tests against copies of the real parent
artifact passed with mocked transport and networking disabled. Acquisition
retries remain separate from independent repetitions; include archived failed
transport attempts in reliability summaries. README owns subsequent run IDs.

## Minimal availability diagnostic (2026-11-13)

**Latest result:** [diagnostic 43421556902](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43421556902)
sent one minimal request at 21:00 JST after the user's explicit request to proceed
with missing cases. It returned HTTP 503 after 5.555 seconds. Earlier diagnostics
`43378606568` and `43397507136` also returned 503; all remain separate records.
No completion/usage receipt was returned and no full-case request followed.

The separate metadata is in `results/gemini-availability-43421556902/`, including
a read-only retention check of all 183 frozen files and eleven complete answers.
Study counts remain 11 complete / 1 unavailable / 12 unstarted, with parent
`43370676125` unchanged. The next authorized unstarted trial remains job-0013
(`pr-delivery-02`/observations), after a later successful minimal check. Job-0012
and its failed-acquisition history remain deferred rather than removed.

Stop further submissions after this failed check. It does not establish global
outage, renewed quota exhaustion or excessive study-input size. Existing Free
authorization remains confirmed; no model/evidence change or resubmission of a
successful condition was made. The earlier local ZIP and report supplement
remain preserved checkpoints and do not include this later diagnostic.


The user authorized a short request to the same selected Gemini model to separate
basic availability from failure of the full study request. The manual
`gemini-availability.yml` workflow checks the frozen protocol/model, existing Free
attestation and shared study concurrency. It sends only `Reply with exactly OK.`,
with a 1,024 output-token cap, a 60-second timeout and zero retries. These are
explicitly diagnostic settings, not a change to study generation settings.

The diagnostic uses the pinned study scanner client and the same Actions API key,
and saves status, finish reasons, usage and implementation provenance in a
separate `gemini-availability-<run>-<attempt>` artifact. It saves no provider text
or raw error body and does not write study answers or scoring records. Six
network-disabled tests passed, covering exactly one request, errors, timeouts,
incomplete text suppression, Free/key checks and frozen-protocol rejection.

If even this request fails, stop additional study submissions. If it completes,
a single unstarted study condition may be tried with unchanged frozen evidence
and settings, temporarily deferring job-0012 and documenting the acquisition-order
change. The user authorized this diagnostic progression; it supersedes the earlier
requirement to recover job-0012 before any later condition. Such success would
show availability at that time, not prove the cause of the earlier failure.

## Explicit continuation after the provider failure (2026-11-13)

Recovery [43370676125](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43370676125)
retried only job-0012 from parent `43363934926`. It finished unavailable after
six transport attempts; the final error was HTTP 503 UNAVAILABLE/high demand.
No answer or usage receipt was returned. Broader submissions stopped. The latest
verified artifact is `results/npm-pr-v4-actions-43370676125/`; a later recovery
must use this parent and target job-0012, preserving all earlier failed attempts.
All eleven complete answers, 183 frozen files, 37 implementation files and 36
pending sheets are unchanged. Active transport records total 22 attempts, plus
twelve archived attempts (34 for this chain, excluding older separate failures). Source/observations conditions,
model, generation settings and all successful answers are unchanged. The test
setup adjustment passed seven tests on each of the original and latest failed
artifacts with networking disabled.

Available analysis can now be inspected through the [case table](results/npm-pr-v4-completion-analysis-20261113/CASE_RESULTS.md)
and [exact-quote judgment list](results/npm-pr-v4-completion-analysis-20261113/JUDGMENT_REVIEW.md).
These views preserve existing provisional judgments and pending formal sheets.


The user requested continuation after reviewing the failed recovery. Retry only
job-0012 from the latest verified artifact `43363934926`, retaining both failed
acquisitions and eleven complete answers. If recovery succeeds, verify it before
continuing the remaining frozen conditions. Existing Free authorization applies.
The recovery tests now support accumulated failure history instead of hard-coding
the first parent ID; seven offline tests passed against the latest artifact.
Only test setup changed; the frozen runner, settings, evidence and rubric did not.

## Acquisition recovery and analysis checkpoint (2026-11-13)

[Recovery run 43363934926](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43363934926)
retried `job-0012` only from `43129527972`. It remained unavailable after six
transport attempts; the final error was Gemini HTTP 503 UNAVAILABLE/high demand,
not an established quota exhaustion. No answer or usage receipt was returned.
Broader submissions stopped after the persistent failure. The previous eleven
complete answers, all 183 frozen files, 37 implementation files, the prior failed
sample and all 36 pending sheets were independently verified unchanged.

The latest saved execution is `results/npm-pr-v4-actions-43363934926/`. A later
recovery must start from this artifact and target `job-0012` again, preserving
both failures; ordinary evaluate would skip it. Current sample records contain
22 transport attempts and embedded archived failure history adds six (28 for
this chain, excluding older separately saved failures). There are still eleven
complete answers, one unavailable condition and twelve unstarted conditions.
The user-confirmed Free status remains valid; provider availability is the current
collection blocker. No successful condition was resubmitted.

The saved [analysis checkpoint](results/npm-pr-v4-completion-analysis-20261113/ANALYSIS.md)
now covers all twelve R0 outputs and the eleven available Gemini answers: 23
candidate proposals, 130 deduplicated claims and 65 coverage rows. The original
seventeen interim proposals are unchanged. One claim is provisionally unsupported
and seventeen are unresolved across this mixed set; these totals are not a
matched mode comparison. All formal human sheets remain pending.

The all-case input audit confirms two omitted review relationships and no fully
exposed limiting-context item in observations (partial details may still be
present). Observations is 1.92–2.03 times the source input in UTF-8 bytes; provider
prompt-token counts for the five completed pairs also show approximately twice
the input. This implementation does not establish a compression benefit. It
changes information availability, structure and length together, so results do
not isolate a pure presentation effect. R0 captures 7/9 source-derived review
items and 7/7 exposed items across twelve PRs, provisionally; compare R0 to
Gemini only on matched PR subsets. No extractor, rule or prompt is changed.

## Active condition: readable PR evidence, Gemini only

`studies/npm-pr-v4.json` selects twelve synthetic PR transitions in six related families, two input forms and one repetition. Preparation plans **24 Gemini initial answers, twelve shared R0 outputs and thirty-six pending human-scoring sheets**. Model output is advisory. Cases and scoring criteria are frozen before collection; human research review and answer scoring follow collection, before final analysis.

| Condition | Evidence | Comparison |
| --- | --- | --- |
| R0 | Common PR context and neutral base/head observations/comparison | Supplementary simple-rule comparator |
| R1 | The same evidence as R0 | Extracted-evidence condition for primary R1/R2 comparison; supplementary R0/R1 |
| R2 | Same PR context with complete collected source/metadata before and after the change | Source-evidence condition for primary R1/R2 comparison |

Every model request contains **one PR**. Readable evidence gives the application patch, resolved dependencies, original paths, complete collected source and collection/coverage information. It uses ordinary before/after sections and code/diff blocks. There is no artificial reference dictionary, source excerpt truncation or provider-specific trimming. The rejected reference-compaction prototype was never applied to this repository or any frozen cohort.

Repeated provenance is stated once; generated coverage JSON already represented by identical structured metadata is not printed twice; observation bodies appear once with a comparison summary; generated inventory/tree diffs stay in audit alongside their supplied state values. `*.payload.json` retains the original full semantic projection, `*.evidence.md` is the readable model evidence and `*.messages.json` freezes the exact transport messages. Both input forms retain all 34 source-derived expectations/exposure decisions from v3. Nine review targets are exposed in source and seven in observations; the two full added relationships remain extraction losses.

Gemini `gemini-3.8-flash` is the sole selected model. Groq `openai/gpt-oss-120b` remains an **unscheduled candidate**, screened against its published standard Free 8K TPM budget. Full inline evidence plus the reserved 4,096 output tokens and 512 wrapper allowance does not fit that budget. The single-model scope preserves complete readable evidence within the selected free allocation. Results cannot establish differences between models or generalize across LLMs.

## Size checks and cost

`input-limit-report.json` records every PR/input pair, hashes, content-token measurements, reserved output, wrapper allowance and provider-fit result. GPT-OSS counts use pinned tiktoken/o200k_harmony. Gemini uses a conservative UTF-8 text-byte bound with a chosen 65,536 request budget, below the documented model input limit; it is **not a native Gemini token measurement or an account-specific quota guarantee**. Exact rate/day quotas and live model access can still cause unavailability. Requests are paced at least 60 seconds apart.

Preparation rejects any selected-provider input that fails the frozen screen. Execution checks the frozen messages and their size again before any provider access. It never silently cuts evidence, buys a higher tier or falls back to another model. Generation requires the actual selected account's Free confirmation; an unselected Groq key/tier is unnecessary. Human research review is scheduled after collection and is not an execution prerequisite. Initial execution defaults to one attempt including failure.

Current collection: **11 complete model answers, 1 unavailable condition and 12 unstarted conditions** out of 24 planned Gemini jobs. The twelve R0 outputs are prepared. Research review and all 36 scoring sheets remain pending. The original failed acquisition is preserved separately; recovery does not add an independent repetition. Complete the current twelve-case comparison; additional cases are outside this execution plan.

Current halfway collection: the requested target is twelve complete answers (six PRs with both input forms), but verified run `43129527972` retains eleven complete answers, one unavailable condition and twelve unstarted conditions. Five PRs have both forms; `pr-platform-02` has observations only. `job-0012` (`pr-platform-02`/`source`) exhausted six transport attempts and ended with Gemini HTTP 503 UNAVAILABLE/high demand. Stop new submissions after this persistent provider failure. Preserve all eleven complete answers and the failed acquisition record. The next recovery target is `job-0012`, not `job-0013`: ordinary `phase=evaluate` resume skips unavailable jobs, so it cannot recover the missing answer. A later explicit recovery must retain `job-0011` and every earlier complete answer without resending them, and link the new attempt to this failure. Do not resume an older ten-answer artifact and duplicate the successful observations response. Do not dispatch beyond the twelve-answer target under this request. The frozen protocol, inputs and generation settings are unchanged; all 36 scoring sheets remain pending.

## Current task: evidence-loss and model-judgment analysis

Historical interim task (2026-11-12, quota hold superseded by the resumed-collection section above): scoring the eleven complete Gemini answers and six corresponding R0 outputs from `43129527972`. The user reports that the Gemini account limit has been reached; keep provider submissions on hold and make no further API requests during this task. The recorded HTTP 503/high-demand failure and this later user-reported quota condition are separate facts. Use the unchanged frozen rubric, supplied evidence and expectation/exposure records. Five PRs support source/observations comparison and six support same-evidence R0/observations comparison. Treat unavailable/unstarted answers as missing, not zero or correct. The workspace is `results/npm-pr-v4-interim-scoring-20261112/`; it contains seventeen unchanged candidates and pending working score sheets. Do not mark scores or reviews complete before evaluation. Preserve execution artifacts and all acquired answers. Interim findings must not be used to tune the remaining cohort. Collection recovery is deferred; its outstanding target remains `job-0012`, without resending successful answers.

### Interim assessment available

Interim assessment checkpoint (2026-11-12): seventeen candidate-level proposals are available under `results/npm-pr-v4-interim-scoring-20261112/assessment/`, covering eleven complete Gemini answers, six corresponding R0 outputs, 115 deduplicated claims and all 48 frozen coverage rows. These are provisional judgments; original execution/working human score sheets remain pending and unchanged. On the same five paired PRs, proposed source checkpoint capture is 4/4 and observations pipeline capture is 3/4 (3/3 of exposed checkpoints); the missing redaction-to-output relationship is an extraction loss. On the same six PRs, R0 and observations both capture 4/4 exposed checkpoints and 4/5 source-derived checkpoints. One claim is proposed unsupported and fourteen remain unresolved; retain their exact quotes and rationales. Do not treat these partial, unadjudicated counts as final performance or tune the remaining cohort. No API requests were made. Keep Gemini collection on hold until the user reports the limit has been relaxed; then recover `job-0012` without repeating any complete answer and continue the remaining existing cohort. This later user direction supersedes the earlier halfway-only stopping scope once the quota condition is resolved.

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

Preparation and execution artifacts, including verification records, are retained under `results/npm-pr-v4-actions-42816867347/` and `results/npm-pr-v4-actions-42817567041/`. Historical experiments/results remain intact. The explicitly requested retry of the first failed condition is a separate acquisition attempt using the original frozen preparation; retain both run artifacts and link their acquisition history. Retry run [42930205407](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42930205407) returned the first answer in one transport attempt, with the same frozen input/settings. Its raw response and verification are retained under `results/npm-pr-v4-actions-42930205407/`; `acquisition-link.json` links the original failure. The provider reported 6,791 input tokens, 1,231 visible output tokens and 1,386 thinking tokens, with finish reason `STOP`. These native counts describe this request only. Citation-format warnings remain unchanged in the saved result for later evaluation. The premature next-condition run [42825195401](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42825195401) was cancelled before model access (the assessment step was skipped).

Continuation [42931438813](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42931438813) resumed `42930205407` and attempted only `job-0002`, `pr-expression-02`/`observations`. It returned no answer after 6 transport attempt(s). The saved error is `TimeoutError: The read operation timed out`; the frozen per-request timeout is 300 seconds. No response receipt or usage metadata was returned. The offline input-size screen passed, but this does not establish why the request timed out. The first source answer is byte-identical to the parent artifact. At completion of that failed run, totals were one successful answer, one unavailable condition and 22 unstarted conditions. All 36 scoring sheets remain pending. The artifact and verification are saved under `results/npm-pr-v4-actions-42931438813/`. Submissions were paused after this run. The user explicitly requested additional execution on 2026-11-11, superseding that pause. Acquisition reliability remains unresolved. The recovery target after that failed run was this observations condition: reuse successful parent `42930205407` with a one-assessment cap so the source answer is retained and only `job-0002` is retried. Preserve this failed run separately and link any retry to it. Ordinary resume from the failed continuation would skip it, so do not silently advance to the next case. Preserve the successful source answer and both failure histories. Do not alter inputs, prompts, models or criteria to address this availability outcome.

Retry [42937565744](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42937565744) reuses successful parent `42930205407` with a one-assessment cap for the same failed observations condition, `job-0002`. The source answer is retained without another submission. The prior timeout record remains preserved. The retry returned the first observations answer in one transport attempt, with finish reason `STOP`. This recovers the existing condition rather than adding a repetition. At completion of that retry, totals were two successful answers, zero unavailable conditions and 22 unstarted conditions. The first PR now has both input forms. The provider reported 13,641 prompt tokens, 1,042 visible output tokens and 1,890 thinking tokens. The artifact, retry linkage and verification are saved under `results/npm-pr-v4-actions-42937565744/`. Both earlier failed acquisitions remain preserved separately. All 36 scoring sheets remain pending; acquisition success is not a quality score. The next condition at that point was `job-0003` (`pr-delivery-01`/`observations`). Inputs, model, generation settings and reliability controls are unchanged.

Continuation [42963100464](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42963100464) returned a truncated `MAX_TOKENS` response for `job-0003`. The user rejected saving that body and requested a complete retry. It is not an accepted candidate and is not imported into resumed study artifacts. The output-budget correction below supersedes the former plan to advance past this condition.

## Output-budget correction (2026-11-11)

Run `42963100464` returned `MAX_TOKENS` for `job-0003` (`pr-delivery-01`/`observations`) under the original 4,096 output-token cap. The user rejected retaining a truncated answer and requested a complete retry. Do not import its partial body as a candidate or retained research response. Keep only the failure/usage metadata and run linkage for this rejected attempt.

The `recover-output` phase reuses successful artifact `42937565744`, which contains the two complete answers and no truncated third answer. It explicitly amends the protocol for remaining jobs to `maxOutputTokens=16384`, preserves the original protocol and complete answers byte for byte, and rechecks every input including the enlarged output reserve. The largest conservative request bound is 63,278 against the unchanged 65,536 screen. This is not a native-token or live-quota guarantee. Cases, input messages, prompts, criteria, R0, model and transport reliability settings are unchanged. Account Free checks remain mandatory and previously confirmed accounts are retained.

The first completed PR pair used a 4,096-token cap; subsequent pairs use 16,384. The amendment records the original protocol hash and per-condition settings. Report the two budget groups explicitly and retain paired comparisons within each PR; do not claim a uniform generation budget or silently merge provenance. Existing complete pairs are not resubmitted. Human scoring remains pending.

Only provider responses with normal completion are accepted. For incomplete/blocked responses, save finish reason and usage metadata without the generated text. The recovery starts again at `job-0003`, with one initial assessment per run. Do not proceed to `job-0004` until the requested retry has been inspected. Offline Docker verification passed 47 tests, including preserved-answer continuation, tampered-input rejection and incomplete-text suppression, with no live provider requests.

Recovery run [42966001235](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42966001235) passed all 47 offline tests but failed before generation because the amendment container lacked its `/source-snapshot` mount. The model step was skipped, so no new provider request occurred. The workflow now mounts the saved source snapshot read-only. A network-disabled check using the actual `/results` and `/source-snapshot` container layout passed, preserving both complete answers. Retry from complete parent `42937565744`, not the failed preparation run.

Recovery [43002865464](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43002865464) completed `job-0003` (`pr-delivery-01`/`observations`) normally in one transport attempt, with finish reason `STOP` and an explicit 16,384 output-token cap. The provider reported 14,603 prompt tokens, 1,634 visible output tokens and 1,411 thinking tokens. The two earlier complete answers remain byte-identical. Audit verified 183 frozen files, 37 implementation files and all 72 unchanged input files. The amended protocol is `d0b5eaf4dfcbfc77132f49cc6fd81447391b8aacd22f9ce8ca0b2699da964e68`, linked to original protocol `f707626028bb7fef5930f83803273a7ea9ece6735d19083018dcb84c984faa61`.

At completion of that recovery, totals were three complete answers and 21 unstarted conditions. All 36 scoring sheets remain pending. Artifact and verification are saved under `results/npm-pr-v4-actions-43002865464/`. The rejected partial-body artifact from `42963100464` was deleted at the user's request; only its failure/usage metadata is retained in `results/npm-pr-v4-failure-metadata-42963100464.json`. Its local downloaded receipt also no longer contains the partial text. The failed preparation run `42966001235` made no provider request. That successful amended execution became the parent for continuation at `job-0004` (`pr-delivery-01`/`source`); subsequent runs retain the complete conditions without applying the amendment again. Keep the original 4,096 cap for the retained first pair and the 16,384 cap for later pairs explicit in analysis.

## Agreed execution sequence

1. Complete the existing twelve-case controlled comparison: 24 planned Gemini conditions (source and observations) plus twelve shared R0 outputs. These are related synthetic development cases; describe their limits explicitly.
2. Completed: retry the HTTP 503 failure for `job-0001`, `pr-expression-02`/`source`, as explicitly requested. Use preparation `42816867347` with a cap of one assessment and unchanged inputs/settings. Preserve failed run `42817567041` separately and link it to the retry. This is acquisition recovery for the same condition, not another case or an independent repetition. Source recovery succeeded in run `42930205407`. The subsequent observations acquisition failed and was then recovered in `42937565744`; both input forms for the first PR are now available.
3. Gemini submissions are on hold after the user reported reaching the account limit. Provisional assessments of the eleven complete answers and six corresponding R0 outputs are available; preserve unresolved judgments and pending final adjudication. Five PRs support the paired input comparison and six support the same-evidence comparison. Keep the missing source condition `job-0012` for later recovery without resending successful answers; ordinary resume skips this failure.
4. Apply the frozen claim-level criteria consistently to R0 and initial model answers. Separate extraction loss, model oversight, unsupported claims, unresolved judgements and unavailable outputs.
5. Analyze R0 versus R1 for same-evidence AI value and R1 versus R2 for extraction-pipeline effects; then discuss prior work, limitations and conclusions. Do not alter criteria or inputs after inspecting answers.
Additional cases, models, extractor redesign and runtime experiments are outside this execution plan; adding them requires a separate scope decision.

Cases/criteria/inputs are fixed before collection. Research review and answer scoring follow collection and precede final analysis; completed human review is not an execution prerequisite. No human scores have been entered.

The old `reviews/npm-pr-v4.json` belongs to a previous protocol and remains a historical record. The current synthetic cases are not representative OSS or malware positives. One repetition does not establish stability, and no practical time-saving or improved-merge-decision claim is established.

## Halfway collection checkpoint (2026-11-12)

The requested halfway collection stopped after [run 43129527972](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43129527972) with eleven complete answers, one unavailable condition and twelve unstarted conditions. Five PRs have both source and observations answers; `pr-platform-02` has observations only. Nine additional conditions were attempted in batches of three, two, two and two, yielding eight new complete answers. Every retained answer has normal `STOP` completion. The final source condition, `job-0012`, exhausted six transport attempts and returned HTTP 503 UNAVAILABLE with a high-demand message; it has no answer or usage receipt. Workflow success means the acquisition failure was recorded, not that all answers were obtained. No further submissions were started after this persistent provider failure.

Each continuation preserved all prior answers byte for byte and verified the unchanged amended protocol, 183 frozen files and 37 implementation files. The first pair retains its original 4,096 output-token cap; subsequent pairs use 16,384. Inputs, prompts, model, criteria, R0 and reliability settings did not change during these batches. Retries are acquisition events, not additional independent repetitions. Artifacts and audits are saved separately under `results/npm-pr-v4-actions-<run>/`; linkage and counts are in `results/npm-pr-v4-halfway-checkpoints.json`. All 36 scoring sheets remain pending.

The twelve-answer target is one complete answer short. A later recovery must explicitly target `job-0012` while retaining all eleven complete answers, including `job-0011`; preserve this failed acquisition as a separately linked record. Ordinary resume from the latest artifact skips unavailable jobs and would incorrectly move to `job-0013` for this recovery task. Resuming the older ten-answer artifact would repeat the successful observations response and is also unsuitable. Do not change inputs or repeat successful answers to address provider availability.

| Run | Parent | New conditions | Complete / unavailable / unstarted |
| --- | --- | --- | --- |
| [43004029587](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43004029587) | `43002865464` | `job-0004`–`job-0006` | 6 / 0 / 18 |
| [43005437619](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43005437619) | `43004029587` | `job-0007`–`job-0008` | 8 / 0 / 16 |
| [43116404647](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43116404647) | `43005437619` | `job-0009`–`job-0010` | 10 / 0 / 14 |
| [43129527972](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43129527972) | `43116404647` | `job-0011`–`job-0012` | 11 / 1 / 12 |
