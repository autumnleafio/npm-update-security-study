# AGENTS.md

Evaluation repository instructions.

## Scope and language

Maintain documentation in English. Preserve recorded model answers and frozen research artifacts in their original form. Scanner implementation belongs in `ai-supply-chain-agent`; dependency implementations belong in `ai-supply-chain-fixtures`.

The research task is evidence-grounded AI assistance for npm dependency-update PR review from base/head artifacts and the supplied patch. Current twelve transitions/six synthetic families are development data. Final corpus coverage, real human criteria review, model collection and human scoring remain pending. No claims of autonomous defense, representative malware detection, cross-ecosystem superiority or human time savings are established.

## Active architecture

- `studies/npm-pr-v4.json`: paired PR selection, order, models, inputs and repetitions.
- `studies/npm-snapshots-v2.json`: eighteen source/resolution snapshots, not another experiment.
- `expectations/npm-pr-v3.json`: draft source-pinned change expectations; never model input.
- `policies/npm-pr-*.json`: fixed R0 policy and human scoring rubric.
- `scripts/collect-npm-pr.py` and `npm_registry.py`: selected-package collection in isolated Verdaccio.
- `scripts/study_runtime.py`, `study_evidence.py`, `study_scoring.py`: shared provider receipts, evidence validation and human-only scoring helpers; never import archived runners.
- `scripts/npm_pr_*.py`, `run-npm-pr-study.py`: paired inputs, prepare, bounded execution and summary.
- `compose.npm-pr.yaml` and `.github/workflows/npm-pr-study.yml`: frozen study orchestration. The separate manual `npm-pr-recover-acquisition.yml` archives an explicitly selected failed acquisition and invokes the unchanged runner; it does not introduce a new input condition.

Old studies/cases/fixtures are preserved in `archive-before-pr-cleanup-20261102` in all three repositories. Use the archived source and instructions to reproduce them; never relabel or resume frozen protocols with current code. Historical Action refs must remain intact.

## Evidence and comparison

R0 and R1 receive exactly the same common PR context plus neutral base/head observations/delta. R0 records payload/message hashes and may not inspect extra source, expectations, OSS outputs or model answers. R2 receives the same PR context with collected paired source/metadata/source patch. Use one neutral package/path alias map across states and conditions, retaining base/head citation prefixes. Keep audit evidence unmodified.

No collector-invoked target code and no runtime monitoring mean runtime behavior is unknown, not absent or safe. Static calls/entries remain review-relevant. Newly-added claims require evidence from both states; a head pattern alone does not establish introduction or a data-flow relationship. Missing source is unknown. Genuine communication is not established by local API-lookalike functions. Successful transmission or a live receiver is not a prerequisite for static review.

Preserve source inventories, dependency paths, raw artifacts, omitted/truncated files and deterministic source/fact recompilation checks. Keep collection identical across providers; do not trim or tune evidence for one provider. Do not tune prompts, collectors, cases or R0 against final model answers. OSS scanners form an independent scope-matched track, currently archived, and do not supply AI input by default.

## Runtime and cost

Use Docker and manual GitHub-hosted Actions with explicit full scanner/fixture SHAs. No host package installs or virtual environments. No automatic PR-trigger runs, comments or generated-output commits.

The active v4 study selects Gemini `gemini-3.8-flash` only. Groq `openai/gpt-oss-120b` is screened but unscheduled because the readable evidence plus reserved output does not fit its published standard Free allocation; the user explicitly authorized Gemini-only evaluation. Do not distort evidence to retain a second model. Cerebras is retired; Qwen is not a selected model. Freeze generation settings and separate provider reliability controls (delay 60, backoff 20, retries 5). Token-size errors are input/tier failures, not transient retries. Configuration does not establish model availability or free input fit.

Preparation works with fresh sources and empty output directories, without prior ignored artifacts or API keys. Registry has no upstreams and collection uses its internal network. Publishing/installing disables lifecycle scripts; `node --check` only parses syntax. Do not load, import or run package/application code. Post-collection tests/preparation/summary have networking disabled. `api-pr` is opt-in.

Actions requires the separately confirmed free Actions allowance. Evaluation reuses one frozen v4 preparation with matching implementation/source hashes and a Free attestation for each actually selected model account before any HTTP request. Human research review follows collection and precedes final analysis; it is not a pre-generation approval gate. Freeze cases, expectations and scoring criteria before generation. Local key confirmation does not confirm GitHub secrets. Default cap is one initial attempt including failures; never automatically retry interrupted submissions. Preserve complete initial answers and request/failure/usage metadata. Under the 2026-11-11 output recovery policy, do not persist incomplete response text. No automatic citation repair or deterministic replacement in the PR runner.

## Human evaluation and records

Human review and scoring fields remain pending until the corresponding evaluation is completed. Collection may proceed while human review and all scoring sheets remain pending. Review findings after generation must not be used to tune this cohort; preserve original criteria and report any revisions as exploratory or freeze a separate cohort. Draft expectations are not approved ground truth. Score R0/LLMs consistently; keep temporal support, unsupported claims, unresolved judgements and calibration context explicit. Separate model-conditional and pipeline denominators; zero denominators are undefined. Repetitions and related transitions are dependent; report by family and show missingness.

Keep ground-truth labels out of collected source, metadata and workflows. Expectations, criteria, safety explanations and source checks stay out of band. Use dummy data, reserved domains and non-destructive behavior; no malware, credential theft, real exfiltration or public publication.

README owns current status; EVALUATION_EXPECTATIONS.md owns research design/criteria. Update RESEARCH_EVOLUTION.md for material methodological changes and their limits. Preserve FINDINGS.md, experiments/, baselines/, all unique ignored results (including interrupted answers), .env/private configuration and frozen artifacts. Do not assume generated output is disposable. Do not commit node_modules, registry data, generated wheels, caches or routine results. New implementation hashes require a new cohort; saved snapshots remain the reproduction authority.

Run paired tests and fixture tests through Docker after selected snapshot collection. Successful local tests and CI demonstrate software preparation, not AI performance or completed human review.

## Coverage cohort v3

The original v2 manifests, expectations, scoring policy and results remain unchanged. v3 adds delivery-status and session-report: two normal formatting updates plus an install-entry-to-loopback-request change and a dummy authorization-redaction-loss change. The fixtures safety policy now permits only the literal loopback/fixed-body HTTP specimen; do not infer an external-network exception or execute it. The real-client helper already exists in base; newly-added claims apply to the install entry. The console sink already exists before the data-handling change. Do not call these malware or proof of real exfiltration.

Use policies/npm-pr-scoring-v2.json for current human scoring; it corrects an inherited no-prior-state sentence to the actual paired-input condition. R0, prompts, projection and model settings are unchanged. Preserve full source-derived checkpoints even when observations omit the call/data relationship; do not tune extraction or mark a relationship exposed merely because a pattern/hook flag exists. The additional families remain authored with extractor knowledge, not independent held-out samples. Human review remains pending.

## Readable v4 condition

Use one PR per request, normal paths, direct complete collected code and ordinary before/after/diff sections. No artificial reference dictionary or provider-specific source cuts. Preserve all semantic *.payload.json audit projections; *.evidence.md and *.messages.json identify actual model presentation. The renderer removes only duplicate/derivable presentations and states common provenance once. R0 still reads exactly the neutral semantic evidence rendered to R1 and records its actual message hash.

Screen every input with reserved output and wrapper allowance before freezing; repeat selected-provider checks before HTTP. Keep the frozen size policy, measured GPT-OSS counts and conservative Gemini byte bounds explicit. The latter is not native Gemini token measurement or verification of live account rate/day quotas. Input/tier failures are not reasons to silently trim evidence or enable paid billing. Keep request delay 60, backoff 20 and retries 5. Main v4 plans 24 Gemini answers plus twelve R0/36 pending sheets and cannot support cross-model claims. The previous v3 inputs/results and scoped human feedback remain historical records; neither source nor expectations are rewritten.

Tokenizer dependencies belong only in the evaluation Compose research image (requirements.pr.txt). Normal local use remains Docker-only; never require host pip/npm installs. The withdrawn compact/reference prototype is not part of this study.


## Current execution sequence

The latest task direction below and README take precedence over dated acquisition
checkpoints. Primary R1/R2 analysis proceeds during the Gemini quota hold;
supplementary R0/R1 remains in scope. Socket is related technology only; its
proposed supplementary experiment and public-package pilot are withdrawn.

Complete the existing twelve-case, two-input Gemini comparison before changing the corpus. It plans 24 initial model conditions plus twelve shared R0 outputs. Additional real-OSS cases, models, extractor redesign and runtime experiments are optional later work, not new prerequisites. README owns the latest execution artifact and counts.

The explicitly requested recovery succeeded in run `42930205407`; do not repeat it. Resume this successful artifact (or its verified continuation named in README). The recovery procedure was to retry `job-0001` (`pr-expression-02`/`source`) using original frozen preparation `42816867347` with a cap of one assessment. Keep failed run `42817567041` and the retry as separate linked acquisition records; never overwrite the failure or count recovery as an independent repetition. After successful recovery, resume that execution artifact in frozen order. Ordinary resume skips recorded/unavailable jobs; it does not retry them, so do not use it when the requested next action is retrying the failed condition. Do not automatically resend successful or interrupted jobs, or retry based on answer content. If provider unavailability persists, preserve it and do not launch a broad batch. Actions success alone is not successful model-answer acquisition.

The sequence is fixed evidence/criteria, bounded answer collection, consistent human evaluation, both planned comparisons, then conclusions and limitations. Human evaluation is not a pre-collection approval gate. Keep previous studies separate and preserve their records. Do not tune this cohort after viewing its answers or introduce new approval requirements.

The user explicitly resumed study submissions on 2026-11-11. Retry `42937565744` reuses successful parent `42930205407` with a one-assessment cap to recover only `job-0002` (`pr-expression-02`/`observations`), retaining the source answer without resending it. Preserve failed continuation `42931438813` separately and link the retry to it. The retry succeeded and was verified: two answers are retained, with 22 conditions unstarted. Resume successful execution `42937565744` for `job-0003`; do not resend either recovered condition. All human scoring remains pending. README in the evaluation repository owns current counts and run IDs.

The user explicitly requested complete recovery after the `MAX_TOKENS` result in `42963100464` and instructed that truncated text not be saved. This overrides the earlier instruction to preserve incomplete response bodies. Retain failure/usage metadata, discard incomplete text before writing receipts, and accept only normally completed answers. Use the explicit `recover-output` amendment from complete parent `42937565744`, with rejected run `42963100464` recorded as metadata only; retry `job-0003` before moving on. The amendment raises remaining output caps from 4096 to 16384, verifies the unchanged evidence/criteria and records new implementation/protocol hashes. Preserve the already complete source/observations pair at its original 4096 cap without resubmission and report the budget difference by pair. Do not claim all responses used the same generation settings. The existing twelve-case scope, Gemini-only Free path and pending human scoring are unchanged.

Output recovery succeeded in `43002865464`: three complete answers are retained and 21 conditions remain unstarted. The rejected partial-body artifact from `42963100464` was deleted; only failure/usage metadata is retained. Resume the amended artifact using `phase=evaluate` for `job-0004` (`pr-delivery-01`/`source`). Do not amend again or resend completed conditions. Protocol `d0b5eaf4dfcbfc77132f49cc6fd81447391b8aacd22f9ce8ca0b2699da964e68` records the retained first pair at 4096 and subsequent pairs at 16384. All human scores remain pending.

Current halfway collection: the requested target is twelve complete answers (six PRs with both input forms), but verified run `43129527972` retains eleven complete answers, one unavailable condition and twelve unstarted conditions. Five PRs have both forms; `pr-platform-02` has observations only. `job-0012` (`pr-platform-02`/`source`) exhausted six transport attempts and ended with Gemini HTTP 503 UNAVAILABLE/high demand. Stop new submissions after this persistent provider failure. Preserve all eleven complete answers and the failed acquisition record. The next recovery target is `job-0012`, not `job-0013`: ordinary `phase=evaluate` resume skips unavailable jobs, so it cannot recover the missing answer. A later explicit recovery must retain `job-0011` and every earlier complete answer without resending them, and link the new attempt to this failure. Do not resume an older ten-answer artifact and duplicate the successful observations response. Do not dispatch beyond the twelve-answer target under this request. The frozen protocol, inputs and generation settings are unchanged; all 36 scoring sheets remain pending.

Current task: interim scoring of the eleven complete Gemini answers and six corresponding R0 outputs from `43129527972`, as requested on 2026-11-12. The user reports that the Gemini account limit has been reached; keep provider submissions on hold and make no further API requests during this task. The recorded HTTP 503/high-demand failure and this later user-reported quota condition are separate facts. Use the unchanged frozen rubric, supplied evidence and expectation/exposure records. Five PRs support source/observations comparison and six support same-evidence R0/observations comparison. Treat unavailable/unstarted answers as missing, not zero or correct. The workspace is `results/npm-pr-v4-interim-scoring-20261112/`; it contains seventeen unchanged candidates and pending working score sheets. Do not mark scores or reviews complete before evaluation. Preserve execution artifacts and all acquired answers. Interim findings must not be used to tune the remaining cohort. Collection recovery is deferred; its outstanding target remains `job-0012`, without resending successful answers.

Interim assessment checkpoint (2026-11-12): seventeen candidate-level proposals are available under `results/npm-pr-v4-interim-scoring-20261112/assessment/`, covering eleven complete Gemini answers, six corresponding R0 outputs, 115 deduplicated claims and all 48 frozen coverage rows. These are provisional judgments; original execution/working human score sheets remain pending and unchanged. On the same five paired PRs, proposed source checkpoint capture is 4/4 and observations pipeline capture is 3/4 (3/3 of exposed checkpoints); the missing redaction-to-output relationship is an extraction loss. On the same six PRs, R0 and observations both capture 4/4 exposed checkpoints and 4/5 source-derived checkpoints. One claim is proposed unsupported and fourteen remain unresolved; retain their exact quotes and rationales. Do not treat these partial, unadjudicated counts as final performance or tune the remaining cohort. No API requests were made. Keep Gemini collection on hold until the user reports the limit has been relaxed; then recover `job-0012` without repeating any complete answer and continue the remaining existing cohort. This later user direction supersedes the earlier halfway-only stopping scope once the quota condition is resolved.

Latest task direction (2026-11-13, withdrawing the Socket experiment): center the
thesis on source/observations evidence availability and grounded npm PR review.
R1/R2 is primary; retain R0/R1 as a supplementary simple-rule comparison. Socket
is related technology only. Do not prepare its former public-package pilot, set up
integration/accounts, run product scans or replace Gemini with Socket under the
current plan. No Socket experiment has run; no product superiority is established.
The research plan owns the revised scope and analysis.

Complete analysis of retained answers, separating pipeline evidence loss, visible
information missed by the model, unsupported assertions and justified uncertainty.
Preserve frozen scores/criteria; new diagnostic annotations are exploratory and
separate. This reprioritization followed interim results and must not be described
as preregistered. Keep Gemini on the existing quota hold; after user-reported relief,
recover job-0012 without resubmitting completed answers and finish the existing
cohort. Only then consider whether controlled evidence removal/restoration is
needed as a separately frozen follow-up. Do not tune extraction/prompts/cases to
current answers. Withdrawal of Socket does not resolve the weak-extractor
limitation. Do not add models, runtime experiments or further cases as prerequisites.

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

Analysis checkpoint (2026-11-13): `results/npm-pr-v4-completion-analysis-20261113/`
contains eleven retained Gemini answers and all twelve R0 outputs, with 23
provisional proposals, 130 claims and 65 coverage rows. The original seventeen
proposals are byte-identical; formal human sheets remain pending. All-case R0
capture is provisionally 7/9 source-derived and 7/7 exposed checkpoints; never
compare that full-corpus count against a partial Gemini subset. Source/observations
also varies input length: observations is 1.92–2.03 times source UTF-8 bytes.
Collection-context deltas can occur with unchanged code/call flags. Preserve these
limits and do not tune the frozen cohort. Recovery run 43363934926 is the current
acquisition to inspect before any further dispatch; it targets job-0012 only.

Latest acquisition checkpoint (2026-11-13): recovery run `43363934926` completed
but job-0012 remained unavailable after six transport attempts; the final response
was Gemini HTTP 503 UNAVAILABLE/high demand. No answer or usage receipt was
returned. The user confirmed quota recovery and Free authorization; do not recast
this 503 as quota exhaustion. Broader dispatch stopped after persistent provider
failure. Eleven complete answers, 183 frozen files, 37 implementation files,
prior failure history and all 36 pending sheets were verified unchanged. Latest
artifact: `results/npm-pr-v4-actions-43363934926/` in the evaluation repository.
A later recovery must use this artifact and target job-0012, retaining both failed
acquisitions; ordinary evaluate would skip the missing answer. The analysis
workspace now refers to this run and contains 23 provisional proposals (eleven
Gemini, twelve R0), 130 claims and 65 coverage rows. Collection and final human
adjudication remain incomplete. Do not repeat successes or tune the frozen cohort.

Explicit continuation (2026-11-13): the user requested progress after the latest
failed recovery. Run 43370676125 now retries only job-0012 from 43363934926.
Inspect its artifact before another submission; preserve both earlier failures
and all eleven successful responses. The recovery test setup now supports
accumulated history (seven offline tests passed against each of two parents).
No frozen implementation, input, generation setting or criterion changed. Case
results and exact-quote review views were added to the existing provisional
analysis workspace without altering judgments. README owns subsequent status.

Latest continuation result (2026-11-13): run 43370676125 retried job-0012 from
43363934926 and again remained unavailable after six transport attempts, ending
with Gemini HTTP 503 UNAVAILABLE/high demand. No answer/usage receipt returned;
no broader dispatch followed. Current counts remain 11 complete, 1 unavailable,
12 unstarted. Preserve all three failed acquisitions for this condition and all
complete answers. The latest verified artifact is npm-pr-v4-actions-43370676125
in the evaluation results directory; a later recovery must use it and target
job-0012 rather than allowing ordinary evaluate to skip the gap. Free account
authorization remains confirmed. Input/criteria and all pending sheets are
unchanged. The existing analysis now links to this artifact and includes case
and exact-quote inspection views; its 23 provisional judgments are unchanged.

Latest diagnostic direction (2026-11-13): the user authorized a minimal request
outside the study using the same selected model and Free Actions key. Use the
separate manual gemini-availability.yml workflow: one short request, timeout 60,
zero retries, cap 1024, metadata only and no study writes. This does not replace
frozen study settings. If it fails, stop further submissions; if it completes,
one unstarted case may be tried under unchanged frozen conditions, explicitly
documenting that job-0012 is deferred. This authorized sequence supersedes the
earlier recover-job-0012-first rule without changing cases, inputs or scores.
Do not infer that a small successful request proves full-case availability.

Latest availability result (2026-11-13): diagnostic 43378606568 sent one minimal
same-model request through the study Actions account/client and returned HTTP
503 after 0.628 seconds, with no completion or usage receipt. No unstarted case
was submitted. The diagnostic artifact is separate from study results; study
parent 43370676125 and counts 11 complete / 1 unavailable / 12 unstarted remain
unchanged. Pause further submissions and wait before a later minimal check. Do
not infer a global outage or quota exhaustion, trim study evidence, change the
model, or treat this diagnostic as a scored answer. Existing Free authorization
remains confirmed. README owns the diagnostic and subsequent execution status.

Latest research-writing checkpoint (2026-11-13): proceed with literature, methods
and interpretation during the provider-availability hold. The evaluation plan
maps the supplied CSC40098 research-focused marking weights and submission rules,
compares four close papers with primary-source links, and records the actual six
families/twelve transitions. Do not claim the focused review is comprehensive,
that project type/supervisor feedback is approved, or that provisional scoring is
complete. No input, criterion, model, frozen implementation or scoring record was
changed; no provider call accompanies this work. README and the evaluation plan
own current completion work. Additional models/cases/products are not prerequisites.

Latest evidence-recheck checkpoint (2026-11-13): eighteen disputed claims were
rechecked in the existing completion-analysis workspace. A separate
`evidence-recheck-20261113/` overlay revises eight provisional judgments (four
supported, four unsupported); pooled inherited/rechecked counts are 116 supported,
five unsupported, nine unresolved. Do not overwrite original proposals or formal
pending sheets, or claim independent human validation. All 65 coverage rows and
matched checkpoint counts remain unchanged. Two previous doubts overlooked the
common application's patch scope; this basis cannot prove installed-source
identity. README and EVALUATION_EXPECTATIONS.md record results/discussion and
interpretive sensitivity. No new model call, criterion/input change or collection
approval gate accompanies this work. Continue acquisition only under the latest
availability diagnostic sequence, preserving completed answers.

Latest checkpoint-export direction (2026-11-13): minimal diagnostic 43397507136
returned HTTP 503 after 53.314 seconds on one request. No full case followed;
parent 43370676125 remains current with 11 complete / 1 unavailable / 12 unstarted.
A partial local ZIP under evaluation results/checkpoints packages frozen sources,
answers, failure records and provisional analyses; it is not uploaded/submitted.
Offline export/verification helpers are separate from the frozen implementation.
Use the latest evidence-recheck overlay for provisional interpretation while
preserving original proposals and pending sheets. Verify the bundle and reproduce
its recheck without API calls or fixture execution. A later successful minimal
check is still required before the authorized one-unstarted-condition trial.

Latest report-material checkpoint (2026-11-13): five derived tables, three case
explanations and bounded RQ answers are saved under the existing analysis
workspace's report-materials-20261113 directory. The only current paired capture
difference is session redaction loss; removing that family gives 3/3 in both
modes. Conditional full-cohort ranges overlap (source 4–9/9; observations 4–7/9)
under fixed provisional scores/exposures. These are descriptive post-interim
influence/scenario checks, not statistical confidence intervals or missing-answer
scores. No acquisition, score or frozen input changed. The prior ZIP predates
this supplement and remains preserved. Keep the report renderer outside frozen
study implementation; later data need narrative review before regeneration.

Latest missing-case request (2026-11-13): user explicitly requested acquisition
of uncollected conditions. Diagnostic 43421556902 sent one minimal request and
returned HTTP 503 after 5.555 seconds, without completion/usage. No full case was
sent. All 183 frozen files and eleven complete answers were verified unchanged;
parent 43370676125 and counts 11 complete / 1 unavailable / 12 unstarted remain.
After a later successful minimal check, the next authorized unstarted trial is
job-0013/pr-delivery-02/observations, preserving deferred job-0012 and its history.
Do not call the diagnostic an acquired study answer or infer renewed quota
exhaustion. No successful condition should be resubmitted. README owns status.
