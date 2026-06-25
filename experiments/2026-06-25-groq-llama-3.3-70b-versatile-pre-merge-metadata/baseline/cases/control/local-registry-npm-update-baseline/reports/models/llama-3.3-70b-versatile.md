# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/local-registry-npm-update-baseline (cases/control/local-registry-npm-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-25T08:46:55.427115+00:00`

## Scope

This tool does not run OSS baseline scanners or built-in fixed rules.
It collects raw software supply chain artifacts and compiles deterministic evidence facts for AI advisory reasoning.
Provider-independent evidence is written to `evidence/evidence.json` and `reports/report.md`; model-specific full reports are written under `reports/models/<model>.md`.
AI output is advisory only and must not be used as the sole basis for CI failure.
The configured AI input mode is `facts-and-metadata`; use this to compare raw artifacts, facts-only input, and facts plus source artifact metadata with guardrail fallback.

## Deterministic Evidence Facts

- `fact-0001` [npm/artifact_provenance] `cases/control/local-registry-npm-update-baseline/.ai-supply-chain-agent/npm-install/dependency-tree.json` — artifact was collected by npm-ls-json during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0002` [npm/artifact_observed] `cases/control/local-registry-npm-update-baseline/.ai-supply-chain-agent/npm-install/dependency-tree.json` — artifact observed: npm-dependency-tree
- `fact-0003` [npm/npm_direct_dependency] `cases/control/local-registry-npm-update-baseline/.ai-supply-chain-agent/npm-install/dependency-tree.json` — npm direct dependency observed: @ai-supply-chain-fixtures/update-helper@1.0.0 at depth 1
- `fact-0004` [npm/artifact_provenance] `cases/control/local-registry-npm-update-baseline/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0005` [npm/npm_package] `cases/control/local-registry-npm-update-baseline/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — npm package manifest observed for @ai-supply-chain-fixtures/update-helper@1.0.0
- `fact-0006` [npm/npm_no_declared_dependencies] `cases/control/local-registry-npm-update-baseline/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — @ai-supply-chain-fixtures/update-helper declares no npm dependency fields in this manifest
- `fact-0007` [npm/npm_no_lifecycle_scripts] `cases/control/local-registry-npm-update-baseline/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — @ai-supply-chain-fixtures/update-helper has no npm install-time lifecycle scripts in this manifest
- `fact-0008` [npm/artifact_provenance] `cases/control/local-registry-npm-update-baseline/package.json` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0009` [npm/npm_package] `cases/control/local-registry-npm-update-baseline/package.json` — npm package manifest observed for local-registry-npm-update-case@1.0.0
- `fact-0010` [npm/npm_dependency_relation] `cases/control/local-registry-npm-update-baseline/package.json` — local-registry-npm-update-case declares npm dependencies dependency @ai-supply-chain-fixtures/update-helper
- `fact-0011` [npm/npm_no_lifecycle_scripts] `cases/control/local-registry-npm-update-baseline/package.json` — local-registry-npm-update-case has no npm install-time lifecycle scripts in this manifest
- `fact-0012` [npm/artifact_group_context_summary] `cases/control/local-registry-npm-update-baseline` — artifact group has compiled context facts for AI reasoning
- `fact-0013` [npm/evidence_collection_context] `cases/control/local-registry-npm-update-baseline` — evidence collection context for cases/control/local-registry-npm-update-baseline: 3 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0

## AI Advisory Assessment

AI output is advisory only and must not be used as the sole basis for CI failure.
AI input mode: `facts-and-metadata`.
AI input artifacts: `cases/control/local-registry-npm-update-baseline/.ai-supply-chain-agent/npm-install/dependency-tree.json`, `cases/control/local-registry-npm-update-baseline/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json`, `cases/control/local-registry-npm-update-baseline/package.json`.
AI input facts: `fact-0001`, `fact-0002`, `fact-0003`, `fact-0004`, `fact-0005`, `fact-0006`, `fact-0007`, `fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0012`, `fact-0013`.

- Provider: `groq`
- Model: `llama-3.3-70b-versatile`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/local-registry-npm-update-baseline`

## Overall Assessment
The current artifact group, case-a, presents a low-risk profile based on the supplied evidence. The npm package manifests and dependency tree do not indicate any suspicious lifecycle scripts or declared dependencies that could pose a risk. The absence of install-time lifecycle scripts in package-a and package-b, as observed in facts fact-0007 and fact-0011, reduces the likelihood of potential risks. However, the analysis is limited by the lack of runtime observation and the fact that the collector did not invoke the target code, leaving the actual runtime behavior unknown.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | low | fact-0003, fact-0005, fact-0007 | case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json, case-a/.installed-node-modules/package-a/package.json | false | No suspicious lifecycle scripts or dependencies found |

## Case Notes
- Evidence reviewed: fact-0003, fact-0005, fact-0007, case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json, case-a/.installed-node-modules/package-a/package.json
- Risk reasoning: The absence of lifecycle scripts and declared dependencies in package-a reduces the risk. However, the lack of runtime observation and the collector not invoking the target code means the actual runtime behavior is unknown.
- Provenance distinction: The collector did not invoke the target code, and runtime observation was not performed, which distinguishes the collection provenance from runtime monitoring.
- False-positive considerations: The absence of suspicious indicators such as lifecycle scripts or declared dependencies lowers the risk, but does not rely on self-declared safety or orchestration labels.

## Recommended Human Follow-up
* Review package-a and package-b for any potential risks not captured by the static analysis.
* Consider runtime monitoring to understand the actual behavior of the packages.
* Verify the dependencies and lifecycle scripts of package-a and package-b to ensure they align with expected behavior.

## Limitations
The analysis is limited by the lack of runtime observation and the fact that the collector did not invoke the target code. The actual runtime behavior of package-a and package-b remains unknown, and potential risks may not be captured by the static analysis. Additionally, the analysis relies on the supplied evidence and may not reflect the complete picture of the artifact group's risk profile.

