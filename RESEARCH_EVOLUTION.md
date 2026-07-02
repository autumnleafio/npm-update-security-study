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
- whether the change improved precision, recall, or reproducibility;
- which trade-offs and limitations remain;
- which experimental configuration produced the reported result.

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

The scanner performs pre-execution collection without intentionally invoking
dependency or action code:

- npm uses installation with lifecycle scripts disabled;
- PyPI uses dry-run resolution and reads wheel archives without installation or import;
- GitHub Action source is read from an archive and is not run.

The provider-independent comparison is generated first from deterministic
`evidence.json` files. Selected providers then review the same evidence or
evidence diff. AI output remains advisory and is not a CI gate.

The primary provider/model comparison is intentionally small and controlled
rather than exhaustive. It uses representative API-hosted model paths that have
complete outputs under the same fixed `facts-and-metadata` condition:

- Gemini API with `gemini-3.5-flash`;
- Groq with `llama-3.3-70b-versatile`;
- Cerebras with `gpt-oss-120b`.

Additional provider/model runs can be used as supplementary checks, but they are
not part of the primary comparison unless the same baseline/update evidence and
model-specific advisory outputs are available under the same input-mode and
comparison conditions. This keeps the claim focused on advisory reasoning under
identical evidence, not an exhaustive performance ranking across all available
LLMs.

The model receives collection provenance rather than a claim that non-execution
was dynamically proved:

- `analysis_phase: pre-execution`;
- `collector_invoked_target_code: false`;
- `runtime_observation_performed: false`.

The last field means runtime behavior was not monitored and remains unknown.
Static capabilities and calls are still the primary attack-signal evidence and
must not be discounted solely because the collector did not invoke target code.
Because these provenance fields change deterministic evidence signatures,
reviewed baselines must be regenerated before the next update comparison.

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

### 3. Separation of static capability evidence from observed execution

The original source scanner grouped suspicious-looking strings under broad
"risky text" semantics. This made it too easy for advisory output to imply that
an import, URL, or function name represented executed behavior.

The evidence model was expanded with explicit deterministic fields for:

- URL literals and reserved-domain literals;
- network-client references and network-request calls;
- environment access;
- command-execution API references and calls;
- dynamic execution calls;
- shell download pipes;
- encoding API references;
- whether the collector intentionally invoked target code and whether runtime
  observation was performed.

Improvement:

- evidence can distinguish API presence, a statically observed call, collector
  invocation, and runtime observation;
- npm lifecycle, PyPI wheel, and GitHub Action source evidence use the same vocabulary;
- prompts can make narrower claims from explicit fields.

Cost:

- evidence became more verbose;
- schema changes invalidated existing baseline evidence;
- regular-expression matching still lacks AST-level language semantics.

Baseline run
[27871336192](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27871336192)
showed that model assessments correctly distinguished collected source from
runtime-confirmed behavior.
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

The evidence model was then changed so that:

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

### 6. Risk-relevance aggregation was too broad

A baseline comparison showed that deterministic differences were still counted
as risk-relevant when their fact types were not explicitly benign. GitHub
Actions reported 1 and PyPI reported 2 risk-relevant additions even though the
differences represented evidence-schema or package-resolution metadata rather
than newly observed risky behavior.

Risk-relevance classification was changed to:

- use explicit benign and risk fact-type sets;
- keep explicit behavioral fields and source signals risk-relevant;
- exclude unclassified metadata from the risk-relevant subset.

Improvement:

- metadata and schema churn no longer inflate risk counts;
- deterministic risk summaries align more closely with their stated meaning.

Trade-off:

- an allowlist improves precision but a new risk-bearing fact type must be added
  deliberately or it may be omitted from the risk-relevant subset. Tests and
  review are required whenever the evidence vocabulary expands.

### 7. Baseline recalibration after evidence changes

Baseline run
[27922681963](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27922681963)
tested the revised evidence semantics and risk classification.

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
| Baselines | Schema changes produced misleading deltas | Baselines are regenerated after reviewed schema changes | Cleaner relative evaluation |

## What became worse or more expensive

The improvements introduced real costs:

- more evidence fields and tests increase implementation and maintenance complexity;
- evidence-schema changes require baseline regeneration and can temporarily
  dominate relative comparisons;
- explicit risk fact-type sets require maintenance as new collectors are added;
- URL neutralization favors precision over recall when network behavior is hidden
  behind aliases or wrappers;
- earlier PyPI fixture wheel builds included variable ZIP metadata, which created
  hash noise even when source behavior was unchanged;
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

The function is not called by the action entry point. This preserves the
pre-execution experiment while providing positive call-level evidence comparable
to the npm and PyPI cases.

The earlier `update-action-v2` state remains useful as the historical URL-only
calibration condition represented by run `27923185398`.

Expected improvement:

- GitHub Actions can now test positive detection of network and command-execution
  calls rather than only mutable-ref risk;
- the model must still distinguish static calls from actual execution and network
  activity;
- all three primary ecosystems now contain newly introduced review-relevant
  capability or call evidence.

Update-trigger run
[27925314171](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/27925314171)
validated the positive case:

- GitHub Actions risk-relevant additions increased from 1 in the URL-only
  condition to 3 in the positive condition;
- deterministic evidence recorded `network_request_call_observed`,
  `environment_access_observed`, `command_execution_call_observed`, and
  `encoding_api_reference_observed`, under pre-execution provenance where the
  collector did not invoke target code and runtime observation was not performed;
- Gemini raised the absolute assessment from Low to Medium and identified the
  new call-level evidence;
- both the absolute and relative reports explicitly stated that no action code,
  command, or network request was proven to have executed.

The result supports the intended positive-case behavior. Wording precision is
not perfect: parts of the relative interpretation referred to "network
requests" and "`child_process` execution" before clarifying in the limitations
that these were static calls and not observed runtime events. This is a residual
language-calibration issue rather than a deterministic evidence error.

### 10. Reproducible PyPI fixture wheels

Repeated baseline runs produced different SHA256 values for the same PyPI
fixture version even though the source and wheel contents used by the scanner
were unchanged. This introduced a non-behavioral delta that the model could
reasonably interpret as package replacement or dependency substitution.

The wheel builder was made deterministic by fixing:

- ZIP entry timestamps;
- archive entry ordering;
- file permissions and creator platform metadata;
- uncompressed ZIP storage, avoiding compressor-version differences.

This removes build-time archive metadata as a confounding variable. For unchanged
fixture inputs, repeated builds must now produce identical wheel bytes and
SHA256 values. A same-version hash change can therefore be treated as a
meaningful fixture or build-tool change rather than routine timestamp noise.

### 11. Model-facing blinding and commit-pinned experiment inputs

Even after removing explicit safety claims from collected artifacts, model
inputs still exposed orchestration paths such as `control`, `realistic`,
`baseline`, and `trigger`, plus fixture-identifying package and repository
names. A model could potentially use those names as shortcuts instead of
reasoning from deterministic evidence.

The scanner now creates a provider-only copy of each input and replaces those
identifiers with deterministic neutral aliases such as `case-a` and
`package-a`. The same aliasing is applied to:

- raw, facts-only, and facts-and-metadata input modes;
- valid citation paths and deterministic fallback output;
- provider review of deterministic evidence diffs.

The original `evidence.json` and provider-independent `evidence-diff.json`
remain unchanged. This preserves auditability while reducing label leakage in
model assessment.

The evaluation workflow also uses commit-pinned defaults for the scanner and
fixture repositories and writes `experiment-config.json` into each uploaded
result. That file records resolved repository SHAs and provider/model/input-mode
settings. This separates reproducible experiment identity from mutable branch
names.

Improvement:

- model conclusions depend less on researcher-facing names;
- citation validation remains aligned with exactly what the model sees;
- final runs can be tied to exact scanner, fixture, and evaluation revisions.

Remaining limitation:

- the experiment is blinded against known orchestration and fixture identifiers,
  not against every semantic clue in synthetic code;
- hosted runner images, base container tags, provider implementations, and model
  service behavior are not fully content-addressed;
- temperature zero reduces sampling variation but does not guarantee identical
  provider prose across repeated requests.

### 12. Primary AI input condition selection

The research supports three model-input conditions, but they answer different
questions:

| Input mode | Evidence supplied | Main value | Main limitation |
| --- | --- | --- | --- |
| `facts-and-metadata` | deterministic facts plus compact artifact and provenance metadata | reproducible, lower-noise CI-oriented reasoning with citation validation and deterministic fallback | depends on what collectors and fact extraction preserve |
| `facts` | deterministic facts only | ablation of metadata contribution and smaller provider payloads | removes context that may affect risk calibration |
| `raw` | collected artifact content | exploratory access to source patterns not represented by configured facts | higher noise, token cost, label-leakage exposure, and unsupported inference risk |

`facts-and-metadata` is therefore the primary PoC condition. It best matches the
intended operational design: deterministic collection first, followed by AI
interpretation that supports a human update-review decision in CI.

This is not a claim that structured input is always more capable than raw source.
Raw input may expose an unknown or aliased attack pattern that the deterministic
extractor missed. Conversely, it may also encourage speculation from irrelevant
strings or incomplete context. The comparison between these modes is therefore
a precision/recall and reproducibility trade-off rather than a simple ranking.

The primary research claim must be phrased accordingly:

> The evaluation measures whether AI can interpret deterministic, normalized
> pre-execution indicators associated with software supply chain attacks.

It does not measure unrestricted end-to-end malware discovery from arbitrary
repository content, nor does it prove runtime attack execution.

### 13. Stable npm root application identity

The first commit-pinned update run exposed a case-construction confounder. The
npm baseline and update directories used different root `package.json` names:
one included `baseline` and the other included `trigger`. Although the dependency
under evaluation correctly changed from `1.0.0` to `1.1.0`, the deterministic
diff and model review also reported a root application identity change.

Both states now use the same root package name,
`local-registry-npm-update-case`. The intended experimental delta is therefore
limited to the dependency version and the lifecycle/source evidence introduced
by that dependency update.

Improvement:

- removes a non-causal application rename from the npm comparison;
- better models a real application receiving a dependency update;
- prevents model attention from being spent on an orchestration-only name
  change.

Cost:

- the reviewed npm baseline evidence must be regenerated once because root
  package facts and the dependency path include the application name.

## Valid conclusions

The current experiment supports the following claims:

- deterministic evidence can distinguish static capability, statically observed
  calls, collector invocation, and the absence of runtime observation;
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
- generalization of byte reproducibility beyond the controlled fixture builder.

## Recommended next research steps

1. Preserve selected final artifacts with the experimental configuration needed
   to reproduce and interpret the result.
2. Repeat the same evidence with multiple models and repeated samples while
   keeping deterministic evidence fixed.
3. Define scoring criteria for unsupported runtime claims, correct execution
   distinctions, risk calibration, evidence citations, and actionable follow-up.
4. Preserve the deterministic fixture-wheel build and verify its hash stability
   when build tooling changes.
5. Validate the new GitHub Actions positive case while retaining the earlier
   URL-only result as a historical calibration condition.
6. Treat AST, data-flow, and isolated dynamic analysis as separate experimental
   conditions rather than silently changing the current static condition.
