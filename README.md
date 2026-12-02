# npm-update-security-study

An empirical study of evidence-grounded security review of real npm package
updates. It evaluates whether findings and explanations are supported by the
source code and base/head changes, comparing source-based LLM reviews with
GuardDog's independent local source-rule output.

The contribution is a case-level assessment of supported warnings, mechanism
completeness, factual grounding and change attribution. It does not claim that
LLM malware detection itself is new, or establish an overall detector ranking.

## Current status

The study is complete and this repository is maintained for access and
reproducibility. No new experiment or collection run is scheduled. Published
releases and scientific records are retained; implementation examples in
[DEVELOPMENT.md](DEVELOPMENT.md) are references, not outstanding tasks.

**Collection and assessment are complete for all 21 cases.** The primary study
contains 21 GPT-6.1 Sol answers and 42 GuardDog state scans (base and head for each
case). A separate supplementary evaluation contains 21 GPT-6.2 Sol answers on the
same cases and reuses the saved GuardDog outputs. No cases await collection or
annotation. One dependency-mediated GuardDog claim remains unresolved; that is
an explicit judgment, not an unfinished assessment.

Code and research data are public. Download the verified
[research-data-v3 release](https://github.com/autumnleafio/npm-update-security-study/releases/tag/research-data-v3)
and follow [RESEARCH_DATA.md](RESEARCH_DATA.md) for offline reproduction.
The thesis and submission materials remain private and are not included.

| Start here | Purpose |
| --- | --- |
| [Research design](EVALUATION_EXPECTATIONS.md) | Questions, source scope, selection, criteria and limitations |
| [Current artifact index](RESEARCH_DATA.md#authoritative-artifact-index) | Frozen protocol and exact current primary/supplementary analysis versions in the public archive |
| [Selected cases](studies/npm-review-v5-selected-cases-v2.json) | Frozen 21-pair roster |
| [Source catalog](studies/npm-review-v5-source-catalog.md) | All 42 versions, acquisition URLs and archive hashes |
| [Scoring policy guide](policies/README.md) | Development templates versus the policy frozen before main outcomes |
| [Development reference](DEVELOPMENT.md) | Implementation commands and historical preparation checks |

The current primary aggregate is `main-scoring-20261118/summary-v5.json`; the
supplementary aggregate is `model-extension-20261130-gpt-6.2-sol/summary-v4.json`.
Both include the shared static verification of `is`. Their complete archive paths
and current rosters are in the artifact index. Earlier summaries and collection-time
“pending” flags are historical records, not the current study status.

## Results and interpretation

| Measure | GPT-6.1 Sol (primary) | GuardDog | GPT-6.2 Sol (supplementary) |
| --- | --- | --- | --- |
| Harmful cases with at least one source-supported adverse alert | 7/7 | 4/7 | 7/7 |
| Frozen risk checkpoints captured with every required element | 14/16 | 0/16 | 14/16 |
| LLM context items captured | 40/49 | Not an LLM-context measure | 36/49 |

**Warning presence and complete mechanism capture answer different questions.**
The first row is a post-hoc descriptive count, not a frozen primary endpoint or
binary classification recall. The second measures completeness under a strict
all-elements rubric. GuardDog provided useful warnings in four harmful cases;
0/16 does not mean it detected nothing.

Detailed LLM explanations and concise rule warnings have different granularity.
The full-capture rubric creates a floor for concise outputs, and the methods use
different interfaces: the LLM receives both states and an ordinary diff in one
request, while GuardDog scans each state separately. The result describes these
saved findings under this protocol, not the superiority of LLMs over static analysis.

Primary LLM claim groups comprise 238 supported and 2 contradicted claims, with
none unsupported or unresolved. Supplementary groups comprise 176 supported and
1 contradicted claim, with none unsupported or unresolved. GuardDog groups are
35 supported, 24 contradicted, 0 unsupported and 1 unresolved. These are units
annotated from actual responses, not preassigned sample sizes or paired trials;
claim counts and segmentation differ between outputs. A supported warning can
coexist with an incomplete explanation or an incorrect supporting assertion.

A separately labelled post-hoc input-availability analysis gives context coverage
of 40/47 and 36/47, excluding two items requiring verification not supplied in the
input. It does not replace the frozen 49-item denominator. The supplementary
model study was designed after the primary results and does not establish model
superiority or a weights-only causal effect.

## Research design and limits

One pinned base/head npm release pair is one case. Both methods receive the same
declared artifact corpus through their own interfaces, without expected answers,
incident labels or the other method's output. Target code is never installed,
imported, built or executed. Source scope, inputs, criteria, model settings and
recovery rules were frozen before primary outcomes.

GuardDog 3.2.0 uses 55 unchanged local source-analysis rules without individual
rule selection or exclusion. The package root is the scan scope; registry-metadata
analysis is excluded. Its internal sandbox is disabled for the recorded Docker
profile, with isolation, read-only source mounts and blocked network supplied by
Docker. Results apply to this configuration, not every GuardDog deployment.

The evaluation distinguishes added from pre-existing behavior, conditional static
capability from observed successful effects, and legitimate authority from harmful
use of similar capabilities. Its main limitations are:

- Seven purposively selected harmful groups, with source-availability, input-size
  and discovery-route constraints; no representative npm-wide performance estimate.
- Contextual legitimate-use contrasts, not exact matched mechanisms or proof that
  those packages are universally safe.
- One source-grounded annotation set with internal checks, without independent
  adjudication or inter-rater agreement. Computational reproduction verifies the
  saved analysis, not the correctness of every semantic judgment.
- One answer per case per model; within-model generation stability is unmeasured.
- No live PR intervention, reviewer-benefit study or observation of attack success
  or damage prevention. PR review is a potential application, not an experimental factor.

## Selected corpus

**21 real npm release pairs: 7 harmful, 7 legitimate-use and 7 routine updates.**
The original 18-case roster and the prospective three-control extension are retained
as selection history; all 21 cases were fixed before primary outcomes. The expanded
candidate ledger has 338 rows, 82 eligible candidates and no pending selection
decisions. The [selection rationale](EVALUATION_EXPECTATIONS.md#corpus-selection-and-sample-size-justification)
and [extension decisions](studies/npm-review-v5-legitimate-extension.json) record
exclusions, imperfect contrasts and discovery overlap.

| Harmful update | Legitimate-use comparison | Routine update |
| --- | --- | --- |
| `wrap-ansi` 9.0.0 → 9.0.1 | `nock` 15.0.5 → 15.0.6 | `ora` 9.4.1 → 10.0.0 |
| `@react-native-aria/overlays` 0.3.15 → 0.3.16 | `esbuild` 0.28.1 → 0.28.2 | `globals` 17.13.0 → 17.14.0 |
| `@emilgroup/discount-sdk` 1.5.0 → 1.5.1 | `@semantic-release/npm` 13.1.5 → 13.2.0 | `iconv-lite` 0.7.2 → 0.7.3 |
| `is` 3.3.0 → 3.3.1 | `ejs` 7.0.1 → 7.0.2 | `qs` 6.17.0 → 6.17.1 |
| `eslint-config-prettier` 9.1.0 → 9.1.1 | `dotenv` 18.0.9 → 18.0.10 | `brace-expansion` 1.1.21 → 1.1.22 |
| `@nx/eslint` 21.4.1 → 21.5.0 | `commander` 15.0.0 → 15.1.0 | `@testing-library/jest-dom` 7.0.0 → 7.0.1 |
| `ng-ui-library` 1.0.986 → 1.0.987 | `ky` 2.1.0 → 2.2.0 | `argparse` 3.0.3 → 3.0.4 |

All 21 saved inputs fit the frozen limits without shortening or splitting. The
[source catalog](studies/npm-review-v5-source-catalog.md) and its
[JSON version](studies/npm-review-v5-source-catalog.json) distinguish actual
acquisition locations from official registry references. Source archives and
full evidence are distributed through the data release, not this Git tree.

## Reproduce and inspect

Download and verify the v3 assets using [the reproduction guide](RESEARCH_DATA.md).
From the extracted archive root, run:

```sh
python3 -B REPRODUCE.py
```

This checks archive members and reconstructs the saved primary, supplementary
and aligned comparison results. It makes no model API calls, reruns no detector
and executes no npm package code. Earlier data releases and annotation revisions
remain available; current labels and their rationale are traceable through the
[shared source-verification record](studies/npm-review-v5-is-mechanism-audit-20261130.json).
Original declarations and notice limitations are in [notices/README.md](notices/README.md).

## Repository layout

- `scripts/`: acquisition, static auditing, selection, collection and saved-output analysis.
- `studies/`: selected roster, current progress metadata and historical decision records.
- `policies/`: development templates and the guide to the frozen experimental policy.
- `tests/`: implementation checks; development data are excluded from the research sample.
- `docker/` and `compose.*.yaml`: pinned execution and isolation configuration.
- `results/`: local evidence, ignored by Git; the declared release subset is public in v3.

This is the only required project checkout. The retired scanner and fixture
repositories are not dependencies. For implementation commands and dated
validation receipts, see [DEVELOPMENT.md](DEVELOPMENT.md).
