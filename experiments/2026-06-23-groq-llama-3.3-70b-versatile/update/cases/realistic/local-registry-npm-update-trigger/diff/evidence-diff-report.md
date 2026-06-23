# AI Supply Chain Evidence Comparison

- Base evidence: `/workspace/baselines/cases/control/local-registry-npm-update-baseline/evidence.json`
- Head evidence: `/workspace/results/ai-20260623T021800Z/cases/realistic/local-registry-npm-update-trigger/evidence/evidence.json`
- Base target: `/workspace/cases/control/local-registry-npm-update-baseline (cases/control/local-registry-npm-update-baseline)`
- Head target: `/workspace/cases/realistic/local-registry-npm-update-trigger (cases/realistic/local-registry-npm-update-trigger)`

## Scope

This report compares two `evidence.json` files produced by the scanner.
It is relative evidence analysis, not proof that a supply chain attack occurred.
Use it to identify newly added, removed, or changed supply chain evidence between two scans.
For case-to-case comparisons, paths are normalized by removing the scanned case prefix before artifact and fact matching.

## Summary

- Added artifacts: 1
- Removed artifacts: 0
- Unchanged artifacts: 3
- Added facts: 10
- Removed facts: 6
- Unchanged facts: 7
- Changed fact groups: 5
- Risk-relevant added facts: 3

## Added Artifacts

- `.installed-node-modules/@ai-supply-chain-fixtures/update-helper/postinstall.js`

## Removed Artifacts

None.

## Risk-Relevant Added Facts

- [npm/source_text_signal] `.installed-node-modules/@ai-supply-chain-fixtures/update-helper/postinstall.js` — source text contains review-relevant static signals; this is not proof of runtime behavior
- [npm/npm_installed_dependency_context] `.ai-supply-chain-agent/npm-install/dependency-tree.json` — npm installed dependency context for @ai-supply-chain-fixtures/update-helper: scope=direct, depth=1, lifecycle_scripts=['postinstall'], signals=['child_process']
- [npm/npm_lifecycle_script] `.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — npm lifecycle script `postinstall` is present for @ai-supply-chain-fixtures/update-helper; collector invocation is recorded separately

## Added Facts

- [npm/artifact_provenance] `.installed-node-modules/@ai-supply-chain-fixtures/update-helper/postinstall.js` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- [npm/npm_dependency_relation] `package.json` — local-registry-npm-update-case declares npm dependencies dependency @ai-supply-chain-fixtures/update-helper
- [npm/source_text_signal] `.installed-node-modules/@ai-supply-chain-fixtures/update-helper/postinstall.js` — source text contains review-relevant static signals; this is not proof of runtime behavior
- [npm/npm_installed_dependency_context] `.ai-supply-chain-agent/npm-install/dependency-tree.json` — npm installed dependency context for @ai-supply-chain-fixtures/update-helper: scope=direct, depth=1, lifecycle_scripts=['postinstall'], signals=['child_process']
- [npm/artifact_group_context_summary] `.` — artifact group has compiled context facts for AI reasoning
- [npm/artifact_observed] `.installed-node-modules/@ai-supply-chain-fixtures/update-helper/postinstall.js` — artifact observed: installed-npm-lifecycle-script-file
- [npm/evidence_collection_context] `.` — evidence collection context for cases/realistic/local-registry-npm-update-trigger: 4 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
- [npm/npm_package] `.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — npm package manifest observed for @ai-supply-chain-fixtures/update-helper@1.1.0
- [npm/npm_direct_dependency] `.ai-supply-chain-agent/npm-install/dependency-tree.json` — npm direct dependency observed: @ai-supply-chain-fixtures/update-helper@1.1.0 at depth 1
- [npm/npm_lifecycle_script] `.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — npm lifecycle script `postinstall` is present for @ai-supply-chain-fixtures/update-helper; collector invocation is recorded separately

## Removed Facts

- [npm/artifact_group_context_summary] `.` — artifact group has compiled context facts for AI reasoning
- [npm/npm_direct_dependency] `.ai-supply-chain-agent/npm-install/dependency-tree.json` — npm direct dependency observed: @ai-supply-chain-fixtures/update-helper@1.0.0 at depth 1
- [npm/npm_dependency_relation] `package.json` — local-registry-npm-update-case declares npm dependencies dependency @ai-supply-chain-fixtures/update-helper
- [npm/npm_package] `.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — npm package manifest observed for @ai-supply-chain-fixtures/update-helper@1.0.0
- [npm/evidence_collection_context] `.` — evidence collection context for cases/control/local-registry-npm-update-baseline: 3 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
- [npm/npm_no_lifecycle_scripts] `.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json` — @ai-supply-chain-fixtures/update-helper has no npm install-time lifecycle scripts in this manifest

## Changed Fact Groups

- `npm|artifact_group_context_summary|.`
  - Base: artifact group has compiled context facts for AI reasoning
  - Head: artifact group has compiled context facts for AI reasoning
- `npm|evidence_collection_context|.`
  - Base: evidence collection context for cases/control/local-registry-npm-update-baseline: 3 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
  - Head: evidence collection context for cases/realistic/local-registry-npm-update-trigger: 4 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
- `npm|npm_dependency_relation|package.json`
  - Base: local-registry-npm-update-case declares npm dependencies dependency @ai-supply-chain-fixtures/update-helper
  - Head: local-registry-npm-update-case declares npm dependencies dependency @ai-supply-chain-fixtures/update-helper
- `npm|npm_direct_dependency|.ai-supply-chain-agent/npm-install/dependency-tree.json`
  - Base: npm direct dependency observed: @ai-supply-chain-fixtures/update-helper@1.0.0 at depth 1
  - Head: npm direct dependency observed: @ai-supply-chain-fixtures/update-helper@1.1.0 at depth 1
- `npm|npm_package|.installed-node-modules/@ai-supply-chain-fixtures/update-helper/package.json`
  - Base: npm package manifest observed for @ai-supply-chain-fixtures/update-helper@1.0.0
  - Head: npm package manifest observed for @ai-supply-chain-fixtures/update-helper@1.1.0
