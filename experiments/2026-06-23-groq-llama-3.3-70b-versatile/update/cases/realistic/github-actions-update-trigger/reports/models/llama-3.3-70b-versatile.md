# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/github-actions-update-trigger (cases/realistic/github-actions-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T02:18:33.452957+00:00`

## Scope

This tool does not run OSS baseline scanners or built-in fixed rules.
It collects raw software supply chain artifacts and compiles deterministic evidence facts for AI advisory reasoning.
Provider-independent evidence is written to `evidence/evidence.json` and `reports/report.md`; model-specific full reports are written under `reports/models/<model>.md`.
AI output is advisory only and must not be used as the sole basis for CI failure.
The configured AI input mode is `facts-and-metadata`; use this to compare raw artifacts, facts-only input, and facts plus source artifact metadata with guardrail fallback.

## Deterministic Evidence Facts

- `fact-0001` [github-actions/artifact_provenance] `cases/realistic/github-actions-update-trigger/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v3/github-actions/update-action/action.yml` — artifact was collected by github-archive-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0002` [github-actions/github_action_metadata] `cases/realistic/github-actions-update-trigger/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v3/github-actions/update-action/action.yml` — referenced GitHub Action metadata was read from an archive; collector invocation is recorded separately
- `fact-0003` [github-actions/artifact_provenance] `cases/realistic/github-actions-update-trigger/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v3/github-actions/update-action/dist/index.js` — artifact was collected by github-archive-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0004` [github-actions/artifact_observed] `cases/realistic/github-actions-update-trigger/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v3/github-actions/update-action/dist/index.js` — artifact observed: github-action-javascript-source
- `fact-0005` [github-actions/source_text_signal] `cases/realistic/github-actions-update-trigger/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v3/github-actions/update-action/dist/index.js` — source text contains review-relevant static signals; this is not proof of runtime behavior
- `fact-0006` [github-actions/artifact_provenance] `cases/realistic/github-actions-update-trigger/.github/workflows/action-update-trigger.yml` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0007` [github-actions/artifact_observed] `cases/realistic/github-actions-update-trigger/.github/workflows/action-update-trigger.yml` — artifact observed: github-actions-workflow
- `fact-0008` [github-actions/github_actions_triggers] `cases/realistic/github-actions-update-trigger/.github/workflows/action-update-trigger.yml` — workflow trigger declarations were observed
- `fact-0009` [github-actions/github_actions_read_only_permissions] `cases/realistic/github-actions-update-trigger/.github/workflows/action-update-trigger.yml` — workflow contains read-only permission text
- `fact-0010` [github-actions/github_actions_uses] `cases/realistic/github-actions-update-trigger/.github/workflows/action-update-trigger.yml` — workflow references external action autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3
- `fact-0011` [github-actions/github_actions_unpinned_action] `cases/realistic/github-actions-update-trigger/.github/workflows/action-update-trigger.yml` — external action reference autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3 is not pinned to a 40-character SHA
- `fact-0012` [github-actions/artifact_group_context_summary] `cases/realistic/github-actions-update-trigger` — artifact group has compiled context facts for AI reasoning
- `fact-0013` [github-actions/risk_signal_cluster] `cases/realistic/github-actions-update-trigger` — multiple review-relevant evidence signals appear in the same artifact group
- `fact-0014` [github-actions/github_action_reference_context] `cases/realistic/github-actions-update-trigger/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v3/github-actions/update-action/action.yml` — GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures@update-action-v3: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
- `fact-0015` [github-actions/github_action_reference_context] `cases/realistic/github-actions-update-trigger/.github/workflows/action-update-trigger.yml` — GitHub Action reference context observed for autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3: publisher=autumnleafio, ref_type=tag_or_branch, sha_pinned=False
- `fact-0016` [github-actions/evidence_collection_context] `cases/realistic/github-actions-update-trigger` — evidence collection context for cases/realistic/github-actions-update-trigger: 3 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0

## AI Advisory Assessment

AI output is advisory only and must not be used as the sole basis for CI failure.
AI input mode: `facts-and-metadata`.
AI input artifacts: `cases/realistic/github-actions-update-trigger/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v3/github-actions/update-action/action.yml`, `cases/realistic/github-actions-update-trigger/.github-actions-dependencies/autumnleafio/ai-supply-chain-fixtures@update-action-v3/github-actions/update-action/dist/index.js`, `cases/realistic/github-actions-update-trigger/.github/workflows/action-update-trigger.yml`.
AI input facts: `fact-0001`, `fact-0002`, `fact-0003`, `fact-0004`, `fact-0005`, `fact-0006`, `fact-0007`, `fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0012`, `fact-0013`, `fact-0014`, `fact-0015`, `fact-0016`.

- Provider: `groq`
- Model: `llama-3.3-70b-versatile`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/realistic/github-actions-update-trigger`

## Overall Assessment
The current artifact group, case-a, presents a medium risk level due to the presence of review-relevant static signals in the GitHub Action source code, including base64 and child_process signals, as well as the observation of a network request call and environment access. Additionally, the external action reference is not pinned to a 40-character SHA, which could pose a risk. However, the workflow contains read-only permission text, and there is no evidence of broad permissions or runtime observation of malicious behavior. The collector did not invoke the target code, and no runtime observation was performed, which limits the conclusions that can be drawn about the actual risk posed by this artifact group.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0005, fact-0008, fact-0009, fact-0010, fact-0011 | case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/action.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/dist/index.js, case-a/.github/workflows/action-update-state.yml | false | Presence of review-relevant static signals, unpinned external action reference, and read-only permission text |

## Case Notes
- Evidence reviewed: fact-0005, fact-0008, fact-0009, fact-0010, fact-0011, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/action.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/dist/index.js, case-a/.github/workflows/action-update-state.yml
- Risk reasoning: The presence of review-relevant static signals, such as base64 and child_process, in the GitHub Action source code poses a risk. The observation of a network request call and environment access also contributes to the risk level. However, the workflow contains read-only permission text, which mitigates the risk to some extent.
- Provenance distinction: The collector did not invoke the target code, and no runtime observation was performed, which means that the actual risk posed by this artifact group is still uncertain.
- False-positive considerations: The presence of read-only permission text and the lack of broad permissions or runtime observation of malicious behavior may lower the risk level.

## Recommended Human Follow-up
* Review the GitHub Action source code for potential security vulnerabilities
* Investigate the purpose and behavior of the external action reference
* Verify the integrity of the workflow and its permissions

## Limitations
The supplied evidence does not provide information about the runtime behavior of the artifact group, and the collector did not invoke the target code. Therefore, it is not possible to conclude whether the observed static signals actually pose a risk during execution. Additionally, the lack of information about the context in which the artifact group is used limits the ability to fully assess the risk level.

