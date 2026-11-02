# Experiments

This directory stores selected research outputs that are intentionally kept under version control.

Use `results/` for per-run scanner output; unique evidence and interrupted answers must be preserved. Copy only selected evidence, reports, and comparison outputs into `experiments/` when they are part of a documented research run.

Recommended layout:

```text
experiments/
  2026-06-evidence-comparison/
    README.md
    case-name/
      base/
        evidence/<artifact-group>/evidence.json
        reports/<artifact-group>.md
      head/
        evidence/<artifact-group>/evidence.json
        reports/<artifact-group>.md
      comparison/
        evidence-diff.json
        evidence-diff-report.md
```

Each experiment directory should explain the target case, scanner ref, AI input mode, provider/runtime, model, baseline evidence source, and the interpretation criteria.

## Historical June/July model comparison scope

The primary comparison is not an exhaustive benchmark of all available LLMs.
It uses a small set of representative API-hosted model paths that completed the
fixed `facts-and-metadata` condition with reproducible baseline/update evidence
and model-specific advisory reports.

The historical comparison set was:

- Gemini API: `gemini-3.5-flash`
- Groq Llama: `llama-3.3-70b-versatile`
- Cerebras GPT-OSS: `gpt-oss-120b`

Additional provider/model runs may be retained as supplementary checks when
useful, but they are not part of the primary comparison unless the same fixed
condition is complete. The purpose of the primary set is to compare advisory
reasoning under identical evidence conditions, not to rank every available
model.

See [`PRIMARY_COMPARISON.md`](PRIMARY_COMPARISON.md) for the historical
cross-model summary.

Selected experiments:

- [`2026-06-23-cerebras-gpt-oss-120b`](2026-06-23-cerebras-gpt-oss-120b/README.md):
  commit-pinned `facts-and-metadata` baseline/update comparison using Cerebras
  `gpt-oss-120b`.
- [`2026-06-23-groq-qwen3-32b`](2026-06-23-groq-qwen3-32b/README.md):
  commit-pinned `facts-and-metadata` baseline/update comparison using Groq
  `qwen/qwen3-32b`, with provider-limit-safe individual update reruns.
- [`2026-06-23-groq-llama-3.3-70b-versatile`](2026-06-23-groq-llama-3.3-70b-versatile/README.md):
  commit-pinned `facts-and-metadata` baseline/update comparison using Groq
  `llama-3.3-70b-versatile`, with individual update runs.
- [`2026-06-25-cerebras-gpt-oss-120b-pre-merge-metadata`](2026-06-25-cerebras-gpt-oss-120b-pre-merge-metadata/README.md):
  commit-pinned `facts-and-metadata` baseline/update comparison using Cerebras
  `gpt-oss-120b` after adding structured model-facing metadata and explicit
  pre-merge / before-adoption advisory scope.
- [`2026-06-25-groq-llama-3.3-70b-versatile-pre-merge-metadata`](2026-06-25-groq-llama-3.3-70b-versatile-pre-merge-metadata/README.md):
  commit-pinned `facts-and-metadata` baseline/update comparison using Groq
  `llama-3.3-70b-versatile` after adding structured model-facing metadata and
  explicit pre-merge / before-adoption advisory scope.
- [`2026-07-02-gemini-3.5-flash-pre-merge-metadata`](2026-07-02-gemini-3.5-flash-pre-merge-metadata/README.md):
  commit-pinned `facts-and-metadata` baseline/update comparison using Gemini
  `gemini-3.5-flash` after adding structured model-facing metadata and explicit
  pre-merge / before-adoption advisory scope.

## Pre-cleanup source archive (2026-11-02)

The annotated tag `archive-before-pr-cleanup-20261102` was pushed before removing inactive code. It preserves all tracked source and original reproduction instructions at these commits:

| Repository | Archived commit | Source |
| --- | --- | --- |
| Evaluation | `6312feeaa43b6dbf6515296af0954ebdae83274b` | [Old runners, workflows, cases and manifests](https://github.com/autumnleafio/ai-supply-chain-eval-targets/tree/archive-before-pr-cleanup-20261102) |
| Fixtures | `ca697adf092191e623cee43b0a32d97b80c5a8ef` | [Five-state/initial npm samples, PyPI builder/source and Action implementations](https://github.com/autumnleafio/ai-supply-chain-fixtures/tree/archive-before-pr-cleanup-20261102) |
| Tool | `d3006c0c1ddf564689c48f59adf40729bbf580d0` | [Scanner and instructions](https://github.com/autumnleafio/ai-supply-chain-agent/tree/archive-before-pr-cleanup-20261102) |

For isolated reproduction, use a separate checkout/worktree at the archived ref and the original pinned scanner/fixture SHAs or saved source snapshot; do not reset the active working tree. Versioned Action tags remain intact. The active v2 PR runner deliberately rejects old protocols and is not a drop-in resumption tool for archived studies.

All tracked saved experiments, manually promoted baselines, findings and research history remain here. All ignored `results/` and `local-results/` directories remain local, including the incomplete October pass (eight complete, ninth initial saved, tenth unstarted) and downloaded preparation artifacts. A Git tag does not back up ignored outputs; they were retained rather than deleted. Private API/npm configuration is retained. Removed `.npm-home/` caches and `pypi/public/` wheels/indexes are regenerable using archived instructions; no unique response/evidence files are removed.

The v2 cleanup changes orchestration and implementation hashes while retaining source bytes, model settings, PR prompts, projections, rules and expected statements. Fresh collection no longer depends on the old absolute-review workflow. Earlier results stay historical development evidence with their original limitations.
