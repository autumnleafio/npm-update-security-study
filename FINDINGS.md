# Archived research findings (June–July 2026)

This document records the saved experiments as of 2026-07-02. The model names,
Cerebras path and conclusions below are historical. New runs and the incomplete
October npm input study are tracked in the repository README and
EVALUATION_EXPECTATIONS.md; they do not replace or extend these saved results.
Original model reports, evidence and experiment configurations are unchanged.

This document summarizes the main findings from the saved controlled
AI advisory supply-chain evaluation.

The detailed methodological history is in
[`RESEARCH_EVOLUTION.md`](RESEARCH_EVOLUTION.md). The model-by-model comparison
table is in [`experiments/PRIMARY_COMPARISON.md`](experiments/PRIMARY_COMPARISON.md).

## Research question

Can AI advisory models use deterministic, pre-execution supply-chain evidence to
identify dependency and GitHub Actions update signals that warrant human review
before merge or adoption?

## Method summary

The evaluation uses three baseline/update pairs:

| Ecosystem | Baseline state | Update state |
| --- | --- | --- |
| npm | dependency version without lifecycle script | updated dependency with `postinstall` and command-execution source evidence |
| PyPI | package version without configured review signals | updated package with `subprocess` and `base64` source references |
| GitHub Actions | external Action ref without configured risky source signals | updated external Action ref with static command, network, environment, and encoding capabilities |

The scanner first produces provider-independent `evidence.json` and
`evidence-diff.json` files. Models then review the same normalized
`facts-and-metadata` evidence package. The collector does not intentionally
execute target package or Action code, and no runtime monitoring is performed.

The primary model comparison uses three representative API-hosted model paths:

- Gemini API: `gemini-3.5-flash`;
- Groq Llama: `llama-3.3-70b-versatile`;
- Cerebras GPT-OSS: `gpt-oss-120b`.

This is not an exhaustive benchmark of all available LLMs.

## Main findings

### 1. Deterministic evidence captured the intended update signals

The update comparisons consistently produced the same provider-independent
evidence deltas:

| Ecosystem | Added artifacts | Added facts | Risk-relevant additions |
| --- | ---: | ---: | ---: |
| npm | 1 | 10 | 3 |
| PyPI | 0 | 7 | 2 |
| GitHub Actions | 0 | 8 | 3 |

All committed baseline comparisons reproduced with zero added artifacts, zero
added facts, and zero risk-relevant additions.

### 2. All three primary model paths flagged the update cases for review

All three primary models rated the npm, PyPI, and GitHub Actions update cases as
review-worthy, generally at medium risk.

This supports the core PoC claim: normalized static evidence can provide enough
context for AI advisory models to prioritize suspicious dependency and workflow
updates before merge or adoption.

### 3. Static/runtime separation mostly held

The models generally preserved the intended distinction:

- static source capabilities are review-relevant;
- collector non-execution is provenance, not proof that code is harmless;
- runtime process creation, network activity, exfiltration, malware, or
  compromise cannot be claimed without runtime observation.

This was a key improvement over earlier evidence semantics, where URL literals
and suspicious-looking text were easier to overinterpret.

### 4. Calibration differed most on GitHub Actions baselines

The main model difference was not update detection. It was baseline calibration.

Gemini 3.5 treated the GitHub Actions baseline as low risk because the workflow
used read-only permissions and the referenced Action source had no configured
risky signals. Llama and Cerebras were more conservative and rated the same
baseline medium because the external Action reference was not pinned to a full
commit SHA.

This is a useful research result: models can agree on update-triggered risk
while differing on how strongly to weight structural supply-chain hygiene issues
such as mutable Action refs.

## Practical implication

The current workflow is best interpreted as a shift-left advisory review aid,
not an autonomous CI gate.

In a practical CI setting, the AI output should be used to prioritize human
review of dependency updates, package changes, and GitHub Actions changes. It
should not fail CI solely because a model labels an artifact risky.

The most defensible current role is:

- surface deterministic evidence deltas;
- summarize why a change is review-worthy;
- distinguish static capability evidence from runtime claims;
- recommend focused human follow-up such as source review, SHA pinning, or
  sandboxed dynamic observation.

## Limitations

The saved results do not show that:

- a real supply-chain attack occurred;
- malicious runtime behavior was observed;
- network, process, filesystem, DNS, or exfiltration behavior occurred;
- the selected models are the best available LLMs;
- the result generalizes to every package ecosystem, provider, model, prompt, or
  input mode;
- the current static collectors have complete recall.

The evaluation cases are controlled simulations. They are useful for measuring
evidence semantics and advisory reasoning, but they do not replace live incident
analysis or dynamic malware behavior observation.

## Next research steps

The next improvements should focus on evidence quality and validation rather
than simply adding more models:

- AST-level static parsing for more precise function-call extraction;
- limited data-flow enrichment for patterns such as environment-to-network or
  download-to-exec;
- optional isolated dynamic observation as a separate experiment track;
- repeated-sample checks if model variance becomes part of the research
  question;
- operational experiments comparing two real repository revisions or dependency
  lockfile states.
