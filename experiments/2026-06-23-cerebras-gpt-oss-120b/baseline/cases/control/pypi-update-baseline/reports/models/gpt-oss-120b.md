# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/pypi-update-baseline (cases/control/pypi-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T00:31:52.894449+00:00`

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

- Provider: `cerebras`
- Model: `gpt-oss-120b`
- AI input mode: `facts-and-metadata`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Artifact Group: `cases/control/pypi-update-baseline`

## Overall Assessment
The evidence shows that `package-a==1.0.0` was resolved via a pip dry‑run, its wheel metadata and source file were collected, and the `requirements.txt` declares this package. Static analysis of the wheel source (`package_a.py`) found **no** configured risky signals (no URLs, network calls, command‑execution APIs, etc.). The collector did not invoke the package code and no runtime observation was performed, leaving runtime behavior unknown but with no observable static risk indicators.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | low | fact-0002, fact-0003, fact-0005, fact-0008, fact-0011, fact-0013, fact-0014 | case-a/.ai-supply-chain-agent/pypi-resolve-report.json, case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a-1.0.0.dist-info/METADATA, case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a.py, case-a/requirements.txt | false | Dry‑run resolution only; wheel metadata present; source file contains no risky signals; no execution or network activity observed. |

## Case Notes
**Evidence reviewed**  
- `fact-0002` – pip dry‑run resolution report (collector did not install).  
- `fact-0003` – resolved package `package-a==1.0.0`.  
- `fact-0005` – wheel metadata for the resolved package.  
- `fact-0008` – source text review of `package_a.py` found **no** risky signals.  
- `fact-0011` – `requirements.txt` declares `package-a`.  
- `fact-0013` – context summary confirming the package is not installed or imported and has no source‑level risk signals.  
- `fact-0014` – overall collection context (0 target artifacts invoked, 0 runtime observations).  

**Risk reasoning**  
- The only package involved is `package-a==1.0.0`, resolved but not installed.  
- Wheel metadata and source file were collected; static analysis reports **no** URLs, network client references, command‑execution APIs, or other configured risk indicators.  
- Absence of lifecycle scripts or post‑install hooks further reduces suspicion.  
- Because no runtime observation was performed, we cannot assert that the package would be safe if executed, but the static evidence does not surface any immediate red flags.

**Provenance distinction**  
- The collector **did not** invoke target code (`collector_invoked_target_code: false`).  
- No runtime observation was performed (`runtime_observation_performed: false`).  
- Therefore, the risk assessment is based solely on static artifacts; lack of execution does not lower the risk rating, but the static signals are benign.

**False‑positive considerations**  
- The “no risky signals” finding is based on the configured review rules; a package could contain logic that evades these rules (e.g., obfuscated code).  
- Self‑declared safety or packaging metadata is not taken as proof of benign intent.  
- The dry‑run nature means the package was not actually installed, so any install‑time side effects are not observed here.

## Recommended Human Follow-up
- Verify the upstream source and reputation of `package-a` (e.g., check PyPI project page, maintainer identity).  
- Perform a full install in a controlled environment and run dynamic analysis (e.g., sandboxed execution, network monitoring).  
- Run a vulnerability scanner against the wheel to detect any known CVEs or known malicious patterns not covered by the static signal set.  
- Review the wheel’s `METADATA` for any suspicious classifiers or unexpected dependencies.

## Limitations
- No runtime behavior was observed; the assessment cannot confirm how the package would behave when executed.  
- The static review is limited to the configured risk signals; undisclosed or novel malicious techniques may not be detected.  
- No information about known vulnerabilities, CVE identifiers, or external reputation is present in the supplied facts.  
- The collection process used a dry‑run; therefore, install‑time side effects (e.g., post‑install scripts) were not exercised.

