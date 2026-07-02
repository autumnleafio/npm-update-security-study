# Experiments

This directory stores selected research outputs that are intentionally kept under version control.

Use `results/` for disposable per-run scanner output. Copy only selected evidence, reports, and comparison outputs into `experiments/` when they are part of a documented research run.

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

## Primary model comparison scope

The primary comparison is not an exhaustive benchmark of all available LLMs.
It uses a small set of representative API-hosted model paths that completed the
fixed `facts-and-metadata` condition with reproducible baseline/update evidence
and model-specific advisory reports.

The current primary comparison set is:

- Gemini API: `gemini-3.5-flash`
- Groq Llama: `llama-3.3-70b-versatile`
- Cerebras GPT-OSS: `gpt-oss-120b`

Additional provider/model runs may be retained as supplementary checks when
useful, but they are not part of the primary comparison unless the same fixed
condition is complete. The purpose of the primary set is to compare advisory
reasoning under identical evidence conditions, not to rank every available
model.

See [`PRIMARY_COMPARISON.md`](PRIMARY_COMPARISON.md) for the current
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
