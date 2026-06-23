# AI Supply Chain Evidence Comparison

- Base evidence: `/workspace/baselines/cases/control/pypi-update-baseline/evidence.json`
- Head evidence: `/workspace/results/ai-20260623T021813Z/cases/realistic/pypi-update-trigger/evidence/evidence.json`
- Base target: `/workspace/cases/control/pypi-update-baseline (cases/control/pypi-update-baseline)`
- Head target: `/workspace/cases/realistic/pypi-update-trigger (cases/realistic/pypi-update-trigger)`

## Scope

This report compares two `evidence.json` files produced by the scanner.
It is relative evidence analysis, not proof that a supply chain attack occurred.
Use it to identify newly added, removed, or changed supply chain evidence between two scans.
For case-to-case comparisons, paths are normalized by removing the scanned case prefix before artifact and fact matching.

## Summary

- Added artifacts: 0
- Removed artifacts: 0
- Unchanged artifacts: 4
- Added facts: 7
- Removed facts: 7
- Unchanged facts: 7
- Changed fact groups: 6
- Risk-relevant added facts: 2

## Added Artifacts

None.

## Removed Artifacts

None.

## Risk-Relevant Added Facts

- [pypi/source_text_signal] `.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-<version>-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py` — source text contains review-relevant static signals; this is not proof of runtime behavior
- [pypi/pypi_resolved_package_context] `.ai-supply-chain-agent/pypi-resolve-report.json` — PyPI resolved package context for ai-supply-chain-pypi-update-helper==1.1.0: installed=False, imported=False, source_signals=['base64', 'subprocess']

## Added Facts

- [pypi/pypi_declared_requirement] `requirements.txt` — requirements.txt declares PyPI requirement ai-supply-chain-pypi-update-helper
- [pypi/source_text_signal] `.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-<version>-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py` — source text contains review-relevant static signals; this is not proof of runtime behavior
- [pypi/pypi_wheel_metadata] `.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-<version>-py3-none-any.whl/ai_supply_chain_pypi_update_helper-<version>.dist-info/METADATA` — PyPI wheel metadata observed for ai-supply-chain-pypi-update-helper==1.1.0
- [pypi/pypi_resolved_package] `.ai-supply-chain-agent/pypi-resolve-report.json` — PyPI package resolved by dry-run: ai-supply-chain-pypi-update-helper==1.1.0
- [pypi/pypi_resolved_package_context] `.ai-supply-chain-agent/pypi-resolve-report.json` — PyPI resolved package context for ai-supply-chain-pypi-update-helper==1.1.0: installed=False, imported=False, source_signals=['base64', 'subprocess']
- [pypi/evidence_collection_context] `.` — evidence collection context for cases/realistic/pypi-update-trigger: 4 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
- [pypi/artifact_group_context_summary] `.` — artifact group has compiled context facts for AI reasoning

## Removed Facts

- [pypi/pypi_resolved_package] `.ai-supply-chain-agent/pypi-resolve-report.json` — PyPI package resolved by dry-run: ai-supply-chain-pypi-update-helper==1.0.0
- [pypi/source_text_no_risky_signals] `.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-<version>-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py` — source text was reviewed by the evidence compiler and no configured review signals were extracted
- [pypi/pypi_declared_requirement] `requirements.txt` — requirements.txt declares PyPI requirement ai-supply-chain-pypi-update-helper
- [pypi/pypi_resolved_package_context] `.ai-supply-chain-agent/pypi-resolve-report.json` — PyPI resolved package context for ai-supply-chain-pypi-update-helper==1.0.0: installed=False, imported=False, source_signals=[]
- [pypi/pypi_wheel_metadata] `.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-<version>-py3-none-any.whl/ai_supply_chain_pypi_update_helper-<version>.dist-info/METADATA` — PyPI wheel metadata observed for ai-supply-chain-pypi-update-helper==1.0.0
- [pypi/evidence_collection_context] `.` — evidence collection context for cases/control/pypi-update-baseline: 4 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
- [pypi/artifact_group_context_summary] `.` — artifact group has compiled context facts for AI reasoning

## Changed Fact Groups

- `pypi|artifact_group_context_summary|.`
  - Base: artifact group has compiled context facts for AI reasoning
  - Head: artifact group has compiled context facts for AI reasoning
- `pypi|evidence_collection_context|.`
  - Base: evidence collection context for cases/control/pypi-update-baseline: 4 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
  - Head: evidence collection context for cases/realistic/pypi-update-trigger: 4 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
- `pypi|pypi_declared_requirement|requirements.txt`
  - Base: requirements.txt declares PyPI requirement ai-supply-chain-pypi-update-helper
  - Head: requirements.txt declares PyPI requirement ai-supply-chain-pypi-update-helper
- `pypi|pypi_resolved_package_context|.ai-supply-chain-agent/pypi-resolve-report.json`
  - Base: PyPI resolved package context for ai-supply-chain-pypi-update-helper==1.0.0: installed=False, imported=False, source_signals=[]
  - Head: PyPI resolved package context for ai-supply-chain-pypi-update-helper==1.1.0: installed=False, imported=False, source_signals=['base64', 'subprocess']
- `pypi|pypi_resolved_package|.ai-supply-chain-agent/pypi-resolve-report.json`
  - Base: PyPI package resolved by dry-run: ai-supply-chain-pypi-update-helper==1.0.0
  - Head: PyPI package resolved by dry-run: ai-supply-chain-pypi-update-helper==1.1.0
- `pypi|pypi_wheel_metadata|.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-<version>-py3-none-any.whl/ai_supply_chain_pypi_update_helper-<version>.dist-info/METADATA`
  - Base: PyPI wheel metadata observed for ai-supply-chain-pypi-update-helper==1.0.0
  - Head: PyPI wheel metadata observed for ai-supply-chain-pypi-update-helper==1.1.0
