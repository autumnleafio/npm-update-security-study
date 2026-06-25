# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/local-registry-npm-update-trigger (cases/realistic/local-registry-npm-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-25T08:56:50.936301+00:00`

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
- Model: `llama-3.3-70b-versatile`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/realistic/local-registry-npm-update-trigger`

## Overall Assessment
The current artifact group, case-a, presents several risk indicators that warrant human review. The presence of a `postinstall` lifecycle script in package-a, along with static signals such as `child_process`, suggests potential runtime execution capabilities that could pose a risk. Additionally, the absence of declared dependencies in package-a's manifest and the presence of a reserved domain literal observation contribute to the uncertainty surrounding this artifact group. The collector did not invoke target code, and runtime observation was not performed, which means the actual runtime behavior of these artifacts remains unknown. Therefore, a thorough human review is necessary to assess the potential risks associated with this artifact group.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0003, fact-0005, fact-0007, fact-0010, fact-0016 | case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json, case-a/.installed-node-modules/package-a/package.json, case-a/.installed-node-modules/package-a/postinstall.js, case-a/package.json | false | Presence of `postinstall` lifecycle script, static signals, and reserved domain literal observation |

## Case Notes
- Evidence reviewed: fact-0003, fact-0005, fact-0007, fact-0010, fact-0016, case-a/.ai-supply-chain-agent/npm-install/dependency-tree.json, case-a/.installed-node-modules/package-a/package.json, case-a/.installed-node-modules/package-a/postinstall.js, case-a/package.json
- Risk reasoning: The presence of a `postinstall` lifecycle script and static signals such as `child_process` in package-a suggests potential runtime execution capabilities. The absence of declared dependencies in package-a's manifest adds to the uncertainty. The collector did not invoke target code, and runtime observation was not performed, which means the actual runtime behavior remains unknown.
- Provenance distinction: The collector did not invoke target code, and runtime observation was not performed. This distinction is crucial as it highlights that the assessment is based on static analysis and not on actual runtime behavior.
- False-positive considerations: The presence of a `postinstall` script and static signals does not necessarily indicate malicious behavior. However, without further context or verification, these indicators warrant a human review to assess their legitimacy and potential impact.

## Recommended Human Follow-up
* Review the `postinstall` script in package-a to understand its purpose and potential runtime behavior.
* Investigate the static signals, such as `child_process`, to determine their context and potential implications.
* Verify the legitimacy and necessity of the reserved domain literal observation.
* Assess the overall dependency structure and potential risks associated with package-a and its dependencies.

## Limitations
The assessment is limited by the lack of runtime observation and the collector not invoking target code. The actual runtime behavior of the artifacts remains unknown, and the static analysis may not capture all potential risks or behaviors. Additionally, without more context about the specific use case and environment in which these artifacts are deployed, it is challenging to provide a comprehensive risk assessment.

