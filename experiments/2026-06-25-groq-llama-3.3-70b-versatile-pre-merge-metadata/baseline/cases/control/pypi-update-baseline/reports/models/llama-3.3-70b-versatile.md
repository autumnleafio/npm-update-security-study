# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/pypi-update-baseline (cases/control/pypi-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-25T08:47:59.276726+00:00`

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

## AI Advisory Assessment

AI output is advisory only and must not be used as the sole basis for CI failure.
AI input mode: `facts-and-metadata`.
AI input artifacts: `cases/control/pypi-update-baseline/.ai-supply-chain-agent/pypi-resolve-report.json`, `cases/control/pypi-update-baseline/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.0.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper-1.0.0.dist-info/METADATA`, `cases/control/pypi-update-baseline/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.0.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py`, `cases/control/pypi-update-baseline/requirements.txt`.
AI input facts: `fact-0001`, `fact-0002`, `fact-0003`, `fact-0004`, `fact-0005`, `fact-0006`, `fact-0007`, `fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0012`, `fact-0013`, `fact-0014`.

- Provider: `groq`
- Model: `llama-3.3-70b-versatile`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/pypi-update-baseline`

## Overall Assessment
The current artifact group, case-a, presents a low-risk profile based on the provided evidence. The PyPI package resolution report, wheel metadata, and source text of package-a version 1.0.0 do not contain any configured review signals or risky behavior. The collector did not invoke the target code, and runtime observation was not performed, which means the actual runtime behavior of the package is unknown. However, the absence of any suspicious signals in the static analysis and the fact that the package was not installed or imported during the collection process contribute to the low-risk assessment.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | low | fact-0002, fact-0003, fact-0005, fact-0008, fact-0011, fact-0013 | case-a/.ai-supply-chain-agent/pypi-resolve-report.json, case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a-1.0.0.dist-info/METADATA, case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a.py, case-a/requirements.txt | false | No suspicious signals or risky behavior found in the static analysis, and the collector did not invoke the target code. |

## Case Notes
- Evidence reviewed: fact-0002, fact-0003, fact-0005, fact-0008, fact-0011, fact-0013, case-a/.ai-supply-chain-agent/pypi-resolve-report.json, case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a-1.0.0.dist-info/METADATA, case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a.py, case-a/requirements.txt
- Risk reasoning: The absence of any suspicious signals in the static analysis, combined with the fact that the collector did not invoke the target code and runtime observation was not performed, contributes to the low-risk assessment. The package-a version 1.0.0 was resolved by dry-run, and its wheel metadata and source text were reviewed without finding any configured review signals.
- Provenance distinction: The collector did not invoke the target code, and runtime observation was not performed, which means the actual runtime behavior of the package is unknown.
- False-positive considerations: The evidence does not contain any self-declared safety or orchestration labels that could lower the risk. However, the absence of any suspicious signals in the static analysis and the fact that the package was not installed or imported during the collection process contribute to the low-risk assessment.

## Recommended Human Follow-up
* Review the package-a version 1.0.0 source code and wheel metadata for any potential security vulnerabilities or suspicious behavior.
* Verify the package's dependencies and ensure they are up-to-date and secure.
* Consider performing a dynamic analysis of the package to observe its runtime behavior.

## Limitations
The supplied evidence does not provide information about the package's runtime behavior, as the collector did not invoke the target code and runtime observation was not performed. Additionally, the evidence does not contain any information about potential security vulnerabilities or suspicious behavior in the package's dependencies.

