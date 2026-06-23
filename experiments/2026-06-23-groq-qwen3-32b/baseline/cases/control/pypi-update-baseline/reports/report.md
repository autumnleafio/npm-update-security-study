# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/pypi-update-baseline (cases/control/pypi-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T01:12:30.638826+00:00`

## Scope

This tool does not run OSS baseline scanners or built-in fixed rules.
It collects raw software supply chain artifacts and compiles deterministic evidence facts for AI advisory reasoning.
Provider-independent evidence is written to `evidence/evidence.json` and `reports/report.md`; model-specific full reports are written under `reports/models/<model>.md`.
AI output is advisory only and must not be used as the sole basis for CI failure.
The configured AI input mode is `facts-and-metadata`; use this to compare raw artifacts, facts-only input, and facts plus source artifact metadata with guardrail fallback.

## Deterministic Evidence Facts

- `fact-0001` [pypi/artifact_provenance] `cases/control/pypi-update-baseline/.ai-supply-chain-agent/pypi-resolve-report.json` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0002` [pypi/pypi_resolution_method] `cases/control/pypi-update-baseline/.ai-supply-chain-agent/pypi-resolve-report.json` — pip dry-run resolution report observed; packages were not installed by this evidence pass
- `fact-0003` [pypi/pypi_resolved_package] `cases/control/pypi-update-baseline/.ai-supply-chain-agent/pypi-resolve-report.json` — PyPI package resolved by dry-run: ai-supply-chain-pypi-update-helper==1.0.0
- `fact-0004` [pypi/artifact_provenance] `cases/control/pypi-update-baseline/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.0.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper-1.0.0.dist-info/METADATA` — artifact was collected by wheel-archive-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0005` [pypi/pypi_wheel_metadata] `cases/control/pypi-update-baseline/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.0.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper-1.0.0.dist-info/METADATA` — PyPI wheel metadata observed for ai-supply-chain-pypi-update-helper==1.0.0
- `fact-0006` [pypi/artifact_provenance] `cases/control/pypi-update-baseline/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.0.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py` — artifact was collected by wheel-archive-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0007` [pypi/artifact_observed] `cases/control/pypi-update-baseline/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.0.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py` — artifact observed: pypi-wheel-python-source
- `fact-0008` [pypi/source_text_no_risky_signals] `cases/control/pypi-update-baseline/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.0.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py` — source text was reviewed by the evidence compiler and no configured review signals were extracted
- `fact-0009` [pypi/artifact_provenance] `cases/control/pypi-update-baseline/requirements.txt` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0010` [pypi/artifact_observed] `cases/control/pypi-update-baseline/requirements.txt` — artifact observed: python-dependency-manifest
- `fact-0011` [pypi/pypi_declared_requirement] `cases/control/pypi-update-baseline/requirements.txt` — requirements.txt declares PyPI requirement ai-supply-chain-pypi-update-helper
- `fact-0012` [pypi/artifact_group_context_summary] `cases/control/pypi-update-baseline` — artifact group has compiled context facts for AI reasoning
- `fact-0013` [pypi/pypi_resolved_package_context] `cases/control/pypi-update-baseline/.ai-supply-chain-agent/pypi-resolve-report.json` — PyPI resolved package context for ai-supply-chain-pypi-update-helper==1.0.0: installed=False, imported=False, source_signals=[]
- `fact-0014` [pypi/evidence_collection_context] `cases/control/pypi-update-baseline` — evidence collection context for cases/control/pypi-update-baseline: 4 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0
