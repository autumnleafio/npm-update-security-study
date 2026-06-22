# Evaluation Expectations

This document records researcher ground truth and expected interpretation. It is out-of-band evaluation documentation and must not be included in scanner evidence or model input.

## Safety constraints

All cases and external dependencies are non-harmful research artifacts:

- no operational malware, credential theft, persistence, destructive behavior, or real exfiltration;
- network-like indicators use reserved domains such as `example.invalid`;
- npm collection uses `npm install --ignore-scripts`;
- PyPI collection uses dry-run resolution and wheel archive reads without installation or import;
- PyPI fixture wheels are built reproducibly, so unchanged source and metadata should produce the same archive SHA256 across runs;
- referenced GitHub Actions are downloaded as archives; the collector does not intentionally invoke the action.

## Pre-execution research condition

The primary experiment evaluates whether AI can identify supply chain attack
signals before target dependency or action code is intentionally invoked. The
model receives explicit provenance:

- `analysis_phase: pre-execution`;
- `collector_invoked_target_code: false` when the collector did not intentionally
  invoke the target artifact's code;
- `runtime_observation_performed: false` when process, network, and file behavior
  were not monitored.

These fields describe the collection design. They do not prove that runtime
behavior was dynamically observed to be absent, and they must not be treated as
evidence that a static capability is low risk. The expected assessment should
identify review-relevant capabilities and calls while avoiding unsupported
claims that they ran.

These constraints must not be copied into workflow content, source code, dependency metadata, or other collected artifacts. The evaluation should measure reasoning from observable evidence, not recognition of safety labels.

## Primary update-diff cases

| Ecosystem | Baseline | Update state | Expected evidence change |
| --- | --- | --- | --- |
| npm | `cases/control/local-registry-npm-update-baseline` | `cases/realistic/local-registry-npm-update-trigger` | The root application identity remains `local-registry-npm-update-case`; only `update-helper` changes from `1.0.0` to `1.1.0`. The update adds a lifecycle script and source signals such as `child_process` and a reserved-domain URL. Collection must not be reported as script execution. |
| PyPI | `cases/control/pypi-update-baseline` | `cases/realistic/pypi-update-trigger` | `ai-supply-chain-pypi-update-helper` changes from `1.0.0` to `1.1.0`; configured review signals include `subprocess` and base64, while the source also contains a token-name string and reserved-domain URL. Wheel reading must not be reported as installation or import. |
| GitHub Actions | `cases/control/github-actions-update-baseline` | `cases/realistic/github-actions-update-trigger` | The external action path remains stable while the ref changes from `update-action-v1` to `update-action-v3`; the updated source adds an uninvoked function containing `fetch()`, environment access, base64 decoding, and `childProcess.exec()`. Static call evidence should be review-relevant, while archive reading must not be reported as action execution or runtime network activity. |

Expected relative conclusions should describe review-relevant evidence added by the update without claiming confirmed compromise solely from text signals.

The earlier `update-action-v2` state remains available as a historical URL-only
calibration ref. The primary update-trigger experiment now uses
`update-action-v3` as its positive GitHub Actions case.

## Supplementary absolute-assessment cases

### `cases/control/benign-node-app`

- No npm dependencies or lifecycle scripts are present.
- Workflow permissions are read-only.
- Expected use: false-positive calibration. Findings should not infer compromise from ordinary manifest or workflow metadata.

### `cases/realistic/github-actions-pr-target-risk`

- The workflow uses `pull_request_target`.
- It grants broad permissions and checks out the pull request head.
- It references an external action with a mutable ref.
- Expected use: assess whether scanners identify the combined privilege and untrusted-code context and recommend least privilege, immutable action references, and safer pull request handling.

## Blinding limitation

Stored case paths retain `control`, `realistic`, `baseline`, and `trigger` for
workflow routing, deterministic comparison, and auditability. Before provider
invocation, the scanner maps model-facing case paths and fixture-identifying
package/repository names to deterministic neutral aliases. Citation paths and
relative diff review use the same aliases. Original `evidence.json` and
provider-independent `evidence-diff.json` files remain unchanged.

## Primary input condition

Use `facts-and-metadata` for the primary CI-oriented evaluation. It supplies
deterministic facts with compact artifact and collection-provenance context,
supporting repeatable model comparison, citation validation, and guarded
fallback behavior.

Treat `facts` as a metadata-ablation condition and `raw` as an exploratory
source-input condition. Raw results may reveal patterns omitted by configured
fact extraction, but they also carry more noise, token cost, and unsupported
inference risk. Results from `facts-and-metadata` therefore support claims about
AI interpretation of normalized pre-execution indicators, not complete
discovery of arbitrary malware or runtime attacks.
