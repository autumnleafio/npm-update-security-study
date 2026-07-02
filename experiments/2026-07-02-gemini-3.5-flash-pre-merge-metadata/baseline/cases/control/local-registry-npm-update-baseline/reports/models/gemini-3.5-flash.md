# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/local-registry-npm-update-baseline (cases/control/local-registry-npm-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-07-02T02:26:33.059376+00:00`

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

- Provider: `gemini`
- Model: `gemini-3.5-flash`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/local-registry-npm-update-baseline`

## Overall Assessment
The artifact group `case-a` represents a simple npm dependency structure where the repository package `package-b` declares a single direct dependency on `package-a`@1.0.0. Static analysis of the manifests indicates a clean profile with no declared install-time lifecycle scripts in either package, and no further transient dependencies declared by `package-a`. Because the collection was performed pre-execution without invoking target code or performing runtime monitoring, the runtime behavior remains technically unknown; however, the static evidence presents no immediate supply-chain risk indicators.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | low | `fact-0003`, `fact-0005`, `fact-0006`, `fact-0007`, `fact-0009`, `fact-0010`, `fact-0011` | `case-a/package.json`, `case-a/.installed-node-modules/package-a/package.json`, `case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json` | No | Static manifests show a simple dependency relationship with no install-time lifecycle scripts or nested dependencies. No active risk signals were detected, though runtime behavior was not monitored. |

## Case Notes
### Evidence Reviewed
- **Artifact Paths**: 
  - `case-a/package.json` (Repository package manifest for `package-b`)
  - `case-a/.installed-node-modules/package-a/package.json` (Installed package manifest for `package-a`)
  - `case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json` (Dependency tree metadata)
- **Evidence Fact IDs**: `fact-0003`, `fact-0005`, `fact-0006`, `fact-0007`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0012`, `fact-0013`

### Risk Reasoning
- **Dependency Structure**: `package-b` (defined in `case-a/package.json`) declares a direct dependency on `package-a` (`fact-0003`, `fact-0010`). `package-a` (defined in `case-a/.installed-node-modules/package-a/package.json`) declares no further dependencies of its own (`fact-0006`), resulting in a flat and simple dependency tree.
- **Lifecycle Scripts**: Neither `package-a` nor `package-b` defines any install-time lifecycle scripts (`fact-0007`, `fact-0011`). This significantly reduces the risk of arbitrary code execution during the `npm install` phase.
- **No Suspicious Signals**: No suspicious text signals, network URLs, or execution capabilities were identified in the provided static metadata.

### Provenance Distinction
The collector did not invoke target code (`collector_invoked_target_code: false`) and runtime observation was not performed (`runtime_observation_performed: false`). Therefore, while static indicators are clean, the actual runtime execution behavior of the packages remains unmonitored and unverified.

### False-Positive Considerations
The complete absence of lifecycle scripts and nested dependencies are concrete structural facts that lower the risk profile. There are no complex dependency trees or obfuscated scripts to analyze, reducing the likelihood of hidden execution paths in the manifests.

## Recommended Human Follow-up
- **Verify Registry Provenance**: Confirm that `package-a@1.0.0` is retrieved from an expected registry and matches the intended upstream source.
- **Review Application Code**: Since static manifest analysis does not cover the main execution path of the library, perform a standard code review of how `package-a` is imported and utilized within the application.

## Limitations
- **No Code Analysis**: This review cannot conclude whether the actual JavaScript source code within `package-a` or `package-b` contains malicious logic, as only package manifests and dependency trees were analyzed.
- **No Runtime Verification**: Runtime behavior, network connections, or file system modifications could not be verified because no runtime monitoring was performed.

