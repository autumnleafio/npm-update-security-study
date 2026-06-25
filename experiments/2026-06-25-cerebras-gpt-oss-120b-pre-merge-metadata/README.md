# Cerebras GPT-OSS 120B Pre-merge Metadata Experiment

This directory preserves the selected baseline and update-trigger outputs for
the Cerebras model condition after adding structured model-facing metadata and
explicit pre-merge / before-adoption advisory scope.

## Runs

| Condition | GitHub Actions run | Target |
| --- | --- | --- |
| Baseline | [28148147231](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/28148147231) | `group:baseline-cases` |
| Update | [28148570121](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/28148570121) | `group:update-triggers` |

## Fixed Experiment Configuration

- Evaluation repository: `e59174ed781de62a6c26523b0e16a7fd17405e65`
- Scanner: `c4f6fb28e578c61bfd548e3cdf49d62400a768d4`
- Fixtures: `874dd00e9d21172a85496d44b7907b1d0001707a`
- Provider: `cerebras`
- Model: `gpt-oss-120b`
- AI input mode: `facts-and-metadata`
- Runner: GitHub-hosted Linux X64
- Analysis condition: pre-merge, before-adoption, pre-execution static evidence review
- Model-facing identifiers: deterministic neutral aliases

This scanner condition adds model-facing `artifact_role`,
`execution_relevance`, and `static_signal_semantics` metadata. These fields are
derived from already-collected evidence and deterministic facts. They do not add
external reputation data, runtime observations, or expected outcome labels.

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

## Cerebras Assessment

The model rated all three update cases as requiring review:

- npm: medium;
- PyPI: medium;
- GitHub Actions: medium.

The model generally followed the strengthened review scope:

- it treated npm `postinstall` as install-relevant while stating that the
  collector did not execute lifecycle scripts;
- it treated PyPI `subprocess` and `base64` as static capability indicators,
  not confirmed runtime execution;
- it treated the GitHub Actions case as an unpinned external action risk before
  merge/adoption, with read-only permissions as a mitigating context;
- it distinguished static evidence from runtime observation and did not claim a
  confirmed compromise.

One minor calibration issue remains: in the npm update case, the model used
mildly inferential wording that URL literals may suggest external resources
before explicitly qualifying that URL literals are neutral static observations
and not evidence of network activity. This is treated as model behavior, not an
evidence-generation issue.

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
- The experiment does not establish generalization across other models, input
  modes, or repeated samples.
- Hosted runner images, provider implementations, and hosted model behavior are
  not fully content-addressed.

## Stored Outputs

- `baseline/`: complete selected output from run `28148147231`;
- `update/`: complete selected output from run `28148570121`;
- each condition includes `experiment-config.json`, deterministic evidence,
  human-readable reports, model reports, and provider-independent diff outputs.
