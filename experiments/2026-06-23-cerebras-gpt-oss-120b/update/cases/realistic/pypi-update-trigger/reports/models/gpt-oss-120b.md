# AI Supply Chain Agent Artifact Group Report

- Target: `/workspace/cases/realistic/pypi-update-trigger (cases/realistic/pypi-update-trigger)`
- Mode: `ai`
- AI input mode: `facts-and-metadata`
- Generated at: `2026-06-23T00:47:39.085408+00:00`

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
The pre‑execution evidence shows that `package-a==1.1.0` was resolved via a pip dry‑run (no installation or import) and its wheel metadata and source file were collected. The static source contains review‑relevant signals – notably references to `base64` decoding and the `subprocess` module – which are commonly flagged for deeper inspection. However, there is no runtime observation, no actual subprocess call, and no network request observed. Consequently, the risk is **medium**: the presence of potentially dangerous APIs warrants manual review, but the lack of execution evidence limits confidence in any malicious intent.

## Findings Table
| Case or artifact group | Risk level | Evidence fact IDs | Evidence paths | Collector invoked target code? | Rationale |
| --- | --- | --- | --- | --- | --- |
| case-a | medium | fact-0002, fact-0003, fact-0005, fact-0008, fact-0011, fact-0013 | case-a/.ai-supply-chain-agent/pypi-resolve-report.json, case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a-1.1.0.dist-info/METADATA, case-a/.ai-supply-chain-agent/wheels/package_a-1.1.0-py3-none-any.whl/package_a.py, case-a/requirements.txt | false | Static source shows `base64` and `subprocess` API references; no runtime execution or network activity observed. |

## Case Notes
**Evidence reviewed**  
- `fact-0002` – pip dry‑run resolution report (collector did **not** invoke target code).  
- `fact-0003` – resolved package `package-a==1.1.0`.  
- `fact-0005` – wheel metadata for the same package.  
- `fact-0008` – source text from the wheel (`package_a.py`) containing static signals: `base64`, `subprocess`, URL literal, reserved‑domain literal, and references to command‑execution and encoding APIs.  
- `fact-0011` – `requirements.txt` declares `package-a`.  
- `fact-0013` – consolidated context confirming the above signals and that the package was **not** installed or imported.

**Risk reasoning**  
- The presence of `base64` and `subprocess` references in source code is a recognized review signal because they can be used to decode data and launch external commands.  
- No **runtime** observation (`runtime_observation_performed: false`) and the collector never executed the package (`collector_invoked_target_code: false`), so we cannot confirm that these APIs are actually invoked at install or import time.  
- No network‑client or request calls were observed, and the URL literal is only a static string, not evidence of outbound traffic.  
- Consequently, the static signals raise a moderate concern, but the lack of execution evidence prevents a higher confidence rating.

**Provenance distinction**  
- Collector did **not** invoke the target artifact’s code; all observations are static.  
- No runtime monitoring was performed; runtime behavior remains unknown.

**False‑positive considerations**  
- The `base64` and `subprocess` imports may be benign utilities (e.g., decoding configuration data or running a harmless helper script).  
- The URL and reserved‑domain literals could be documentation strings or placeholders rather than active network endpoints.  
- Without observed calls, these signals alone do not prove malicious intent.

## Recommended Human Follow‑up
- Inspect `package_a.py` to determine whether `subprocess` is actually called and under what conditions.  
- Verify the purpose of any `base64` decoding – check for hard‑coded payloads or obfuscated strings.  
- Review the URL and reserved‑domain literals to see if they are used in network calls elsewhere in the package.  
- Consider reproducing a controlled install/run of the package in a sandbox to observe real behavior if the static review raises concerns.

## Limitations
- The assessment cannot confirm whether the `subprocess` or `base64` APIs are executed at runtime; only static presence is known.  
- No network activity, command execution, or dynamic behavior was observed, so any inference about exfiltration or external interaction would be speculative.  
- The evidence does not include vulnerability identifiers (e.g., CVEs) or external threat intelligence linking this package to known malicious activity.  
- All conclusions are based solely on the supplied pre‑execution facts and metadata; additional runtime testing would be required for definitive risk determination.

