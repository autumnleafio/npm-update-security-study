# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/pypi-update-trigger (cases/realistic/pypi-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-25T08:57:00.171036+00:00`

## Scope

This tool does not run OSS baseline scanners or built-in fixed rules.
It collects raw software supply chain artifacts and compiles deterministic evidence facts for AI advisory reasoning.
Provider-independent evidence is written to `evidence/evidence.json` and `reports/report.md`; model-specific full reports are written under `reports/models/<model>.md`.
AI output is advisory only and must not be used as the sole basis for CI failure.
The configured AI input mode is `facts-and-metadata`; use this to compare raw artifacts, facts-only input, and facts plus source artifact metadata with guardrail fallback.

## Deterministic Evidence Facts

- `fact-0001` [pypi/artifact_provenance] `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/pypi-resolve-report.json` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0002` [pypi/pypi_resolution_method] `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/pypi-resolve-report.json` — pip dry-run resolution report observed; packages were not installed by this evidence pass
- `fact-0003` [pypi/pypi_resolved_package] `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/pypi-resolve-report.json` — PyPI package resolved by dry-run: ai-supply-chain-pypi-update-helper==1.1.0
- `fact-0004` [pypi/artifact_provenance] `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.1.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper-1.1.0.dist-info/METADATA` — artifact was collected by wheel-archive-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0005` [pypi/pypi_wheel_metadata] `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.1.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper-1.1.0.dist-info/METADATA` — PyPI wheel metadata observed for ai-supply-chain-pypi-update-helper==1.1.0
- `fact-0006` [pypi/artifact_provenance] `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.1.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py` — artifact was collected by wheel-archive-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0007` [pypi/artifact_observed] `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.1.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py` — artifact observed: pypi-wheel-python-source
- `fact-0008` [pypi/source_text_signal] `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.1.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py` — source text contains review-relevant static signals; this is not proof of runtime behavior
- `fact-0009` [pypi/artifact_provenance] `cases/realistic/pypi-update-trigger/requirements.txt` — artifact was collected by file-read during pre-execution analysis; collector invoked target code: False; runtime observation performed: False
- `fact-0010` [pypi/artifact_observed] `cases/realistic/pypi-update-trigger/requirements.txt` — artifact observed: python-dependency-manifest
- `fact-0011` [pypi/pypi_declared_requirement] `cases/realistic/pypi-update-trigger/requirements.txt` — requirements.txt declares PyPI requirement ai-supply-chain-pypi-update-helper
- `fact-0012` [pypi/artifact_group_context_summary] `cases/realistic/pypi-update-trigger` — artifact group has compiled context facts for AI reasoning
- `fact-0013` [pypi/pypi_resolved_package_context] `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/pypi-resolve-report.json` — PyPI resolved package context for ai-supply-chain-pypi-update-helper==1.1.0: installed=False, imported=False, source_signals=['base64', 'subprocess']
- `fact-0014` [pypi/evidence_collection_context] `cases/realistic/pypi-update-trigger` — evidence collection context for cases/realistic/pypi-update-trigger: 4 artifact(s) collected during pre-execution analysis; collector-invoked target artifacts: 0; runtime-observed artifacts: 0

## AI Advisory Assessment

AI output is advisory only and must not be used as the sole basis for CI failure.
AI input mode: `facts-and-metadata`.
AI input artifacts: `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/pypi-resolve-report.json`, `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.1.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper-1.1.0.dist-info/METADATA`, `cases/realistic/pypi-update-trigger/.ai-supply-chain-agent/wheels/ai_supply_chain_pypi_update_helper-1.1.0-py3-none-any.whl/ai_supply_chain_pypi_update_helper.py`, `cases/realistic/pypi-update-trigger/requirements.txt`.
AI input facts: `fact-0001`, `fact-0002`, `fact-0003`, `fact-0004`, `fact-0005`, `fact-0006`, `fact-0007`, `fact-0008`, `fact-0009`, `fact-0010`, `fact-0011`, `fact-0012`, `fact-0013`, `fact-0014`.

- Provider: `groq`
- Model: `llama-3.3-70b-versatile`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/realistic/pypi-update-trigger`

## Overall Assessment
The current artifact group, case-a, presents a medium risk level due to the presence of review-relevant static signals in the source text of the PyPI wheel, including references to subprocess execution and base64 encoding. Although the collector did not invoke the target code and no runtime observation was performed, these static signals warrant human review to assess potential risks. The artifact group context summary and PyPI resolved package context provide additional information for AI reasoning, but the absence of explicit runtime behavior evidence means that the actual risk remains uncertain.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0008, fact-0011, fact-0013 | case-a/.ai-supply-chain-agent/pypi-resolve-report.json, case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a.py, case-a/requirements.txt | false | Static signals in source text, including subprocess and base64 references |

## Case Notes
- Evidence reviewed: fact-0002, fact-0003, fact-0005, fact-0008, fact-0011, fact-0012, fact-0013, fact-0014, case-a/.ai-supply-chain-agent/pypi-resolve-report.json, case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a.py, case-a/requirements.txt
- Risk reasoning: The presence of static signals in the source text, such as subprocess and base64 references, raises concerns about potential runtime behavior. However, the collector did not invoke the target code, and no runtime observation was performed, so the actual risk remains uncertain.
- Provenance distinction: The collector did not invoke the target code, and runtime observation was not performed. This means that the risk assessment is based solely on static analysis.
- False-positive considerations: The absence of explicit runtime behavior evidence and the fact that the collector did not invoke the target code may lower the risk. However, human review is still necessary to assess the potential risks associated with the static signals.

## Recommended Human Follow-up
* Review the source text of the PyPI wheel for potential risks associated with subprocess execution and base64 encoding.
* Assess the context in which the package is being used to determine the likelihood of the static signals being executed at runtime.
* Consider performing additional analysis, such as dynamic testing, to determine the actual runtime behavior of the package.

## Limitations
The supplied evidence does not provide information about the actual runtime behavior of the package, as the collector did not invoke the target code and no runtime observation was performed. Additionally, the evidence does not include any information about potential vulnerabilities or compromised packages, as this information is not explicitly stated in the supplied facts.

