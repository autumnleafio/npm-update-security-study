# Groq Llama 3.3 70B Baseline/Update Experiment

This directory preserves the selected baseline and update-trigger outputs for
the commit-pinned Groq Llama model condition.

## Runs

| Condition | GitHub Actions run | Target |
| --- | --- | --- |
| Baseline | [27997196081](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27997196081) | `group:baseline-cases` |
| npm update | [27997592170](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27997592170) | `cases/realistic/local-registry-npm-update-trigger` |
| PyPI update | [27997603835](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27997603835) | `cases/realistic/pypi-update-trigger` |
| GitHub Actions update | [27997613601](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27997613601) | `cases/realistic/github-actions-update-trigger` |

The update cases were run individually to keep each Groq request within the
available provider-tier token limit while preserving the same evidence mode and
case contents.

## Fixed Experiment Configuration

- Evaluation repository: `1284187dcf303114ab608d16f0933db0f680c876`
- Scanner: `5c0c452149bb83cf337553b4bb379de9ec34eb6f`
- Fixtures: `874dd00e9d21172a85496d44b7907b1d0001707a`
- Provider: `groq`
- Model: `llama-3.3-70b-versatile`
- AI input mode: `facts-and-metadata`
- Runner: GitHub-hosted Linux X64
- Analysis condition: pre-execution static evidence review
- Model-facing identifiers: deterministic neutral aliases

The evaluation SHA includes only previously selected experiment outputs beyond
the earlier model conditions. No case, baseline, workflow, scanner, or fixture
change was introduced for this model comparison.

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
provider-independent diffs are identical to the Cerebras and Groq Qwen
experiments.

## Llama Assessment

The model's absolute update reports rated all three update cases as medium risk.
Its relative reviews correctly identified the newly introduced review signals
and repeatedly distinguished pre-execution static analysis from runtime
observation:

- the npm lifecycle script and `child_process` signal were not treated as proof
  that the script ran;
- the PyPI imports were described as potential capabilities rather than
  confirmed malicious behavior;
- the GitHub Action's URL literal was not treated as proof of a network request;
- no case was described as a confirmed compromise.

Two calibration issues are relevant:

1. The baseline npm case was rated medium even though it had no lifecycle
   scripts or configured risky source signals. Cerebras and Qwen rated the same
   case low. This indicates a more conservative baseline tendency and reduces
   separation between the baseline and update absolute ratings.
2. The PyPI reports use phrases such as "command execution APIs" when the
   deterministic evidence establishes `subprocess` and `base64` references but
   no command-execution call. The reports still state that execution was not
   observed, but the capability wording is stronger than the supplied fact.

## Comparison with Other Model Conditions

All three evaluated model conditions identify the update deltas and avoid
claiming confirmed execution, communication, malware, or compromise.

| Model | Baseline npm | Baseline PyPI | Baseline GitHub Actions | Update absolute ratings | Notable interpretation issue |
| --- | --- | --- | --- | --- | --- |
| Cerebras `gpt-oss-120b` | low | low | medium | all medium | comparatively precise evidence terminology |
| Groq `qwen/qwen3-32b` | low | low/none | medium | all medium | described a no-signal fact as "marked as safe" |
| Groq `llama-3.3-70b-versatile` | medium | low | medium | all medium | conservative npm baseline and stronger PyPI capability wording |

This is a descriptive comparison of one output per case, not evidence of a
stable model ranking.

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
- The update condition combines three individual runs.
- A single output per case does not measure model response variance.
- Hosted runner images, provider implementations, and hosted model behavior are
  not fully content-addressed.

## Stored Outputs

- `baseline/`: complete selected output from run `27997196081`;
- `update/cases/realistic/`: selected case outputs from the three individual
  update runs;
- `update/individual-run-configs/`: exact configuration record for each
  individual update run.
