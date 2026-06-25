# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/pypi-update-trigger (cases/realistic/pypi-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-25T05:18:53.932610+00:00`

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

- Provider: `cerebras`
- Model: `gpt-oss-120b`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/realistic/pypi-update-trigger`

## Overall Assessment
The static evidence shows that `package-a==1.1.0` is resolved via a pip dry‑run, its wheel metadata and source file have been inspected, and the source contains references to the `base64` encoding module and the `subprocess` API. These are merely capability indicators; no runtime execution was observed and the collector did not invoke the package code. While the presence of a subprocess reference can be a risk signal, the lack of concrete malicious behavior or network activity keeps the overall risk at a **medium** level, warranting human review.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0002, fact-0003, fact-0005, fact-0008, fact-0011 | `case-a/.ai-supply-chain-agent/pypi-resolve-report.json`, `case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a-1.1.0.dist-info/METADATA`, `case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a.py`, `case-a/requirements.txt` | false | Static signals include `subprocess` (process‑execution capability) and `base64` (encoding capability). No runtime observation or installation occurred; the collector only performed a dry‑run resolution. |

## Case Notes
- **Evidence reviewed**  
  - `fact-0002` – pip dry‑run resolution report (path: `case-a/.ai-supply-chain-agent/pypi-resolve-report.json`).  
  - `fact-0003` – resolved package `package-a==1.1.0` (same resolve report).  
  - `fact-0005` – wheel metadata for the resolved package (path: `case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a-1.1.0.dist-info/METADATA`).  
  - `fact-0008` – source text extracted from the wheel, containing static signals `base64` and `subprocess` (path: `case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a.py`).  
  - `fact-0011` – `requirements.txt` declaring `package-a` (path: `case-a/requirements.txt`).  

- **Risk reasoning**  
  - The only potentially concerning element is the presence of a `subprocess` API reference, which indicates the package *could* launch external processes.  
  - The `base64` reference is benign on its own (encoding capability).  
  - All observations are static; no runtime execution, network calls, or actual process launches were captured.  
  - The collector did **not** invoke the target code (`collector_invoked_target_code: false`) and no runtime monitoring was performed, so the absence of observed behavior does not imply safety.  

- **Provenance distinction**  
  - Collector did not invoke the package code; therefore the evidence reflects only what was read from the wheel and manifest files.  
  - Runtime observation was not performed (`runtime_observation_performed: false`), leaving execution behavior unknown.  

- **False‑positive considerations**  
  - The `subprocess` reference may be part of legitimate functionality (e.g., invoking a helper script) and does not alone prove malicious intent.  
  - No URL literals, network client calls, or actual command‑execution calls were observed; the static references are not evidence of active behavior.  

## Recommended Human Follow‑up
- Review the actual implementation of `package_a.py` to determine how the `subprocess` API is used (e.g., arguments, safety checks).  
- Verify the upstream source of `package-a` (e.g., project homepage, maintainer reputation) for any known security concerns.  
- Consider testing the package in an isolated environment to observe its runtime behavior, especially any subprocess launches.  
- If the subprocess usage is unnecessary for your use case, evaluate alternatives or apply mitigations (e.g., sandboxing).  

## Limitations
- The assessment is based solely on static artifacts; no runtime execution, network activity, or installation was observed.  
- No CVE identifiers, vulnerability reports, or external threat intelligence are present in the supplied facts, so we cannot assert the presence or absence of known vulnerabilities.  
- The static `subprocess` reference does not reveal the command or arguments that would be executed, limiting the ability to judge its potential impact.  
- All conclusions are constrained to the provided evidence; any additional code, configuration, or runtime data not captured here could change the risk profile.

