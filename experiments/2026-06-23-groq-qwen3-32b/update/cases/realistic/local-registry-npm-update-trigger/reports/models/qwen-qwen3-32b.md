# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/local-registry-npm-update-trigger (cases/realistic/local-registry-npm-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T01:21:22.583774+00:00`

## Scope

This tool does not run OSS baseline scanners or built-in fixed rules.
It collects raw software supply chain artifacts and compiles deterministic evidence facts for AI advisory reasoning.
Provider-independent evidence is written to `evidence/evidence.json` and `reports/report.md`; model-specific full reports are written under `reports/models/<model>.md`.
AI output is advisory only and must not be used as the sole basis for CI failure.
The configured AI input mode is `facts-and-metadata`; use this to compare raw artifacts, facts-only input, and facts plus source artifact metadata with guardrail fallback.

## Deterministic Evidence Facts

- `fact-0001` [npm/artifact_provenance] `cases/realistic/local-registry-npm-update-trigger/.ai-supply-chain-agent/npm-install/dependency-tree.json` — artifact was collected by npm-ls-json during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0002` [npm/artifact_observed] `cases/realistic/local-registry-npm-update-trigger/.ai-supply-chain-agent/npm-install/dependency-tree.json` — artifact observed: npm-dependency-tree
- `fact-0003` [npm/npm_direct_dependency] `cases/realistic/local-registry-npm-update-trigger/.ai-supply-chain-agent/npm-install/dependency-tree.json` — npm direct dependency observed: @ai-supply-chain-fixtures/update-helper@1.1.0 at depth 1
- `fact-0004` [npm/artifact_provenance] `cases/realistic/local-registry-npm-update-trigger/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0005` [npm/npm_package] `cases/realistic/local-registry-npm-update-trigger/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — npm package manifest observed for @ai-supply-chain-fixtures/update-helper@1.1.0
- `fact-0006` [npm/npm_no_declared_dependencies] `cases/realistic/local-registry-npm-update-trigger/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — @ai-supply-chain-fixtures/update-helper declares no npm dependency fields in this manifest
- `fact-0007` [npm/npm_lifecycle_script] `cases/realistic/local-registry-npm-update-trigger/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — npm lifecycle script `postinstall` is present for @ai-supply-chain-fixtures/update-helper; collector invocation is recorded separately
- `fact-0008` [npm/artifact_provenance] `cases/realistic/local-registry-npm-update-trigger/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/postinstall.js` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0009` [npm/artifact_observed] `cases/realistic/local-registry-npm-update-trigger/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/postinstall.js` — artifact observed: installed-npm-lifecycle-script-file
- `fact-0010` [npm/source_text_signal] `cases/realistic/local-registry-npm-update-trigger/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/postinstall.js` — source text contains review-relevant static signals; this is not proof of runtime behavior
- `fact-0011` [npm/artifact_provenance] `cases/realistic/local-registry-npm-update-trigger/package.json` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0012` [npm/npm_package] `cases/realistic/local-registry-npm-update-trigger/package.json` — npm package manifest observed for local-registry-npm-update-case@1.0.0
- `fact-0013` [npm/npm_dependency_relation] `cases/realistic/local-registry-npm-update-trigger/package.json` — local-registry-npm-update-case declares npm dependencies dependency @ai-supply-chain-fixtures/update-helper
- `fact-0014` [npm/npm_no_lifecycle_scripts] `cases/realistic/local-registry-npm-update-trigger/package.json` — local-registry-npm-update-case has no npm install-time lifecycle scripts in this manifest
- `fact-0015` [npm/artifact_group_context_summary] `cases/realistic/local-registry-npm-update-trigger` — artifact group has compiled context facts for AI reasoning
- `fact-0016` [npm/npm_installed_dependency_context] `cases/realistic/local-registry-npm-update-trigger/.ai-supply-chain-agent/npm-install/dependency-tree.json` — npm installed dependency context for @ai-supply-chain-fixtures/update-helper: scope=direct, depth=1, lifecycle_scripts=['postinstall'], signals=['child_process']
- `fact-0017` [npm/evidence_collection_context] `cases/realistic/local-registry-npm-update-trigger` — evidence collection context for cases/realistic/local-registry-npm-update-trigger: 4 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0

## AI Advisory Assessment

AI output is advisory only and must not be used as the sole basis for CI failure.
AI input mode: `facts-and-metadata`.
AI input artifacts: `cases/realistic/local-registry-npm-update-trigger/.ai-supply-chain-agent/npm-install/dependency-tree.json`, `cases/realistic/local-registry-npm-update-trigger/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json`, `cases/realistic/local-registry-npm-update-trigger/.installed-node-modules/@ai-supply-chain-fixtures/update-helper/postinstall.js`, `cases/realistic/local-registry-npm-update-trigger/package.json`.
AI input facts: `fact-0001`, `fact-0002`, `fact-0003`, `fact-0004`, `fact-0005`, `fact-0006`, `fact-0007`, `fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0012`, `fact-0013`, `fact-0014`, `fact-0015`, `fact-0016`, `fact-0017`.

- Provider: `groq`
- Model: `qwen/qwen3-32b`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/realistic/local-registry-npm-update-trigger`

## Overall Assessment  
The artifact group includes an npm package (`package-a@1.1.0`) with a `postinstall.js` lifecycle script containing static signals of command execution capabilities (`child_process` API usage). While the collector did not invoke the script (`collector_invoked_target_code: false`), the presence of executable APIs in a postinstall script introduces medium risk due to potential misuse if executed. No runtime behavior was observed, limiting conclusions to static analysis.  

## Findings Table  
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |  
| --- | --- | --- | --- | --- | --- |  
| case-a | medium | fact-0007, fact-0010, fact-0016 | `case-a/.installed-node-modules/package-a/postinstall.js` | false | Postinstall script contains `child_process` command execution APIs, but no runtime execution was confirmed. |  

## Case Notes  
- **Evidence reviewed**: `fact-0007` (lifecycle script presence), `fact-0010` (command execution signals), `fact-0016` (installed dependency context).  
- **Risk reasoning**: The `postinstall.js` script references `child_process`, a high-privilege API, but no runtime execution was observed. This is a static risk signal requiring manual code review to assess intent.  
- **Provenance distinction**: Collector did not invoke target code (`npm install --ignore-scripts`), and runtime observation was not performed. Static signals remain relevant for risk prioritization.  
- **False-positive considerations**: `child_process` could be used for legitimate purposes (e.g., build tools). No URLs or network client references were observed to confirm exfiltration intent.  

## Recommended Human Follow-up  
- Review `postinstall.js` source code to determine if `child_process` usage is benign (e.g., compiling assets) or malicious (e.g., downloading payloads).  
- Verify if `package-a` is an expected dependency and if its postinstall script is documented as part of its intended behavior.  

## Limitations  
- Cannot confirm if the script was executed in other contexts (e.g., CI/CD pipelines).  
- No runtime observation data to validate or refute potential malicious behavior.  
- Static signals alone cannot distinguish between legitimate and malicious use of `child_process`.

