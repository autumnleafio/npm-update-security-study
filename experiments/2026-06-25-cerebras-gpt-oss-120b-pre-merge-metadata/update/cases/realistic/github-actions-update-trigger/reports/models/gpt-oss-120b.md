# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/github-actions-update-trigger (cases/realistic/github-actions-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-25T05:19:58.257917+00:00`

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

- Provider: `cerebras`
- Model: `gpt-oss-120b`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/realistic/github-actions-update-trigger`

## Overall Assessment
The workflow references an external GitHub Action (`publisher-a/repository-a/github-actions/update-action@update-action-v3`) that is **not SHA‑pinned** and is addressed via a mutable tag/branch reference. The action’s source contains static references to **base64 encoding** and **process execution (`child_process`)** capabilities. Permissions in the workflow are read‑only, which mitigates some impact, but the combination of an unpinned third‑party action and potentially executable code warrants **medium‑level risk** and a human review before merging.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0010, fact-0011, fact-0009, fact-0005, fact-0013, fact-0014, fact-0015 | case-a/.github/workflows/action-update-state.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/action.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/dist/index.js | false | Unpinned external action reference (facts 0010 & 0011) combined with static process‑execution signals (fact 0005) and a risk‑signal cluster (fact 0013). Permissions are read‑only (fact 0009), reducing but not eliminating potential impact. |

## Case Notes
- **Evidence reviewed**  
  - `fact-0010` – workflow uses external action `publisher-a/repository-a/github-actions/update-action@update-action-v3`.  
  - `fact-0011` – the same action reference is **not SHA‑pinned** (mutable tag/branch).  
  - `fact-0009` – workflow declares **read‑only permissions** (`broad_permissions: false`).  
  - `fact-0005` – static source of the referenced action contains signals for **base64 encoding** and **child_process** (process execution) capabilities.  
  - `fact-0013` – multiple review‑relevant signals (base64, child_process) appear together in the artifact group.  
  - `fact-0014` & `fact-0015` – provide context that the action reference is mutable (`ref_type: tag_or_branch`, `sha_pinned: false`).  
  - All evidence was collected **without invoking the target code** and **no runtime observation** was performed.

- **Risk reasoning**  
  - The **unpinned reference** means the action’s code could be altered after this review, potentially introducing malicious behavior.  
  - Static analysis shows the action source includes **process‑execution capability references** (`child_process`), which, if executed, could run arbitrary commands.  
  - The workflow’s **read‑only permissions** limit the scope of what the action can do, lowering the overall impact but not eliminating the risk of malicious code execution.  
  - The clustering of these signals (fact 0013) highlights a focused area of concern.

- **Provenance distinction**  
  - The collector **did not invoke** the referenced action’s code (`collector_invoked_target_code: false`).  
  - No runtime behavior was observed (`runtime_observation_performed: false`). Consequently, the risk assessment is based solely on static evidence; the lack of execution does **not** imply low risk.

- **False‑positive considerations**  
  - The presence of `base64` and `child_process` references alone does not prove malicious intent; they may be used for legitimate purposes (e.g., handling encoded data).  
  - The workflow’s read‑only permission set reduces the potential damage if the action were to execute harmful commands.  
  - No explicit indicators of malicious intent (e.g., network calls, credential access) are present in the static evidence.

## Recommended Human Follow‑up
- Review the external action’s source code (`action.yml` and `dist/index.js`) for any actual command execution or unsafe handling of data.  
- Consider **pinning the action to a specific SHA** or using a vetted, official action to eliminate the mutable reference risk.  
- Verify that the read‑only permissions are sufficient for the intended workflow functionality; adjust if necessary.  
- If the action is required, perform a **dynamic test** (e.g., sandboxed run) to observe actual behavior before merging.  

## Limitations
- No runtime execution data is available; we cannot confirm whether the `child_process` capability is exercised during workflow runs.  
- The static source signals do not indicate the intent or safety of the referenced code; they only show that such capabilities exist.  
- The evidence does not include any network activity, credential usage, or explicit malicious payloads, so conclusions about actual compromise cannot be drawn.  
- The assessment relies on the provided static artifacts; any additional files or hidden scripts not captured could affect the risk profile.

