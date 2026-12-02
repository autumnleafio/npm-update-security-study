# AGENTS.md

## Completed study and maintenance scope

This project is complete. Maintain the published code and research evidence;
there is no remaining collection, scoring, recording or submission task. Do not
resume experiments, call model APIs, rebuild submitted artifacts or reopen case
selection unless the user requests new work or a concrete issue requires it.
All documentation is English; user-facing discussion may be Japanese.

The repository is public and retained for research access. The thesis, declaration,
slides, video, progress reports and submission records remain local under ignored
`manuscript/`. Never commit or upload them or private configuration. Administrative
completion evidence belongs in the private submission guide, not public ledgers.

## Document authority

- README.md: completed research, results, interpretation and navigation.
- EVALUATION_EXPECTATIONS.md: design, selection, scoring criteria and claim boundaries.
- RESEARCH_DATA.md: public release scope and authoritative artifact index.
- DEVELOPMENT.md: implementation commands and dated preparation checks, not a work queue.
- policies/README.md: development templates versus the frozen main policy.
- studies/npm-review-v5-corpus-progress.json and npm-review-v5-draft.json: mutable
  study metadata; current_work, execution_protocol and main_scoring identify current
  state. Earlier checkpoint objects retain their historical status.
- manuscript/report.md and report.pdf: private editable thesis and standalone report.
- manuscript/submission.md and completion.json: private submitted-file index and status.

Historical "pending", "unpublished" and old aggregate versions in immutable
receipts describe their creation time. Do not treat them as current instructions.
The old operational chronology is available in Git history; no current evidence
was discarded by consolidating these instructions.

## Current experimental record

The frozen selection is `studies/npm-review-v5-selected-cases-v2.json`: 21 real
npm base/head pairs, comprising seven harmful groups, seven legitimate-use
contrasts and seven routine updates. The original 18-case roster is historical;
three legitimate contrasts were added prospectively before primary outcomes.
The expanded candidate ledger has 338 rows, 82 eligible and no pending decisions.
Preserve exclusions, discovery overlap, source limits and imperfect contrasts.
These are purposive contextual comparisons, not exact matches or a representative
npm sample. Source integrity does not itself prove original-release identity.

The main protocol is under
`results/npm-review-v5-corpus-20261113/protocol-freeze-20261118/` and was frozen
before main outcomes. Use its protocol.json, collection-contract.json,
scoring-policy.json and criteria-manifest.json. `draft_not_frozen` in development
policy templates is intentional; never relabel or substitute them for the frozen
policy. Preserve hashes, source scope, aliases, inputs, prompts and settings.

Primary collection: GPT-6.1 Sol, medium, 16,384 output tokens, one complete answer
per case; 21 answers and 42 GuardDog base/head scans. GuardDog 3.2.0 uses 55 unchanged
local source rules, package-root scope and the pinned Docker isolation profile.
The supplementary GPT-6.2 Sol study has one answer on each of the same 21 cases,
new response-specific annotations and reused GuardDog outputs. It was designed
after primary outcomes and is separate from the prospective primary study.
No repeated-generation stability or weights-only causal effect is established.

Current files beneath `results/npm-review-v5-corpus-20261113/`:

- Primary: `main-scoring-20261118/analysis-roster-v5.json` and `summary-v5.json`.
- Supplement: `model-extension-20261130-gpt-6.2-sol/analysis-roster-v3.json`
  and `summary-v4.json`.
- Aligned comparison and shared static verification: `is-mechanism-audit-20261130/`.

Primary LLM results: 14/16 mechanism checkpoints, 40/49 context items and
238/2/0/0 claim groups (supported/contradicted/unsupported/unresolved).
Supplementary LLM: 14/16, 36/49 and 176/1/0/0. The post-hoc input-availability
sensitivities are 40/47 and 36/47; they do not replace frozen denominators.
GuardDog: 0/16 full checkpoints and 35/24/0/1 claim groups. The dependency-mediated
baseline claim remains unresolved. The is audit supports a conditional static
chain, not observed runtime success or arbitrary-host reachability.

Both LLM configurations give supported adverse alerts in 7/7 harmful cases;
GuardDog does so in 4/7. These are post-hoc descriptive counts, not binary recall.
Lead with warning presence before full mechanism capture. Concise warnings and
detailed explanations have different granularity; the all-elements rubric and
joint-review versus separate-scan interfaces prevent a general detector ranking.
Response-specific claim groups are not paired independent experimental trials.

## Scientific and execution boundaries

- No target npm source is installed, imported, built or executed. Preserve static
  source evidence; do not fabricate paths, repair missing source or infer successful
  effects from conditional capabilities or incident labels.
- Keep criteria, incident reports and baseline findings out of model requests.
- Preserve correct, contradicted, unsupported and unresolved judgments separately.
  A supported warning need not have a complete or entirely correct explanation.
- Do not penalize GuardDog for prose or action fields it does not produce.
- No independent or blinded adjudication, inter-rater agreement or measured reviewer
  benefit is established. Integrity and reconstruction checks do not validate every
  semantic judgment. An external evaluator is not an outstanding completion gate.
- PR deployment, merge intervention and attack prevention are not measured outcomes.
- Financial analysis is excluded from the thesis; technical limits and exclusions
  remain reportable. Never expose credentials or change billing.
- Preserve failed attempts and unchanged completed responses. No automatic or
  uncertain-outcome retries, partial-response scoring, best-of retries or replacement
  of completed conditions. New experiments require explicit user scope.
- Corrections to scientific annotations require append-only revisions with source
  quotations and reasons; no retrospective alteration of frozen criteria.

## Distribution and preservation

Research-data-v3 is public and contains 3,817 members, 21 cases, both LLM analyses,
42 original source archives, the saved 42 GuardDog scans and annotation revisions.
The archive SHA-256 is
`b2d80377c9d5df955fa3b4beee672a547546ff2881879fc047a9638f73b9d0d9`.
Use studies/npm-review-v5-data-release-v3.json and the 2026-12-01 publication record.
V1/v2 and release tags remain unchanged. Offline `REPRODUCE.py` verifies saved
analyses without model calls, detector reruns or target execution.

Keep all current-study originals, rejected-candidate evidence, failures, criteria,
outputs, annotation revisions, release packages and required implementation/tests.
Delete only clearly disposable files or verified duplicate extractions. Original
notices and missing owner/year limitations remain in notices/README.md; do not
invent ownership or assert legal clearance. Older private evidence ZIPs contain
thesis copies and must never replace public data-only packages.

A submitted document is a retained delivery record. Do not overwrite its content
or regenerate it during routine cleanup. Any future correction must be separately
identified and must not imply that the submitted copy was changed.

Published manuscript history was removed under explicit authorization on
2026-11-23. Keep history backups private, do not push backup refs or merge pre-cleanup
history, and do not claim erasure from external caches or third-party copies.
Merged temporary branches may be removed after verifying their heads are retained
in main or archive tags. Do not rewrite history or delete releases in routine cleanup.

## Repository boundaries

This is the only required project checkout. The separate ai-supply-chain-agent and
ai-supply-chain-fixtures repositories are retired and archived. Do not restore their
scanner, collectors, workflows, registry or Docker services. Preserve their private
configuration, Git history and archived remote state.

The six-file tests/data/guarddog-smoke pair is required development-only data,
excluded from main results. Do not install, import or execute it. Existing relocation
references do not require a sibling checkout. No routine experimental rerun or
additional software test is necessary for documentation-only maintenance.
