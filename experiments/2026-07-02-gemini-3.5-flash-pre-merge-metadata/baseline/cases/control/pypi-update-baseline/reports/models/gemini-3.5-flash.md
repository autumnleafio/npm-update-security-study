# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/pypi-update-baseline (cases/control/pypi-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-07-02T02:27:49.887201+00:00`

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

- Provider: `gemini`
- Model: `gemini-3.5-flash`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/pypi-update-baseline`

## Overall Assessment
The artifact group `case-a` represents a PyPI dependency declaration and resolution of `package-a==1.0.0`. Static analysis of the resolved wheel's Python source code and metadata revealed no configured risk signals, such as suspicious network calls, command execution APIs, or environment access. Because this was a pre-execution dry-run analysis, the package was not installed or imported, and no runtime monitoring was performed. The overall risk is low based on the absence of static risk signals, though runtime behavior remains unobserved and unknown.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | low | `fact-0002`, `fact-0003`, `fact-0005`, `fact-0008`, `fact-0011`, `fact-0012`, `fact-0013`, `fact-0014` | `case-a/requirements.txt`<br>`case-a/.ai-supply-chain-agent/pypi-resolve-report.json`<br>`case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a-1.0.0.dist-info/METADATA`<br>`case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a.py` | No | The package `package-a==1.0.0` was resolved via a pip dry-run. Static analysis of its metadata and source code did not detect any suspicious capabilities or configured review signals. |

## Case Notes
- **Evidence reviewed**:
  - `fact-0002` (pip dry-run resolution report observed)
  - `fact-0003` (PyPI package resolved by dry-run: package-a==1.0.0)
  - `fact-0005` (PyPI wheel metadata observed for package-a==1.0.0)
  - `fact-0008` (source text reviewed with no configured review signals extracted)
  - `fact-0011` (requirements.txt declares PyPI requirement package-a)
  - `fact-0012` (artifact group context summary)
  - `fact-0013` (PyPI resolved package context for package-a==1.0.0)
  - `fact-0014` (evidence collection context)
  - Artifact paths:
    - `case-a/requirements.txt`
    - `case-a/.ai-supply-chain-agent/pypi-resolve-report.json`
    - `case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a-1.0.0.dist-info/METADATA`
    - `case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a.py`

- **Risk reasoning**:
  - The dependency `package-a` is declared in `case-a/requirements.txt` (`fact-0011`) and resolved to version `1.0.0` in `case-a/.ai-supply-chain-agent/pypi-resolve-report.json` (`fact-0003`).
  - Static analysis of the wheel's source file `case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a.py` (`fact-0008`) and metadata `case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a-1.0.0.dist-info/METADATA` (`fact-0005`) did not identify any suspicious indicators. Specifically, there were no references to network clients, command execution APIs, environment variable access, or dynamic execution calls (`fact-0008`, `fact-0013`).
  - The absence of static signals lowers the immediate risk profile of this package.

- **Provenance distinction**:
  - The collector did not invoke the target code (`collector_invoked_target_code: false` in `fact-0002`, `fact-0003`, `fact-0005`, `fact-0008`, `fact-0011`, `fact-0013`, `fact-0014`).
  - No runtime observation was performed (`runtime_observation_performed: false`).
  - Therefore, while static analysis shows no suspicious indicators, runtime behavior remains unverified and cannot be assumed to be completely absent of risk.

- **False-positive considerations**:
  - The lack of flagged signals in `fact-0008` and `fact-0013` indicates that the static analysis rules did not trigger on the source code. This is a strong indicator of a benign package, but it is not a guarantee of absolute safety, as obfuscated code or dynamic behaviors not captured by static rules could theoretically exist.

## Recommended Human Follow-up
- Verify the origin and publisher of `package-a==1.0.0` to ensure it is the intended package and not a typosquatting attempt.
- Perform a manual spot-check of `case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a.py` to confirm its functionality aligns with expectations.
- If the package is approved for adoption, consider running it in a sandboxed environment with runtime monitoring enabled to observe actual execution behavior.

## Limitations
- Since no runtime observation was performed (`runtime_observation_performed: false`), dynamic behaviors such as network connections, file system modifications, or process execution at import or runtime cannot be ruled out.
- The static analysis is limited to the configured review signals; any novel or obfuscated execution patterns not covered by the static compiler would not be detected.
- The analysis is based solely on the provided static evidence and does not include external threat intelligence or vulnerability database lookups.

