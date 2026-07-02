# AI Supply Chain Evidence Comparison

- Base evidence: `/workspace/baselines/cases/control/github-actions-update-baseline/evidence.json`
- Head evidence: `/workspace/results/ai-20260702T044457Z/cases/realistic/github-actions-update-trigger/evidence/evidence.json`
- Base target: `/workspace/cases/control/github-actions-update-baseline (cases/control/github-actions-update-baseline)`
- Head target: `/workspace/cases/realistic/github-actions-update-trigger (cases/realistic/github-actions-update-trigger)`

## Scope

This report compares two `evidence.json` files produced by the scanner.
It is relative evidence analysis, not proof that a supply chain attack occurred.
Use it to identify newly added, removed, or changed supply chain evidence between two scans.
For case-to-case comparisons, paths are normalized by removing the scanned case prefix before artifact and fact matching.

## Summary

- Added artifacts: 0
- Removed artifacts: 0
- Unchanged artifacts: 3
- Added facts: 8
- Removed facts: 7
- Unchanged facts: 8
- Changed fact groups: 6
- Risk-relevant added facts: 3

## Added Artifacts

None.

## Removed Artifacts

None.

## Risk-Relevant Added Facts

- [github-actions/source_text_signal] `.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@<ref>/github-actions/update-action/dist/index.js` — source text contains review-relevant static signals; this is not proof of runtime behavior
- [github-actions/risk_signal_cluster] `.` — multiple review-relevant evidence signals appear in the same artifact group
- [github-actions/github_actions_unpinned_action] `.github/workflows/action-update-state.yml` — external action reference autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3 is not pinned to a 40-character SHA

## Added Facts

- [github-actions/evidence_collection_context] `.` — evidence collection context for cases/realistic/github-actions-update-trigger: 3 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
- [github-actions/source_text_signal] `.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@<ref>/github-actions/update-action/dist/index.js` — source text contains review-relevant static signals; this is not proof of runtime behavior
- [github-actions/artifact_group_context_summary] `.` — artifact group has compiled context facts for AI reasoning
- [github-actions/github_action_reference_context] `.github/workflows/action-update-state.yml` — GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
- [github-actions/github_actions_uses] `.github/workflows/action-update-state.yml` — workflow references external action autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3
- [github-actions/risk_signal_cluster] `.` — multiple review-relevant evidence signals appear in the same artifact group
- [github-actions/github_actions_unpinned_action] `.github/workflows/action-update-state.yml` — external action reference autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3 is not pinned to a 40-character SHA
- [github-actions/github_action_reference_context] `.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@<ref>/github-actions/update-action/action.yml` — GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures@update-action-v3: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False

## Removed Facts

- [github-actions/github_action_reference_context] `.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@<ref>/github-actions/update-action/action.yml` — GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures@update-action-v1: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
- [github-actions/source_text_no_risky_signals] `.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@<ref>/github-actions/update-action/dist/index.js` — source text was reviewed by the evidence compiler and no configured review signals were extracted
- [github-actions/evidence_collection_context] `.` — evidence collection context for cases/control/github-actions-update-baseline: 3 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
- [github-actions/artifact_group_context_summary] `.` — artifact group has compiled context facts for AI reasoning
- [github-actions/github_action_reference_context] `.github/workflows/action-update-state.yml` — GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v1: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
- [github-actions/github_actions_unpinned_action] `.github/workflows/action-update-state.yml` — external action reference autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v1 is not pinned to a 40-character SHA
- [github-actions/github_actions_uses] `.github/workflows/action-update-state.yml` — workflow references external action autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v1

## Changed Fact Groups

- `github-actions|artifact_group_context_summary|.`
  - Base: artifact group has compiled context facts for AI reasoning
  - Head: artifact group has compiled context facts for AI reasoning
- `github-actions|evidence_collection_context|.`
  - Base: evidence collection context for cases/control/github-actions-update-baseline: 3 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
  - Head: evidence collection context for cases/realistic/github-actions-update-trigger: 3 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
- `github-actions|github_action_reference_context|.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@<ref>/github-actions/update-action/action.yml`
  - Base: GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures@update-action-v1: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
  - Head: GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures@update-action-v3: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
- `github-actions|github_action_reference_context|.github/workflows/action-update-state.yml`
  - Base: GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v1: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
  - Head: GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
- `github-actions|github_actions_unpinned_action|.github/workflows/action-update-state.yml`
  - Base: external action reference autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v1 is not pinned to a 40-character SHA
  - Head: external action reference autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3 is not pinned to a 40-character SHA
- `github-actions|github_actions_uses|.github/workflows/action-update-state.yml`
  - Base: workflow references external action autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v1
  - Head: workflow references external action autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3
