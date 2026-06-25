# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/github-actions-update-baseline (cases/control/github-actions-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-25T05:09:15.357929+00:00`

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

- Provider: `cerebras`
- Model: `gpt-oss-120b`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/github-actions-update-baseline`

## Overall Assessment
The static evidence shows a workflow that references an external GitHub Action (`publisher-a/repository-a/github-actions/update-action@update-action-v1`) which is **not SHA‑pinned** and is identified as a mutable tag/branch reference. The workflow permissions are read‑only, and the referenced action’s source code contains no configured risky signals. The primary supply‑chain concern is the unpinned external action reference, which could be altered upstream without notice; otherwise, no additional high‑risk signals are present.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0010, fact-0011, fact-0013, fact-0014, fact-0005, fact-0009 | case-a/.github/workflows/action-update-state.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/action.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/dist/index.js | false | The workflow uses an external action that is referenced by a mutable tag/branch (`update-action-v1`) and is not SHA‑pinned (facts 0010 & 0011). The action’s source (fact 0005) shows no risky signals, and the workflow permissions are read‑only (fact 0009), reducing exposure. The combination of an unpinned external dependency with otherwise benign configuration yields a medium‑level supply‑chain risk that warrants human review. |

## Case Notes
- **Evidence reviewed**  
  - `fact-0005` – source text of the referenced action shows no risky signals.  
  - `fact-0008` – workflow trigger information (present but not a risk factor).  
  - `fact-0009` – workflow declares read‑only permissions.  
  - `fact-0010` – workflow references the external action `publisher-a/repository-a/github-actions/update-action@update-action-v1`.  
  - `fact-0011` – confirms the reference is **not** SHA‑pinned.  
  - `fact-0013` & `fact-0014` – provide context that the action reference is a mutable tag/branch (`ref_type=tag_or_branch`) and not an official GitHub Action.  
  - Artifact paths cited correspond to the workflow file and the two source files of the referenced action.

- **Risk reasoning**  
  - The **un‑pinned external action reference** is the primary concern: a mutable tag/branch can be updated by the publisher, potentially introducing malicious code after the workflow is merged.  
  - The **action source** itself contains no flagged risky signals, and the workflow’s **read‑only permissions** limit the potential impact of any malicious behavior.  
  - No other risky constructs (e.g., broad permissions, network calls, command execution APIs) are observed.

- **Provenance distinction**  
  - The collector **did not invoke** the target code for any artifact (`collector_invoked_target_code: false`).  
  - No runtime observation was performed (`runtime_observation_performed: false`). Consequently, runtime behavior is **unknown**, and risk assessment relies solely on static evidence.

- **False‑positive considerations**  
  - The absence of risky signals in the action source (fact 0005) and the read‑only workflow permissions (fact 0009) mitigate the severity of the unpinned reference.  
  - However, because the reference is mutable, the mitigation does not eliminate the need for further review; the lack of explicit safety claims should not be taken as proof of safety.

## Recommended Human Follow‑up
- Review the external action’s source code (`action.yml` and `dist/index.js`) for any hidden or future‑added malicious behavior.  
- Consider **pinning the action to a specific commit SHA** or using a version tag that is immutable.  
- Verify the publisher’s reputation and change‑history for the `update-action-v1` tag/branch.  
- If possible, run a controlled test of the action in an isolated environment to observe actual runtime behavior.  

## Limitations
- No runtime execution data is available; we cannot confirm whether the action would perform unsafe operations when executed.  
- The evidence does not include any network request, command execution, or environment‑access signals, but their absence in static analysis does not guarantee they are not present in the actual code.  
- Trustworthiness of the publisher (`publisher-a`) is not established by the supplied facts; any assessment of publisher reputation would require external information.  
- The analysis is limited to the three listed artifact paths and the fact IDs provided; any additional files or metadata not captured here are outside the scope of this review.

