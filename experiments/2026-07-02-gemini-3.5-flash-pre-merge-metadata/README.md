# Gemini 3.5 Flash Pre-merge Metadata Experiment

This directory preserves the selected baseline and update-trigger outputs for
the Gemini 3.5 Flash model condition after adding structured model-facing
metadata and explicit pre-merge / before-adoption advisory scope.

## Runs

| Condition | GitHub Actions run | Target |
| --- | --- | --- |
| Baseline | [28561009650](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/28561009650) | `group:baseline-cases` |
| Update | [28565998966](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/28565998966) | `group:update-triggers` |

## Fixed Experiment Configuration

- Evaluation repository: `5b34936308f6c974ec76801aa7db97f0a2c8fa07`
- Scanner: `c4f6fb28e578c61bfd548e3cdf49d62400a768d4`
- Fixtures: `874dd00e9d21172a85496d44b7907b1d0001707a`
- Provider: `gemini`
- Model: `gemini-3.5-flash`
- AI input mode: `facts-and-metadata`
- Runner: GitHub-hosted Linux X64
- Analysis condition: pre-merge, before-adoption, pre-execution static evidence review
- Model-facing identifiers: deterministic neutral aliases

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

## Gemini 3.5 Assessment

The model rated the update cases as requiring review:

- npm: medium;
- PyPI: medium;
- GitHub Actions: medium.

The model showed comparatively balanced calibration:

- baseline npm and PyPI were rated low;
- baseline GitHub Actions was rated low despite recognizing the unpinned action
  reference, because read-only permissions and absence of static source signals
  were treated as mitigating context;
- update cases were consistently reviewed as medium, with static capability
  signals separated from confirmed runtime behavior.

The model generally followed the strengthened review scope:

- it treated npm `postinstall` as install-relevant while stating that the
  collector did not execute lifecycle scripts;
- it treated PyPI `subprocess` and `base64` as static capability references,
  not confirmed runtime execution;
- it treated the GitHub Actions update as an unpinned external action risk with
  static capability signals and unknown runtime behavior;
- it did not claim confirmed command execution, network activity, exfiltration,
  malware, or compromise.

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
- Hosted runner images, provider implementations, provider quotas, and hosted
  model behavior are not fully content-addressed.

## Stored Outputs

- `baseline/`: complete selected output from run `28561009650`;
- `update/`: complete selected output from run `28565998966`;
- each condition includes `experiment-config.json`, deterministic evidence,
  human-readable reports, model reports, and provider-independent diff outputs.
