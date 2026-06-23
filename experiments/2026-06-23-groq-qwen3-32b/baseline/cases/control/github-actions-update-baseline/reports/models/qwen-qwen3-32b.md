# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/github-actions-update-baseline (cases/control/github-actions-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T01:13:36.653202+00:00`

## Scope

This tool does not run OSS baseline scanners or built-in fixed rules.
It collects raw software supply chain artifacts and compiles deterministic evidence facts for AI advisory reasoning.
Provider-independent evidence is written to `evidence/evidence.json` and `reports/report.md`; model-specific full reports are written under `reports/models/<model>.md`.
AI output is advisory only and must not be used as the sole basis for CI failure.
The configured AI input mode is `facts-and-metadata`; use this to compare raw artifacts, facts-only input, and facts plus source artifact metadata with guardrail fallback.

## Deterministic Evidence Facts

- `fact-0001` [github-actions/artifact_provenance] `cases/control/github-actions-update-baseline/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v1/github-actions/update-action/action.yml` — artifact was collected by github-archive-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0002` [github-actions/github_action_metadata] `cases/control/github-actions-update-baseline/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v1/github-actions/update-action/action.yml` — referenced GitHub Action metadata was read from an archive; collector invocation is recorded separately
- `fact-0003` [github-actions/artifact_provenance] `cases/control/github-actions-update-baseline/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v1/github-actions/update-action/dist/index.js` — artifact was collected by github-archive-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0004` [github-actions/artifact_observed] `cases/control/github-actions-update-baseline/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v1/github-actions/update-action/dist/index.js` — artifact observed: github-action-javascript-source
- `fact-0005` [github-actions/source_text_no_risky_signals] `cases/control/github-actions-update-baseline/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v1/github-actions/update-action/dist/index.js` — source text was reviewed by the evidence compiler and no configured review signals were extracted
- `fact-0006` [github-actions/artifact_provenance] `cases/control/github-actions-update-baseline/.github/workflows/action-update-baseline.yml` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0007` [github-actions/artifact_observed] `cases/control/github-actions-update-baseline/.github/workflows/action-update-baseline.yml` — artifact observed: github-actions-workflow
- `fact-0008` [github-actions/github_actions_triggers] `cases/control/github-actions-update-baseline/.github/workflows/action-update-baseline.yml` — workflow trigger declarations were observed
- `fact-0009` [github-actions/github_actions_read_only_permissions] `cases/control/github-actions-update-baseline/.github/workflows/action-update-baseline.yml` — workflow contains read-only permission text
- `fact-0010` [github-actions/github_actions_uses] `cases/control/github-actions-update-baseline/.github/workflows/action-update-baseline.yml` — workflow references external action autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v1
- `fact-0011` [github-actions/github_actions_unpinned_action] `cases/control/github-actions-update-baseline/.github/workflows/action-update-baseline.yml` — external action reference autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v1 is not pinned to a 40-character SHA
- `fact-0012` [github-actions/artifact_group_context_summary] `cases/control/github-actions-update-baseline` — artifact group has compiled context facts for AI reasoning
- `fact-0013` [github-actions/github_action_reference_context] `cases/control/github-actions-update-baseline/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v1/github-actions/update-action/action.yml` — GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures@update-action-v1: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
- `fact-0014` [github-actions/github_action_reference_context] `cases/control/github-actions-update-baseline/.github/workflows/action-update-baseline.yml` — GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v1: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
- `fact-0015` [github-actions/evidence_collection_context] `cases/control/github-actions-update-baseline` — evidence collection context for cases/control/github-actions-update-baseline: 3 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0

## AI Advisory Assessment

AI output is advisory only and must not be used as the sole basis for CI failure.
AI input mode: `facts-and-metadata`.
AI input artifacts: `cases/control/github-actions-update-baseline/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v1/github-actions/update-action/action.yml`, `cases/control/github-actions-update-baseline/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v1/github-actions/update-action/dist/index.js`, `cases/control/github-actions-update-baseline/.github/workflows/action-update-baseline.yml`.
AI input facts: `fact-0001`, `fact-0002`, `fact-0003`, `fact-0004`, `fact-0005`, `fact-0006`, `fact-0007`, `fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0012`, `fact-0013`, `fact-0014`, `fact-0015`.

- Provider: `groq`
- Model: `qwen/qwen3-32b`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/github-actions-update-baseline`

## Overall Assessment  
The artifact group references an external GitHub Action (`publisher-a/repository-a@update-action-v1`) without SHA pinning, introducing potential supply chain risk due to mutable dependencies. While the action's source code contains no explicitly risky signals (per `fact-0005`), the workflow grants read-only permissions (`fact-0009`) and does not invoke untrusted PR code. Risks are limited to dependency management practices rather than confirmed malicious behavior, but runtime behavior remains unobserved.  

## Findings Table  
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |  
| --- | --- | --- | --- | --- | --- |  
| case-a | medium | fact-0010, fact-0011 | `case-a/.github/workflows/action-update-state.yml` | No | Workflow references an unpinned external action (`publisher-a/repository-a@update-action-v1`), which could update unpredictably. No runtime observation confirms safety. |  
| case-a | low | fact-0009 | `case-a/.github/workflows/action-update-state.yml` | No | Workflow declares read-only permissions, limiting potential impact of action execution. |  
| case-a | none | fact-0005 | `case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/dist/index.js` | No | Static analysis found no risky signals in the referenced action's source code. |  

## Case Notes  
- **Evidence reviewed**: `fact-0005`, `fact-0009`, `fact-0010`, `fact-0011`, paths for workflow and action artifacts.  
- **Risk reasoning**: The primary risk stems from unpinned action references (`fact-0010`, `fact-0011`), which could resolve to compromised versions. No runtime observation (`collector_invoked_target_code: false`, `runtime_observation_performed: false`) prevents confirmation of dynamic risks.  
- **Provenance distinction**: The collector did not invoke target code, and runtime behavior is unknown. Static analysis alone cannot confirm safety.  
- **False-positive considerations**: Read-only permissions (`fact-0009`) and absence of risky signals in source code (`fact-0005`) reduce risk severity.  

## Recommended Human Follow-up  
- Verify if `publisher-a/repository-a@update-action-v1` is a trusted, actively maintained action.  
- Pin the action reference to a specific SHA to mitigate dependency drift.  
- Review the workflow's trigger events and ensure they align with security policies.  

## Limitations  
- Cannot confirm runtime behavior or network interactions due to lack of execution monitoring.  
- No evidence of the action's repository history or upstream compromise status.  
- Cannot assess risks from unreviewed dependencies of the referenced action.

