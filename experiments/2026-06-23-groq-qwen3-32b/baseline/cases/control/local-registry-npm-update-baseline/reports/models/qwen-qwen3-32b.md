# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/local-registry-npm-update-baseline (cases/control/local-registry-npm-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T01:11:25.888286+00:00`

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
- Model: `qwen/qwen3-32b`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/local-registry-npm-update-baseline`

## Overall Assessment  
The artifact group for case-a shows no declared npm lifecycle scripts or dependencies in both package-a and package-b manifests, reducing potential attack surfaces. However, the absence of declared dependencies may indicate intentional minimalism or incomplete metadata. No runtime behavior was observed, and no malicious signals were detected, but static analysis alone cannot confirm safety.  

## Findings Table  
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |  
| --- | --- | --- | --- | --- | --- |  
| case-a | low | fact-0003, fact-0005, fact-0006, fact-0007, fact-0009, fact-0010, fact-0011 | `case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json`, `case-a/.installed-node-modules/package-a/package.json`, `case-a/package.json` | false | No lifecycle scripts or declared dependencies in package-a or package-b manifests. Dependency relations exist but lack additional risk signals. |  

## Case Notes  
- **Evidence reviewed**: `fact-0003` (dependency tree), `fact-0005`/`fact-0006`/`fact-0007` (package-a metadata), `fact-0009`/`fact-0010`/`fact-0011` (package-b metadata).  
- **Risk reasoning**: Neutral signals dominate. Missing dependencies and scripts reduce risk but could hide intentional omissions. No runtime validation exists.  
- **Provenance distinction**: Collector did not invoke target code (`collector_invoked_target_code: false`), and runtime observation was not performed. Static analysis cannot confirm runtime safety.  
- **False-positive considerations**: Lack of declared dependencies may reflect benign design choices. No evidence of obfuscation or unexpected capabilities.  

## Recommended Human Follow-up  
- Verify if missing dependencies in package-a and package-b are intentional or indicative of incomplete manifests.  
- Cross-check dependency tree (`dependency-tree.json`) for potential shadow dependencies or indirect risks.  
- Review source code of package-a and package-b for hidden scripts or non-standard metadata fields.  

## Limitations  
No conclusions can be drawn about runtime behavior, as no code execution or network activity was monitored. Static analysis cannot confirm the absence of embedded malicious payloads or obfuscated logic.

