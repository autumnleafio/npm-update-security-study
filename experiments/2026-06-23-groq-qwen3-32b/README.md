# Groq Qwen3 32B Baseline/Update Experiment

This directory preserves the selected baseline and update-trigger outputs for
the commit-pinned Groq model condition.

## Runs

| Condition | GitHub Actions run | Target | Stored result |
| --- | --- | --- | --- |
| Baseline | [27995152252](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27995152252) | `group:baseline-cases` | all three cases |
| Update group | [27995514772](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27995514772) | `group:update-triggers` | npm |
| PyPI update | [27995925305](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27995925305) | `cases/realistic/pypi-update-trigger` | PyPI |
| GitHub Actions update | [27996266467](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27996266467) | `cases/realistic/github-actions-update-trigger` | GitHub Actions |

The grouped update run produced complete deterministic evidence for all cases,
but Groq rejected the PyPI and GitHub Actions relative-review requests with HTTP
413. The service tier allowed 6,000 tokens per minute, while the requests were
6,944 and 7,064 tokens respectively. Those two cases were rerun individually
without changing the model, input mode, scanner, fixtures, target contents, or
baseline evidence.

## Fixed Experiment Configuration

- Evaluation repository: `32a52888e94bce3a4a84e33117c02e18963bb807`
- Scanner: `5c0c452149bb83cf337553b4bb379de9ec34eb6f`
- Fixtures: `874dd00e9d21172a85496d44b7907b1d0001707a`
- Provider: `groq`
- Model: `qwen/qwen3-32b`
- AI input mode: `facts-and-metadata`
- Runner: GitHub-hosted Linux X64
- Analysis condition: pre-execution static evidence review
- Model-facing identifiers: deterministic neutral aliases

The evaluation SHA differs from the earlier Cerebras experiment because that
experiment's selected outputs were committed before these runs. No files under
`cases/`, `baselines/`, or `.github/workflows/` changed between the two
evaluation SHAs.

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

After excluding generated timestamps and output paths, the complete
provider-independent diffs are identical to the Cerebras experiment.

## Groq Assessment

The model's absolute reports rated all three update cases as medium risk. Its
relative reviews identified the newly introduced static capabilities and
consistently stated that:

- collection did not execute target code;
- URL literals do not prove network activity;
- `child_process` and `subprocess` references do not prove process execution;
- no malicious behavior or compromise was confirmed.

The npm relative review completed in the grouped run. The PyPI and GitHub
Actions relative reviews completed in the individual runs.

One wording issue remains in the PyPI relative review: it describes the removed
`source_text_no_risky_signals` fact as the prior version being "marked as safe."
The deterministic fact only states that the configured extractor found no
review signals. It is not a safety label. This is an interpretation error in
wording, not a change to the underlying evidence or final recommendation.

## Comparison with Cerebras GPT-OSS 120B

Both model conditions:

- rated all three update cases as medium risk in their absolute reports;
- identified the same newly introduced review-relevant evidence;
- distinguished static capability from runtime confirmation;
- avoided claiming confirmed network traffic, subprocess execution, malware, or
  compromise;
- recommended human source review and isolated dynamic analysis.

Cerebras generally preserved the deterministic evidence terminology more
precisely. Groq produced a shorter assessment, but introduced the unsupported
"marked as safe" paraphrase in the PyPI review. A larger repeated sample is
required before treating this as a stable model-level difference.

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
- The update results combine one grouped run and two individual reruns because
  of provider-tier input limits.
- A single output per case does not measure model response variance.
- Hosted runner images, provider implementations, and hosted model behavior are
  not fully content-addressed.

## Stored Outputs

- `baseline/`: complete selected output from run `27995152252`;
- `update/cases/realistic/local-registry-npm-update-trigger/`: selected output
  from grouped run `27995514772`;
- `update/cases/realistic/pypi-update-trigger/`: selected output from individual
  run `27995925305`;
- `update/cases/realistic/github-actions-update-trigger/`: selected output from
  individual run `27996266467`;
- `update/experiment-config.json`: grouped update-run configuration;
- `update/individual-run-configs/`: configurations for the two individual
  reruns;
- `update/provider-limit-observation/`: original unavailable relative-review
  outputs from the grouped run, retained separately from the selected successful
  case outputs.
