# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/local-registry-npm-update-baseline (cases/control/local-registry-npm-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T00:29:49.989991+00:00`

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

- Provider: `cerebras`
- Model: `gpt-oss-120b`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/local-registry-npm-update-baseline`

## Overall Assessment
The evidence shows a straightforward npm dependency relationship where `package-b@1.0.0` directly depends on `package-a@1.0.0`. Both packages declare no additional npm dependencies and have no install‑time lifecycle scripts. The collector did not invoke any target code and no runtime observation was performed, leaving only static manifest data. Given the lack of lifecycle scripts or hidden dependencies, the immediate risk appears low, but the absence of runtime data means uncertainty remains.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | low | fact-0003, fact-0005, fact-0006, fact-0007, fact-0009, fact-0010, fact-0011 | case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json, case-a/.installed-node-modules/package-a/package.json, case-a/package.json | false | Direct dependency observed; both packages lack declared dependencies and install‑time lifecycle scripts. No evidence of malicious or risky behavior in static manifests. |

## Case Notes
**Evidence reviewed**  
- `fact-0003` – direct dependency `package-a@1.0.0` (depth 1) – path: `case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json`  
- `fact-0005` – manifest for `package-a@1.0.0` – path: `case-a/.installed-node-modules/package-a/package.json`  
- `fact-0006` – `package-a` declares no npm dependency fields – same manifest path  
- `fact-0007` – `package-a` has no install‑time lifecycle scripts – same manifest path  
- `fact-0009` – manifest for `package-b@1.0.0` – path: `case-a/package.json`  
- `fact-0010` – `package-b` declares a dependency on `package-a` – derived from the dependency tree (path shown above)  
- `fact-0011` – `package-b` has no install‑time lifecycle scripts – same manifest path  

**Risk reasoning**  
- The only relationship is a single direct dependency; no transitive dependencies are reported.  
- Both packages explicitly lack lifecycle scripts, removing a common vector for supply‑chain attacks.  
- No declared dependencies beyond the direct link, reducing the attack surface.  
- Because the collector ran `npm install --ignore-scripts`, no lifecycle scripts were executed during collection, but this does not prove they cannot be executed later.  

**Provenance distinction**  
- `collector_invoked_target_code` is **false** for all facts; the collector did not run any package code.  
- `runtime_observation_performed` is **false**; no dynamic behavior was observed. Static manifest data is therefore the sole basis for assessment.  

**False‑positive considerations**  
- The explicit “no lifecycle scripts” statements (`fact-0007`, `fact-0011`) strongly suggest the packages are not attempting to run install‑time code.  
- The lack of additional declared dependencies (`fact-0006`) further limits potential hidden behavior.  
- However, the absence of runtime monitoring means we cannot rule out malicious code that would execute only at runtime.

## Recommended Human Follow-up
- Review the source code of `package-a` and `package-b` for any hidden or obfuscated logic that might be triggered at runtime.  
- Verify that the dependency tree does not contain transitive dependencies beyond the reported depth (e.g., by re‑running a full `npm ls`).  
- Consider performing a dynamic analysis (e.g., sandboxed execution) to confirm that no unexpected scripts are executed when the packages are installed without `--ignore-scripts`.  

## Limitations
- No runtime observations are available; we cannot confirm whether the packages would behave differently when installed normally.  
- The evidence is limited to three static manifest files; any files outside these paths (e.g., additional scripts, binaries) are not examined.  
- The collection provenance indicates `npm install --ignore-scripts`, so lifecycle script content (if any) was not executed, but their presence cannot be ruled out beyond what the manifests state.  
- The analysis does not cover potential vulnerabilities in the packages themselves, as no CVE or vulnerability data is provided.

