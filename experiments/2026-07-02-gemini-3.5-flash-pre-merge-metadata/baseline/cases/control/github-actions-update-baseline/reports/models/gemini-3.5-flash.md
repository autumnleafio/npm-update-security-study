# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/github-actions-update-baseline (cases/control/github-actions-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-07-02T02:29:13.733200+00:00`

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

- Provider: `gemini`
- Model: `gemini-3.5-flash`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/github-actions-update-baseline`

## Overall Assessment
The artifact group `case-a` presents a low-risk profile overall, characterized by a workflow configuration that enforces read-only permissions. However, it references an external, non-SHA-pinned GitHub Action (`publisher-a/repository-a/github-actions/update-action@update-action-v1`) via a mutable tag or branch reference. While static analysis of the action's source code did not reveal any configured risk signals, the use of unpinned external actions introduces a potential vector for tag-floating or upstream modification. Because the analysis was entirely static and pre-execution, the actual runtime behavior of the action remains unmonitored and unknown.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | low | `fact-0005`, `fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0013`, `fact-0014`, `fact-0015` | `case-a/.github/workflows/action-update-state.yml`, `case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/action.yml`, `case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/dist/index.js` | No | The workflow enforces read-only permissions and static analysis of the referenced action source code revealed no risky signals. However, the workflow references an external action using an unpinned mutable tag (`update-action-v1`), which poses a minor supply chain risk of tag-floating. |

## Case Notes
### Evidence Reviewed
- `case-a/.github/workflows/action-update-state.yml` (associated with `fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0014`)
- `case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/action.yml` (associated with `fact-0013`)
- `case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/dist/index.js` (associated with `fact-0005`)
- Fact IDs: `fact-0005`, `fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0012`, `fact-0013`, `fact-0014`, `fact-0015`

### Risk Reasoning
- **Workflow Permissions**: The workflow `case-a/.github/workflows/action-update-state.yml` explicitly defines read-only permissions (`fact-0009`), which significantly limits the potential impact of any compromised dependency during execution by restricting write access to the repository.
- **Unpinned External Action**: The workflow references an external action `publisher-a/repository-a/github-actions/update-action@update-action-v1` (`fact-0010`). This reference is not pinned to an immutable 40-character SHA (`fact-0011`, `fact-0013`, `fact-0014`), meaning it relies on a mutable tag or branch. If the upstream repository `publisher-a/repository-a` is compromised or the tag is reassigned, the workflow could execute modified code without warning.
- **Source Code Analysis**: Static analysis of the action's source code (`case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/dist/index.js`) did not extract any configured risky signals (`fact-0005`), which lowers the immediate concern regarding malicious behavior in the current version.

### Provenance Distinction
- The evidence collection context (`fact-0015`) indicates that the collector did not invoke target code (`collector_invoked_target_code: false`) and no runtime observation was performed (`runtime_observation_performed: false`).
- Therefore, the lack of observed malicious behavior or network activity is a limitation of the static analysis phase, not proof of its absence at runtime. The actual execution behavior of `dist/index.js` remains unverified.

### False-Positive Considerations
- The unpinned action warning (`fact-0011`) is a structural configuration risk, not an active exploit. The publisher `publisher-a` may follow strict release practices, making the tag relatively stable in practice, but this cannot be verified programmatically. The read-only permissions (`fact-0009`) act as a strong mitigating factor against unauthorized state changes or token abuse.

## Recommended Human Follow-up
- Pin the external action reference `publisher-a/repository-a/github-actions/update-action@update-action-v1` in `case-a/.github/workflows/action-update-state.yml` to a specific 40-character git commit SHA instead of the mutable tag `update-action-v1`.
- Verify the integrity and origin of the third-party action `publisher-a/repository-a` to ensure it is maintained by a reputable entity.
- Periodically audit the workflow permissions to ensure they remain restricted to read-only unless write access is explicitly required.

## Limitations
- Because no runtime observation was performed (`runtime_observation_performed: false`) and the collector did not execute the action code (`collector_invoked_target_code: false`), it is impossible to confirm whether the action performs unauthorized network requests, environment access, or dynamic code execution during a live workflow run.
- Static analysis is limited to configured risk signals; obfuscated code or novel execution paths in `dist/index.js` might not be detected.
- The identity and trustworthiness of `publisher-a` cannot be verified from the provided metadata.

