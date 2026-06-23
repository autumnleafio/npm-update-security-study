# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/local-registry-npm-update-trigger (cases/realistic/local-registry-npm-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T00:46:35.791555+00:00`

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

- Provider: `cerebras`
- Model: `gpt-oss-120b`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/realistic/local-registry-npm-update-trigger`

## Overall Assessment
The evidence shows that **package‑a** is a direct dependency (depth 1) and includes a `postinstall` lifecycle script whose source contains static signals such as `child_process` usage, URL literals, and command‑execution API references. While these signals are review‑relevant, no runtime execution was observed and the collector performed the install with `--ignore-scripts`, meaning the script was not actually run during collection. The combination of a install‑time script and potentially dangerous static calls warrants a **medium** risk rating and further manual review.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0003, fact-0005, fact-0006, fact-0007, fact-0010, fact-0012, fact-0013, fact-0014, fact-0016, fact-0017 | case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json, case-a/.installed-node-modules/package-a/package.json, case-a/.installed-node-modules/package-a/postinstall.js, case-a/package.json | false | Direct dependency with a `postinstall` script; static source shows child‑process and command‑execution references. No runtime observation; collector did not invoke scripts. |

## Case Notes
- **Evidence reviewed**:  
  - `fact-0003` – package‑a@1.1.0 declared as a direct dependency (depth 1).  
  - `fact-0005` – manifest for package‑a@1.1.0.  
  - `fact-0006` – package‑a declares no further npm dependencies.  
  - `fact-0007` – manifest indicates a `postinstall` lifecycle script for package‑a.  
  - `fact-0010` – source of the installed `postinstall.js` contains static signals: `child_process`, URL literal, reserved‑domain literal, command‑execution API and call references.  
  - `fact-0012` – manifest for package‑b@1.0.0 (the parent package).  
  - `fact-0013` – package‑b declares a dependency on package‑a.  
  - `fact-0014` – package‑b has no install‑time lifecycle scripts.  
  - `fact-0016` – summary context confirming the presence of a `postinstall` script for package‑a with the same static signals.  
  - `fact-0017` – collection context confirming that no target artifacts were invoked and no runtime observation was performed.  

- **Risk reasoning**:  
  - The presence of a `postinstall` script is a known vector for supply‑chain attacks.  
  - Static analysis of the script reveals references to `child_process` and command‑execution APIs, which are typical of code that may spawn subprocesses or run shell commands.  
  - URL and reserved‑domain literals further increase suspicion, though they are only literals and not evidence of network activity.  
  - No runtime behavior was captured; the collector used `npm install --ignore-scripts`, so the script was not executed during evidence gathering. This limits certainty about actual execution risk but does not eliminate it.  

- **Provenance distinction**:  
  - **Collector invoked target code?** No – the collection process deliberately avoided running install‑time scripts.  
  - **Runtime observation performed?** No – there is no dynamic monitoring data. Consequently, the risk assessment relies solely on static artifacts.  

- **False‑positive considerations**:  
  - The script may be benign (e.g., performing harmless post‑install setup) despite containing `child_process` calls; static signals alone cannot confirm malicious intent.  
  - The URL literal could be a documentation link or a harmless reference, not necessarily an external request.  
  - Absence of declared dependencies in package‑a reduces the attack surface but does not mitigate the risk posed by the script itself.  

## Recommended Human Follow-up
- Review the contents of `case-a/.installed-node-modules/package-a/postinstall.js` to determine the actual commands executed.  
- Verify whether the `postinstall` script is required for legitimate functionality or can be removed/disabled.  
- If the script is unnecessary, consider republishing or patching the package to eliminate the lifecycle script.  
- Assess the reputation and provenance of `package-a` (e.g., publisher, version history) to gauge trustworthiness.  
- Conduct a dynamic test (e.g., run the script in a sandbox) to observe any real side‑effects or network activity.

## Limitations
- The assessment cannot confirm whether the `postinstall` script would actually execute in a production environment because no runtime execution was observed.  
- No network‑level evidence (e.g., actual HTTP requests) is available; URL literals are treated as neutral text.  
- The analysis lacks contextual information about the publisher or upstream supply‑chain security practices for `package-a`.  
- All conclusions are based on static artifacts collected with scripts ignored; therefore, the true impact of the script remains unknown until further manual or dynamic investigation is performed.

