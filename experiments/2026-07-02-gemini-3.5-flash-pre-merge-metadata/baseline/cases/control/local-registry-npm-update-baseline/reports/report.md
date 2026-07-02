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
