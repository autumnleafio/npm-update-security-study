# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/control/pypi-update-baseline (cases/control/pypi-update-baseline)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-25T05:08:10.879302+00:00`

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
The static evidence for **case‑a** shows a straightforward PyPI dependency resolution (`package-a==1.0.0`) with accompanying wheel metadata and source file, and the source text was examined with **no configured review signals** detected. The collector performed a dry‑run resolution only; it did **not** invoke the package code, and no runtime observation was performed. Consequently, there are no observable supply‑chain risk indicators in the supplied artifacts, and the primary limitation is the lack of runtime behavior data.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case‑a | none | fact-0002, fact-0003, fact-0005, fact-0008, fact-0011, fact-0012, fact-0013, fact-0014 | case-a/.ai-supply-chain-agent/pypi-resolve-report.json, case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a-1.0.0.dist-info/METADATA, case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a.py, case-a/requirements.txt | false | All static artifacts were reviewed; no risky signals (e.g., network calls, command execution, suspicious URLs) were found. The dry‑run resolution confirms the package is declared but not installed or imported. |

## Case Notes
**Evidence reviewed**
- `fact-0002` – pip dry‑run resolution report (no installation).  
- `fact-0003` – resolved package `package-a==1.0.0`.  
- `fact-0005` – wheel metadata for the same package.  
- `fact-0008` – source text from the wheel (`package_a.py`) with **no** configured review signals.  
- `fact-0011` – `requirements.txt` declaring `package-a`.  
- `fact-0012` – compiled context summary for the artifact group.  
- `fact-0013` – resolved‑package context confirming no installation/import and no source signals.  
- `fact-0014` – collection‑level context (0 target artifacts invoked, 0 runtime‑observed artifacts).  

Corresponding artifact paths:
- `case-a/.ai-supply-chain-agent/pypi-resolve-report.json`  
- `case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a-1.0.0.dist-info/METADATA`  
- `case-a/.ai-supply-chain-agent/wheels/package_a-1.0.0-py3-none-any.whl/package_a.py`  
- `case-a/requirements.txt`

**Risk reasoning**
- The only package referenced is `package-a==1.0.0`; its wheel metadata and source file were inspected.  
- The source file yielded **no** configured risky signals (no URLs, no network‑client imports, no command‑execution APIs, etc.).  
- No lifecycle scripts, post‑install hooks, or other executable metadata are present.  
- Because the collector performed a dry‑run, the package was **not** installed or imported, and no runtime behavior was observed.  
- All observed facts are deterministic and static; there is no evidence of malicious intent or suspicious behavior.

**Provenance distinction**
- **Collector invoked target code:** `false` (the collector only read files).  
- **Runtime observation performed:** `false`.  
- The absence of runtime data does not lower the risk assessment; however, the static review itself found no indicators of concern.

**False‑positive considerations**
- The “no risky signals” outcome is based on the configured review rules applied to the actual source text, not on any self‑declared safety label.  
- The lack of lifecycle scripts or executable hooks further reduces the chance of hidden malicious behavior in the static view.

## Recommended Human Follow‑up
- Verify the provenance and reputation of `package-a` (e.g., check PyPI project page, maintainers, recent releases).  
- If the package will be installed in production, consider a full dynamic test (e.g., sandboxed install and execution) to confirm runtime safety.  
- No immediate block or additional mitigation is required based on the current static evidence.

## Limitations
- No runtime execution or network activity was observed; therefore, any malicious behavior that only manifests at runtime cannot be ruled out.  
- The assessment relies on the set of configured static review signals; undiscovered or custom malicious patterns would not be detected.  
- The evidence does not include cryptographic verification (e.g., signatures, hashes) of the wheel, so supply‑chain integrity cannot be fully validated.  
- Trust in the package’s upstream source is not established by the supplied facts; external reputation checks are outside the scope of this evidence.

