# Baselines

This directory stores reviewed artifact-group `evidence.json` files used for relative AI advisory comparisons.

Default mapping:

```text
target_path=cases/<group>/<case>
  baselines/cases/<group>/<case>/evidence.json
```

For `target_path=.`, each emitted artifact group is compared against the corresponding path under this directory when it exists. Create baseline files manually from reviewed GitHub Actions artifacts. Do not let the self-hosted AI workflow commit generated baselines automatically.

Invalidate and remove a baseline whenever collected source, package/action metadata, dependency identity, collector behavior, or evidence schema changes. Regenerate it from a fresh workflow artifact and promote it only after human review.

Before promotion, verify that the baseline does not contain evaluation ground-truth labels or stale artifact paths. Do not hand-edit generated `evidence.json` to remove those values; regenerate from corrected inputs so the audit trail remains reproducible.

Historical baseline case sources and promotion instructions are preserved in the [pre-cleanup archive](https://github.com/autumnleafio/ai-supply-chain-eval-targets/tree/archive-before-pr-cleanup-20261102). These saved baselines are not current PR-study inputs.
