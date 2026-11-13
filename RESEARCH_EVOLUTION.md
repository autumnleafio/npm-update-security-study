# Research Evolution and Evidence-Semantics Record

This document records how the controlled AI advisory evaluation evolved, which
problems were observed, what changed, and what improved or regressed. It is a
research audit trail rather than model input. Scanner collectors must not ingest
this document.

## Reading the timeline

Sections 1–13 describe the archived June/July baseline/update comparison.
Sections 14–19 describe the October npm extension and local preliminary runs.
Statements about “current” models or pending work inside a dated step refer to
that step's date. The README is the current status index, and
EVALUATION_EXPECTATIONS.md owns present scoring criteria. Current preparation,
local execution, Actions integration, human scoring, and repeated evaluation
are separate milestones.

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

## Archived primary evaluation design (June–July 2026)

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

### 14. Planned case and evaluation-method extension (2026-10-29)

The current input includes risk-oriented interpretations, and the guarded output
can replace citation-invalid model prose with deterministic text. Small update
cases also provide limited dependency-chain and false-positive controls. These
issues motivate extending the existing research design in the
[README](README.md#research-design-and-next-validation) and its
[evaluation criteria](EVALUATION_EXPECTATIONS.md#archived-absolute-review-extension-october-2026).

The hypothesis is that matched npm chain states, neutral/source input comparison,
and separate model/repair/replacement scoring will make information loss and
model-added value measurable. Model refresh retains the original free-access
constraint while preserving historical results.

Implementation and validation are pending. No improvement is yet demonstrated.
Trade-offs include synthetic-case generalizability, single-reviewer limitations,
and variation across quota-limited execution dates. Required validation covers
Docker dependency resolution, source coverage, neutral-payload isolation, and
repeated scoring with frozen inputs. No new model calls or cases accompany this
planning update.

### 15. npm chain implementation exposes source-coverage limits (2026-10-29)

The npm pilot now holds application identity and direct adapter version fixed
while root overrides select five versions of an indirect core. It adds a normal
functional update, justified install-time process use, a review-signal hook, and
a matched uninvoked helper. Expectations remain in the existing
`EVALUATION_EXPECTATIONS.md`; no new research-plan file is introduced.

An isolated Docker validator publishes six packages into a no-uplink Verdaccio
registry, parses JavaScript without executing it, and invokes the existing npm
collector with lifecycle scripts disabled. It confirmed the exact depth-two
path and version in all five cases (Node v20.19.2, npm 9.2.0), with artifact/fact
counts 4/18, 4/18, 5/22, 5/22, and 4/18. It generated deterministic comparisons
without invoking a model or promoting any baseline.

Observed limitation: ordinary package entry sources are not collected, and the
state-05 helper is packaged but omitted because no lifecycle hook references it.
Thus a normal source change and an uninvoked-helper comparison currently lack
necessary source evidence. Both process-hook states add three risk-relevant
facts despite different context. The experiment must measure context rather
than equate a signal count with maliciousness. Input-comparison readiness stays
false until broader source coverage is explicitly designed and validated.

The same validation exposed fixture basenames repeated in registry tarball
URLs after full package names were aliased. The tool now aliases the complete
matching tarball route without rewriting unrelated scopes or stored evidence;
regression tests and the five-state Docker validation pass. Collection and fact
semantics were not expanded to make the cases fit. This preserves the gap as a
research finding. Model reasoning, reachability accuracy, and detection quality
remain unmeasured; zero model requests were made.

### 16. Explicit bounded npm source condition (2026-10-29)

The preceding coverage gap meant the AI could not assess ordinary entry-source
changes or a helper without a lifecycle declaration. The tool now offers
`--collect-npm-source` as an opt-in collection condition. It inventories literal
entry candidates, heuristic relative references, and additional package-local
JavaScript with fixed provider-independent budgets. It records selection,
omissions, unresolved references, and collection limits as audit artifacts and
compact facts. Installed manifests and legacy lifecycle evidence retain their
existing bounds; omitted manifest selection is also reported in this condition.
Source-context metadata separates declarations and syntax from reachability and
runtime behavior. Collection does not invoke package code.

Docker checked both collection conditions on all five npm states. Legacy
artifacts reproduce prior hashes; opt-in artifact/fact counts are 10/33, 10/33,
11/37, 11/37, and 11/37. All application, adapter, and core entry files were
collected, along with the state-05 uninvoked helper. The three package inventories
per state had no source omissions, truncation, or unresolved literal entries or
references. Dependency versions, depth-two paths, and blinding passed in both
conditions. No model requests were made.

Trade-offs: more evidence and tokens, bounded coverage on larger packages,
heuristic reference matches including possible comment/string matches, and no
call graph, condition selection, computed-import resolution, or runtime proof.
Fact signatures change with source role: the 04->05 comparison includes two
risk-relevant additions without establishing new dangerous capability. Preserve
this distinction during scoring. Default collection and historical baselines
remain unchanged. The pilot source-coverage gate passes; neutral input
projection, separate response capture, and model-performance evaluation are
still pending.

### 17. Matched npm input projections and separate scan-response records (2026-10-29)

Explicit risk labels in compiled facts and replacement of invalid model prose
limited attribution of outcomes to model reasoning. The tool adds two npm-only
research modes: `source` and `observations`. Both use `npm-review-v1`, matching
collection metadata, and citation repair without deterministic replacement.
Legacy input modes and the production default are preserved.

The `npm-observations-v1` allowlist removes compiler summaries, judgement fact
types, clusters, review flags, and risk-oriented counts while retaining declared
and resolved dependency data, lifecycle inventories, source-pattern observations,
selected source lines, scope/coverage, and pre-execution provenance. New IDs are
mapped to original audit IDs outside provider input. Feature selection still
uses predefined detectors and may lose contextual source semantics; the change
does not establish an unbiased representation.

A network-disabled Docker preparation checked the same five frozen cases.
Review instructions and collection metadata match across the pair. Perturbing
judgement annotations leaves inputs unchanged, and audit data remains unchanged.
Only prompt preparation was performed; zero model calls were made. Original
artifact content is also retained in grouped scan evidence for future snapshots.

Scan traces now preserve original provider content, normalized initial and
repaired candidates, final output, and deterministic replacement separately.
They record logical messages/hashes, audit-ID mapping, timestamps, reliability
controls, and logical versus HTTP attempt counts. Mocked-provider tests cover
citation repair, replacement, empty content, request errors, and transport
retries. Citation validity is not evidence of correct risk reasoning.

Trade-offs include larger audit files, continued extraction-selection bias,
npm-only projection support, no live API validation, and trace coverage limited
to artifact scans. Complete provider wire payloads and token usage are not yet
recorded. Freeze scoring and verify account access before running the live pilot;
no model-performance improvement is claimed by these implementation checks.

## 18. One-case free-tier Gemini pilot and citation inspection (2026-10-29)

The user confirmed that the project for the current Gemini key is Free with
billing not configured. The official pricing page lists Free-tier access for
`gemini-3.8-flash`; the API model catalog confirmed that exact ID before any
generation. It is now the default for new tool runs. Cerebras is retired from
new CLI, Compose, and workflow routing; `all-api` means Gemini plus Groq.
Historical provider comparisons are unchanged. The evaluation workflow rejects
scanner revisions with the old provider list before API calls; its pinned ref
must be updated to a reviewed compatible commit before dispatch.

A pre-response protocol froze one npm-chain-04 case: 11 collected artifacts and
37 audit facts from the expanded-source condition, with identical audit bytes
for both modes. One initial sample per mode used temperature 0, timeout 300,
delay 60, backoff 20, and max retries 5. Only Gemini was called. Working trees
were uncommitted, so the exact executed scanner source and hashes were saved.
The local ignored run is `results/npm-chain-pilot-20261029T045526Z`; it has not been promoted to the primary
comparison or committed experiments.

| Representation | Initial label | After citation repair | Logical completions | Generation HTTP attempts |
| --- | --- | --- | --- | --- |
| source | medium | medium | 2 | 2 |
| observations | high | medium | 2 | 4 |

There were four logical completions, six generation HTTP attempts, and one
separate read-only catalog request. No deterministic replacement was used.
Both answers separated static evidence from observed compromise or exfiltration
and recovered the transitive chain. The source answer identified a fixed printf
command. Observations omitted that argument and the environment variable name,
so requests for additional source inspection are not automatically mistakes.
The logical source messages were 14,200 characters versus 21,067 for observations;
these small fixtures do not show that structured input saves tokens. Token usage
was not captured.

Inspection found citation-checker errors: a visible URL/domain suffix in the
source answer and an exact lifecycle command in observations were incorrectly
treated as unsupported paths. The later `npm-visible-literals-v2` fix recognizes
these values from the actual model-visible representation, without validating
observations against omitted raw source. Offline replay requires no repair for
the original source answer; observations still has ambiguous index.js shorthand.
Original responses, repairs, hashes, and the executed pre-fix snapshot remain
unchanged. No additional API run was made for the correction.

The high-to-medium shift during guided citation regeneration means final labels
cannot replace scoring initial model answers. This was unblinded engineering
inspection; human adjudication is pending. No accuracy,
input-validity, or superiority conclusion follows from one development case.
Temporal claims such as a hook being newly introduced are also unsupported by
this single-state input. Server-reported model version, full wire payloads, and
intermediate transport-error diagnostics were not retained. Next, review initial
claims independently and run repeated matched states within free quotas, keeping
both collector scope and citation-validation version fixed.

## 19. Representation-aware scoring and an interrupted five-state first pass

The next check separates supported factual claims, unsupported claims, omitted
items, and information absent from the selected input. Risk labels and machine
citation flags are descriptive outputs, not accuracy scores. A generic file
name or a registry origin derived from supplied URLs can trigger the heuristic
checker without inventing an artifact. Those examples require semantic review
separate from mechanical citation validation. Mechanical validation does not
establish claim correctness; no human verdict has been recorded.

A Gemini-only first pass froze five opt-in-source states, two input modes, and
one initial sample per condition before generation. This is distinct from the
planned three-repetition study. Protocol and implementation hashes, dependency
path/version checks, coverage gates, metadata parity, annotation invariance,
and seven network-disabled execution tests were checked. Completed samples are
not silently repeated; interrupted requests require inspection. Provider-visible
responses and returned usage/model metadata are saved before normalization so
an interruption need not erase the first answer.

Eight of ten assessments finished. State 05 source returned its first answer,
but citation regeneration was interrupted after a user-reported usage-limit
notice; state 05 observations was not started. The run was stopped without a
paid fallback. This leaves four complete pairs and one partial pair, not a
completed five-state comparison. Native completed traces contain 12 logical
completions and 13 HTTP attempts; the interrupted job has one durable response
but an unknown transport count. Do not report those counts as the entire run.

The earlier and current state 04 observations share the same initial-message
hash and configured model name, yet the core finding label is high previously
and medium now. This is descriptive variation, not evidence of improvement or
a controlled causal effect; the earlier server model version was not saved.
Source/observations also differ in retained semantics and metadata noise, so
this design compares the input pipelines rather than format alone.

All original records remain unchanged. The local ignored output is `results/npm-chain-study-20261029T0527Z`;
no baseline or primary experiment was promoted. Human adjudication, repeated
samples, held-out cases, completion of the missing pair, and semantic validation
of all claims remain pending. The interrupted repair must not be automatically
resent when the run is resumed.

## 20. Reconciled research phases, runtime claims, and CI preparation

The audit found stale “live evaluation pending” statements beside completed
local pilot records, historical models described as current, incompatible
workflow defaults and README commit refs, and an implemented local five-state
runner without a corresponding Actions workflow. Preparation also depended on
an ignored prior-run account file, which a fresh checkout could not supply.

The current-status index now distinguishes archived three-ecosystem update
comparisons from the five-state absolute-assessment input study, as well as
implemented, locally validated, Actions-integrated, and actually dispatched
milestones. The one-sample ten-condition runner and the planned three-sample
thirty-condition study are explicitly separate. No evidence of source-helper
reachability, model superiority, or human adjudication was added.

A dedicated manual Actions workflow reuses the Docker collector, tests and
preparer. Its default phase makes no model requests, requires explicit reviewed
scanner/fixture commit SHAs, and keeps account/runner usage attestations separate
from inference results. The earlier unusable default refs were removed rather
than replaced with invented unpublished commit IDs. No Actions or model run was
started during this consistency correction.

New runner preparation (schema v2) no longer requires ignored historical output
or an API key. It records an unconfirmed account unless an operator attestation
is supplied; provider execution rejects an unconfirmed account. The v1 local
protocols, input/output bytes and interrupted-sample markers remain unchanged.
Because code hashes differ, reproducing v1 requires its saved source snapshot;
the new implementation must not silently resume an old cohort.

Local validation passed 106 tool unit tests, 13 evaluation/preflight tests,
fresh isolated collection of all five states and network-disabled input
preparation. YAML and shell syntax were checked; no provider keys were supplied
to validation. This is not a GitHub dispatch or model-performance result.

These changes improve consistency and checkout portability, not demonstrated
model accuracy. Actions still needs the reviewed changes committed/pushed and
validated on GitHub. Hosted-runner quota is not automatically measured by an
attestation. Human scoring, completion of missing conditions, independent rules-
only scoring, held-out validation and repeated sampling remain incomplete.

## 21. Thesis scope, independent families, and two scoring denominators

The master's-thesis revision narrows the main question from a broad claim about
agent defensive advantage to evidence-grounded, static npm pre-adoption review.
The artifact uses fixed collection and advisory generation, not autonomous
investigation. PyPI/Actions saved runs remain exploratory supporting material.
Relevant npm and PyPI LLM detection studies are cited in the existing evaluation
plan; using LLMs on packages alone is not asserted as a novel contribution.

The five development states share one code family and are not five independent
held-out samples. A limited main evaluation is planned using at least four
held-out families, three matched states per family, two LLM inputs and three
repetitions (72 initial responses), plus a same-observations rules-only baseline.
This remains unimplemented, is not a power-analysis result, and is not silently
substituted into the ten-job pilot runner. Repeats of the existing family remain
development data. Selection, baseline, prompts and analysis must freeze before
held-out outputs are inspected.

Scoring now explicitly has two denominators. Model-conditional assessment does
not penalize the model for unseen information; whole-pipeline assessment still
records lost contextual facts and missed evidence-grounded review items. This
prevents a lossy extractor from appearing better merely by excluding its lost
information from evaluation. Calibration facts and review concerns are scored
separately, and concern precision is not a malware-detection accuracy claim.

The rules-only comparator must produce comparable evidence-linked items under
the same input rather than serve as an empty straw man. OSS results remain an
independent, scope-matched reference; differences in scanner purpose cannot be
used as artificial false negatives. Initial outputs and regeneration are kept
separate, with no claim that repair causally improves model reasoning.

This strengthens the protocol, not measured performance. Human scoring roles,
independent expectation tables, rule policy and held-out cases are still needed.
The plan records missing-data policy, small-family limitations, response/family
independence, optional double coding, budget limits and thesis chapter structure.
No model/API run was resumed, and existing datasets and results are unchanged.

## 22. Development expectation ledger and same-input R0 implementation

The five development states now have a draft expectation ledger derived from
direct inspection of 25 package/application source files, with source hashes
and selected literal/manifest checks. The 37 rows distinguish static facts,
calibration context, review targets and provenance. They remain draft criteria
pending adjudication, not a completed gold standard.

A separate R0 policy consumes only the actual model-visible observations JSON.
It records the R1 initial-message hash and payload hash, includes dependency and
benign contextual observations, and combines source patterns with declaration
context. A declaration is directly linked only when its literal Node target
matches the source path; a helper filename alone does not imply install-time
execution. References and calls are separate, URL/encoding/environment text
alone does not become a maliciousness verdict, and severity is left unset.
The rules function cannot read audit source, expectation files or providers.

Network-disabled preparation emits R0 reports and blank scoring sheets, with
per-condition exposure per item/category. For example, the fixed version-check
arguments are visible in source but not in the current observations projection.
Loss is recorded without assigning the model an error for unseen information.
No precision/recall is computed from these draft expectations. Cases remain one
development family and these outputs do not establish model benefit.

Protocol v3 freezes expectation, policy and comparator implementation hashes.
The original v1 interrupted cohort and v2 preparation records are unchanged.
The same Docker preparation is wired into Actions; no model run is authorized
by preparing an offline comparison. Full source snapshots preserve all three
repository layouts so the comparator and ledger can be reproduced together.
Human review, held-out cases and the 72-response main study remain unfinished.

Validation now includes the pinned [Actions prepare run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40845511019), not only local
Docker execution. It used evaluation `777c0239f22cbaf834aec144b4761b56c14996a4`,
scanner `afeae66b3ec086d832b84ad9e7884bbf9b3ac785`, and fixtures
`48ba33e37211239b30d6d0bacd27301f36ed3584`. The downloaded artifact's protocol,
ten input-message hashes and frozen R0 output hashes were verified. R0 consumed
the identical observations messages designated for R1 in all five states; no
model request was made and grading fields remained blank. The draft exposure
check reports 37 source-visible items and 25 observations-visible items; these
counts describe information availability, not accuracy or human-approved truth.
Evaluation tests (23) and [tool tests (106)](https://github.com/autumnleafio/ai-supply-chain-agent/actions/runs/40844660723) passed in CI. This supports
reproducibility of the preparation path on a GitHub-hosted Docker runner; it does
not validate model benefit, held-out generalization or runtime behavior.

## 23. Approved Gemini and Groq GPT-OSS model set (2026-10-29)

The user selected Groq `openai/gpt-oss-120b` as the second research model beside
Gemini `gemini-3.8-flash`, under the existing no-additional-cost constraint.
The purpose is to check whether conclusions about evidence representation and
rule-versus-LLM review hold for a second model path, not to expand into a broad
model leaderboard. GPT-OSS on Groq is distinct from the archived Cerebras route
and from proprietary GPT models served by the OpenAI API.

The same frozen corpus, messages, prompts and scoring criteria must be used.
Record provider-specific generation/reasoning settings and limits; do not trim
one provider's evidence to fit its tier. The existing development runner remains
Gemini-only and no saved protocol or result is relabeled as a two-model run.
Two-model study execution, Groq Free-account verification and input-size checks
remain pending. No generation or cloud run was started for this plan change.

The earlier size proposal yields 72 initial answers per model or 144 for both,
before repairs/retries. It is provisional, not a required sample count or an
automatic collection budget; freeze actual counts against free usage and human
grading capacity before generation. An additional model increases grading and
quota demands and still does not establish broad generalization. Required
validation is offline preparation/input identity, separate reliability controls,
usage/failure recording and later human-scored matched outputs.

## 24. Two-model development execution and offline validation (2026-10-29)

The approved second model initially existed only in the plan. The v4 development
runner and its Docker/Actions entry points now implement Gemini, Groq GPT-OSS,
or both. Both is the default: five states, two inputs and one sample yield
20 initial jobs. This is still the existing development family, not held-out
validation or the proposed repeated main study.

Both provider paths consume identical logical and transport-message text for
each paired input; R0 uses the same observations payload. Provider identity,
model, output cap, reasoning setting, usage, finish status, response information,
logical completions and transport attempts are recorded independently. Gemini's
output cap and Groq's completion cap are both 4096; Groq reasoning effort is
medium with returned reasoning excluded, while Gemini thinking remains the
provider default. This is not a claim of equal effective reasoning budgets.

Execution requires each selected account's Free attestation and API key before
any provider call. The default cap is one initial assessment total, including
failed assessments. HTTP 413 is terminal without retry or evidence trimming;
transient errors retain provider-specific retries. Failures do not erase the
other provider's outputs. Empty/truncated/blocked output is preserved as
unavailable, not counted as a successful answer. In-flight requests block new
collection until inspected; terminal results are never automatically rerun.

Network-disabled Docker validation passed 36 tests and fresh preparation of
20 paired jobs with zero provider requests. Tests exercise both real HTTP
adapters with synthetic responses and check matching inputs, separate usage and retry controls, terminal
size failures, missing-account guards, secret redaction and exclusion of returned
reasoning. Frozen v1/v2/v3 runs are unchanged; new preparation uses v4. This
validates software behavior only. The pinned [v4 Actions prepare run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40862027517) also
passed all 36 tests. It used evaluation `1d188bc2cd67c248218e25333e322ef5d57508d7`,
scanner `d1f23ce5b581b87c82621d87a4ae26391602b2db`, and unchanged fixtures
`48ba33e37211239b30d6d0bacd27301f36ed3584`. Downloaded artifacts verified twenty
jobs with paired input hashes, five shared R0 reports, blank grading and zero
model requests. Groq Free-account limits, actual API success, human scoring and
the held-out main study remain unverified.

## 25. Main corpus, draft rubric and manifest-driven repeated study (2026-10-29)

The earlier five states were one tuned development family and could not serve
as independent validation. Four new synthetic code families now cover lifecycle
links across files, data versus dynamic evaluation, local bindings that resemble
network APIs, and API references versus explicit branch conditions. Three states
per family produce twelve states. Cases were specified from source/review
boundaries before model output, not selected for successful model results. The
author knew the extractor and policy, so this is not independent real-package
sampling or fully blinded corpus design. No attack-detection claim is supported.

The source ledger pins sixty application/package files and sixty-five draft
expectations. The human rubric separates claims, concern capture, calibration,
provenance, input exposure and whole-pipeline extraction loss. Human review and
grading stay pending. Zero denominators remain undefined; unresolved judgements
and bounds are retained. Initial answers are primary, repairs secondary. R0 uses
the same observations and is scored once per state, not once per repetition.

The main runner prepares 144 initial jobs (12 states, 2 representations, 2
models, 3 repetitions), twelve R0 outputs and 156 blank scoring sheets. A seeded
order shuffles cases per repetition and the four conditions per case. Corpus,
logical/transport messages, policy, rubric, code and orchestration are frozen.
Evaluation reuses a specific prepared artifact; it does not recollect evidence.
A protocol-bound human review declaration and fresh per-account Free attestations
are required before any provider call. Default execution attempts one initial
sample, counting failures. Terminal and interrupted requests cannot be silently
repeated. Human grading is validated against frozen candidates and denominators,
then summarized descriptively by family and condition with missingness intact.

Collection validation exposed case-label leakage: blinding recognized only
control/realistic paths. It now recognizes the generic cases/group/case structure
already used by report grouping. Audit evidence is unchanged. Regression tests
cover all five input modes and relative diff aliases. This is an orchestration
anonymization correction before model generation, not tuning risk extraction,
prompts or R0 after observing held-out model performance.

All fixtures remain non-destructive: process commands are fixed version/printf
operations, dynamic evaluation uses a fixed arithmetic expression, and request-
shaped functions return descriptor objects instead of using real network APIs.
Syntax is parsed and packages are installed with scripts disabled. Validation
passed 20 main-study tests, 108 scanner tests, 8 fixture tests and 36 existing
development tests in network-disabled Docker containers. Fresh preparation
generated 144 initial jobs, twelve R0 reports and 156 blank scoring sheets with
zero model requests. Checks cover source pins, isolated registry resolution,
complete configured coverage, neutral inputs, repeated jobs, human-review guards,
resumption, actual transport-message identity with synthetic HTTP responses,
scoring denominators and missingness. The pinned [main-study Actions prepare run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40875460645) passed 20 main-study and eight
fixture tests; the [scanner CI](https://github.com/autumnleafio/ai-supply-chain-agent/actions/runs/40875452672) also passed. It used evaluation
`883e4ff9717ef2234ff0527691ccec3c8c37921f`, scanner
`1c9ef6fb50e20fe1a42038f9d768aafc512aa692`, and fixtures
`62e79be1615c227d4cc9b994466e4f8a8e6e3e2b`. Downloaded artifacts verified 144 jobs,
paired/repeated input hashes, twelve shared R0 outputs, 156 blank scoring sheets,
pending human review and zero model requests. Model success, Free-tier fit,
human gold standard and generalization remain unverified.

## 26. Coverage and scoring-design audit before main generation (2026-10-31)

Source inspection found that the twelve candidate states emphasize normal
operations, API lookalikes and invocation conditions. The only postinstall runs
a fixed Node version query. There is no source example calling a real network
API or handling a secret-like value; dynamic evaluation uses fixed arithmetic.
These controls do not establish capture of review-worthy sensitive data flows
or broad practical effectiveness. Successful preparation CI did not validate
the scientific coverage of the case selection.

The existing plan now maps command use, communication, sensitive data handling,
dynamic evaluation, entry conditions and dependency structure to actual source
examples and missing conditions. The hypothesis is that matched review-target
and ordinary examples can distinguish grounded review from over-alerting. New
examples, final sample counts and their safety feasibility remain to be defined;
no fixture or model input changed in this audit. Real-OSS applicability remains
an additional validation condition before any practical-effectiveness claim.

The frozen exposure records also show that all seven current review_target
items are unexposed in observations (65 total items: 65 source-exposed, 43
observations-exposed). Consequently every R0/R1 model-conditional recall
denominator is zero. Returning undefined is correct software behavior, but this
metric cannot yet answer the proposed recall comparison. The plan calls for
source-derived coarse review checkpoints separate from detailed calibration
and conditions, followed by exposure validation and human review. No revised
category or count is approved, and no gold label is inferred from R0 output.

The improvement is an explicit scope and a documented obstacle to interpreting
the planned comparison; case coverage and the scoring defect remain unresolved.
Required validation is safe paired source cases, human-checked expectations,
nonzero comparison-level visible review denominators, and fresh matched,
anonymized inputs before generation. Normal controls may retain zero review
denominators. Preserved preparation artifacts and historical responses remain
unchanged. This documentation audit made zero provider requests and ran no CI.

## 27. Concrete paired-case and scoring specification (2026-11-02)

The coverage audit identified missing review-target contrasts and unusable
observations-side recall denominators. The existing research plan now specifies
four candidate pairs: command purpose at installation, request invocation entry,
dummy authentication data logging, and decoded data versus evaluated code. Each
pair records files, changed factors, entry conditions, accepted source claims
and claims that the evidence cannot support. Bounded command/dynamic examples
remain review-mechanism cases, not malicious positives or arbitrary external
code execution. Related structures are not independent real-world samples.

The hypothesis is that separating coarse checkpoints from detailed calibration
will permit meaningful same-input review comparison while preserving extraction
loss. Proposed scoring distinguishes a qualified follow-up from unsupported
data-flow assertions; the DATA relationship is unexposed unless actual excerpts
support it. Source-derived expectations must precede exposure checks and may
not be fitted to R0 findings. Existing ledgers and scoring code remain unchanged.

Communication feasibility exposed a concrete limit: genuine loopback requests
still violate the current fixture no-network policy. The NET pair is specified
but ineligible without an explicit scoped policy change. Descriptor mocks and
permanently unreachable calls will not be substituted and counted as genuine
communication coverage. No policy exception or runtime experiment was approved.

The improvement is a reviewable implementation contract and explicit admission
criteria. Remaining limits include synthetic selection, closed arithmetic,
dummy data, pending NET eligibility and pending human review. Required validation
is safe implementation, source-pinned revised expectations, full source coverage,
matched blinded inputs, nonzero comparison-level visible denominators and
meaningful offline scoring checks before new collection. No new fixtures,
protocol, scoring code, model requests or CI run resulted from this design step.

## 28. Restore the PR-review research objective (2026-11-02)

The researcher clarified that the intended outcome is AI assistance during PR
review. The recent main-study design instead evaluated independent package
states without prior-state input. That task can validate evidence interpretation
but cannot establish review of a proposed change or support temporal claims.

The active research plan now defines one case as pinned base/head snapshots and
the supplied application patch, with matching external dependency evidence from
both states. R0/R1 share PR context and neutral observations/deltas; R2 shares
PR context with corresponding source. Change checkpoints, temporal attribution,
normal-update calibration and state-specific citations replace single-state
interpretation as the primary outcome. A shared alias map must span base/head.
The hypothesis is that this alignment tests supported advice about the actual
proposed change while still isolating extraction losses and same-input AI value.

The required live-loopback receiver is withdrawn. Static evidence can support
review of a request path without a successful transmission experiment. This does
not waive fixture safety or make descriptor mocks genuine network evidence.
Runtime observation would be a separate optional condition.

Historical baseline/update runs and the five/twelve-state absolute studies are
preserved as exploratory/development evidence. Their machine protocols, source
pins and outputs are not rewritten or relabeled. The active plan and repository
guidance now identify the PR manifest, neutral diff projection, change-aware R0,
paired runner and scoring as pending implementation. State-based counts of
96/144 do not define the PR-study budget. Manual snapshot/patch simulations can
test the review task without automatic PR triggers or posted comments.

This correction improves construct alignment, not measured model performance.
Costs include new preparation/rule/scoring work and potentially larger paired
inputs. Required validation includes source-derived transition expectations,
matching provider inputs, addition/removal/unchanged and normal-update cases,
missing-base behavior, temporal-claim checks, valid exposure denominators and
real human review. Human efficiency, production utility and attack prevention
remain untested. This documentation change made no model requests or CI runs.

## 29. Paired PR development implementation and npm scope evidence (2026-11-02)

The corrected PR objective lacked executable paired inputs and a usable
same-input comparator. A new versioned development path now pairs eight
transitions in four inspected source families, preserving the older protocols.
It checks audit artifacts against source pins and deterministic recompilation,
builds common application patches and dependency inventories, blinds base/head
jointly, and produces neutral observations/deltas and corresponding source.
R0 reads exactly the R1 payload. Seven coarse review checkpoints are visible in
observations; detailed semantics remain separately measured extraction losses.
The hypothesis is that this supports change-grounded comparison without fitting
truth to model answers or treating missing details as LLM errors.

The new manifest plans 32 initial jobs, eight shared R0 candidates and forty
blank human-scoring sheets. Bounded execution requires protocol-bound human
review and both Free accounts, preserves raw initial responses/usage/failures,
and refuses altered inputs or ambiguous interrupted resubmission. Summary uses
human entries only, includes temporal judgements, and preserves missingness,
zero denominators and family grouping. No automatic repair/fallback is enabled.
Manual Actions preparation/evaluation is implemented. The pinned
[PR prepare run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/41442565761) passed 26 PR tests using evaluation
`f00e8ba7dcbd8135316db32fe78f2a8c24811c73`, scanner
`1c9ef6fb50e20fe1a42038f9d768aafc512aa692` and fixtures
`62e79be1615c227d4cc9b994466e4f8a8e6e3e2b`. Downloaded artifacts verified all
frozen/code hashes, matching provider inputs, eight R0 candidates, forty blank
sheets, pending human review and zero model requests. Evaluation was skipped.
Network-disabled local Docker also passed 26 PR tests and 20 preserved
absolute-study tests with synthetic HTTP responses. Input bytes are recorded;
actual token counts and Free-tier fit remain unverified. Observations serialize
more bytes than source in this cohort; extraction is not a compression claim.

The plan also grounds npm selection in observed abuse volume and documented
harm, citing Sonatype Q3 2026 package classifications and Wiz's 2025 credential-
exfiltration investigation. Detected packages are not distinct victims or a
global success-rate comparison. Limiting ecosystems controls task semantics and
grading cost, rather than establishing that other ecosystems are safe.

Remaining limitations include reused synthetic source, only four families,
missing genuine communication and sensitive-data-flow cases, pending final
case selection/human adjudication, and unverified live API/Free-tier fit. Local
software success is not evidence of useful model advice, malware detection,
human time savings or a completed thesis evaluation. A separate reviewed final
corpus and new frozen cohort remain necessary before stronger conclusions.

## Scope of conclusions and incomplete validation

The archived comparison and deterministic checks support only the following scoped observations:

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

1. Preserve archived outputs, configurations and frozen absolute-study protocols.
2. Specify base/head PR transitions and matched normal updates from source, with explicit safety, collection coverage and expected change checkpoints.
3. Implement a versioned PR manifest, paired evidence preparation, neutral diff input and shared base/head aliases. Preserve collection parity and omission records.
4. Implement and validate same-input change-aware R0 and human scoring, including temporal claims, unchanged behavior, missing evidence, extraction losses and zero denominators.
5. Freeze a new cohort and actual response budget after human source/criteria review and account/free-usage checks. Existing absolute-review CI does not validate the PR implementation.
6. Collect matched answers only within execution prerequisites, and report supported/unsupported concerns, missed changes, citations, repairs, failures and missingness separately.
7. Treat real-OSS applicability, human-review efficiency, automatic PR integration and runtime analysis as separate later validation conditions before making corresponding claims.


## 2026-11-02 — Separate active PR infrastructure from archived studies

The PR runner still depended on provider, evidence and scoring code inside the retired single-state runners, and its preparation workflow required an old absolute-study collection artifact. Merely deleting old files would therefore break the current experiment or keep an obsolete workflow operational.

Shared provider settings/durable receipts, snapshot checks, source pins/human scoring and isolated registry publishing now have independent modules. The PR workflow freshly collects only its selected snapshots, then tests/prepares without networking or provider keys. The active protocol advances to v2 because implementation/orchestration hashes change; the v1 prompt, projection, fixed-rule/scoring policies, source bytes, expectations and configured models are retained. Same-corpus message equivalence is a cleanup validation, not new model evidence.

All three repositories preserve pre-cleanup source in `archive-before-pr-cleanup-20261102`. Old executable studies, unused initial samples and PyPI/Action fixture source leave the active tree; tracked reports, baseline evidence, source snapshots, findings and unique ignored results remain intact. Regenerable registry cache and wheel/index output are removed. Generic tool ecosystem collectors are not removed.

This reduces active workflow ambiguity and permits preparation without old experiment artifacts. Reproducing or resuming historical cohorts requires their original pinned source/snapshot. Current eight PR transitions remain development data with missing communication/sensitive-data coverage, pending real human review and no collected v2 model answers. Validation details are recorded in the README when complete; preparation does not establish AI usefulness.

Cleanup validation passed 29 paired PR/collection tests and four fixture contracts. Fresh collection retained twelve snapshots/sixteen packages. All sixteen model-message files match the saved v1 cohort byte for byte; job order/hashes, provider settings, sixty source pins and exposure records are unchanged. The new preparation retains 32 planned initial jobs/eight R0/forty pending sheets, with zero real provider requests. A hash audit verified 2,040 retained data/private-configuration files unchanged, apart from the two explicitly maintained archive-index documents. These checks substantiate infrastructure equivalence only.

The standalone [v2 Actions prepare run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/41458078876) also passed 29 PR/collection tests plus four fixture contracts with zero model requests. Downloaded artifacts verified all 105 frozen files, 33 implementation files, sixty source pins, sixteen v1-identical message files and forty pending human sheets. This closes the old workflow/artifact dependency in CI while leaving the research condition and unresolved coverage limits unchanged.


## 2026-11-10 — Add bounded communication and dummy-data change coverage

The eight existing PR transitions lacked a genuine client path and an authorization-to-output relationship. Request-shaped local descriptors were only calibration controls. The hypothesis is that paired normal/review-oriented updates can evaluate changed-entry/data-flow reasoning while retaining those controls and separating source loss from model errors.

The v3 cohort adds delivery-status and session-report with three versions and an adapter each. Normal updates change only ordinary formatting. The communication update adds an install entry reaching an unchanged genuine node:http helper with a literal 127.0.0.1:48153 destination and fixed status body. This is an explicitly bounded exception to the earlier client ban; collection/tests never invoke it and no receiver is required. The data update removes authorization redaction before an existing console sink using a fixed dummy literal, without real secret acquisition or networking.

The original sixteen package directories, twelve snapshots, v2 manifests/expectations/policies and all results remain unchanged. v3 has twelve PR transitions/six families, 48 planned initial jobs, twelve R0 and sixty pending sheets. The prompt, observation projection, R0 policy and providers are unchanged. Full call/data relationships remain source checkpoints even when observations omit them; no extractor tuning or weaker criteria are used to create apparent coverage. Source-only losses and undefined conditional denominators must remain explicit.

A stale single-state sentence in the inherited scoring rubric contradicted the paired protocol. A new scoring-v2 policy corrects it while retaining the old file for reproduction. These remain inspected synthetic development cases authored with extractor knowledge, not held-out OSS or malicious positives. Human source review, final selection, actual account/input fit and model/human results remain pending. Validation must substantiate collection, source pins, normal controls, blinding, relationship exposure and unchanged original inputs before claiming preparation complete.

Local validation passed 33 PR/collection tests and eight fixture tests. Eighteen snapshots from twenty-four package directories collected with complete configured coverage; preparation verified 101 source pins and produced 48 planned initial jobs, twelve R0 candidates and sixty pending human sheets, with zero real model requests. Nine source-derived review checkpoints are exposed in source and seven in observations; the two added full relationships remain unexposed in observations. A new install reference changes helper context even while its source bytes remain identical; R0 can record changed observations without claiming a newly added HTTP implementation. All sixteen original message files, eight original exposure records and provider settings remain unchanged. Human source/criteria review and model evaluation remain pending.

The [v3 Actions prepare run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42759809818) passed all 41 tests after fresh collection and made zero real provider requests. Downloaded artifacts verified 157 frozen-file hashes, 33 implementation hashes, 101 source pins, unchanged original sixteen message files/eight exposure records and sixty pending human sheets. The source/observations checkpoint counts remain nine/seven, retaining both new relationship losses explicitly. Existing source, historical artifacts and private configuration were checked across 2,896 unchanged files. These results validate preparation and preservation; human source review, final corpus selection and model evaluation remain pending.


## 2026-11-10 — Prefer readable per-case evidence and Gemini-only evaluation

Groq's standard Free token allocation cannot accommodate the existing case inputs plus their output reservation. An artificial reference-compaction prototype preserved values but made the presentation less like ordinary PR review. The researcher rejected that direction and explicitly permitted Gemini-only evaluation if needed.

v4 renders one PR per request with directly readable source, paths, before/after sections and diffs. It removes duplicate/derivable presentations only, retaining complete semantic audit payloads, source bytes, expectations and exposure decisions. Source is never cut to retain Groq. Offline screens include reserved output and wrapper allowance and reject oversized selected inputs before provider access. The main condition selects Gemini only (24 planned answers plus twelve R0/36 pending sheets); Groq is a documented unscheduled candidate, not a failed or graded answer.

The study still addresses AI value over same-input R0 and extraction effects, but loses cross-model inference. Readability and model selection change together, so v4 is not pooled with v3 as identical prompts/conditions. Native Gemini token counts/account quotas remain unverified; a conservative text byte bound is used transparently. Deprecated Gemini temperature control is omitted rather than treated as deterministic sampling. Tokenizer dependencies remain confined to the research Docker image.

All earlier protocols/results and scoped human replies remain unchanged. Full source/exposure and protocol review remain pending, and no generation has occurred in v4. Validation must check complete inline source, unchanged semantic projections/expectations, request-size guards, selected-account routing, model-secret redaction and the preserved initial-answer/human-scoring workflow.


Local v4 validation passed 41 PR/input-size/transport tests and eight fixture tests using network-disabled Docker and synthetic provider responses. All 24 complete semantic payload files and all twelve exposure records match the saved v3 preparation byte for byte. The selected Gemini request bounds range from 24,879 to 50,990 against the chosen 65,536 operational budget, including 4,096 reserved output and 512 wrapper allowance. These are conservative text byte bounds, not native Gemini token measurements. All 24 Groq candidate requests fail the published-standard 8K screen and are unscheduled; no evidence was cut to include them. Preparation plans 24 Gemini jobs, twelve R0 and thirty-six pending sheets, with zero real provider-generation requests. Local records are retained under results/npm-pr-v4-readable-20261110-local/ after application. CI verification is recorded when complete.

The [v4 Actions prepare run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42783315622) passed all 49 tests after fresh collection and generated zero model requests. Downloaded outputs verified 182 frozen files, 36 implementation files, 101 source pins and unchanged 24 semantic payloads/twelve exposure records. The maximum selected Gemini conservative request bound is 50,990 under the chosen 65,536 budget, with native Gemini tokens/live quotas unmeasured; all 24 Groq candidate screens fail their standard Free budget. Both rendering and selected-account routing were exercised using synthetic HTTP only. This validates preparation/preservation, not live Gemini generation or model quality. The selected Gemini Free declaration was reflected in Actions without changing Google billing. A concrete protocol-bound review record remains pending; answer scoring is unperformed.


## 2026-11-10 — Schedule human research review after collection

The revised workflow schedules research review after answer collection and before final analysis. The previous runner required completed human review before collection. New preparations remove that execution gate while leaving review/scoring pending and freezing their timing in the protocol.

Source/criteria/input/model hashes, size guards, selected-account Free confirmation, initial-answer preservation and a default one-initial-attempt cap remain required. Source evidence, case expectations, prompts, R0, model settings and the scoring rubric are unchanged. This implementation/policy change requires a separate preparation; saved cohorts and their pending records remain intact. Later review findings cannot be used to tune this cohort or retroactively change its denominators; report exploratory findings or freeze a new cohort. Model collection is not research validation or completed human grading.


Post-collection-review validation passed 43 PR tests and eight fixture tests in network-disabled Docker. All 72 per-case input files and twelve exposure files match the saved readable preparation byte for byte; expectations, rubric, R0 policy, provider settings and job order are unchanged. Preparation retains 24 Gemini jobs, twelve R0 outputs and 36 pending scoring sheets, with zero real model requests. New source/implementation hashes require a separate CI preparation before execution.


## 2026-11-10 — Preserve the twelve-case comparison and resume recorded progress

The existing twelve cases remain the current controlled comparison. An independent OSS corpus can strengthen later validation but does not replace these cases or block their evaluation. The sequence remains fixed evidence/criteria, collection of 24 Gemini conditions alongside twelve R0 outputs, human evaluation, same-input AI-value and extraction-pipeline analyses, then conclusions and limitations.

Preparation 42816867347 passed all 51 tests. First execution 42817567041 preserved one unavailable source condition after six transport attempts ending in provider HTTP 503 high demand. No answer or usage metadata was returned. Zero answers are successful and 23 jobs remain unstarted. The initially documented continuation would have retained the failed job and selected the next observations condition. That continuation was superseded by the explicitly requested same-condition retry described below. All human sheets remain pending. This is an acquisition outcome, not evidence of model accuracy or an input-size error.

## 2026-11-11 — Retry the failed source condition before continuing

The agreed next step is recovery of `job-0001`, `pr-expression-02`/`source`, under the same frozen input and settings. Next-condition dispatch `42825195401` was cancelled during Docker build; its assessment step was skipped. Retry `42930205407` uses original preparation `42816867347` with a one-assessment cap. It succeeded in one transport attempt: the first answer was retained verbatim with 6,791 provider-reported prompt tokens and finish reason `STOP`. Frozen protocol, all 182 frozen files, message hash, model/generation settings, Free account record and 36 pending scoring sheets were verified. Citation-format warnings are retained without repair; no quality score has been assigned. Original failed run `42817567041` remains preserved. Separate run records distinguish acquisition attempts from the single planned experimental condition; do not erase failures or count retries as independent repetitions.

After successful recovery, collect the remaining existing twelve-case/two-input conditions, evaluate with the frozen criteria, and analyze both planned comparisons. Additional cases, models, extraction changes and runtime experiments are outside this execution plan. No source, prompt, rubric, generation setting or implementation is changed by this correction.


Continuation [42931438813](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42931438813) resumed `42930205407` and attempted only `job-0002`, `pr-expression-02`/`observations`. It returned no answer after 6 transport attempt(s). The saved error is `TimeoutError: The read operation timed out`; the frozen per-request timeout is 300 seconds. No response receipt or usage metadata was returned. The offline input-size screen passed, but this does not establish why the request timed out. The first source answer is byte-identical to the parent artifact. At completion of that failed run, totals were one successful answer, one unavailable condition and 22 unstarted conditions. All 36 scoring sheets remain pending. The artifact and verification are saved under `results/npm-pr-v4-actions-42931438813/`. Submissions were paused after this run. The user explicitly requested additional execution on 2026-11-11, superseding that pause. Acquisition reliability remains unresolved. The recovery target after that failed run was this observations condition: reuse successful parent `42930205407` with a one-assessment cap so the source answer is retained and only `job-0002` is retried. Preserve this failed run separately and link any retry to it. Ordinary resume from the failed continuation would skip it, so do not silently advance to the next case. Preserve the successful source answer and both failure histories. Do not alter inputs, prompts, models or criteria to address this availability outcome.

Retry [42937565744](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42937565744) reuses successful parent `42930205407` with a one-assessment cap for the same failed observations condition, `job-0002`. The source answer is retained without another submission. The prior timeout record remains preserved. The retry returned the first observations answer in one transport attempt, with finish reason `STOP`. This recovers the existing condition rather than adding a repetition. At completion of that retry, totals were two successful answers, zero unavailable conditions and 22 unstarted conditions. The first PR now has both input forms. The provider reported 13,641 prompt tokens, 1,042 visible output tokens and 1,890 thinking tokens. The artifact, retry linkage and verification are saved under `results/npm-pr-v4-actions-42937565744/`. Both earlier failed acquisitions remain preserved separately. All 36 scoring sheets remain pending; acquisition success is not a quality score. The next condition at that point was `job-0003` (`pr-delivery-01`/`observations`). Inputs, model, generation settings and reliability controls are unchanged.

Continuation [42963100464](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42963100464) returned a truncated `MAX_TOKENS` response for `job-0003`. The user rejected saving that body and requested a complete retry. It is not an accepted candidate and is not imported into resumed study artifacts. The output-budget correction below supersedes the former plan to advance past this condition.

## Output-budget correction (2026-11-11)

Run `42963100464` returned `MAX_TOKENS` for `job-0003` (`pr-delivery-01`/`observations`) under the original 4,096 output-token cap. The user rejected retaining a truncated answer and requested a complete retry. Do not import its partial body as a candidate or retained research response. Keep only the failure/usage metadata and run linkage for this rejected attempt.

The `recover-output` phase reuses successful artifact `42937565744`, which contains the two complete answers and no truncated third answer. It explicitly amends the protocol for remaining jobs to `maxOutputTokens=16384`, preserves the original protocol and complete answers byte for byte, and rechecks every input including the enlarged output reserve. The largest conservative request bound is 63,278 against the unchanged 65,536 screen. This is not a native-token or live-quota guarantee. Cases, input messages, prompts, criteria, R0, model and transport reliability settings are unchanged. Account Free checks remain mandatory and previously confirmed accounts are retained.

The first completed PR pair used a 4,096-token cap; subsequent pairs use 16,384. The amendment records the original protocol hash and per-condition settings. Report the two budget groups explicitly and retain paired comparisons within each PR; do not claim a uniform generation budget or silently merge provenance. Existing complete pairs are not resubmitted. Human scoring remains pending.

Only provider responses with normal completion are accepted. For incomplete/blocked responses, save finish reason and usage metadata without the generated text. The recovery starts again at `job-0003`, with one initial assessment per run. Do not proceed to `job-0004` until the requested retry has been inspected. Offline Docker verification passed 47 tests, including preserved-answer continuation, tampered-input rejection and incomplete-text suppression, with no live provider requests.

Recovery [43002865464](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43002865464) completed `job-0003` (`pr-delivery-01`/`observations`) normally in one transport attempt, with finish reason `STOP` and an explicit 16,384 output-token cap. The provider reported 14,603 prompt tokens, 1,634 visible output tokens and 1,411 thinking tokens. The two earlier complete answers remain byte-identical. Audit verified 183 frozen files, 37 implementation files and all 72 unchanged input files. The amended protocol is `d0b5eaf4dfcbfc77132f49cc6fd81447391b8aacd22f9ce8ca0b2699da964e68`, linked to original protocol `f707626028bb7fef5930f83803273a7ea9ece6735d19083018dcb84c984faa61`.

At completion of that recovery, totals were three complete answers and 21 unstarted conditions. All 36 scoring sheets remain pending. Artifact and verification are saved under `results/npm-pr-v4-actions-43002865464/`. The rejected partial-body artifact from `42963100464` was deleted at the user's request; only its failure/usage metadata is retained in `results/npm-pr-v4-failure-metadata-42963100464.json`. Its local downloaded receipt also no longer contains the partial text. The failed preparation run `42966001235` made no provider request. That successful amended execution became the parent for continuation at `job-0004` (`pr-delivery-01`/`source`); subsequent runs retain the complete conditions without applying the amendment again. Keep the original 4,096 cap for the retained first pair and the 16,384 cap for later pairs explicit in analysis.

## Halfway collection checkpoint (2026-11-12)

The requested halfway collection stopped after [run 43129527972](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/43129527972) with eleven complete answers, one unavailable condition and twelve unstarted conditions. Five PRs have both source and observations answers; `pr-platform-02` has observations only. Nine additional conditions were attempted in batches of three, two, two and two, yielding eight new complete answers. Every retained answer has normal `STOP` completion. The final source condition, `job-0012`, exhausted six transport attempts and returned HTTP 503 UNAVAILABLE with a high-demand message; it has no answer or usage receipt. Workflow success means the acquisition failure was recorded, not that all answers were obtained. No further submissions were started after this persistent provider failure.

Each continuation preserved all prior answers byte for byte and verified the unchanged amended protocol, 183 frozen files and 37 implementation files. The first pair retains its original 4,096 output-token cap; subsequent pairs use 16,384. Inputs, prompts, model, criteria, R0 and reliability settings did not change during these batches. Retries are acquisition events, not additional independent repetitions. Artifacts and audits are saved separately under `results/npm-pr-v4-actions-<run>/`; linkage and counts are in `results/npm-pr-v4-halfway-checkpoints.json`. All 36 scoring sheets remain pending.

The twelve-answer target is one complete answer short. A later recovery must explicitly target `job-0012` while retaining all eleven complete answers, including `job-0011`; preserve this failed acquisition as a separately linked record. Ordinary resume from the latest artifact skips unavailable jobs and would incorrectly move to `job-0013` for this recovery task. Resuming the older ten-answer artifact would repeat the successful observations response and is also unsuitable. Do not change inputs or repeat successful answers to address provider availability.

## 2026-11-13 — Assess Socket as an established-product comparator

Historical proposal; its scope is refined by the evidence-focused plan below.

The user requested product comparison and selected Socket as the preferred
candidate. The scientific motivation is to distinguish practical added review
value from weaknesses of the self-authored extraction/R0 baseline. Socket's
standard documented scan analyzes dependencies identified by manifests; private
package sources are not covered, and archive upload does not establish arbitrary
source analysis. The isolated fixture cohort is therefore not currently eligible
for a valid standard-path Socket detector comparison. This is a capability
assessment, not a measured failure to detect its changes.

The [research plan](EVALUATION_EXPECTATIONS.md#socket-comparator-feasibility-2026-11-13)
records sources, Free-plan limitations and requirements for a separate, small
public-package pilot or a verified free private-source route. No new corpus,
workflow, subscription, public package or external scan was created. Existing
v4 conditions/results and the Gemini quota hold are unchanged. Any later product
comparison needs its own frozen protocol, explicit differences in context and
coverage, and independent criteria; it cannot be presented as non-AI versus AI.

## 2026-11-13 — Prioritize evidence availability; retain Socket as a supplementary pilot

Historical decision; the Socket experiment was subsequently withdrawn below.

The user approved source/observations comparison as the thesis center and asked
for consistent documentation across repositories. R1/R2 is primary, with unchanged
same-evidence R0/R1 as a supplementary simple-rule baseline. After considering
Socket as related technology only, the user explicitly chose to retain a small
supplementary Socket/source-based Gemini pilot on public npm updates. The proposed
starting scope is one review-relevant update and one ordinary control; both systems
must assess the same updates under a separate frozen protocol. Execution requires
actual free access, package/version coverage and Gemini quota relief. No product
scan or product-performance result exists; this does not block the main analysis.

This decision followed the provisional eleven-answer assessment. It is a
post-interim revision of thesis emphasis and analysis organization, not a
preregistered hypothesis or a new frozen cohort. Preserve all sources, input and
model settings, expectations, rubric, results and pending human score records.
Analyze pipeline evidence loss separately from visible-checkpoint misses,
unsupported assertions and justified uncertainty. Keep any new diagnostic coding
as exploratory annotations. Source/observations is not a format-only intervention;
weak extraction remains a validity limitation and does not prove minimum necessary
evidence or the inferiority of extraction generally.

Next complete the retained-answer analysis. Gemini stays on quota hold until the
user reports relief; then recover job-0012 without duplicating successful answers
and complete the existing twelve-case cohort. A controlled evidence-removal or
restoration study is a possible separately frozen follow-up only if justified by
the analysis. The bounded product pilot is planned separately; expansion beyond
it, extra models, extractor redesign and runtime experiments are not prerequisites. The research plan defines the revised questions,
analysis and limitations; no new API request or experimental result accompanies
this documentation revision.

## 2026-11-13 — Withdraw Socket experiment; retain related-technology discussion

The user removed the supplementary Socket experiment from the active plan after
clarifying that its standard interface cannot substitute for controlled Gemini
source/observations inputs. The public-package pilot and its integration, account
setup, scans and new model conditions are no longer planned. No Socket experiment
was performed. Earlier feasibility work and the intermediate decision above remain
history, not active instructions or comparative performance evidence.

Primary R1/R2 and supplementary same-evidence R0/R1 remain unchanged. Prioritize
analysis of missing input evidence, visible information missed by the model,
unsupported assertions and justified uncertainty. The weak-extractor limitation
remains; withdrawing a product comparison does not resolve it. Any controlled
evidence-removal/restoration follow-up needs separate frozen conditions and is
optional. Preserve v4 evidence, criteria, results and the existing Gemini quota
hold/recovery sequence. No provider requests accompany this documentation change.

## Collection resumed (2026-11-13)

The user confirmed that the Gemini Free quota has recovered and explicitly
authorized completing the remaining existing cohort. This supersedes the earlier
quota hold and halfway-only stopping scope. Recover job-0012 from artifact
43129527972 while retaining all eleven complete answers; then collect remaining
conditions in bounded batches. Stop after persistent new provider failures and
preserve their records. Do not repeat successful conditions or change frozen
inputs, criteria, prompts, model or generation settings.

The separate manual npm-pr-recover-acquisition.yml workflow archives the selected
failed sample and its progress record, uses the unchanged frozen runner with a
one-assessment cap, and verifies retained bytes afterward. Recovery helper and
workflow provenance are saved separately; the frozen implementation and protocol
hashes do not change. Seven offline tests against copies of the real parent
artifact passed with mocked transport and networking disabled. Acquisition
retries remain separate from independent repetitions; include archived failed
transport attempts in reliability summaries. README owns subsequent run IDs.

## 2026-11-13 — Failed acquisition recovery and full-input/R0 audit

The user confirmed recovery of the Free quota and authorized completing the
existing cohort. Explicit recovery `43363934926` preserved parent `43129527972`
and retried only job-0012, without changing the frozen runner, input, model or
generation settings. Six transport attempts ended in HTTP 503/high demand, with
no answer or usage receipt. This provider-availability outcome is distinct from
the earlier user-reported quota condition. Broader dispatch stopped. A later
recovery must retain both failed attempts and all eleven successes; ordinary
resume would skip the unavailable condition.

Independent checks verified the unchanged protocol, 183 input/criteria files,
37 implementation files, eleven complete answers and 36 pending sheets. Current
sample transport counts omit archived failures: report 22 active plus six
embedded historical attempts, with still older separate failures reported
separately. No retry is an independent repetition.

The analysis workspace was extended to all twelve R0 candidates alongside the
eleven retained Gemini answers: 23 provisional proposals, 130 claims and 65
coverage rows. The original seventeen proposals are unchanged. Full-corpus R0
capture is provisionally 7/9 source-derived and 7/7 exposed review items; its
performance comparison with Gemini still uses only the same six available PRs.
The five source/observations pairs remain the primary paired subset. Formal
human scoring is not completed by these proposals.

The all-case input audit records two omitted review relationships and twelve
whole limiting-context items unexposed in observations, despite potentially
useful partial context. Observations is 1.92–2.03 times source UTF-8 size; returned
prompt counts on acquired pairs also show approximately twice the input. No
compression benefit or pure representation effect follows. Observation deltas
can also arise from collection context while source bytes and call flags remain
unchanged, producing ambiguous R0 headings. These are post-interim diagnostics;
the evidence, rule policy, scoring rubric and prompts are not modified.

## 2026-11-13 — Explicit continuation with accumulated failure history

The user requested continuation. Recovery 43370676125 used latest parent
43363934926 and retried only job-0012. The test fixture setup was updated to
allocate a fresh test history ID and count prior archived attempts, replacing
hard-coded first-parent assumptions. Seven network-disabled tests passed against
each of the original and latest failed artifacts. The recovery helper and all
frozen implementation/input/generation hashes are unchanged.

The acquisition remained unavailable after six transport attempts, ending with
HTTP 503/high demand. No answer or usage receipt was returned; broader dispatch
stopped. Independent verification retained eleven answers, 183 frozen files,
37 implementation files, all 36 pending sheets and both prior failed acquisitions.
The latest chain contains 22 active and twelve archived transport attempts; older
separately saved failures remain additional history. A later recovery must start
from 43370676125 and target job-0012, not skip it through ordinary evaluate.

The existing analysis gained a twelve-case result table and an exact-quote view
of the eighteen provisionally unsupported/unresolved entries. These are readable
views of existing judgments, not new outcomes, changed scores or completed human
adjudication. All 23 candidate proposals remain byte-identical.

## 2026-11-13 — Minimal same-model availability diagnostic

After repeated full-case acquisition failures, the user authorized a separate
minimal request before further study submissions. Workflow gemini-availability.yml
uses the same pinned scanner client, selected model and confirmed Free Actions
key; it sends a short request once with cap 1024, timeout 60 and zero retries.
These diagnostic settings are not study generation settings. Six offline tests
verified one-request handling, Free/key and protocol checks, errors, timeouts and
suppression of incomplete text. No study record is modified by the diagnostic.

Run 43378606568 returned HTTP 503 in 0.628 seconds at 15:25 JST. No completion or
usage metadata was returned. Only diagnostic metadata and implementation hashes
were retained; raw provider text/error bodies were not saved. No unstarted study
case was dispatched. A minimal-input failure on this account/model/route means
full input size is not an established sufficient explanation; it does not prove
a global outage, quota exhaustion or the exact cause of earlier failures. Study
parent 43370676125 and the frozen evidence, answers and scores are unchanged.
Wait before another minimal availability check instead of repeated full-case
submissions. The diagnostic is not a scored answer or independent repetition.

## 2026-11-13 — MSc assessment alignment and critical related-work comparison

The user supplied the CSC40098 report brief, evaluation guide, research/system
marksheets, Level 7 criteria and declaration form, then requested continuation of
the research. The existing plan now maps the research-focused weights to current
evidence and outstanding work, records submission requirements without inventing
a word/video-length requirement, and prioritizes literature, methodology and
results/discussion during provider unavailability. Formal project-type approval,
CSC40100 feedback and supervisor contacts are not inferred from the repository.

Four close papers were compared using their primary texts and available venue
records. The review identifies overlap in npm update analysis, preprocessing,
indicator correctness and knowledge-grounded explanations. Ryan et al.'s v3
methods distinguish a 4,070-package source corpus from the smaller binary-task
sample; CASHEWS uses a different coverage definition and missing-file treatment;
IntelGuard's SocketAI baseline is a reproduced pipeline rather than a current
commercial-service measurement. Published performance figures are not imported
as measurements of this study. This is a focused first comparison, not a completed
systematic review or proof of an unoccupied research gap.

The plan's aspirational coverage table was replaced with the actual six-family,
twelve-transition inventory checked against frozen source payloads. RQ identifiers
are retained; RQ2 wording now describes differences between pipelines without
implying an isolated causal effect of format. The changes clarify documentation,
not cases, expected items, exposure decisions, scores or model-facing prompts.
All 23 provisional proposals and frozen records remain unchanged. No API request,
new model, Socket experiment, publication or completed human evaluation occurs.

## 2026-11-13 — Contextual evidence recheck and results interpretation

The user requested continuation of claim/evidence assessment. The seventeen
unresolved and one unsupported claim were rechecked against complete relevant
answer paragraphs and supplied evidence. Eight provisional statuses change:
four to supported and four to unsupported. The revised overlay has 116 supported,
five unsupported and nine unresolved claims, with 112 other judgments inherited.
Original proposals, all 65 coverage rows, expectations, answers and formal pending
sheets are preserved. The recheck is not independent human validation.

Two earlier assessment doubts overlooked the common application patch's declared
scope, which supports unchanged root index.js text. This does not establish
identity of installed dependency source. Other decisions distinguish qualified
hypotheses/static-call language from runtime assertions, and unsupported
performance/convention/absence claims from justified follow-up requests. Nine
ambiguous statements remain unresolved; contextual-reading sensitivity scenarios
are recorded separately. No exposure denominator or checkpoint was changed.

The matched five-PR result remains source 4/4 versus observations 3/4 source-derived
items (observations 3/3 exposed). The matched six-PR rule/model result remains
4/5 source-derived and 4/4 exposed for both. Source review-claim support becomes
7/9 after resolving the significant-overhead assertion as unsupported. These are
different measures, not a general ranking of source versus extraction or AI versus
rules. The existing plan includes the results/discussion interpretation and limits.

Evidence exhibits, exact quotes, hashes, overlay claims, summaries and an offline
reproduction script are saved in the existing completion-analysis workspace's
`evidence-recheck-20261113/` directory. Original acquisition/scoring records and
frozen implementation are unchanged. No provider API request or target-code
execution occurred. Collection remains subject to the latest availability-check
sequence in README; no new human approval gate was added.

## 2026-11-13 — Second availability check and portable local checkpoint

Following the user's request for further progress, diagnostic `43397507136`
sent one minimal request with the same selected model and confirmed Free Actions
account. It returned HTTP 503 after 53.314 seconds. No study request followed;
parent `43370676125` and all acquisition/scoring counts remain unchanged. This
failure is recorded independently of quota assertions and study performance.

A separate offline exporter/verifier packages the frozen acquisition, three source
snapshots, original and revised provisional analysis, diagnostics and selected
earlier failure metadata. It retains hidden source files, rejects private config,
symlinks and recognized credential patterns, and refuses archive overwrite. These
helpers are outside the frozen collector/prompt/runner implementation. They do
not change the protocol or require new model generation. The local checkpoint
is not a public release, final report or submitted assessment. Portable integrity
and recheck commands support inspection without target execution or API access.

Checkpoint validation: five export/path/config guard tests passed. A fresh ZIP
extraction verified 183 frozen inputs, 37 implementation files, eleven complete
receipts, 36 pending formal sheets and 23 analysis candidates. The portable recheck
reproduced all four saved judgment/report outputs byte-for-byte. Deliberate source
corruption and a missing scanner __init__.py were both rejected by the verifier.
These checks establish preservation and portability, not completed adjudication.

## 2026-11-13 — Report tables, family influence and completion scenarios

The user requested further progress. Five report tables and three source/input/
answer case explanations were derived from the existing coverage ledger and
rechecked provisional claims, with explicit answers to RQ1–RQ3. No response,
score, criterion or exposure decision changed. The work adds post-interim
descriptive analyses, not preregistered tests or new experimental repetitions.

The five-pair 4/4 versus 3/4 capture result differs only on the omitted session
redaction-to-output relationship. Both modes capture the three jointly exposed
items; removing the session family gives 3/3 versus 3/3. This identifies
concentration in one case rather than a stable aggregate effect. Assuming current
judgments/exposures remain fixed and remaining answers are acquired, full-cohort
capture can range from 4 to 9 of 9 items for source and 4 to 7 for observations.
These conditional extrema are not confidence intervals, predictions or missing
answer scores. The full-cohort ordering is not fixed by the available subset.

The renderer preserves missing conditions as null, zero-denominator outcomes as
undefined and unmatched cases outside paired aggregates. Saved receipt hashes
and prompt-token counts were checked against all eleven complete response records.
The report includes limiting-context distinctions and unresolved judgments,
without asserting independent scoring reliability. Original artifacts and the
previous local ZIP are unchanged; the report supplement is saved separately in
the completion-analysis workspace. No provider or target-code execution occurred.

## 2026-11-13 — Missing-case continuation attempt blocked by availability

The user explicitly requested progression of unacquired cases. Minimal diagnostic
43421556902 sent one request at 21:00 JST and returned HTTP 503 after 5.555 seconds,
without completion or usage. No full study condition followed the failed check.
The next authorized unstarted trial is still job-0013/pr-delivery-02/observations
after a later successful minimal check, retaining deferred job-0012 and its history.
All 183 frozen files and eleven complete answers were verified unchanged; counts
remain 11 complete / 1 unavailable / 12 unstarted and parent 43370676125 is current.
The result does not establish renewed quota exhaustion or a global outage.
No scores, inputs, model settings or prior archive/report artifacts changed.
