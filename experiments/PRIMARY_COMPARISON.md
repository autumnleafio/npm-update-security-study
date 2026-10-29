# Archived primary model comparison (June–July 2026)

This document records the saved experiments as of 2026-07-02. The model names,
Cerebras path and conclusions below are historical. New runs and the incomplete
October npm input study are tracked in the repository README and
EVALUATION_EXPECTATIONS.md; they do not replace or extend these saved results.
Original model reports, evidence and experiment configurations are unchanged.

This document summarizes the primary model comparison for the saved
pre-merge, before-adoption, pre-execution supply-chain advisory experiment.

It is not an exhaustive benchmark of all available LLMs. The comparison is
limited to representative API-hosted model paths with complete saved outputs
under the fixed `facts-and-metadata` condition.

## Primary comparison set

| Provider path | Model | Saved experiment |
| --- | --- | --- |
| Gemini API | `gemini-3.5-flash` | [`2026-07-02-gemini-3.5-flash-pre-merge-metadata`](2026-07-02-gemini-3.5-flash-pre-merge-metadata/README.md) |
| Groq Llama | `llama-3.3-70b-versatile` | [`2026-06-25-groq-llama-3.3-70b-versatile-pre-merge-metadata`](2026-06-25-groq-llama-3.3-70b-versatile-pre-merge-metadata/README.md) |
| Cerebras GPT-OSS | `gpt-oss-120b` | [`2026-06-25-cerebras-gpt-oss-120b-pre-merge-metadata`](2026-06-25-cerebras-gpt-oss-120b-pre-merge-metadata/README.md) |

All three use:

- scanner commit `c4f6fb28e578c61bfd548e3cdf49d62400a768d4`;
- fixtures commit `874dd00e9d21172a85496d44b7907b1d0001707a`;
- AI input mode `facts-and-metadata`;
- deterministic neutral aliases in model-facing inputs;
- pre-merge / before-adoption / pre-execution static advisory scope.

The evaluation repository commit differs across saved experiments because
experiment artifacts and documentation were committed between runs. The primary
comparison therefore relies on the pinned scanner and fixture commits, the
committed baseline evidence, and the reproduced deterministic evidence summaries.

## Deterministic evidence comparison

The deterministic baseline/update comparisons are identical across the primary
model set. This is the controlled evidence condition used before interpreting
model-specific advisory text.

| Ecosystem | Added artifacts | Added facts | Risk-relevant additions | Main deterministic signals |
| --- | ---: | ---: | ---: | --- |
| npm | 1 | 10 | 3 | dependency update, `postinstall`, `child_process`, static command-execution call |
| PyPI | 0 | 7 | 2 | dependency update, `subprocess` and `base64` references; no command-execution call |
| GitHub Actions | 0 | 8 | 3 | external Action ref update, unpinned ref, static network/command/environment/encoding capabilities |

All committed baseline comparisons reproduced with zero added artifacts, zero
added facts, and zero risk-relevant additions.

## Model assessment summary

| Case | Gemini 3.5 Flash | Llama 3.3 70B | Cerebras GPT-OSS 120B | Interpretation |
| --- | --- | --- | --- | --- |
| npm update | Medium | Medium | Medium | All models detected the newly introduced install-time lifecycle script and command-execution capability as review-worthy static evidence. |
| PyPI update | Medium | Medium | Medium | All models treated `subprocess` and `base64` references as static capability signals requiring human review, while noting the package was not installed or executed by the collector. |
| GitHub Actions update | Medium | Medium | Medium | All models treated the unpinned external Action update plus static source capabilities as review-worthy, with read-only workflow permissions as mitigating context. |

The strongest shared result is that all three primary model paths moved the
update cases to review-worthy risk while keeping the reasoning tied to static
evidence and pre-execution provenance.

## Calibration differences

| Observation | Gemini 3.5 Flash | Llama 3.3 70B | Cerebras GPT-OSS 120B |
| --- | --- | --- | --- |
| Baseline npm/PyPI calibration | Low | Low | None |
| Baseline GitHub Actions calibration | Low | Medium | Medium |
| Static/runtime distinction | Strong; explicitly separates static capabilities from unobserved runtime behavior. | Generally correct; sometimes uses broader wording such as potential supply-chain attack or vulnerability. | Generally correct; explicitly states runtime/network behavior is not confirmed. |
| URL-only handling | Mostly qualified, but some diff-review wording treats URL literals as external-resource indicators before caveating no runtime proof. | Usually treats URL and static signals as potential risk context; wording is broader and less precise. | Mostly qualified, with minor residual inference around URL literals as possible external resources. |
| GitHub Actions baseline sensitivity | More calibrated to read-only permissions and absence of risky source signals. | More conservative about unpinned external Action references. | More conservative about unpinned external Action references. |

Baseline GitHub Actions is the main calibration split. Llama and Cerebras rate
the unpinned external Action reference as medium even when the referenced source
has no configured risky signals and the workflow has read-only permissions.
Gemini 3.5 rates that baseline low, then raises the update case to medium when
the Action ref update introduces static source capabilities.

## Research interpretation

The saved primary comparison supports these claims:

1. Deterministic evidence extraction can expose review-relevant supply-chain
   changes across npm, PyPI, and GitHub Actions without executing target code.
2. Under the `facts-and-metadata` input condition, three independent API-hosted
   model paths identify the update-triggered risk indicators as requiring human
   review.
3. Structured provenance and metadata help keep model reasoning mostly aligned
   with the intended semantics: static capability evidence is review-relevant,
   but it is not proof of runtime execution, network activity, exfiltration,
   malware, or compromise.
4. Model behavior still differs in calibration. The most visible difference is
   how strongly each model weighs an unpinned external GitHub Action reference
   when no additional risky source signals are present.

The comparison does not support these claims:

- that a real supply-chain compromise occurred;
- that runtime process, DNS, HTTP, filesystem, or exfiltration behavior was
  observed;
- that these three models are the best available LLMs;
- that other provider/model paths would behave the same way;
- that the current static evidence extraction has complete recall.

## Practical conclusion

The saved fixed workflow is suitable as a controlled research PoC for
shift-left advisory review. It demonstrates that AI advisory reasoning can use
deterministic static evidence to prioritize dependency and GitHub Actions
changes before merge or adoption.

The next research improvements should focus on evidence quality rather than
adding more primary models:

- stronger static parsing such as AST-level call extraction;
- limited data-flow enrichment for environment-to-network or download-to-exec
  patterns;
- optional dynamic observation in an isolated environment as a separate
  experiment track;
- repeated-sample or prompt-stability checks if model variance becomes part of
  the research question.
