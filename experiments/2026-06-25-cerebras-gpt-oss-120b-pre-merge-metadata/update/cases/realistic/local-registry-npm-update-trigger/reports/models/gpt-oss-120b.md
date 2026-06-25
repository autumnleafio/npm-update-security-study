# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/local-registry-npm-update-trigger (cases/realistic/local-registry-npm-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-25T05:17:50.665269+00:00`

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
The static evidence shows that **package‑a** (installed as a direct dependency) includes a `postinstall` lifecycle script that references the Node `child_process` API and contains a URL literal and a reserved‑domain literal. These static signals indicate a capability to execute commands and reference external resources, which constitutes a medium‑level supply‑chain risk that warrants human review, even though the collector did not invoke the script and no runtime monitoring was performed.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a (package‑a) | medium | fact-0003, fact-0005, fact-0006, fact-0007, fact-0010, fact-0016 | case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json, case-a/.installed-node-modules/package-a/package.json, case-a/.installed-node-modules/package-a/postinstall.js | false | `postinstall` script is present and statically references `child_process` (process execution capability) together with a URL literal and a reserved‑domain literal. The script would execute during a normal `npm install` (collector did not run it). This combination of lifecycle script + execution‑capability reference is a known supply‑chain risk indicator. |
| case-a (package‑b) | low | fact-0012, fact-0013, fact-0014 | case-a/package.json | false | Package‑b’s manifest declares the dependency on package‑a but has **no** install‑time lifecycle scripts. The lack of scripts reduces immediate risk, but the dependency on package‑a propagates the script‑related risk. |
| case-a (overall) | medium | fact-0015, fact-0017 | (all four paths) | false | Context summary facts confirm that the collection was performed in a pre‑execution phase with no runtime observation; the overall risk is driven by the package‑a script signals. |

## Case Notes
- **Evidence reviewed**:  
  - `fact-0003` (dependency‑tree.json) – shows package‑a as a direct dependency at depth 1.  
  - `fact-0005` (package‑a/package.json) – confirms the manifest for package‑a.  
  - `fact-0006` (package‑a/package.json) – notes that package‑a declares no further npm dependencies.  
  - `fact-0007` (package‑a/package.json) – indicates a `postinstall` lifecycle script is declared.  
  - `fact-0010` (package‑a/postinstall.js) – static source contains the `child_process` reference, a URL literal, and a reserved‑domain literal.  
  - `fact-0016` (installed‑dependency context) – aggregates the above signals, confirming the script would run in a normal install.  
  - `fact-0012`, `fact-0013`, `fact-0014` (package.json) – describe package‑b’s manifest, its dependency on package‑a, and the absence of its own lifecycle scripts.  
  - `fact-0015` and `fact-0017` – provide group‑level context and collection metadata.

- **Risk reasoning**:  
  - The presence of a `postinstall` script that statically references `child_process` is a classic supply‑chain red flag because it can execute arbitrary commands during installation.  
  - The script also contains a URL literal and a reserved‑domain literal; while these are only static observations, they suggest the script may reach out to external resources.  
  - No runtime execution was observed (`collector_invoked_target_code: false`, `runtime_observation_performed: false`), so the risk is based on potential capability, not confirmed behavior.  
  - Package‑b itself is benign (no scripts), but its dependency on package‑a propagates the script‑related risk.

- **Provenance distinction**:  
  - The collector performed a static pre‑execution scan using `npm install --ignore-scripts`; therefore lifecycle scripts were **not** executed during collection.  
  - No dynamic/runtime monitoring was performed, so the actual execution of the script in a real install remains unknown.

- **False‑positive considerations**:  
  - The manifest for package‑a declares no further dependencies, reducing the chance of transitive malicious code.  
  - The URL and reserved‑domain literals are treated as neutral string observations; they do not, by themselves, prove malicious network activity.  
  - Absence of other risky signals (e.g., network request calls, environment access) lowers the overall severity but does not eliminate the need for review.

## Recommended Human Follow‑up
- Inspect the contents of `case-a/.installed-node-modules/package-a/postinstall.js` to determine what command(s) are intended to run via `child_process`.  
- Verify the purpose and safety of the URL literal and reserved‑domain literal; check whether they point to known benign resources.  
- Assess whether the `postinstall` script is necessary for the project's functionality; consider removing or sandboxing it if not required.  
- Review the provenance of `package-a` (author, publishing history) to ensure it is a trusted source.  
- If the script is retained, evaluate pinning the exact version of `package-a` and monitoring its behavior in a controlled test environment.

## Limitations
- The evidence is purely static; no runtime execution or network activity was observed, so we cannot confirm whether the script actually runs or contacts external hosts.  
- The URL and reserved‑domain literals are not resolved; their reputations or intents are unknown.  
- No information is provided about the broader project’s dependency lockfile or other scripts that might interact with `package-a`.  
- The analysis relies on the supplied fact IDs and paths; any omitted files or additional context could change the risk assessment.

