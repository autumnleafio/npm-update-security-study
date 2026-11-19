# Research data and reproduction

The thesis and submission guide are local documents, excluded from new Git
commits and this research-data release. Earlier local evidence ZIP revisions
contain manuscript copies and must not be uploaded.

## Download and scope

Download the [research-data-v1 GitHub Release](https://github.com/autumnleafio/npm-update-security-study/releases/tag/research-data-v1).
The repository remains private; readers need repository access to download it.
A release upload is not a change to public visibility or an academic submission.

The release assets are:

- `npm-update-security-study-research-data-v1.zip`: evidence and offline reconstruction code.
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
byte-for-byte with the saved `summary-v3.json`. No model API call, detector rerun
or target execution is needed. Do not install, import, build or execute acquired
npm source artifacts; they include harmful research specimens.

Within the extracted archive, start with `README.md`,
`studies/npm-review-v5-selected-cases-v2.json`, the source catalog, and
`results/npm-review-v5-corpus-20261113/main-scoring-20261118/FINAL_CHECKPOINT.md`.
The archive mirrors repository-relative paths so saved evidence references resolve.
The [source catalog](studies/npm-review-v5-source-catalog.md) also exposes the
acquisition URLs and archive hashes directly in GitHub without downloading the ZIP.

See [notices/README.md](notices/README.md) for original declarations, recovered
notices, separately labelled reference texts and the remaining notice limitations.

## Local thesis and Git history

`manuscript/` remains on the author's machine and is ignored by Git. Its two
previously tracked files were removed from the current branch without changing
their local contents. This protects future commits and the research-data release.
It does not erase earlier commits containing the thesis. Historical removal requires
a separately authorized history rewrite; no such removal is claimed here.
