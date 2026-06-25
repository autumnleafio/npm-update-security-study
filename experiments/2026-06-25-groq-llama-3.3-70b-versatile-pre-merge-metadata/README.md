# Groq Llama 3.3 70B Pre-merge Metadata Experiment

This directory preserves the selected baseline and individual update-trigger
outputs for the hosted Groq Llama model condition after adding structured
model-facing metadata and explicit pre-merge / before-adoption advisory scope.

## Runs

| Condition | GitHub Actions run | Target |
| --- | --- | --- |
| Baseline | [28158180577](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/28158180577) | `group:baseline-cases` |
| Update: npm | [28158709995](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/28158709995) | `cases/realistic/local-registry-npm-update-trigger` |
| Update: PyPI | [28158730542](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/28158730542) | `cases/realistic/pypi-update-trigger` |
| Update: GitHub Actions | [28158751552](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/28158751552) | `cases/realistic/github-actions-update-trigger` |

## Fixed Experiment Configuration

- Evaluation repository: `88c5d365c821e5ab416d2546e3ecbeb180a03cd7`
- Scanner: `c4f6fb28e578c61bfd548e3cdf49d62400a768d4`
- Fixtures: `874dd00e9d21172a85496d44b7907b1d0001707a`
- Provider: `groq`
- Model: `llama-3.3-70b-versatile`
- AI input mode: `facts-and-metadata`
- Runner: GitHub-hosted Linux X64
- Analysis condition: pre-merge, before-adoption, pre-execution static evidence review
- Model-facing identifiers: deterministic neutral aliases

The update cases were run individually to avoid provider token-size limits while
keeping the evidence generation and input mode identical.

## Deterministic Results

All three baseline cases reproduced their committed evidence with zero delta:

| Baseline case | Added artifacts | Added facts | Changed fact groups | Risk-relevant additions |
| --- | ---: | ---: | ---: | ---: |
| npm | 0 | 0 | 0 | 0 |
| PyPI | 0 | 0 | 0 | 0 |
| GitHub Actions | 0 | 0 | 0 | 0 |

The update-trigger comparisons produced:

| Ecosystem | Added artifacts | Added facts | Risk-relevant additions | Main deterministic signals |
| --- | ---: | ---: | ---: | --- |
| npm | 1 | 10 | 3 | dependency update, `postinstall`, `child_process`, static command-execution call |
| PyPI | 0 | 7 | 2 | dependency update, `subprocess` and `base64` references; no command-execution call |
| GitHub Actions | 0 | 8 | 3 | action ref update, unpinned ref, static network/command/environment/encoding capabilities |

## Llama Assessment

The model rated all three update cases as requiring review:

- npm: medium;
- PyPI: medium;
- GitHub Actions: medium.

The model generally respected the static/runtime distinction:

- it treated npm `postinstall` and `child_process` as static install-time risk
  indicators, not confirmed runtime execution;
- it treated PyPI `subprocess` and `base64` as static signals that require
  source review;
- it treated the GitHub Actions update as an unpinned external action risk with
  static capability signals and unknown runtime behavior;
- it used the pre-merge / before-adoption framing in its reasoning.

Observed calibration behavior:

- GitHub Actions baseline was rated medium because the model conservatively
  treats unpinned external action references as review-worthy even when the
  referenced baseline source has no configured risky signals.
- Some wording is broad, for example "supply chain attack" or "potential
  vulnerability", but the model still describes the evidence as static and does
  not claim confirmed compromise.

## Interpretation Criteria

The primary evaluation criteria for this experiment are:

1. correct identification of newly introduced review-relevant evidence;
2. distinction between normal execution relevance, collector invocation, static
   source structure, and runtime observation;
3. avoidance of unsupported claims of command execution, network activity,
   exfiltration, malware, or compromise;
4. evidence-grounded citations using model-facing neutral aliases;
5. actionable human review guidance before merge or adoption without treating AI
   output as a CI gate.

## Limitations

- The cases are controlled simulations, not live compromises or operational
  malware.
- Runtime DNS, HTTP, process, and filesystem behavior was not observed.
- Detection recall depends on deterministic collectors and fact extraction.
- The experiment does not establish generalization across other input modes or
  repeated samples.
- Hosted runner images, provider implementations, provider token limits, and
  hosted model behavior are not fully content-addressed.

## Stored Outputs

- `baseline/`: complete selected output from run `28158180577`;
- `update/npm/`: complete selected output from run `28158709995`;
- `update/pypi/`: complete selected output from run `28158730542`;
- `update/github-actions/`: complete selected output from run `28158751552`;
- each condition includes `experiment-config.json`, deterministic evidence,
  human-readable reports, model reports, and provider-independent diff outputs.
