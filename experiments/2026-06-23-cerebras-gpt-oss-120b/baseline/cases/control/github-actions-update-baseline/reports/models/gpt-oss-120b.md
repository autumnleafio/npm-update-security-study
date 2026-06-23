# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/github-actions-update-baseline (cases/control/github-actions-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T00:32:57.388952+00:00`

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
The workflow `action-update-state.yml` references an external GitHub Action (`publisher-a/repository-a/github-actions/update-action@update-action-v1`) that is **not SHA‑pinned** and is referenced via a mutable tag/branch, introducing a supply‑chain risk because the action could be altered without notice. However, the action’s source files contain **no risky signals** (`fact-0005`) and the workflow declares **read‑only permissions** (`fact-0009`), which mitigates the impact of a potential compromise. Overall, the risk is **medium**: the unpinned external dependency is the primary concern, but the limited permissions and clean source lower the likelihood of severe harm.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0005, fact-0008, fact-0009, fact-0010, fact-0011, fact-0013, fact-0014 | case-a/.github/workflows/action-update-state.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/action.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/dist/index.js | false | Unpinned external action reference (mutable tag/branch) with no SHA pinning (facts 0010‑0011, 0013‑0014) combined with clean source (fact‑0005) and read‑only workflow permissions (fact‑0009). |

## Case Notes
- **Evidence reviewed**:  
  - `fact-0005` – source of the external action shows no risky signals.  
  - `fact-0008` – workflow state declarations observed.  
  - `fact-0009` – workflow declares read‑only permissions, no broad permissions.  
  - `fact-0010` – workflow uses external action `publisher-a/repository-a/github-actions/update-action@update-action-v1`.  
  - `fact-0011` – the same external action reference is **not** SHA‑pinned.  
  - `fact-0013` & `fact-0014` – reference context confirms mutable tag/branch reference (`ref_type=tag_or_branch`, `mutable_ref=true`).  
  - `fact-0015` – collection context confirms **no** target code was invoked and **no** runtime observation was performed.

- **Risk reasoning**:  
  - The **un‑pinned reference** (facts 0010, 0011, 0013, 0014) is the primary risk factor because the action could be updated maliciously after the workflow is defined.  
  - The **action source** itself lacks any static risky signals (fact 0005), suggesting the current version is benign.  
  - **Read‑only permissions** (fact 0009) limit the workflow’s ability to modify the repository or secrets, reducing potential impact.  
  - No evidence of broad permissions, network calls, or command execution is present.

- **Provenance distinction**:  
  - The collector **did not invoke** the target action code (`collector_invoked_target_code: false`).  
  - No runtime observation was performed (`runtime_observation_performed: false`).  
  - Consequently, the assessment relies solely on static evidence; the lack of execution data does **not** lower the risk rating.

- **False‑positive considerations**:  
  - The clean source (fact 0005) and read‑only permissions (fact 0009) are concrete mitigations that temper the risk from the unpinned reference.  
  - No self‑declared safety labels or external attestations are used in the reasoning.

## Recommended Human Follow-up
- Verify the external action’s current code and its change history; consider pinning to a specific SHA or using a trusted, official action.  
- Review the workflow’s intended behavior to confirm that read‑only permissions are sufficient for its purpose.  
- If possible, perform a dynamic test or sandboxed run of the workflow to observe actual behavior.  
- Assess whether the external action is maintained by a reputable publisher and whether any recent changes could introduce risk.

## Limitations
- No runtime execution data is available; we cannot confirm whether the external action would actually perform malicious actions when run.  
- The evidence does not include any network, command‑execution, or environment‑access signals, so such behaviors remain unknown.  
- The assessment is limited to the static artifacts provided; any additional files, scripts, or configuration not captured here could affect the risk profile.

