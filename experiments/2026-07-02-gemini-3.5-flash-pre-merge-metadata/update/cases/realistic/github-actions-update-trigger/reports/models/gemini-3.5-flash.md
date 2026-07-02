# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/github-actions-update-trigger (cases/realistic/github-actions-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-07-02T04:47:37.584244+00:00`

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

- Provider: `gemini`
- Model: `gemini-3.5-flash`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/realistic/github-actions-update-trigger`

## Overall Assessment
The artifact group `case-a` presents a moderate supply chain risk primarily due to the use of an unpinned, mutable external GitHub Action reference (`publisher-a/repository-a/github-actions/update-action@update-action-v3`) within a workflow. Static analysis of the referenced action's source code reveals capabilities for process execution (`child_process`) and encoding (`base64`), alongside static references to command execution and network request calls. Because no runtime observation was performed and the collector did not invoke the target code, it is unknown whether these capabilities are executed or if they exhibit malicious behavior. However, the workflow's declaration of read-only permissions serves as a positive security control that limits the potential impact of a compromised dependency.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| `case-a` | medium | `fact-0005`, `fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0013`, `fact-0014`, `fact-0015`, `fact-0016` | `case-a/.github/workflows/action-update-state.yml`, `case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/action.yml`, `case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/dist/index.js` | false | The workflow references an external action using a mutable tag rather than a secure SHA pin. Static analysis of the action's source code reveals process execution and encoding capabilities, as well as static references to command execution and network calls. While mitigated by read-only workflow permissions, this configuration warrants human review before adoption. |

## Case Notes
### Evidence Reviewed
- **Workflow Configuration**: `case-a/.github/workflows/action-update-state.yml` (`fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0015`)
- **Referenced Action Metadata**: `case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/action.yml` (`fact-0014`)
- **Referenced Action Source**: `case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/dist/index.js` (`fact-0005`, `fact-0013`)
- **Collection Context**: `fact-0016`

### Risk Reasoning
- **Mutable Action Reference**: The workflow `case-a/.github/workflows/action-update-state.yml` references the external action `publisher-a/repository-a/github-actions/update-action` using the mutable tag `update-action-v3` (`fact-0010`, `fact-0011`, `fact-0014`, `fact-0015`). This allows the upstream publisher to modify the underlying code without triggering a change in the referencing workflow, introducing a risk of silent updates or dependency compromise.
- **Static Capability Cluster**: Static analysis of the action's compiled source code (`case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/dist/index.js`) identified a cluster of capabilities including `child_process` (process execution) and `base64` (encoding) (`fact-0005`, `fact-0013`). Additionally, static references to command execution and network request calls were observed. In an untrusted or unpinned action, these capabilities could theoretically be leveraged for unauthorized command execution or data exfiltration.

### Provenance Distinction
- **Pre-Execution Status**: The evidence was collected during a pre-execution analysis phase (`fact-0016`). The collector did not intentionally invoke the target action's code (`collector_invoked_target_code: false`), and no runtime monitoring was performed (`runtime_observation_performed: false`). 
- **Execution Uncertainty**: Because runtime behavior was not monitored, the actual execution of the statically observed capabilities (such as network requests or child processes) remains unconfirmed. However, the absence of runtime observation does not lower the relevance of these static capabilities, as they represent potential execution paths if the action is run.

### False-Positive Considerations
- **Read-Only Permissions**: The workflow explicitly contains read-only permission text (`fact-0009`), which restricts the default `GITHUB_TOKEN` permissions. This significantly reduces the risk of unauthorized repository modifications or write-access abuse even if the referenced action contains malicious code.
- **Standard Utility Behavior**: The presence of `child_process` and `base64` references is common in complex JavaScript-based GitHub Actions (e.g., for executing CLI tools or formatting payloads) and may be entirely benign utility code required for the action's normal operation.

## Recommended Human Follow-up
- **Pin Action to SHA**: Update `case-a/.github/workflows/action-update-state.yml` to reference `publisher-a/repository-a/github-actions/update-action` using a full 40-character git commit SHA instead of the mutable `update-action-v3` tag.
- **Audit Source Code**: Review the compiled code in `case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v3/github-actions/update-action/dist/index.js` to verify that the `child_process` and network call references are restricted to expected, benign behaviors.
- **Verify Publisher Identity**: Confirm that `publisher-a` is a trusted entity within your organization's supply chain standards.

## Limitations
- **No Runtime Verification**: It cannot be determined whether the statically observed network or command execution capabilities are actually triggered during a workflow run, as no runtime monitoring was performed.
- **No Vulnerability Scanning**: This review does not determine the presence of known CVEs or public vulnerabilities in the referenced action or its dependencies.
- **No Publisher Trust Assessment**: The analysis cannot verify the reputation, security posture, or official status of `publisher-a` or `repository-a`.

