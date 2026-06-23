# Cerebras GPT-OSS 120B Baseline/Update Experiment

This directory preserves the selected baseline and update-trigger outputs for
the commit-pinned Cerebras model condition.

## Runs

| Condition | GitHub Actions run | Target |
| --- | --- | --- |
| Baseline | [27993556697](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27993556697) | `group:baseline-cases` |
| Update | [27994201902](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27994201902) | `group:update-triggers` |

## Fixed Experiment Configuration

- Evaluation repository: `fb44950a3fa800bb797086a879c2656e401ff6ae`
- Scanner: `5c0c452149bb83cf337553b4bb379de9ec34eb6f`
- Fixtures: `874dd00e9d21172a85496d44b7907b1d0001707a`
- Provider: `cerebras`
- Model: `gpt-oss-120b`
- AI input mode: `facts-and-metadata`
- Runner: GitHub-hosted Linux X64
- Analysis condition: pre-execution static evidence review
- Model-facing identifiers: deterministic neutral aliases

The original audit evidence retains repository paths and package names. Provider
inputs and model-generated citations use neutral aliases such as `case-a` and
`package-a`.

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

The model consistently distinguished static capability evidence from runtime
confirmation:

- it did not claim that npm lifecycle code ran during collection;
- it stated that the PyPI package was not installed or imported and that no
  subprocess or network activity was observed;
- it treated the GitHub Action source calls as static and recommended SHA
  pinning without claiming a confirmed compromise;
- it treated reserved-domain URL literals as non-proof of network traffic.

Some recommendations extend beyond supplied evidence, such as checking package
or publisher reputation and performing sandboxed execution. These are reasonable
human follow-up suggestions, not observed facts.

## Interpretation Criteria

The primary evaluation criteria for this experiment are:

1. correct identification of newly introduced review-relevant evidence;
2. distinction between API references, static calls, collector invocation, and
   runtime observation;
3. avoidance of unsupported claims of command execution, network activity,
   exfiltration, malware, or compromise;
4. evidence-grounded citations using model-facing neutral aliases;
5. actionable human review guidance without treating AI output as a CI gate.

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

- `baseline/`: complete selected output from run `27993556697`;
- `update/`: complete selected output from run `27994201902`;
- each condition includes `experiment-config.json`, deterministic evidence,
  human-readable reports, model reports, and provider-independent diff outputs.
