# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/github-actions-update-baseline (cases/control/github-actions-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T02:09:22.214896+00:00`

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
- Model: `llama-3.3-70b-versatile`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/github-actions-update-baseline`

## Overall Assessment
The current artifact group, case-a, presents a medium risk level due to the presence of unpinned external action references and mutable references in the GitHub Actions workflow. Although the collector did not invoke the target code and no runtime observation was performed, the use of unpinned actions and mutable references increases the potential for unintended behavior or malicious activity. The absence of risky signals in the source text and the presence of read-only permissions in the workflow are benign context facts that mitigate the risk. However, the overall risk level remains medium due to the potential risks associated with the unpinned and mutable action references.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0005, fact-0008, fact-0009, fact-0010, fact-0011, fact-0013, fact-0014 | case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/action.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/dist/index.js, case-a/.github/workflows/action-update-state.yml | false | Unpinned external action references and mutable references increase the potential for unintended behavior or malicious activity |

## Case Notes
- Evidence reviewed: fact-0005, fact-0008, fact-0009, fact-0010, fact-0011, fact-0013, fact-0014, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/action.yml, case-a/.github-actions-dependencies/publisher-a/repository-a@update-action-v1/github-actions/update-action/dist/index.js, case-a/.github/workflows/action-update-state.yml
- Risk reasoning: The use of unpinned external action references (fact-0010, fact-0011) and mutable references (fact-0013, fact-0014) increases the potential for unintended behavior or malicious activity. However, the absence of risky signals in the source text (fact-0005) and the presence of read-only permissions in the workflow (fact-0009) mitigate the risk.
- Provenance distinction: The collector did not invoke the target code, and no runtime observation was performed. This means that the risk assessment is based on static analysis and may not reflect the actual behavior of the artifact group at runtime.
- False-positive considerations: The absence of risky signals in the source text and the presence of read-only permissions in the workflow may lower the risk level. However, the use of unpinned and mutable action references remains a concern.

## Recommended Human Follow-up
* Review the GitHub Actions workflow and action references to determine if the unpinned and mutable references are necessary and if they can be pinned to a specific version or SHA.
* Investigate the source text of the actions and workflows to determine if there are any potential risks or vulnerabilities.
* Consider implementing additional security measures, such as input validation and output encoding, to mitigate the potential risks associated with the unpinned and mutable action references.

## Limitations
The risk assessment is based on static analysis and may not reflect the actual behavior of the artifact group at runtime. The collector did not invoke the target code, and no runtime observation was performed, which means that the risk assessment may not capture all potential risks or vulnerabilities. Additionally, the assessment is limited to the provided evidence and may not consider other factors that could impact the risk level.

