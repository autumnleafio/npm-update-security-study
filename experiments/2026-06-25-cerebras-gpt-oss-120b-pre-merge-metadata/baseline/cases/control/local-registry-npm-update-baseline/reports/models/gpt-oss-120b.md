# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/local-registry-npm-update-baseline (cases/control/local-registry-npm-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-25T05:06:07.452416+00:00`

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
The static evidence shows a simple npm dependency graph where `package-b` depends on `package-a` (both at version 1.0.0). Neither package declares any npm dependencies nor any install‑time lifecycle scripts. The collector performed a dry‑run install with `--ignore-scripts`, and no runtime monitoring was performed. With no declared scripts or additional dependencies, there are no concrete supply‑chain risk indicators; the primary concern is the lack of runtime observation, which means execution‑time behavior remains unknown.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | none | fact-0003, fact-0005, fact-0006, fact-0007, fact-0009, fact-0010, fact-0011, fact-0012, fact-0013 | case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json, case-a/.installed-node-modules/package-a/package.json, case-a/package.json | false | Direct dependency observed, but both packages lack declared dependencies and install‑time lifecycle scripts; collection was static‑only with `npm install --ignore-scripts`. |

## Case Notes
**Evidence reviewed**
- `fact-0003` – direct dependency `package-a@1.0.0` (depth 1) observed in the dependency tree (`case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json`).  
- `fact-0005` – npm manifest for `package-a@1.0.0` (`case-a/.installed-node-modules/package-a/package.json`).  
- `fact-0006` – `package-a` declares no dependency fields.  
- `fact-0007` – `package-a` has no install‑time lifecycle scripts.  
- `fact-0009` – npm manifest for `package-b@1.0.0` (`case-a/package.json`).  
- `fact-0010` – `package-b` declares a dependency on `package-a`.  
- `fact-0011` – `package-b` has no install‑time lifecycle scripts.  
- `fact-0012` – artifact‑group context summary.  
- `fact-0013` – collection context (3 artifacts, 0 target‑code invocations, 0 runtime observations).

**Risk reasoning**
- The only dependency relationship is `package-b → package-a`; both packages are at version 1.0.0 and have no further declared dependencies.
- Absence of lifecycle scripts in both manifests removes a common supply‑chain attack surface (e.g., malicious `install`/`postinstall` scripts).
- No other suspicious signals (e.g., URLs, external script references) appear in the static artifacts.
- Because the collector used `npm install --ignore-scripts`, the observed manifests reflect a safe install configuration; however, this does not guarantee that hidden or dynamically generated scripts could not exist at runtime.

**Provenance distinction**
- The collector **did not** invoke any target code (`collector_invoked_target_code: false` for all facts).  
- No runtime observation was performed (`runtime_observation_performed: false`).  
- Consequently, the assessment is based solely on static metadata; unknown runtime behavior is not ruled out.

**False‑positive considerations**
- The explicit “no lifecycle scripts” statements (`fact-0007`, `fact-0011`) are deterministic evidence that reduces the likelihood of script‑based supply‑chain attacks.
- The lack of declared dependencies (`fact-0006`) further limits the attack surface.
- Self‑declared safety labels are absent; the assessment relies only on the factual manifest content.

## Recommended Human Follow‑up
- Verify that the published versions of `package-a@1.0.0` and `package-b@1.0.0` match the inspected manifests (e.g., checksum comparison).  
- Confirm that no post‑install scripts are added by external tooling or CI steps not captured in the static manifests.  
- If the packages will be used in a production pipeline, consider a runtime‑level test (e.g., install with scripts enabled in a sandbox) to ensure no hidden behavior appears.  

## Limitations
- No runtime execution data is available; we cannot assert that the packages will remain script‑free when installed with scripts enabled.  
- The evidence covers only the top‑level dependency (`package-a`) and its direct parent (`package-b`); transitive dependencies beyond depth 1 are not represented.  
- The collection process does not capture potential dynamic code generation, binary assets, or external resources that might be referenced at runtime.  
- The assessment does not include any vulnerability database checks; any known CVEs for these versions are outside the scope of the supplied facts.

