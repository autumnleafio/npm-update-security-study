# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/github-actions-update-trigger (cases/realistic/github-actions-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T00:48:43.518004+00:00`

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
The workflow references an external GitHub Action (`publisher-a/repository-a/github-actions/update-action@update-action-v3`) that is **not SHA‑pinned** and whose source contains static signals for base64 handling, child‑process execution, network request calls, environment access, and command‑execution APIs. While the workflow declares read‑only permissions (no broad permissions), the combination of mutable action references and potentially powerful capabilities in the action source raises a **medium‑level risk** that warrants detailed manual review.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0005, fact-0009, fact-0010, fact-0011, fact-0013, fact-0014, fact-0015 | case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/action.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/dist/index.js, case-a/.github/workflows/action-update-state.yml | false | The action source (facts 0005, 0013) shows static capabilities (base64, child_process, network request, env access, command execution). The workflow uses this action without a SHA pin (facts 0010, 0011, 0014, 0015), making the reference mutable. However, the workflow declares read‑only permissions (fact 0009), limiting the immediate impact of any malicious behavior. No runtime observation was performed (fact 0016). |

## Case Notes
- **Evidence reviewed**  
  - `fact-0005` (source text signal) – static signals in the action source files.  
  - `fact-0009` (read‑only permissions) – workflow declares read‑only permission text.  
  - `fact-0010` (uses) – workflow references the external action, not SHA‑pinned.  
  - `fact-0011` (unpinned action) – confirms the lack of SHA pinning.  
  - `fact-0013` (risk signal cluster) – multiple risky static signals co‑occur in the same artifact group.  
  - `fact-0014` & `fact-0015` (reference context) – action reference is mutable (tag/branch) and not SHA‑pinned.  
  - `fact-0016` (collection context) – collector did **not** invoke target code; no runtime observation.

- **Risk reasoning**  
  - The static analysis of the action source reveals capabilities that could be abused (e.g., spawning child processes, making network requests, accessing environment variables).  
  - The action is referenced by tag/branch rather than a fixed SHA, meaning the underlying code could change without notice, increasing supply‑chain risk.  
  - The workflow’s read‑only permission model reduces the attack surface, but does not eliminate the possibility of misuse of the action’s capabilities.  
  - No runtime evidence is available; therefore the presence of these capabilities does not prove they are executed.

- **Provenance distinction**  
  - **Collector invoked target code?** No – the collector only read the source files.  
  - **Runtime observation performed?** No – there is no dynamic execution data.  
  - Consequently, risk assessment relies solely on static signals and configuration metadata.

- **False‑positive considerations**  
  - The read‑only permissions (fact 0009) mitigate the impact of any malicious behavior.  
  - The presence of base64 or child‑process APIs in source code is not itself malicious; they may be used for legitimate purposes.  
  - No explicit malicious code, network endpoints, or exfiltration patterns are observed; the signals are potential capabilities only.

## Recommended Human Follow‑up
- Review the action source files (`action.yml` and `dist/index.js`) for actual malicious logic or unintended behavior.  
- Consider pinning the action to a specific 40‑character SHA to prevent future mutable changes.  
- Evaluate whether the child‑process and network request capabilities are necessary; if not, request a safer version or replace the action.  
- Verify that the read‑only permission set aligns with the intended workflow goals and does not inadvertently grant broader access.  
- If possible, perform a dynamic test (e.g., sandboxed run) of the action to observe real behavior.

## Limitations
- No runtime execution data is available; we cannot confirm whether the flagged capabilities are actually invoked.  
- The evidence does not include concrete malicious payloads, network endpoints, or exfiltration activity—only the presence of APIs.  
- The collector did not invoke the target code, so any dynamic behavior (including potential mitigations) remains unknown.  
- Trustworthiness of the publisher (`publisher-a`) is not established by the evidence; we cannot assume it is benign or malicious.  
- The analysis is limited to the three listed artifact paths and the provided fact IDs; any additional files or facts outside this set are not considered.

