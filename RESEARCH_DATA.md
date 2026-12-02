# Research data and reproduction

The thesis and submission guide are local documents, excluded from Git commits
and research-data releases. Earlier private evidence ZIP revisions contain the
thesis and must not be uploaded.

## Download and scope

Download the [research-data-v3 GitHub Release](https://github.com/autumnleafio/npm-update-security-study/releases/tag/research-data-v3),
published on 1 December 2026. The repository and all three research-data releases
are public. No GitHub account or invitation is needed. Anonymous downloads of all
four v3 assets were verified against their recorded sizes and SHA-256 hashes; see
[the publication record](studies/npm-review-v5-publication-20261201.json).

The release assets are:

- `npm-update-security-study-research-data-v3.zip`: evidence and offline reconstruction code.
- `PACKAGE_MANIFEST.json`: paths, sizes and SHA-256 hashes of archive members.
- `validation.json`: extraction, integrity and reproduction checks.
- `SHA256SUMS`: checksums for the three assets above.

The archive includes all 21 selected cases (7 harmful, 7 legitimate-use and 7 routine),
42 original source archives, acquisition/provenance records, 338 candidate
dispositions, frozen experimental conditions and criteria, 42 saved LLM answers
(21 each for GPT-6.1 Sol and GPT-6.2 Sol), the reused 42 GuardDog state scans,
annotations with revision history and aggregate results. These are the same 21
cases, not 42 independent cases. It is not a complete mirror of every rejected
source or historical workspace file.

Excluded: thesis and submission documents, reporting/submission draft snapshots,
private configuration, Git metadata and development-only tests. Historical data
receipts may refer to excluded local files; these references are not copies of
those files or dependencies of the saved-result reconstruction.

## Offline reproduction

Published archives and their hashes remain stable after study completion.
A temporary extracted copy may be removed after verification; preserve the original
ZIP and any separate validation receipt. Removing a duplicate extraction does not
remove the source evidence or require a new release.

Verify the downloaded assets with `shasum -a 256 -c SHA256SUMS`. Extract the ZIP
into an empty directory and run from its root:

```sh
python3 -B REPRODUCE.py
```

The check verifies member hashes and reproduces the historical primary summary-v4,
current primary summary-v5, supplementary summary-v4 and their aligned comparison.
The summaries reproduce byte-for-byte from saved evidence. No model API call,
detector rerun or target execution is needed. Do not install, import, build or
execute acquired npm source artifacts; they include harmful research specimens.

Within the extracted archive, start with `README.md`,
`studies/npm-review-v5-selected-cases-v2.json`, the source catalog, and
`results/npm-review-v5-corpus-20261113/is-mechanism-audit-20261130/CHECKPOINT.md`.
The archive mirrors repository-relative paths so saved evidence references resolve.
The [source catalog](studies/npm-review-v5-source-catalog.md) also exposes the
acquisition URLs and archive hashes directly in GitHub without downloading the ZIP.

See [notices/README.md](notices/README.md) for original declarations, recovered
notices, separately labelled reference texts and the remaining notice limitations.

## Authoritative artifact index

The following paths are relative to `results/npm-review-v5-corpus-20261113/`
inside the extracted **v3** archive. They are archive locations, not GitHub file
links. Use these versions for the current reported results.

| Role | Path within that directory |
| --- | --- |
| Main protocol frozen before outcomes | `protocol-freeze-20261118/protocol.json` |
| Frozen scoring policy | `protocol-freeze-20261118/scoring-policy.json` |
| Frozen case criteria index | `protocol-freeze-20261118/criteria-manifest.json` |
| Current primary annotations | `main-scoring-20261118/analysis-roster-v5.json` |
| Current primary aggregate | `main-scoring-20261118/summary-v5.json` |
| Current supplementary annotations | `model-extension-20261130-gpt-6.2-sol/analysis-roster-v3.json` |
| Current supplementary aggregate | `model-extension-20261130-gpt-6.2-sol/summary-v4.json` |
| Aligned current model comparison | `is-mechanism-audit-20261130/comparison.json` |
| Shared static verification and amendment | `is-mechanism-audit-20261130/CHECKPOINT.md` |
| Post-hoc primary warning-presence count | `main-scoring-20261118/descriptive-alert-presence-v1.json` |

The tracked [audit record](studies/npm-review-v5-is-mechanism-audit-20261130.json)
binds the current analysis files by hash. The live progress ledgers' `current_work`,
`execution_protocol` and `main_scoring` fields identify completed work; dated
preparation checkpoints retain their then-current status. `draft_not_frozen` in
[development policy templates](policies/README.md) does not describe the frozen
main policy, whose status is `frozen_before_main_outcomes`. These templates and
historical receipts are preserved without relabelling their original contents.

Reconstruction verifies integrity and calculation from saved annotations. It does
not establish independent semantic agreement or prove all annotations correct.

## Current amendments and historical releases

The [v3 package record](studies/npm-review-v5-data-release-v3.json) identifies the
verified standalone archive. It includes the supplementary model evaluation and
shared is static-verification audit, with append-only amendments for both models.
Current primary claim groups are 238 supported, 2 contradicted, 0 unsupported and
0 unresolved; supplementary groups are 176/1/0/0. One baseline dependency-mediated
judgment remains unresolved. Both LLM configurations give supported adverse alerts
in 7/7 harmful cases, compared with GuardDog's 4/7. These are post-hoc descriptive
counts, not binary classification recall. Both LLM configurations capture 14/16 fixed mechanism
checkpoints; context coverage is 40/49 for the primary model and 36/49 for the
supplementary model. GuardDog captures 0/16 complete checkpoints under the strict
all-elements rubric; this describes explanation completeness, not absence of
useful warnings. Output granularity and the joint-review versus separate-scan
interfaces limit comparisons of these scores. Their separately labelled input-availability sensitivities
are 40/47 and 36/47. No independent adjudication, generation stability or general
model superiority is established.

Public v1/v2 remain unchanged. V2 retains primary summary-v4 (237/2/0/1 claims)
and does not include the supplementary model or later is amendment. Earlier
annotations and preparation-time publication fields inside v3 remain historical;
the external publication record documents the subsequent upload. The thesis is
not included in any public data release.

## Local thesis and Git history

`manuscript/` remains local and Git-ignored. On 2026-11-23, the author authorized
removing its two formerly tracked files from published Git history. Seven commits
were rewritten, and `main` and the `research-data-v1` tag were updated. A fresh
remote mirror verified that the files are absent from reachable branch/tag history;
other branches, the archive tag and advertised pull-request refs were unchanged.

The current research tree, release-tag tree and four release assets were preserved.
Local manuscript and Git-history backups remain private outside this checkout;
never push backup refs or merge the old history back into the published branch.
Historical receipts retain their original commit identifiers as provenance. The
release manifest records the updated tag target separately from the original one.
This does not guarantee erasure from GitHub caches, previously known commit URLs,
or copies held by others.
