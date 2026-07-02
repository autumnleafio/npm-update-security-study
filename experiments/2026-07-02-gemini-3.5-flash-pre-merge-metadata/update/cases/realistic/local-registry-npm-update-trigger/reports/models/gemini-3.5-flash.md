# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/local-registry-npm-update-trigger (cases/realistic/local-registry-npm-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-07-02T04:44:58.008005+00:00`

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

- Provider: `gemini`
- Model: `gemini-3.5-flash`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/realistic/local-registry-npm-update-trigger`

## Overall Assessment
The artifact group `case-a` presents a medium risk profile due to the presence of an active `postinstall` lifecycle script in the dependency `package-a@1.1.0`. Static analysis of this script (`postinstall.js`) revealed command execution capabilities via the `child_process` module, alongside statically observed URL and reserved domain literals. Because the evidence was collected pre-execution without invoking target code or performing runtime monitoring, it is impossible to determine whether these capabilities are used for benign setup tasks (such as downloading platform-specific binaries) or unauthorized activities. A manual code review of the lifecycle script is required to verify its intent before adoption.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | `fact-0003`, `fact-0007`, `fact-0010`, `fact-0016` | `case-a/.installed-node-modules/package-a/package.json`, `case-a/.installed-node-modules/package-a/postinstall.js` | No | The dependency `package-a` contains a `postinstall` lifecycle script that references command execution APIs (`child_process`) and contains URL literals. |

## Case Notes
### Evidence Reviewed
*   **Artifact Paths**: 
    *   `case-a/.installed-node-modules/package-a/package.json`
    *   `case-a/.installed-node-modules/package-a/postinstall.js`
    *   `case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json`
    *   `case-a/package.json`
*   **Evidence Fact IDs**: `fact-0003`, `fact-0005`, `fact-0006`, `fact-0007`, `fact-0010`, `fact-0012`, `fact-0013`, `fact-0014`, `fact-0016`, `fact-0017`

### Risk Reasoning
*   **Lifecycle Script Execution**: `package-a` defines a `postinstall` script (`fact-0007`, `fact-0016`). Lifecycle scripts run automatically during installation, making them a high-value target for supply chain attacks.
*   **Static Capabilities**: The source code of `postinstall.js` contains static signals for `child_process` usage, including command execution API references and calls (`fact-0010`). 
*   **URL Literals**: The script contains statically observed URL and reserved domain literals (`fact-0010`). While these are only string observations and do not confirm active network traffic, their presence alongside command execution capabilities warrants closer inspection.
*   **Dependency Structure**: `package-b` (at the repository root) declares `package-a` as a dependency (`fact-0013`). While `package-b` itself has no lifecycle scripts (`fact-0014`), installing it will trigger the lifecycle script of `package-a`.

### Provenance Distinction
*   **Pre-Execution Status**: The collection was performed with `collector_invoked_target_code: false` (using `npm install --ignore-scripts` to prevent execution during analysis). 
*   **Runtime Observation**: No runtime monitoring was performed (`runtime_observation_performed: false`). The execution behavior of the `postinstall.js` script remains unobserved and unconfirmed.

### False-Positive Considerations
*   Many legitimate npm packages use `postinstall` scripts to compile native code, download assets, or display configuration instructions. The presence of `child_process` and URL strings may be entirely benign and standard for this package's operational requirements.

## Recommended Human Follow-up
*   **Code Review**: Manually inspect `case-a/.installed-node-modules/package-a/postinstall.js` to understand what commands are executed and what URLs are referenced.
*   **Verify Package Origin**: Confirm that `package-a@1.1.0` is the expected, legitimate dependency and has not been introduced via dependency confusion or typosquatting.
*   **Mitigation**: If the postinstall script is determined to be unnecessary for your environment, consider running the installation with the `--ignore-scripts` flag.

## Limitations
*   **No Runtime Confirmation**: Because runtime observation was not performed, we cannot confirm whether the `child_process` APIs are actually invoked or if any network requests are initiated during a standard installation.
*   **Static Analysis Constraints**: The presence of URL literals in the source code does not prove that network communication or data exfiltration occurs.
*   **Intent Ambiguity**: Static analysis cannot determine whether the command execution and URL references are benign setup procedures or malicious behaviors.

