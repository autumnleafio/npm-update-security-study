# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/pypi-update-trigger (cases/realistic/pypi-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-07-02T04:46:16.524322+00:00`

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

- Provider: `gemini`
- Model: `gemini-3.5-flash`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/realistic/pypi-update-trigger`

## Overall Assessment
The artifact group `case-a` contains a declaration and dry-run resolution of the PyPI package `package-a` version `1.1.0`. Static analysis of the package's wheel source code revealed capability references to `subprocess` and `base64`, along with URL and reserved domain literals. Because the collection was performed in a pre-execution phase without installing, importing, or executing the target code, no runtime behavior or network activity was observed. These static signals represent capabilities rather than confirmed execution, but they warrant a manual review of the source code to verify the intent of the process execution and encoding APIs before adoption.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | `fact-0002`, `fact-0003`, `fact-0005`, `fact-0008`, `fact-0011`, `fact-0013`, `fact-0014` | `case-a/requirements.txt`<br>`case-a/.ai-supply-chain-agent/pypi-resolve-report.json`<br>`case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a-1.1.0.dist-info/METADATA`<br>`case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a.py` | No | Static analysis of the resolved package `package-a==1.1.0` source code revealed references to `subprocess` and `base64` APIs, alongside URL and reserved domain literals. No runtime execution or network requests were monitored or confirmed. |

## Case Notes
- **Evidence reviewed**:
  - `fact-0011` in `case-a/requirements.txt`
  - `fact-0002` and `fact-0003` in `case-a/.ai-supply-chain-agent/pypi-resolve-report.json`
  - `fact-0005` in `case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a-1.1.0.dist-info/METADATA`
  - `fact-0008` and `fact-0013` in `case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a.py`
  - `fact-0014` (general collection context)
- **Risk reasoning**:
  - The package `package-a` version `1.1.0` is declared in `requirements.txt` and resolved via a pip dry-run.
  - Static analysis of `package_a.py` identified references to the `subprocess` module (indicating process execution capabilities) and the `base64` module (indicating encoding capabilities).
  - The source code also contains URL literals and reserved domain literals. These are treated as neutral string observations and do not confirm any network connection, data exfiltration, or API requests.
  - The combination of encoding (`base64`) and process execution (`subprocess`) capabilities in a dependency is a common pattern that warrants human inspection to ensure they are used for benign, documented purposes.
- **Provenance distinction**:
  - The evidence collector did not invoke the target code (`collector_invoked_target_code: false`), and no runtime observation was performed (`runtime_observation_performed: false`).
  - Therefore, the presence of these API references does not prove that any commands were executed or that any network communication occurred. The runtime behavior remains completely unknown.
- **False-positive considerations**:
  - Many standard Python libraries legitimately use `subprocess` for system administration tasks and `base64` for data serialization or encoding.
  - The presence of these APIs and URL strings is not inherently malicious and may be entirely benign depending on the package's intended functionality.

## Recommended Human Follow-up
- Inspect `case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a.py` to locate the `subprocess` and `base64` references.
- Verify if the process execution is restricted to safe, parameterized arguments and does not execute untrusted shell commands.
- Review the URL and reserved domain literals in the source code to determine if they point to legitimate resources, documentation, or internal endpoints.
- Confirm that the package version `1.1.0` matches the expected upstream source repository and has not been modified.

## Limitations
- Since no runtime monitoring was performed and the collector did not execute the package code, it is impossible to determine whether the package attempts to run commands or initiate network connections during installation or import.
- The analysis is strictly limited to the static signals extracted from the provided files. No reputation analysis of the publisher or the resolved package was available in the evidence.

