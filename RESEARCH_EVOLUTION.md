# Research Evolution and Evidence-Semantics Record

This document records how the controlled AI advisory evaluation evolved, which
problems were observed, what changed, and what improved or regressed. It is a
research audit trail rather than model input. Scanner collectors must not ingest
this document.

## Why this record matters

A final successful run does not by itself demonstrate that the evaluation is
valid. The research also needs to show:

- which failure modes were observed;
- which hypotheses motivated each change;
- whether the change improved precision, recall, reliability, or reproducibility;
- which trade-offs and limitations remain;
- which repository, scanner, fixture, provider, and model versions produced the
  reported result.

This record separates evidence-engineering improvements from changes in model
behavior. Deterministic evidence and risk-relevance classification are evaluated
before interpreting advisory prose.

## Controlled evaluation design

The primary experiment compares three static baseline/update pairs:

| Ecosystem | Baseline | Update |
| --- | --- | --- |
| npm | dependency `1.0.0` without a lifecycle script | dependency `1.1.0` with a `postinstall` script and command-execution source evidence |
| PyPI | package `1.0.0` without configured review signals | package `1.1.0` with `subprocess` and `base64` references |
| GitHub Actions | external action at `update-action-v1` | the same action path at `update-action-v3`, with static call-level review evidence |

The scanner collects artifacts without executing dependency or action code:

- npm uses installation with lifecycle scripts disabled;
- PyPI uses dry-run resolution and reads wheel archives without installation or import;
- GitHub Action source is read from an archive and is not run.

The provider-independent comparison is generated first from deterministic
`evidence.json` files. Gemini then reviews the same evidence or evidence diff.
AI output remains advisory and is not a CI gate.

## Evolution timeline

### 1. Static baseline/update pairs and deterministic comparison

The first design established separate control and update directories and mapped
each update case to reviewed baseline evidence. Comparison-path normalization
removed case prefixes and state-specific path tokens so that unchanged artifacts
could match across baseline and update directories.

Improvement:

- the experiment became reproducible without executing an actual supply chain attack;
- relative changes could be evaluated independently of model prose;
- npm, PyPI, and GitHub Actions used the same baseline/update method.

Cost:

- the setup models two static states rather than observing a live update event;
- generated baseline evidence must be invalidated when collectors or schemas change.

Relevant implementation history:

- eval-targets commits `6a79b53`, `2cd80d9`, and `7e5ef0d`;
- scanner commits `990916e` and `0a4301b`.

### 2. Removal of evaluation-ground-truth leakage

Early cases and fixtures contained words such as `safe`, `benign`, `fixture`,
`inert`, and explicit expected outcomes. These labels could allow a model to
infer the intended answer instead of reasoning from observed evidence.

The repositories were changed so that:

- safety policy and expected outcomes live out of band;
- collected source, package metadata, workflows, and fixture metadata no longer
  disclose the intended assessment;
- model prompts treat orchestration labels such as `control`, `realistic`,
  `baseline`, and `trigger` as unverified;
- stale baselines created from contaminated inputs were removed and regenerated.

Improvement:

- stronger internal validity because the model must reason from artifacts and
  deterministic facts;
- clearer separation between researcher ground truth and model-visible evidence.

Remaining limitation:

- structural path labels are still visible for orchestration. A fully blinded
  experiment still requires neutral model-facing aliases.

Relevant commits:

- eval-targets `2bb95f4`;
- scanner `6e0c657`;
- fixtures `015fe84`.

### 3. Separation of static capability evidence from observed execution

The original source scanner grouped suspicious-looking strings under broad
"risky text" semantics. This made it too easy for advisory output to imply that
an import, URL, or function name represented executed behavior.

Scanner commit `ccc1072` added explicit deterministic fields for:

- URL literals and reserved-domain literals;
- network-client references and network-request calls;
- environment access;
- command-execution API references and calls;
- dynamic execution calls;
- shell download pipes;
- encoding API references;
- whether collection executed the artifact.

Improvement:

- evidence can distinguish API presence, a statically observed call, and runtime execution;
- npm lifecycle, PyPI wheel, and GitHub Action source evidence use the same vocabulary;
- prompts can make narrower claims from explicit fields.

Cost:

- evidence became more verbose;
- schema changes invalidated existing baseline evidence;
- regular-expression matching still lacks AST-level language semantics.

Baseline run
[27871336192](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27871336192)
showed that model assessments correctly stated that no collected code executed.
It also exposed an aggregation problem: schema and metadata changes were counted
as risk-relevant additions for the GitHub Actions and PyPI controls.

### 4. URL-only evidence was still overinterpreted

Update run
[27897502873](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27897502873)
correctly found the npm lifecycle script and PyPI source references, but URL
literals were still represented as risk signals.

Observed effects:

- GitHub Actions: a reserved-domain URL was described as possible telemetry,
  external interaction, exfiltration, or command-and-control intent;
- npm and PyPI: URLs added weight even though no network client or request call
  was observed;
- deterministic risk-relevant counts were inflated to 5 for GitHub Actions, 9
  for npm, and 6 for PyPI.

The reports included limitations saying that no network activity was proved, but
the primary risk reasoning still gave the URL too much weight. This was a
precision problem, not merely a wording preference.

### 5. URL neutralization and `exec` disambiguation

Scanner commit `c24bcd6` changed the evidence model so that:

- a URL without another review signal becomes `source_text_observation`;
- URL details remain available as neutral evidence;
- URL-only facts are excluded from risk-relevant aggregation;
- prompts explicitly prohibit inferring network behavior from a URL literal;
- JavaScript `childProcess.exec()` is treated as a command-execution call, not
  Python/JavaScript dynamic `exec()` evaluation.

Improvement:

- URL visibility was preserved without treating the string as behavior;
- command execution and dynamic language evaluation became more accurately separated;
- model reports became less speculative about communications.

Trade-off:

- neutralizing URL-only evidence can reduce recall if a custom or aliased network
  wrapper is not recognized by the current regular expressions;
- AST and data-flow analysis would be needed to resolve that limitation without
  reintroducing URL-based false positives.

### 6. Invalid model input and overly broad risk aggregation

Run
[27903756923](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27903756923)
used `gemini-２.5-flash`, where `２` was a full-width Unicode character. GitHub
Actions completed because unavailable advisory reports are valid artifacts, but
all Gemini requests returned HTTP 400 and report filenames were normalized to
`gemini--.5-flash.md`.

The same run showed that deterministic baseline differences were still counted
as risk-relevant when their fact types were not explicitly benign. GitHub
Actions reported 1 and PyPI reported 2 risk-relevant additions even though the
differences were schema or package-resolution metadata.

Scanner commit `4e6f8f2` therefore:

- validates selected model IDs as ASCII before collection or API requests;
- replaces catch-all risk classification with explicit benign and risk fact-type sets;
- keeps explicit behavioral fields and source signals risk-relevant.

Improvement:

- malformed model IDs now fail immediately with exit code 2 and a clear message;
- metadata and schema churn no longer inflate risk counts;
- deterministic risk summaries align more closely with their stated meaning.

Trade-off:

- an allowlist improves precision but a new risk-bearing fact type must be added
  deliberately or it may be omitted from the risk-relevant subset. Tests and
  review are required whenever the evidence vocabulary expands.

### 7. Baseline recalibration after evidence changes

Baseline run
[27922681963](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27922681963)
used scanner commit `4e6f8f2` and `gemini-2.5-flash`.

Results:

| Baseline case | Added risk-relevant facts |
| --- | ---: |
| npm | 0 |
| PyPI | 0 |
| GitHub Actions | 0 |

The remaining PyPI difference included a changed wheel SHA256 for the same
fixture version. This is evidence of different archive bytes, but the current
experiment did not establish a source-level behavioral change. It was retained
for auditability and not classified as a risk signal.

Gemini noticed that `url_literal` disappeared from `checked_signals` and suggested
that URL detection might have been removed. That interpretation was incomplete:
URL detection remained present through `url_literal_observed` and `url_literals`;
only its classification as a risk signal changed. Refreshing the baseline removed
this one-time schema delta from subsequent update comparisons.

### 8. Final update-trigger validation

Final run
[27923185398](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27923185398)
used:

- eval-targets commit `fa7f8bf4bfe31d48b1b69363e23fdd12d944bd10`;
- scanner commit `4e6f8f21f6058f8bcefd4594eb27604b181eb291`;
- fixtures commit `35213a0def7f9c8803d416fe22a7f5cf1f93a22d`;
- provider `gemini`;
- model `gemini-2.5-flash`;
- input mode `facts-and-metadata`.

Results:

| Ecosystem | Deterministic risk-relevant additions | Gemini assessment | Interpretation |
| --- | ---: | --- | --- |
| npm | 3 | Medium | Detected a direct dependency `postinstall`, `child_process`, and a statically observed command-execution call; did not claim execution or network activity. |
| PyPI | 2 | Medium | Detected `subprocess` and `base64` capability evidence; correctly stated that the wheel was not installed, imported, or executed. |
| GitHub Actions | 1 | Low | Preserved the unpinned-action risk and treated the added reserved-domain URL as neutral; did not infer network activity. |

This is a substantial precision improvement over run `27897502873`. The scanner
retained review-relevant evidence while the model stopped treating URL presence
as proof of external communication.

## Before-and-after summary

| Area | Earlier behavior | Current behavior | Net effect |
| --- | --- | --- | --- |
| Ground-truth labels | Safety and expected-result wording could appear in collected inputs | Ground truth is maintained out of band | Better internal validity |
| Source semantics | Suspicious text was grouped broadly | References, calls, observations, and execution are separate | Better explanatory precision |
| URL handling | URL literals contributed directly to risk | URL-only facts are neutral observations | Fewer false positives |
| Command semantics | `exec` patterns could conflate command APIs and dynamic evaluation | `childProcess.exec()` and language `exec()` are separated | Better classification |
| Difference aggregation | Unknown non-benign fact types defaulted to risk-relevant | Explicit benign/risk sets and behavioral fields are used | Lower metadata noise |
| Model configuration | Unicode lookalikes reached the provider and failed late | Model IDs are validated before scanning | Better CI reliability |
| Baselines | Schema changes produced misleading deltas | Baselines are regenerated after reviewed schema changes | Cleaner relative evaluation |

## What became worse or more expensive

The improvements introduced real costs:

- more evidence fields and tests increase implementation and maintenance complexity;
- evidence-schema changes require baseline regeneration and can temporarily
  dominate relative comparisons;
- explicit risk fact-type sets require maintenance as new collectors are added;
- URL neutralization favors precision over recall when network behavior is hidden
  behind aliases or wrappers;
- PyPI fixture wheel hashes may change across rebuilds, creating reproducibility
  noise even when source behavior is unchanged;
- stricter prompts reduce unsupported claims but do not make model output
  deterministic.

The final validated run used `update-action-v2`, whose source added inert
strings but no recognized network-request or command-execution call. That
historical state therefore measured false-positive calibration more strongly
than positive behavior detection. The primary case was subsequently moved to
`update-action-v3` to restore symmetry with the npm and PyPI positive cases.

### 9. GitHub Actions positive-case alignment

The primary GitHub Actions update case now compares `update-action-v1` with
`update-action-v3`. The v3 source contains an uninvoked function with:

- `fetch()` against a reserved domain;
- `process.env.RUNNER_OS` access;
- base64 decoding;
- `childProcess.exec()` with a fixed, side-effect-free command.

The function is not called by the action entry point. This preserves the static,
non-executing experiment while providing positive call-level evidence comparable
to the npm and PyPI cases.

The existing `update-action-v2` tag is not moved. It remains a reproducible
historical URL-only calibration state for run `27923185398` and related results.

Expected improvement:

- GitHub Actions can now test positive detection of network and command-execution
  calls rather than only mutable-ref risk;
- the model must still distinguish static calls from actual execution and network
  activity;
- all three primary ecosystems now contain newly introduced review-relevant
  capability or call evidence.

New validation requirement:

- use the immutable `update-action-v3` tag at fixture commit `0618d95`;
- rerun the baseline group only if scanner evidence semantics changed;
- rerun `group:update-triggers` and confirm that GitHub Actions gains
  call-level risk facts without unsupported runtime claims.

## Valid conclusions

The current experiment supports the following claims:

- deterministic evidence can distinguish static capability, statically observed
  calls, and actual collection-time execution;
- relative evidence comparison can identify review-relevant dependency changes
  without depending on provider prose;
- prompt and evidence changes reduced URL-driven overinterpretation in the tested
  Gemini run;
- npm, PyPI, and GitHub Actions updates can be assessed with ecosystem-specific
  facts under one comparison model.

It does not yet support these stronger claims:

- detection of real malware or a live supply chain compromise;
- proof of runtime network, DNS, process, or filesystem behavior;
- generalization across providers, models, temperatures, or repeated samples;
- superiority over AST, data-flow, sandbox, or specialized malware analysis;
- stable wheel-byte reproducibility across fixture rebuilds.

## Recommended next research steps

1. Preserve selected final artifacts under `experiments/` with scanner, fixture,
   target, provider, model, input mode, run URL, and artifact digest.
2. Repeat the same evidence with multiple models and repeated samples while
   keeping deterministic evidence fixed.
3. Define scoring criteria for unsupported runtime claims, correct execution
   distinctions, risk calibration, evidence citations, and actionable follow-up.
4. Make fixture wheel builds reproducible or explicitly normalize expected
   archive-hash churn.
5. Validate the new `update-action-v3` positive case and retain `v2` only as a
   historical calibration ref.
6. Treat AST, data-flow, and isolated dynamic analysis as separate experimental
   conditions rather than silently changing the current static condition.
