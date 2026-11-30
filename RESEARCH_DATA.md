# Research data and reproduction

The thesis and submission guide are local documents, excluded from new Git
commits and this research-data release. Earlier local evidence ZIP revisions
contain manuscript copies and must not be uploaded.

## Download and scope

Download the [research-data-v2 GitHub Release](https://github.com/autumnleafio/npm-update-security-study/releases/tag/research-data-v2).
The repository and both research-data releases are public as of 30 November 2026.
No GitHub account or invitation is needed to access the code or download the data.
The thesis and submission materials remain local and are not published.
Anonymous access was verified for the repository and all eight release assets;
see [the publication record](studies/npm-review-v5-publication-20261130.json).

The release assets are:

- `npm-update-security-study-research-data-v2.zip`: evidence and offline reconstruction code.
- `PACKAGE_MANIFEST.json`: paths, sizes and SHA-256 hashes of archive members.
- `validation.json`: extraction, integrity and reproduction checks.
- `SHA256SUMS`: checksums for the three assets above.

The archive includes all 21 selected cases (7 harmful, 7 legitimate-use and 7 routine),
42 original source archives, acquisition/provenance records, 338 candidate
dispositions, frozen experimental conditions and criteria, 21 saved LLM answers,
42 GuardDog state scans, active annotations with revision history and aggregate
results. It is not a complete mirror of every rejected source or historical file.
Original research artifact bytes and both unresolved judgments are preserved.

Excluded: thesis and submission documents, reporting/submission draft snapshots,
private configuration, Git metadata and development-only tests. Historical data
receipts may refer to excluded local files; these references are not copies of
those files or dependencies of the saved-result reconstruction.

## Offline reproduction

Verify the downloaded assets with `shasum -a 256 -c SHA256SUMS`. Extract the ZIP
into an empty directory and run from its root:

```sh
python3 -B REPRODUCE.py
```

The check reconstructs all 21 cases and compares the complete aggregate JSON
byte-for-byte with the saved `summary-v4.json`. No model API call, detector rerun
or target execution is needed. Do not install, import, build or execute acquired
npm source artifacts; they include harmful research specimens.

Within the extracted archive, start with `README.md`,
`studies/npm-review-v5-selected-cases-v2.json`, the source catalog, and
`results/npm-review-v5-corpus-20261113/scoring-audit-20261124/CHECKPOINT.md`.
The archive mirrors repository-relative paths so saved evidence references resolve.
The [source catalog](studies/npm-review-v5-source-catalog.md) also exposes the
acquisition URLs and archive hashes directly in GitHub without downloading the ZIP.

See [notices/README.md](notices/README.md) for original declarations, recovered
notices, separately labelled reference texts and the remaining notice limitations.

The v2 release corrects one @nx/eslint claim-support judgment and retains the
original annotation history. Current LLM counts are 237 supported, 2 contradicted
and 1 unresolved. Frozen primary coverage remains 14/16 mechanisms and 40/49
context items. A separately labelled post-hoc input-availability analysis yields
40/47 context coverage. The audit checks 300 claim groups and 65 item decisions;
it is not independent adjudication. The unchanged v1 release preserves the older
v3 aggregate; `REPRODUCE-v3.py` also reproduces that history in the v2 package.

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


## Prepared supplementary package (not yet published)

The [v3 package record](studies/npm-review-v5-data-release-v3.json) describes a
locally prepared and extraction-verified standalone archive. It adds GPT-6.2 Sol
responses and source-linked assessments on the same 21 cases: 42 LLM answers in
total, with the original 42 GuardDog scans reused. No new independent cases or
repeated-generation stability evidence are added. Both primary and supplementary
aggregates reproduce byte-for-byte with `python3 -B REPRODUCE.py` in the extracted
v3 archive. Thesis and submission files remain excluded.

The public v1/v2 releases remain unchanged and do not contain this supplement.
The v3 archive has not been uploaded. Use its validation receipt and SHA256SUMS
before a later release; do not substitute an older thesis-containing private ZIP.


The active v3 package additionally includes the is static-verification audit and
append-only amendments for both models. It reproduces current primary summary-v5,
supplementary summary-v4 and their aligned comparison. Public v2 and earlier local
v3 preparations retain prior annotations; use the current tracked package hash.
