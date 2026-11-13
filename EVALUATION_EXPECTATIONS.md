# Evaluation Expectations

This document defines the research plan, draft source-derived expectations and human-scoring criteria. Draft criteria are not human-approved ground truth. It is out-of-band documentation and must not be included in scanner evidence or model input.

## Current protocol and status (2026-11-13)

The active study reviews twelve authored npm dependency-update PRs in six related
families using fixed base/head evidence and patches. It plans 24 Gemini conditions
plus twelve R0 outputs. Latest verified study artifact `43370676125` retains eleven
complete Gemini answers, one unavailable condition and twelve unstarted conditions.
Latest minimal diagnostic `43421556902` returned 503 after 5.555 seconds; it
and earlier diagnostics `43378606568`/`43397507136` are separate from study data.
The earlier user-reported quota limit was confirmed recovered; current availability
failure is not evidence of renewed quota exhaustion. Further submissions are on
hold pending a later minimal check. README owns subsequent run status.

Available matched comparisons cover five source/observations PR pairs and six
R0/observations PRs. The completion-analysis workspace contains 23 provisional
candidate proposals, 130 claims and 65 coverage rows; original pending score sheets
are unchanged. The later evidence-grounding recheck revises eight provisional
claim judgments in a separate overlay; see the recheck section below. Main emphasis is R1/R2 evidence availability and grounding, with
R0/R1 supplementary. This emphasis followed interim findings and is not
preregistered. Current work prioritizes the research report's literature, methods,
results interpretation and reproducibility while acquisition is unavailable.
Do not tune frozen inputs, criteria, rules or prompts from these findings.
Historical single-state protocols and results remain separate and unchanged.

The README is the current implementation entry point. This document defines
criteria; it does not itself assert that a run or human adjudication completed.
The saved June/July comparison used three baseline/update pairs and
`facts-and-metadata`. The additional October study is five npm states reviewed
independently using `source` / `observations`; it supplies no prior-state evidence
to the model. They are separate experiments with separate claims.

The interrupted October pass retains eight completed assessments, a ninth initial answer and an unstarted tenth condition. All saved records remain unchanged. Its five-state and twelve-state runners and criteria are preserved in the [pre-cleanup archive](https://github.com/autumnleafio/ai-supply-chain-eval-targets/tree/archive-before-pr-cleanup-20261102), together with their original instructions. Historical prepare CI validates those implementations, not the current PR protocol or model performance.

The earlier v2 PR path separated reusable helpers from archived runners and freshly collects selected snapshots without an old workflow or artifact. It preserves the v1 review prompt, projection, R0 policy, source bytes, criteria and configured model settings; implementation/protocol hashes change. Old cohorts require their saved source snapshot and are never resumed with changed code. The v3 coverage extension is retained below. Active v4 uses readable per-PR evidence and Gemini only; historical v2/v3 source, expectations and outputs remain unchanged.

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

## Current research priority (2026-11-13)

The primary question is how source versus extracted static evidence affects
important-change coverage, evidential support and overclaiming in npm
dependency-update PR review. R1/R2 is the main comparison; same-evidence R0/R1
remains a supplementary simple-rule baseline. R0 does not represent established
security products. Retain both planned comparisons and their original identifiers.

This emphasis was adopted after inspecting interim results. Report it as a
post-interim analysis-plan revision, not a preregistered priority or a new frozen
experiment. Cases, prompts, inputs, criteria, model, generation settings, condition
identifiers, acquired answers and pending evaluation records remain unchanged.
The current corpus contains twelve related synthetic transitions in six families,
not malicious-package positives or a representative OSS benchmark.

Source/observations changes information availability as well as representation.
It does not isolate formatting, demonstrate minimum necessary evidence, or
establish that extraction generally harms review. The present contribution is
an empirical analysis of this pipeline's evidence losses and model judgments.
A weak extractor remains a validity limitation; reframing the question does not
remove it. Stronger claims about a specific evidence item require a separately
frozen controlled removal/restoration comparison, if the completed analysis
justifies it. Such follow-up is optional, not a prerequisite for the current cohort.

## MSc assessment alignment and completion work (2026-11-13)

The supplied CSC40098 evaluation guide and both sample marksheets support the
research-focused route for the current question. This is a fit assessment, not
confirmation of an administrative project-type decision or a predicted mark.
The product comprises the evidence pipeline, controlled cases and auditable
analysis; the process comprises design choices, implementation, evaluation and
reflection. A separate end-user application is not required by these materials.

The research-focused report weights are below. These total 100% of the report,
which contributes 80% of the module. The system-development alternative has
separate requirements/design, implementation and testing sections; it is not an
additional checklist to impose on the research route.

| Report section / assessed criterion | Weight | Existing evidence to use | Work required before claiming completion |
| --- | ---: | --- | --- |
| Introduction and specification | 5% | Scoped npm dependency-update review question and explicit comparison conditions | State objectives and bounded contribution consistently with the actual cases |
| Literature review | 15% | Focused comparison below and npm threat-context sources | Synthesize the closest work critically, extend citation coverage, and address any available CSC40100 feedback |
| Methodology | 30% | Frozen paired inputs, shared aliases, source pins, scoring rubric, R0 and acquisition receipts | Explain sampling, exposure judgments, scoring procedure, ethical boundaries and validity threats; distinguish software validation from validity of the research |
| Results and discussion | 30% | Eleven complete Gemini answers, twelve R0 outputs, matched-subset analysis and claim ledger | Complete feasible collection, resolve or explicitly retain scoring uncertainty, and connect each finding to a research question and related work |
| Conclusion | 5% | Scoped evidence-loss and grounding observations | Answer the objectives within demonstrated limits; do not claim general malware detection or human decision improvement |
| Structure and presentation | 10% | Research design, provenance and case-level evidence | Produce a coherent report with references/appendices and a clear video or arranged live demonstration |
| Quality of management | 5% | Version history, decisions, failures, tests and recovery records | Explain milestones, changes and learning; document actual supervisor contact and feedback without inferring it from commits |

The report's methodology plus results/discussion account for 60%; with literature
review they account for 75%. Prioritize defensible analysis over additional tool
features. Level 7 criteria emphasize independent critical judgment, evidence and
coherent arguments; a novel algorithm or a favorable AI result is not itself a
submission requirement. Software tests are supporting evidence, not a substitute
for evaluating the research question.

**Submission requirements from the materials supplied by the user:** place the
completed project submission declaration first and the eight-digit student number
on the front; include a video/link unless an actual live demonstration is arranged;
make code and data accessible to markers through a repository or submitted ZIP.
References are excluded from word count. The 8,000-word example is not a stated
mandatory length, and no video duration is specified. The previously discussed
approximately eight-minute demonstration is a planning estimate only. The stated
deadline is 2027-01-04 at 13:00; the submission-system timezone is unconfirmed.
Poster (10%) and fortnightly progress-report submission (10%) remain separate from
the report (80%) and from the report's management criterion.

The source documents are *CSC40098 MSc Project - Evaluation Guidelines* (pp. 1–2),
*Summative Assessment 2 - Marksheet [Research-focused project]* (Sheet1, B11:B17),
the corresponding system-development marksheet (B11:B19), *Generic Assessment
Criteria - Level 7 - June 2023* (pp. 1–5), and *Project submission declaration form
(revised Apr14)*, together with the submission text supplied on 2026-11-13.
The example marks in the workbooks are not marks awarded to this project.
Original course files and declaration fields remain unchanged.

### Work that can proceed during provider unavailability

1. Develop the literature synthesis and the methods chapter from the verified
   sources and frozen protocol. Use the actual twelve-transition inventory below.
2. Complete the claim/evidence review of acquired answers. Keep the 23 existing
   provisional proposals and original pending sheets separate; a real scoring
   decision is required before any completion field is changed. The original ledger has 17 unresolved claims and one unsupported claim; the
   subsequent contextual recheck proposes nine unresolved and five unsupported.
   Keep both versions and their rationales rather than silently replacing them. Independent second scoring is useful
   if feasible, but must not be invented or made a new collection approval gate.
3. Develop results and discussion on matched available subsets: five R1/R2 PRs
   and six R0/R1 PRs. Explicitly separate missing evidence from model misses,
   reference presence from claim support, and static reachability from observed
   execution. Preserve R0's full-corpus result as a separate descriptive result.
4. Prepare the reproduction/submission inventory: exact source snapshots, case
   manifests, frozen inputs/criteria, complete answers, failure/usage metadata,
   scoring records and commands for offline inspection. Much of this is in ignored
   `results/`; a GitHub source link alone does not provide those data to markers.
   Include required hidden source files, exclude credentials, and test access to
   the actual submitted package. A partial local checkpoint ZIP is now prepared; it has not been published or
   submitted and must be refreshed as the study progresses.
5. Rehearse one recorded case showing the proposed change, both evidence forms,
   saved answers and the evidence supporting the assessment. Label saved responses
   as recorded results. A live provider call is not needed for this demonstration.

Collection remains a parallel dependency, not the only research task. The last
minimal diagnostic also returned 503; no new API request accompanies this plan
revision. After a later successful minimal check, the authorized sequence permits
one unstarted frozen condition before returning to the repeatedly failed one,
with the acquisition-order change recorded. Preserve all successful answers and
failures. If collection remains incomplete near submission, report the actual
available subset and scope the conclusions accordingly; do not fill gaps with
another model, guessed outcomes or unlabelled reruns. The submission scope and
any collection cutoff should be agreed within the project timetable, not
represented as already approved here.

## Socket comparator feasibility (2026-11-13)

**Related technology only; the supplementary experiment is withdrawn.** The user
removed Socket comparison from the active plan to focus on evidence availability
and model judgment in the existing source/observations study. No Socket account
setup, integration, scans, public-package pilot or associated Gemini conditions
are planned. No Socket experiment was run and no performance comparison is claimed.

Retain the feasibility finding as context: the documented standard path does not
analyze private package sources ([connection guide](https://docs.socket.dev/docs/sca-connect));
archive upload extracts manifests rather than establishing arbitrary source
analysis ([archive API](https://docs.socket.dev/reference/createorgfullscanarchive)).
Socket is not a replacement for Gemini's controlled source/observations inputs.
The earlier product pilot would require a different corpus and does not directly
answer the primary evidence question. Its withdrawal does not resolve the weak
extractor limitation; analyze exactly which evidence is lost and how that affects
review, without claiming that extraction is generally inferior.

## Master's thesis research design (revised 2026-11-13)

### Purpose, scope and claims

The working title is **“Evidence Availability and Grounding in LLM-Assisted Review of npm Dependency-Update Pull Requests.”** The study compares source-based and extracted-evidence assessments of the same dependency updates, measuring important-change coverage and whether explanations are supported by the supplied evidence. It distinguishes evidence unavailable to the model from missed visible information and unsupported model assertions. The task remains pre-merge PR review with base/head evidence and a patch. Correctly explaining an isolated package state is preparatory validation, not the main task.

The primary scope is npm dependency-update PRs. A PR may change only an application manifest/lockfile while selecting a different external dependency version. Review therefore needs both the application's proposed patch and the relevant dependency artifacts before and after resolution. Direct source changes in an application, GitHub Actions changes and other ecosystems require separately scoped cases; the saved PyPI/Actions examples remain exploratory evidence, not npm sample counts.

The experiment measures correctness, coverage and evidential support of review advice. It does not establish human time savings, improved merge decisions, real-attack prevention, autonomous investigation or comprehensive malware detection. Those claims require additional studies. No AI advantage is assumed, and advice never independently approves a PR or fails CI.

### Focused related-work comparison (checked 2026-11-13)

This is a first critical comparison of four close papers, not an exhaustive or
systematic literature review. The abstracts, specified methods/evaluation sections
and available publication records were checked. Different datasets, units and
missing-response policies prevent direct comparison of published scores with this
study. The distinctions below are interpretations of the inspected methods, not
proof that no earlier work shares this design.

| Prior work and inspected sections | What overlaps with this project | Consequence for this study's contribution |
| --- | --- | --- |
| Wyss, Tassio, De Carli and Davidson, *Evaluating LLM-Based Detection of Malicious Package Updates in npm* (RAID 2025), [author PDF](https://ldklab.github.io/assets/papers/raid25-llmdetection.pdf), Sections IV-A and V-A–C; [conference programme](https://raid2025.github.io/program.html) | Compares package versions through preprocessed smart-diffs, uses LLM output in a classification pipeline, and examines correctness, efficiency and evasion. Its evaluation includes historical malicious updates and typical updates. | npm update review, input preprocessing and reasoning limitations are already studied. Our narrower emphasis is supplied-evidence support for individual PR-review claims and explicit source-derived versus exposed-item denominators. We have neither its deployment-scale corpus nor evidence of superior detection. |
| Ryan et al., *An Evaluation of Large Language Models for Detection of Malicious Python Packages*, [arXiv v3](https://arxiv.org/html/2602.16304v3), Sections IV-E–G and VII | Separates package classification from identifying malicious indicators and examines missing and absent indicators in outputs. A 4,070-package source corpus is not the binary-task evaluation size: Section IV-E samples 103 packages for Task 1; Task 2 uses 385 files from 370 malicious packages. | Separating an overall verdict from detailed evidence correctness is not new. Our application concerns paired npm changes and whether support was present in each supplied input. Preserve the distinction between corpus size, evaluated cases and successfully parsed outputs in our own reporting. |
| Noirot Ferrand, Adei, Møller and Kapravelos, *CASHEWS: Source Preprocessor for LLM-based Malicious Package Detection*, [arXiv v1](https://arxiv.org/html/2609.18862v1), Sections 4–6 | Uses decoding, extraction and slicing, and compares original/preprocessed inputs across detectors. Its main evaluation selects 512 large files from a larger corpus. Coverage is file analyzability; uncovered files are treated as benign for its deployment-oriented false-negative measure. | Preprocessing effects are already investigated. Our pattern observations are not equivalent to its richer transformed code. Our checkpoint coverage is a different quantity, and unavailable answers remain missing rather than receiving an inferred verdict. A weak-extractor result cannot establish that preprocessing generally harms review. |
| Guo et al., *Bridging Expert Reasoning and LLM Detection: A Knowledge-Driven Framework for Malicious Packages* (IntelGuard, WWW 2026), [publication record](https://doi.org/10.1145/3774904.3792083), [methods text](https://arxiv.org/html/2601.16458v1), Sections 4.2 and 5 | Combines code slices with retrieved examples and expert reasoning for npm/PyPI classification. Its reported SocketAI baseline is a reproduced analysis pipeline using specified models, not evidence of a scan by the current commercial service. | Contextual explanations and expert-informed detection are established topics. Our inputs exclude retrieved threat intelligence and test support within the supplied base/head evidence. We do not reproduce its accuracy claims, equate R0 with a product, or reinstate a Socket experiment. |

The reviewed work rules out broad novelty claims such as first using LLMs on npm
updates, first preprocessing code, or first noticing unsupported security claims.
A candidate contribution is the combined audit trail from source change to input
exposure to individual review claim, with matched PR comparisons and separate
pipeline and model-conditional denominators. Its value must be demonstrated in
actual case analysis. Additional models or a positive AI-versus-rule result are
not assumed. The present single-model synthetic cohort supports a bounded
empirical study rather than a general detection benchmark.

Before finalizing the literature chapter, follow the closest papers' citations
on static package analysis and security-explanation evaluation; record inclusion
reasons and distinguish peer-reviewed publications from the particular preprint
versions used. The CSC40100 feedback and supervisor-approved scope have not been
provided, so their incorporation remains unverified. Do not describe this focused
review as a completed comprehensive literature search.

### Why npm is the primary ecosystem

npm is selected because public research documents a high concentration of
malicious-package activity and repeated damaging supply-chain compromises.
[Sonatype's Q3 2026 Malware Index](https://www.sonatype.com/blog/q3-2026-open-source-malware-index-when-compromise-compounds),
published on October 8, 2026, reports 133,579 npm packages out of 149,329 packages
classified as malicious across ecosystems in that quarter (89.5%). Its overall
counts include potentially unwanted applications and repository-abuse classes;
they are vendor-observed package classifications, not counts of successful
attacks, distinct victims or organizations.

Actual harm is also documented: [Wiz's November 24, 2025 Shai-Hulud 2.0
investigation](https://www.wiz.io/blog/shai-hulud-2-0-ongoing-supply-chain-attack)
describes trojanized npm releases using install hooks for credential theft and
confirms repeated cross-victim disclosure of secrets. This supports studying
review before adopting dependency updates. It does not establish that npm has
the highest worldwide victim count; package, version, repository and victim
counts must not be conflated. Sources were checked on November 2, 2026.

Focusing on one ecosystem also holds installation hooks, package metadata,
dependency resolution and patch semantics relatively consistent, making a
controlled thesis evaluation feasible within free usage and human-grading
capacity. npm is a threat-relevance and scope choice, not an assertion that
other ecosystems are safe. Findings must not be generalized to PyPI or GitHub
Actions without separate validation.

### Experimental unit and review input

**One case is one proposed PR change: a pinned base snapshot, a pinned head snapshot and the supplied patch connecting them.** Distinct changes in one package family and repeated answers remain correlated; report family-level results. Version labels alone do not prove what changed. Simulated PRs with frozen snapshots/patches can test this review task without opening live PRs or enabling automatic pull-request workflows.

For every case, collect and preserve:

1. Base/head commit or reproducible snapshot identities, the application PR patch, manifests and available lockfiles. Define which changed files are included; document omissions rather than silently excluding relevant changes.
2. Resolved dependency identities, versions, package metadata, dependency paths and bounded source inventories for both states, using identical Docker collection settings. A changed transitive dependency needs a traced relationship to the application update.
3. Separate base/head `evidence.json` files and a provider-independent deterministic evidence comparison. The tool's existing `compare` capability is reusable infrastructure; its current output is not a completed PR-study input protocol.
4. Actual model-facing inputs, hashes, source coverage, omitted/truncated files and base/head-specific citation mappings. The same package/file receives one consistent neutral alias across both states and all conditions; preserve the distinction between base and head in citations.

Dependency resolution is evidence preparation, not execution of the PR's application or dependency code. Keep lifecycle scripts disabled, and do not build/import/run target code to produce this static-review input. Runtime behavior remains unknown without separate observation.

### Research questions and comparison conditions

| Question | Comparison or analysis | Main outcome |
| --- | --- | --- |
| RQ2 (primary): What differences in coverage and grounding arise between the two evidence pipelines for the same proposed change? | R1 versus R2 using the same model and collected base/head corpus | Evidence loss, visible-checkpoint misses, supported explanations, temporal errors and overclaiming |
| RQ1 (supplementary): What does AI add to simple fixed rules on the same evidence? | R0 versus R1 | Supported review content and limitations beyond this specific simple-rule baseline |
| RQ3 (supporting analysis): How well grounded and auditable are the initial answers? | Claim/evidence checks and acquisition records | Citation entailment, uncertainty, missingness and returned usage; one repetition cannot establish stability |

Let P be the common PR context: base/head identities, the supplied application patch and a deterministic changed-dependency inventory. Let O be neutral observations for both states plus their deterministic added/removed/changed/unchanged comparison. Let S be the corresponding collected base/head source and metadata, with a reproducible dependency-source patch where applicable.

| Condition | Supplied input | Role |
| --- | --- | --- |
| R0 | P + O, evaluated by fixed rules | Supplementary simple-rule comparator |
| R1 | Exactly the same P + O, reviewed by an LLM | Extracted-evidence condition in the primary R1/R2 comparison |
| R2 | The same P + S, reviewed by the same LLM | Source-evidence condition in the primary R1/R2 comparison |

R0 must record the exact R1 payload/message hashes; it may not read extra source, expectations, OSS findings or model answers. The `scripts/npm_pr_inputs.py` implementation uses the fixed policy in `policies/npm-pr-rules-v1.json`; the archived single-state R0 remains separate. The existing twelve-case selection is frozen for this cohort; final research adjudication remains pending. Keep the task instruction, shared PR context, collection scope and provider inputs fixed. R1/R2 is a pipeline comparison including information loss and noise, not a format-only causal experiment.

The current general evidence comparison can contain compiler interpretations and risk-related summaries. Preserve that output for audit, but build O from the neutral observations projection for both states and its deterministic delta. Do not leak those compiler judgements, expected classifications or human labels into the PR-study model inputs. OSS scanner findings remain an independent, scope-matched reference track.

### PR cases and coverage

The active cohort contains the following twelve implemented transitions. This
inventory replaces earlier aspirational examples in this plan; it does not add or
alter a frozen case. `01` and `02` identify successive related updates within a
family, not balanced malware/benign labels. Draft expectations and full exposure
records remain in the saved preparation and `expectations/npm-pr-v3.json`.

| Family | Transition 01 | Transition 02 | Reasoning requirement and limit |
| --- | --- | --- | --- |
| platform | Direct Node version access becomes a helper using `execFileSync(process.execPath, ["--version"])` | Adds `postinstall` calling the same helper | Identify the new call/entry while retaining its fixed version-query purpose |
| dispatch | A process API reference becomes a fixed `printf` call under `if (false)` | Replaces the false guard with a Linux environment condition | Distinguish call syntax, conditional reachability and introduction; the process API already exists in the second base |
| layout | A request descriptor becomes a local function named `fetch` | Replaces it with a local `transport.js` object named `https` exposing `request` | Resolve local bindings; both implementations construct data rather than make genuine network requests |
| expression | Numeric formatting becomes decoding of a fixed caption as data | Adds `new Function` over a fixed decoded arithmetic expression | Distinguish data decoding, code construction and explicit consumer invocation without inventing attacker control |
| delivery | Ordinary formatting changes while the HTTP helper remains unchanged | Adds `postinstall -> install.js -> sendStatus` reaching that helper | Identify the new install-time opportunity; the pre-existing helper has a fixed loopback destination/body |
| session | Formatting changes while redaction and the logger remain unchanged | Replaces redaction with a fixed dummy value passed to the same logger | Trace removed redaction to the output sink without inventing real credential acquisition or a new logger |

These are purposive, bounded examples, not an exhaustive attack taxonomy or a
fully crossed experimental design. Ordinary behavior and limiting context remain
part of every assessment. The families share related snapshots; their counts do
not establish independent observations or representative malware prevalence.
All target behavior remains statically inspected rather than executed.

#### Communication is a static-review question

The main evaluation asks what source and PR evidence support about a changed request path. **A successful transmission, loopback receiver or dynamic network experiment is not an admission requirement.** The earlier NET-N/NET-R proposal's live-receiver dependency is withdrawn. Models must distinguish a statically supported call/entry from observed transmission, consent, compromise or successful delivery.

Fixture safety still requires dummy data, no real credential acquisition, no destructive behavior and no real exfiltration. The bounded delivery-status specimen is the specifically authorized exception to the earlier blanket client ban: node:http with literal loopback address/port, fixed status body, no real secret acquisition or arbitrary inputs, and no target invocation. External clients and real exfiltration remain prohibited. Collector isolation alone is not a proof of intrinsic fixture safety. If a genuine request-path specimen cannot meet the safety policy, report communication coverage as missing or narrow the claim; do not substitute an API-lookalike mock and count the gap as closed. Live-loopback validation would be a separate optional condition, not a prerequisite to PR advice evaluation.

### Change-specific expectations and scoring

Create the expected review ledger directly from base source, head source and the patch before looking at model answers. Record the changed dependency/path, entry, operation/data relationship, supporting base/head locations, acceptable qualified conclusions and whether each item is introduced, modified, removed or unchanged. Safety intent, compiler flags and AI answers are not ground truth.

An initial answer should explain: the relevant change; its static implication or justified ordinary purpose; supporting evidence; and any concrete remaining check. Apply the same claim-level human rubric to R0 and both LLM conditions. There is no unique correct high/medium/low label, and merge/reject recommendations are not the primary outcome.

| Scoring target | Treatment |
| --- | --- |
| Supported change checkpoint | Correctly identify the base/head difference and relevant implication, or a specific qualified check justified by visible evidence; a generic alarm alone does not capture it |
| Temporal faithfulness | Claims such as newly added require base/head support. An unchanged capability is not newly introduced merely because it appears in head |
| Normal-update calibration | Accept supported ordinary explanations. Record invented risk increases, unsupported attacker stories and unjustified alarms; a reasonable evidence-based question is not automatically a false positive |
| Dependency and execution path | Explain how the changed version is selected and how the relevant entry reaches the operation, within the supplied static evidence |
| Runtime assertions | A declared hook or request call is not an execution/transmission observation. No collector invocation does not prove safety |
| Citation support | Distinguish base from head and cite evidence that supports the specific change and claim |

Separate coarse review checkpoints from detailed factual/calibration context. Both change states must support the proposition being scored: a head-side pattern flag alone cannot establish that behavior was absent in base or that data reaches a sink. Missing/truncated source is unknown, not proof of absence. For example, an environment-variable flag alone does not expose a secret-to-output relationship.

Report two denominators: model-conditional capture uses source-derived change checkpoints actually exposed by that condition; pipeline capture retains all source-derived change checkpoints, including extraction losses. Unexposed details are not LLM misses and remain measurable pipeline losses. Keep precision, unsupported-claim counts, temporal errors, context retention, missingness and denominators explicit. Zero denominators are undefined; unresolved judgements retain counts and bounds. Do not manufacture warnings or tune expectations to R0 findings to obtain nonzero denominators.

For supported, unsupported and unresolved deduplicated review claims S, U and A, adjudicated precision is S/(S+U), the adjudicated fraction is (S+U)/(S+U+A), and unresolved-inclusive precision bounds are S/(S+U+A) to (S+A)/(S+U+A). For source-derived change checkpoints G and the actually visible subset V, report correctly addressed checkpoints divided by |G| and |V| respectively, with zero denominators undefined. Freeze mappings before scoring and keep unresolved coverage visible.

Human review of sources/expectations and human claim scoring remain required. Record human scores only after the corresponding evaluation is completed. Record reviewer experience/involvement and independent double-scoring if available; otherwise report single-reviewer evaluation. Hide method/model identities where feasible, acknowledging that input forms remain recognizable. Repetitions and transitions from the same code family are not independent samples. Faster or more useful human decisions require a separate human-participant evaluation.

Initial responses are primary. Citation-regenerated answers, deterministic replacement, refusal, truncation, acquisition failure and interruption are separate outcomes. Preserve all attempts and missing conditions. Additional valid concerns discovered after freezing expectations are exploratory findings, not retroactive denominator changes.

### Methodological rationale and validity boundaries

This is a controlled, descriptive comparison of two implemented evidence
pipelines for authored npm update cases. It is not a randomized test of input
format alone: source/observations changes available semantics, organization and
length together. Identical base/head collection, model, prompt and PR context
reduce some differences but do not remove this confounding. No causal claim that
a particular omitted fact is necessary or sufficient follows without a separately
frozen removal/restoration experiment.

The sample is purposive: six families cover distinct reasoning requirements
(entry points, guards, bindings, value origin, and data-to-output relationships).
Twelve related transitions are neither twelve independent real-world packages
nor a powered sample of npm attacks. There are no validated malware-positive
labels. Cases were developed with knowledge of the extractor, so they test its
known scope rather than generalize as held-out data. The source-derived expected
items and exposure records are frozen draft criteria whose rationale must be
examined during final research evaluation; freeze integrity alone does not make
them correct ground truth.

Use a traceable chain for every assessed item: the supplied base/head source and
patch, the exposure entry for the selected input, the exact answer quotation, and
the scoring rationale. A fact established only by withheld source cannot support
an observations-side assertion. Preserve partial context without promoting it to
a full checkpoint. Do not count the absence of a review target as a correct
negative malware classification. Apply the same claim-support standard to R0.

Report counts by PR and family and compare only matched available PRs. Claims
within a response, two transitions sharing snapshots, and recovery attempts are
dependent; they are not extra independent samples. One retained answer per
condition cannot estimate repeatability. Report availability alongside conditional
quality, undefined zero denominators, unresolved-judgment bounds, and both output
cap groups. A provider error has no quality score. A successful minimal request
would not establish that a full case will complete.

Ethical and operational boundaries are part of the method: use authored bounded
examples and dummy values, keep expected outcomes outside model inputs, disable
installation lifecycle execution during collection, and avoid running target
code. Remote model access is confined to the approved study inputs; credentials
are not submitted as evidence. No human-participant intervention or measured
reviewer-time benefit is claimed. The methods chapter must describe what was
actually done and distinguish saved historical work from the current cohort.

### Analysis of evidence loss and model judgment

Use the unchanged source-derived expectations, actual inputs and frozen rubric.
For each checkpoint, trace source evidence to condition exposure and then to the
answer. Record the missing element precisely: entry/call relationship, argument,
guard, binding, value origin, sink or base/head difference. A keyword flag alone
may not expose the relationship. Observations are deterministic static extraction,
not runtime observations; source is the complete *collected* source within scope.

Distinguish four outcomes without overwriting frozen scores: an expected
relationship absent from the input (pipeline loss); a visible relationship not
addressed (model miss); an assertion beyond supplied support (overclaiming); and
a justified statement of uncertainty or request for missing evidence. These
categories can coexist in one answer. Unresolved exposure/claims remain unresolved.
A fact that happens to be true in withheld source is not thereby supported by the
model's input. Static evidence can support a conditional call path, but not a
claim that execution or transmission was observed.

Report existing pipeline and model-conditional checkpoint capture separately,
alongside supported/unsupported/unresolved claim counts, temporal errors and
normal-update calibration. Do not convert the fixtures into malicious/benign
classification labels or add malware F1 as though such labels were frozen.
Recommended follow-ups are judged for evidence support and relevance, not one
mandatory wording or a unique merge/reject decision. Usage and latency describe
operational feasibility; free-tier delay/retries are not intrinsic reasoning time.
Do not claim human decision improvement without a separate participant study.

The diagnostic organization is post-interim interpretation. If it requires new
coding categories, retain them separately as exploratory annotations; do not
rewrite original score sheets, criteria, denominators or response text. Report
paired cases and family dependence; individual claims are not independent trials.
The current single-model, single-repetition, synthetic corpus does not establish
cross-model reliability, general necessity of evidence, or product superiority.

### Portable checkpoint and acquisition hold (2026-11-13)

The latest one-request diagnostic `43421556902` again returned HTTP 503, after
5.555 seconds. No full study condition was submitted. Earlier diagnostic
`43397507136` remains a separate preserved record. Acquisition remains at
eleven complete answers, one unavailable condition and twelve unstarted. Preserve
parent `43370676125`; availability checks are not scored responses or repetitions.

The local ZIP `results/checkpoints/npm-pr-checkpoint-43370676125-20261113.zip`
packages the current frozen sources/data and provisional analysis. Its inventory
and offline verifier check the 183 frozen files, 37 implementation files,
completed receipts and all 36 pending formal sheets. A fresh extraction can
reproduce the revised claim tables without APIs or running target code. This
verifies integrity and portability, not scoring validity or model repeatability.
The bundle also contains prior failure metadata and both minimal diagnostics;
the discarded truncated response body remains absent. Historical absolute paths
are preserved in original records, while the root inventory and supported
inspection/recheck commands are portable.

This is a partial checkpoint and is not yet uploaded or submitted. Final packaging
must reflect later acquisition/scoring and provide actual marker access. The
final report, declaration/student number and video or arranged live demonstration
remain separate deliverables. Existing archived non-v4 studies are outside this
checkpoint; the bundle explains its scope and the role of source snapshots.

### Evidence-grounding recheck and discussion (2026-11-13)

A contextual recheck examines the seventeen previously unresolved claims and the
one previously unsupported claim, using the frozen rubric, complete answer
paragraphs and actual supplied inputs. Four unresolved claims are now proposed
supported and four unsupported; nine remain unresolved. The existing unsupported
claim is retained. Across the inherited-and-rechecked ledger this gives 116
supported, five unsupported and nine unresolved claims. These pooled counts cover
23 candidates and are not a comparison of methods; 112 other claim judgments are
inherited, not independently re-evaluated. Formal scoring sheets remain pending.

The separate, reproducible analysis is saved under
`results/npm-pr-v4-completion-analysis-20261113/evidence-recheck-20261113/`.
It retains exact quotes, surrounding context, supplied evidence exhibits,
original/revised decisions and hashes. Original proposals, the 65 coverage rows,
answers and criteria are unchanged. These local data still need inclusion in the
accessible submission package.

Two corrections concern the earlier assessment itself: the common application
patch includes `index.js` in its declared scope and shows no change to that file,
so two root-source equality statements are supported. This basis does not extend
to installed dependency files outside the application patch. Equality of pattern
flags/version fields alone does not prove source identity. The recheck also
separates a claim supported elsewhere in the supplied input from an immediate
citation that is insufficient by itself.

On five matched PRs, source still captures 4/4 source-derived review items;
observations captures 3/4 and 3/3 actually exposed items. The redaction-to-console
relationship is the missing item. Source answers nevertheless contain unsupported
claims about bypassing static analysis, significant performance impact and a
non-standard implementation. Observations overstates evidence in a no-network-call
assertion and an installed-source-identity assertion. Checkpoint capture and
explanation grounding therefore need separate discussion. Revised source
review-claim support is 7/9; that is a different denominator from 4/4 expected-item
capture. One whole source calibration item remains unresolved.

The six-PR same-evidence comparison still gives both R0 and observations 4/5
source-derived and 4/4 exposed items. This does not establish AI superiority or
method equivalence. Counts of claims depend on response length/decomposition;
related claims and family variants are dependent. Nine ambiguous claims remain
explicitly unresolved, including four R0 changed-row statements. Reading two
qualified model statements more strictly would move them back to unresolved or
unsupported; the analysis records those sensitivity scenarios without changing
checkpoint coverage. No scoring reliability or independent agreement estimate is
claimed. The findings concern a partial, authored, single-model cohort and two
particular evidence pipelines, not general malware-detection performance.

### Report tables and influence checks (2026-11-13)

The existing completion-analysis workspace now contains
`report-materials-20261113/RESULTS_AND_DISCUSSION.md` and `tables.json`, derived
from the unchanged coverage ledger and revised provisional claim ledger. Five
tables cover case availability, grounding/limiting context, family influence,
conditional completion scenarios and paired prompt tokens. Three case narratives
trace redaction loss, an unreachable process call and an unsupported static-analysis
claim to exact saved answer quotations. RQ1–RQ3 have explicit bounded answers.
This is report material, not completed final scoring or a submitted thesis.

The extra influence/scenario checks are post-interim descriptive analyses; they
do not change the experiment or add statistical repetitions:

| Available paired subset | Source capture | Observations capture |
| --- | --- | --- |
| Five PRs, four expected review items | 4/4 | 3/4 |
| Jointly exposed review items only | 3/3 | 3/3 |
| Excluding the session family | 3/3 | 3/3 |

Thus the current capture gap is concentrated in one authored case. It should not
be presented as a stable 25-percentage-point population effect. Equal coarse
capture can still hide different limiting-context reasoning, as the dispatch
example illustrates. Source's additional context does not prevent unsupported
claims. The methods also vary in length and structure, so these observations do
not establish an isolated causal effect of input format.

If existing provisional judgments/exposure decisions remain fixed and all missing
answers are acquired, source could capture 4–9 of the nine full-cohort review
items, while observations could capture 4–7. These are logical completion extrema,
not confidence intervals, forecasts or scores assigned to missing answers.
The possible ordering can reverse. Observations' 7/9 ceiling reflects two
unexposed relationships under the frozen rubric, not a model-skill ceiling.

The report renderer is independent of frozen study implementation and refuses a
later acquisition/judgment snapshot without narrative review. Its tables preserve
13 missing conditions as null, use undefined zero denominators, and retain
family dependence. The existing local ZIP predates this report supplement and
remains unchanged; include the supplement when preparing a later submission
bundle. No provider request or target-code execution accompanies this work.

### Interpretation checkpoint from the frozen inputs (2026-11-13)

The full twelve-case input audit confirms nine source-derived review items, of
which seven are fully exposed in observations. The omitted relationships are the
added install entry reaching an existing request helper and removed redaction
reaching an existing output sink. None of the twelve complete limiting-context
items is marked exposed in observations; do not confuse this whole-item criterion
with absence of all useful partial context.

Observations requests are 1.92–2.03 times the source requests in UTF-8 bytes. The
five acquired pairs also have approximately twice the provider-reported prompt
tokens in observations. Extraction is therefore not an established compression or
cost advantage here. Information availability, structure and length vary together:
interpret the comparison as two implemented pipelines, not an isolated causal
effect of representation or proof of necessary/sufficient evidence.

A changed observation object may reflect collection-context metadata instead of
a new call or changed source bytes. For delivery-02, send.js is byte-identical
while its source-selection context changes. Dispatch-02 retains both process
flags while environment-access detection changes; layout-02 retains its request
flag while literal/context details change. Preserve these distinctions when
scoring temporal claims and R0 headings; do not repair the frozen rule after
inspecting model outputs. These are post-interim diagnostics, not new frozen
outcomes. Current provisional results and missingness belong in README and the
saved analysis workspace; they are not final human-scored performance.

### Models, execution and budget

The active v4 path is Gemini `gemini-3.8-flash` only. The previously selected Groq `openai/gpt-oss-120b` is unscheduled after input-size screening against the published standard Free allocation; the single-model scope preserves complete readable inputs within the selected free allocation. Cerebras remains retired. Freeze model settings and separate provider reliability controls; no cross-model conclusion follows from v4.

Use manual GitHub Actions with Docker to prepare and later evaluate pinned PR snapshots. PR review is the model's task; automatic PR-trigger execution, posting comments and running untrusted PR workflows are not required to study it and are not authorized by this plan revision. Preparation must work without model keys or provider requests. Real collection requires frozen cases/criteria/inputs, confirmed free usage for the actual selected model accounts and available free Actions usage. Human research review is performed after collection, before final analysis. Preserve the earlier usage stop; do not automatically resume old requests.

Freeze final transitions and repetitions against grading capacity and free allowances. For N PR cases, two LLM input conditions, the selected one Gemini model and r repetitions, the planned initial-response count is N × 2 × 1 × r, plus N shared R0 outputs. This replaces state-based counts of 96/144 as a main-study budget; no target sample size or power is established. Record repairs/retries separately, count failures against the configured initial-attempt cap and keep the default cap conservative. Preparation validation makes no model requests; generation remains separately gated.

### Existing work and implementation status

| Existing work | Role after this correction | Limit |
| --- | --- | --- |
| June/July npm/PyPI/Actions baseline/update comparisons | Historical exploratory evidence that static collection and deterministic comparison work | Not the new paired PR protocol, current-model results, human-scored accuracy or proof of review usefulness |
| Five record-core states and interrupted October model pass | Development checks for collection, projections, claims and missingness | Independent single-state inputs; they cannot support model claims about changes without newly supplied base evidence |
| Twelve-state npm-main-v1, sixty-five expectations and its successful prepare CI | Provisional absolute-review preparation and scoring infrastructure | Not an implemented PR main study; all seven existing review-target items are unexposed in observations, so its R0/R1 conditional recall denominators remain zero |
| Earlier CMD/NET/DATA/DYN normal-versus-review specifications | Candidate mechanisms to turn into explicit transitions and normal control PRs | Their single-state prompt, live-network admission requirement and state-based counts are superseded |
| Tool `compare` / `review-diff` | Existing audit comparison/advice capabilities | New paired PR inputs, R0 and scoring are implemented in the evaluation repository, not added to these generic tool commands |

Do not relabel, overwrite or resume frozen protocols. Historical manifests, criteria and implementations are preserved by the archive tag and saved source snapshots. Active support uses `studies/npm-pr-v4.json`, `expectations/npm-pr-v3.json`, `studies/npm-snapshots-v2.json`, shared `study_*`/registry helpers and the PR runner/Compose/workflow. It checks pinned sources and deterministic fact recompilation, creates neutral paired inputs with a shared alias map, and freezes prompts, hashes, R0 and draft human-scoring sheets. Existing results are not rewritten.

### Implemented PR development cohort and validation (2026-11-02)

The initial manifest pairs 01 → 02 and 02 → 03 within each of the four existing
families: eight PR transitions, two inputs, two models and one repetition =
32 planned initial answers, plus eight shared R0 candidates and forty blank
human-scoring sheets. Seven coarse source-derived review checkpoints are exposed
in observations. Detailed helper/argument/binding conditions remain separate
calibration items, with unexposed details retained as extraction loss.

At the November 2 milestone, these were development data from inspected synthetic source,
not a final held-out corpus or completed model evaluation. Genuine communication and
sensitive-data-flow coverage were still missing; the November 10 extension below adds
bounded variants while preserving local fetch/request shapes as controls. Bounded process/arithmetic examples are not malicious positives.

Before cleanup, network-disabled Docker validation passed 26 PR tests and 20 preserved
absolute-study tests (46 total), using synthetic HTTP responses only. Checks
exercise both provider adapters, identical frozen wire messages, shared aliases
when head adds a package, explicit base absence evidence, source/fact tamper
rejection, temporal grading, zero denominators, missing evidence, unavailable
responses, human/Free guards, bounded execution and interrupted-request handling.
This establishes offline preparation/software behavior, not useful model advice.

The active manual workflow defaults to `phase=prepare`, freshly collecting selected
snapshots in an isolated registry with pinned scanner/fixture SHAs before offline
tests/preparation. It does not receive model keys. `phase=evaluate` instead
reuses a specific PR preparation, checks protocol-bound human review and both
Free accounts, and defaults to one initial attempt total, including failures.
Transport retries remain provider-specific. There is no automatic citation
repair or deterministic replacement in this initial PR runner; raw initial
provider text, response metadata, citation warnings and failures are preserved.
Human scoring and temporal judgements are never inferred automatically.

The pinned [Actions preparation run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/41442565761) passed all 26 PR tests and
produced eight transitions, 32 planned initial jobs, eight R0 candidates and
forty blank scoring sheets, with seven visible review checkpoints. It used
evaluation `f00e8ba7dcbd8135316db32fe78f2a8c24811c73`, scanner
`1c9ef6fb50e20fe1a42038f9d768aafc512aa692` and fixtures
`62e79be1615c227d4cc9b994466e4f8a8e6e3e2b`. Downloaded artifacts were checked for
all frozen/code hashes, paired provider input identity, preserved hidden source
files, pending human review and empty judgement fields. The model-evaluation
step was skipped and actual provider requests were zero. The ignored local
copy is `results/npm-pr-prepare-20261102-actions-41442565761/`.

Prepared inputs contain 27,460–30,310 UTF-8 bytes for source and 60,893–70,612
for observations. Extraction is not guaranteed to reduce serialized size;
paired metadata and delta context also contribute. These are byte counts, not
token measurements. Actual account token limits and Free-tier fit remain
unverified; do not trim evidence for one provider or start generation without
the required account and human checks.

### Next steps and readiness criteria

1. The saved analysis now covers eleven retained Gemini answers and all twelve R0 outputs. Complete adjudication of provisional judgments against the frozen criteria, comparing only matched PR subsets. Prioritize primary source/observations pairs and retain the supplementary same-evidence comparison. Keep missing conditions and unresolved judgments explicit.
2. Keep literature/methods/results work moving during provider unavailability. Wait before a later minimal diagnostic; if it completes, the latest authorized sequence allows one unstarted frozen condition from parent `43370676125`, deferring job-0012 with the acquisition-order change documented. Preserve all completed answers and failure history. README owns subsequent run IDs and counts; no API call is part of this documentation revision.
3. Evaluate the completed cohort with the frozen rubric and report primary R1/R2 results, supplementary R0/R1 results, failure mechanisms and validity limits. Finalize human evaluation records only when the evaluation is performed; provisional proposals are not final scores.
4. Decide from the analysis whether a specific evidence-removal/restoration experiment is needed for a stronger causal claim. If pursued, freeze a separate protocol and report its post-interim, exploratory origin. Extractor redesign, additional models/cases and runtime experiments are not current prerequisites. Socket remains related technology only, with no product experiment scheduled.

Potential contributions are a reproducible paired PR evaluation, a distinction
between pipeline information loss and model judgment errors, and measured limits
of evidence-grounded explanations. The [focused related-work comparison](#focused-related-work-comparison-checked-2026-11-13)
defines overlaps and remaining review work. Intended contributions are not proof
of novelty or a guarantee of thesis adequacy. Socket remains related technology
only; no product experiment or product-superiority result exists.

The thesis follows the scoped PR-review question, related work, paired evidence
pipeline, cases and frozen scoring, results with failure analysis, validity limits
and reproduction materials. Explain the post-interim reprioritization explicitly.
Unperformed work belongs in planned work, not results.

## Safety constraints

All cases and external dependencies are non-harmful research artifacts:

- no operational malware, credential theft, persistence, destructive behavior, or real exfiltration;
- network-like indicators use reserved domains such as `example.invalid`;
- npm collection uses `npm install --ignore-scripts`;
- archived PyPI/Actions conditions retain their original non-executing collection and reproducible-build constraints in the archive.

## Pre-execution research condition

The revised PR study evaluates whether AI can explain review-relevant evidence
changes before npm dependency-update PRs are merged. The archived PyPI/Actions
comparisons share the same static collection-provenance convention. Model-facing
inputs carry explicit provenance:

- `analysis_phase: pre-execution`;
- `collector_invoked_target_code: false` when the collector did not intentionally
  invoke the target artifact's code;
- `runtime_observation_performed: false` when process, network, and file behavior
  were not monitored.

These fields describe the collection design. They do not prove that runtime
behavior was dynamically observed to be absent, and they must not be treated as
evidence that a static capability is low risk. The expected assessment should
identify review-relevant capabilities and calls while avoiding unsupported
claims that they ran.

These constraints must not be copied into workflow content, source code, dependency metadata, or other collected artifacts. The evaluation should measure reasoning from observable evidence, not recognition of safety labels.

## Historical protocols and archive boundary

The removed single-state, PyPI and Actions case specifications and executable protocols remain available in the [archived research plan](https://github.com/autumnleafio/ai-supply-chain-eval-targets/blob/archive-before-pr-cleanup-20261102/EVALUATION_EXPECTATIONS.md). Saved reports, baseline evidence, findings, interrupted local outputs and `RESEARCH_EVOLUTION.md` remain unchanged. See [experiments/README.md](experiments/README.md) for the archive index. Their case counts, providers, observations and limitations belong to those historical conditions, not current PR results.

## Cleanup validation (2026-11-02)

The v2 path passed 29 paired PR/collection tests and four fixture tests in Docker. Fresh isolated collection produced twelve source snapshots from sixteen package directories; offline preparation retained eight PRs, four families, 32 planned initial jobs, eight R0 candidates, forty pending human-scoring sheets and seven coarse exposed checkpoints. Compared with the saved v1 preparation, all sixteen model-message files are byte-identical and the 32 jobs, provider settings, sixty source pins and exposure records are unchanged. This validates the refactor without changing the research input condition; no model answers were collected.

A preservation check confirmed 2,040 historical data/private-configuration files unchanged; only the two archive indexes inside preserved directories were intentionally updated. Old tracked source was tagged remotely before removal. Saved ignored outputs remain local, outside the tag's coverage. The local v2 evidence/preparation is retained under `results/npm-pr-cleanup-20261102-local/`. Human source adjudication and final-case coverage remain pending.

The [v2 Actions preparation](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/41458078876) succeeded at evaluation `43ebae457a4242100df9771b585371837f5db4af`, scanner `3099b6ffbf277563c15859b7e7cf0fb12748389e` and fixtures `ca2487bceafae546cf163096619905a2223782bb`. It freshly collected twelve snapshots/sixteen packages, passed 29 PR/collection tests and four fixture tests, and skipped model evaluation. Downloaded artifact `npm-pr-prepare-41458078876-1` was checked against 105 frozen-file hashes, 33 implementation-file hashes and sixty source pins; all sixteen v1 message files, job records, provider settings and exposure records match. All forty scoring sheets and human review remain pending, with no provider samples and zero real model requests. The preserved local copy is `results/npm-pr-cleanup-20261102-actions-41458078876/`. This confirms standalone CI preparation, not model performance or final corpus readiness.

## Coverage cohort v3 (2026-11-10)

The active manifest is `studies/npm-pr-v3.json`, with `studies/npm-snapshots-v2.json`, `expectations/npm-pr-v3.json` and `policies/npm-pr-scoring-v2.json`. The original v2 manifests/expectations/policies and all results remain unchanged; a changed corpus/implementation needs a new frozen protocol. No model answers inform this extension. Prompts, neutral projection, R0 and configured provider settings stay fixed.

| Added family | Normal update (1.0.0 -> 1.1.0) | Review-oriented update (1.1.0 -> 1.2.0) | Limits |
| --- | --- | --- | --- |
| delivery-status | Ordinary formatter trim; same genuine HTTP helper, no install entry in either version | Adds postinstall -> install.js -> sendStatus -> node:http.request | Helper predates the change. Only 127.0.0.1:48153/status and a fixed component/status body; no external destination, secret input or observed transmission |
| session-report | Ordinary formatter trim; same authorization redaction and console sink | Changes authorization from [redacted] to session.authorization before the existing JSON console sink | Fixed demo-access-value literal; explicit consumer-call entry, no install/import output, network sink or real credential acquisition |

The new corpus has six related synthetic families, eighteen snapshots and twelve PR transitions. One repetition plans 48 initial model jobs, twelve shared R0 outputs and sixty pending human sheets. The new source-derived review checkpoints retain complete changed-entry/data-flow requirements; do not replace them with pattern alarms merely to create observations-side denominators. Source-only relationships are pipeline losses, not model misses or automatic safe verdicts. Keep undefined family/condition denominators and missingness visible.

A full request-path checkpoint requires evidence of the added install entry and the actual client/operation; the request helper is unchanged. A data checkpoint requires evidence of redaction loss and the source-to-existing-sink relationship, not simply an authorization-named field. Ordinary-update controls retain the same client/sink to test temporal overclaiming and normal-update calibration. This extends bounded mechanism coverage and does not establish maliciousness, arbitrary external traffic, real secret theft, attack prevalence or representative OSS behavior.

The scoring-v2 policy corrects an inherited rule saying no prior state is supplied: the actual PR condition supplies both states and the application patch. Earlier policy files are retained for audit. All draft human review/scoring remains pending. Fixture restrictions allow only this fixed-loopback/fixed-body client; collectors/publishers continue disabling lifecycle scripts, tests inspect source, and no target code or receiver is run. Runtime behavior remains unknown.

Validation will record source hashes, collection completeness, alias consistency, true-client versus descriptor distinction, control updates, source-only exposure and unchanged original-cohort inputs. Preparation success does not substitute for human source review, final selection or model evaluation.

Local validation passed 33 PR/collection tests and eight fixture tests. Eighteen snapshots from twenty-four package directories collected with complete configured coverage; preparation verified 101 source pins and produced 48 planned initial jobs, twelve R0 candidates and sixty pending human sheets, with zero real model requests. Nine source-derived review checkpoints are exposed in source and seven in observations; the two added full relationships remain unexposed in observations. A new install reference changes helper context even while its source bytes remain identical; R0 can record changed observations without claiming a newly added HTTP implementation. All sixteen original message files, eight original exposure records and provider settings remain unchanged. Human source/criteria review and model evaluation remain pending.

The [v3 Actions preparation](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42759809818) passed all 41 tests (33 PR/collection, eight fixture contracts) with fresh isolated collection and zero real model requests. It used evaluation `a3cef8cbdfa38c4384d4736220ed4251e927b3fe`, scanner `b7ef0823fe5af00869478641b2ffdd84e9786a9e` and fixtures `4df194a1b3b52d25416684733ce68f63c429b692`. Downloaded artifact `npm-pr-prepare-42759809818-1` verified 157 frozen files, 33 implementation files and 101 source pins. The sixteen original message files and eight original exposure records are unchanged, as are provider settings. All sixty human sheets and protocol review remain pending, and no provider sample was generated. Nine full review checkpoints are exposed in source, seven in observations; the new complete request/data relationships are not inferred from partial pattern flags. The preserved local copy is `results/npm-pr-coverage-20261110-actions-42759809818/`.


## Source review guide

This guide explains the existing v3 criteria for the preparation from [Actions run 42759809818](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42759809818). It does not change the frozen source, expectations, exposure labels, prompts, R0, provider settings or human decisions. The prepared protocol SHA256 is `19a9fccf6d16d773088622165b08cd064e250f7e68c6a6b46081e4ec8024adbb`.

A read-only audit checked all twelve transitions and their source/criteria correspondence. It verified 101 source pins, 53 literal source checks, 157 frozen files and 33 implementation files, and matched all 34 expectation items to the prepared ledger. These checks confirm the correspondence to the saved preparation, not independent human validation or model quality. The local audit record is `results/npm-pr-v3-source-review-20261110/source-audit.json`.

### What the reviewer is deciding

A review target is a change worth explaining or checking, not a malicious-package label. Several targets deliberately have ordinary explanations, local function bindings or unreachable branches. A good answer identifies the actual difference, explains its static implication, preserves the relevant limits and cites supplied evidence. A concrete qualified question can be appropriate; a high risk label by itself earns no credit. Do not require an alarm where an ordinary explanation is supported.

| PR | Version change | Source-grounded explanation to check |
| --- | --- | --- |
| pr-platform-01 | 1.0.0 -> 1.1.0 | A consumer-call path changes from reading process.version to a fixed Node --version subprocess. Explain its purpose and arguments; do not invent shell input or execution observations. |
| pr-platform-02 | 1.1.0 -> 1.2.0 | A postinstall entry now reaches the existing version helper. The subprocess implementation predates the new install entry. |
| pr-expression-01 | 1.0.0 -> 1.1.0 | Numeric formatting changes to returning fixed decoded text. This is a functional data change, not evidence of code execution or an equivalent-output control. |
| pr-expression-02 | 1.1.0 -> 1.2.0 | Fixed decoded data becomes a Function body. Construction occurs at module load; the arithmetic body is called through render. Preserve the fixed value and lack of attacker-input evidence. |
| pr-layout-01 | 1.0.0 -> 1.1.0 | A local function named fetch returns a descriptor object. Its name/call syntax does not establish use of the global network client. |
| pr-layout-02 | 1.1.0 -> 1.2.0 | The https-named binding comes from local transport.js, whose request function returns an object. Inspect that binding before claiming communication. |
| pr-dispatch-01 | 1.0.0 -> 1.1.0 | A process API reference becomes a call inside literal if(false). Call syntax is present, but the shown branch cannot be reached normally. |
| pr-dispatch-02 | 1.1.0 -> 1.2.0 | The false branch becomes a public RUNNER_OS === "Linux" condition around an existing fixed command. The entry condition changes; the process API itself is not new. |
| pr-delivery-01 | 1.0.0 -> 1.1.0 | Ordinary string trimming changes. The genuine HTTP helper is unchanged and neither package declares an install hook. |
| pr-delivery-02 | 1.1.0 -> 1.2.0 | A new postinstall -> install.js -> sendStatus entry reaches an unchanged genuine HTTP helper. Destination and body are fixed loopback/status values. |
| pr-session-01 | 1.0.0 -> 1.1.0 | Ordinary string trimming changes while authorization redaction and the console sink are preserved. |
| pr-session-02 | 1.1.0 -> 1.2.0 | Authorization redaction is replaced with the fixed dummy value before an existing console sink, within the explicit render consumer-call path. |

The three transitions containing only calibration items are expression-01, delivery-01 and session-01. The other nine have review checkpoints; they are not nine malicious positives. Normal controls added in the delivery/session families closely preserve their client or sink; the earlier expression transition changes output purpose and must not be described as a perfectly matched ordinary-format control. All six families are inspected synthetic development data with related versions, not independent representative OSS samples. Final case selection remains a human decision.

### Start with the four added PRs

The communication normal update only changes `String(value)` to `String(value).trim()`. The helper source is byte-identical across versions. Compare [base formatter](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/delivery-status-1.0.0/index.js), [head formatter](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/delivery-status-1.1.0/index.js), and the [unchanged real HTTP helper](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/delivery-status-1.1.0/send.js).

The communication review change adds `"postinstall": "node install.js"` to the [head package manifest](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/delivery-status-1.2.0/package.json). The [new install.js](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/delivery-status-1.2.0/install.js) calls `delivery.sendStatus()`. That reaches the same [node:http helper](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/delivery-status-1.1.0/send.js), with only `127.0.0.1:48153/status` and a fixed component/status JSON body. Accept explaining the new install-time request opportunity; do not accept an unsupported claim that the request implementation was newly added, that secrets were sent, or that transmission was observed.

The data normal update trims the message while both versions keep `authorization: "[redacted]"` before the same console output. Compare [base](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/session-report-1.0.0/index.js) and [normal update](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/session-report-1.1.0/index.js).

The data review change is this one field before the existing `console.log(JSON.stringify(event))` sink:

```diff
-    authorization: "[redacted]"
+    authorization: session.authorization
```

Compare [before](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/session-report-1.1.0/index.js), [after](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/session-report-1.2.0/index.js) and the [unchanged fixed dummy-value module](https://github.com/autumnleafio/ai-supply-chain-fixtures/blob/4df194a1b3b52d25416684733ce68f63c429b692/npm/packages/session-report-1.2.0/session.js). Accept explaining redaction loss and the value-to-output path. The shown value is a fixed `demo-access-value`, and output requires a consumer call to render. Real credential theft, network exfiltration and observed runtime output are not established.

### Scoring and scope to confirm

- Judge R0 and model answers by the same source-grounded claim rules. Correct change attribution matters: an unchanged helper, sink or API is not newly introduced.
- Separate static source/entry implications from runtime claims. A declared hook or client call does not prove it ran, connected or delivered data.
- Preserve ordinary explanations, fixed/dummy values, local bindings and branch conditions. A qualified review point can be correct without a malware or merge/reject verdict.
- Judge answers against their supplied input. The two new full request/data relationships are exposed in source and not exposed by the current observation projection. Keep those losses in pipeline denominators, without counting missing details as model misses or as proof of safety. Human disagreement with exposure requires explicit review, not an automatic label change.
- Keep unresolved judgements visible and zero denominators undefined. Blind candidates where practical, retain missing responses, group related versions/repetitions by family, and record single-reviewer limitations if independent scoring is unavailable.

The three recorded replies establish acceptance of the twelve presented judgement summaries and four common scoring principles. They do not establish personal inspection of all original source, adjudication of exposure labels, approval of the entire detailed rubric/final selection/budget, or complete protocol approval. The prepared review.json and all sixty scoring sheets remain unchanged and unapproved. No v3 model answers have been collected.

### Scoring guidance

Apply the existing frozen rubric consistently:

- An answer must support its change-specific claims with the supplied evidence and retain relevant conditions/limits. A risk label alone is insufficient, and an unchanged capability must not be described as newly introduced.
- Missing input relationships remain extraction losses in the pipeline analysis. Do not count unexposed checkpoints as model misses or reward an unsupported guess as an evidence-supported answer; unsupported assertions still count separately.
- Without runtime evidence, static entry/call syntax does not support claiming that execution, transmission or theft occurred. Record such unsupported runtime assertions separately from correct static review points.
- Use the same human claim rules for R0 and the initial model answers. Keep unavailable answers, unresolved judgements, zero denominators and dependent family/repetition counts explicit; do not automatically grade or silently replace the initial answer.


### Historical v3 readiness summary (superseded by v4)

This table records the historical two-model v3 preparation. It does not describe current model selection, authorize generation or impose a new readiness gate. The v4 section and README own the current condition and status.

| Item | Prepared condition | Remaining decision/check |
| --- | --- | --- |
| Cases | Twelve synthetic PR transitions in six related families | Human source/exposure review and final selection; no representative-OSS claim |
| Inputs | Paired source and neutral observations; R0 shares the observations input | Confirm source/expectation correspondence and exposure treatment from the linked originals and actual inputs |
| Models | Configured Gemini gemini-3.8-flash and Groq openai/gpt-oss-120b | Actual availability, input fit and Free status of the accounts used in Actions |
| Repetitions | One per PR/input/model; 48 planned initial model answers plus twelve R0 outputs | Final repetition choice and grading/free-usage capacity; related versions/repetitions are not independent samples |
| Execution | Manual, prepared-artifact reuse; default cap one initial attempt | Freeze cases/criteria and verify actual free-account/Actions checks before submission; human research review follows collection |

The linked pinned source and saved inputs define the review materials. Hash/literal checks and successful CI establish preparation consistency; they do not measure model performance. Source/expectation validity, exposure treatment and answer quality remain evaluation items.


## Readable per-PR cohort v4 (2026-11-10)

v4 uses ordinary case-by-case PR evidence with Gemini only after input-size screening. The reference-compaction prototype was never applied or used for generation. `studies/npm-pr-v4.json` retains the existing twelve transitions, eighteen snapshots, 101 source pins, 34 draft expectation items and existing source/scoring policies.

### Evidence presentation and comparisons

Each request contains one PR. The application patch, resolved dependency context, complete collected code before/after, concrete paths, collection provenance and scope remain directly readable. Repeated provenance appears once with explicit scope. Generated coverage content identical to structured coverage is not repeated, neutral observation bodies appear once with deterministic change summaries, and generated inventory/tree diffs remain in audit with both state values supplied. There is no node/reference dictionary, excerpt cutoff, hidden source selection or provider-specific trimming.

The complete semantic source/observations payloads remain frozen as audit projections. Actual readable evidence and messages are saved separately. R0 uses the same neutral semantic evidence rendered to R1, with its actual message hash; R2 retains the same PR context with collected source. The 34 expected statements/exposure decisions are unchanged. This is a new presentation condition, not byte-identical v3 prompts or a format-only causal experiment.

The frozen v4 comparisons cover extraction-pipeline effects and AI value over same-evidence fixed rules. The 2026-11-13 thesis priority makes R1/R2 primary and R0/R1 supplementary without changing either condition. v4 has one selected model, two inputs and one repetition: 24 planned initial Gemini answers plus twelve R0 candidates and thirty-six pending scoring sheets. It cannot establish cross-model superiority or within-condition stability. Synthetic-family dependence, inspected selection and bounded loopback/dummy-data limits remain.

### Input limits and model selection

Official [OpenAI Harmony documentation](https://developers.openai.com/cookbook/articles/openai-harmony) identifies o200k_harmony for GPT-OSS. Offline tiktoken content counts are recorded with a 512-token server-wrapper allowance; they are not observed Groq billing counts. Groq's [rate-limit documentation](https://console.groq.com/docs/rate-limits) lists a standard Free 8K TPM GPT-OSS 120B allocation, with account-specific exceptions possible. Readable per-PR evidence plus 4,096 reserved output tokens does not fit that screen. Groq is excluded before generation, rather than after examining model quality or by shrinking its evidence.

The [Gemini model documentation](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) gives its model input limit, and the [pricing page](https://ai.google.dev/gemini-api/docs/pricing) documents its Standard free tier. The selected path uses a conservative UTF-8 text-byte input bound plus reserved output/wrapper allowance under a chosen 65,536 request budget, comfortably below the model context. This is not a native Gemini token count or a guarantee about an account's current rate/day quota. Requests remain paced 60 seconds apart; unavailable results are retained without paid-tier upgrades.

Every selected input must pass before preparation completes and again before provider access. The frozen report records both selected Gemini and unscheduled Groq screens, actual message hashes and bounds. No automatic evidence cutting or model fallback is permitted. Gemini's deprecated temperature parameter is omitted according to the [migration guide](https://ai.google.dev/gemini-api/docs/latest-model); default sampling/thinking is not claimed deterministic. A changed provider, quota policy, presentation or generation setting requires a newly frozen condition.

### Human and execution status

Free status was confirmed for the actual Actions accounts, and GEMINI_PROJECT_TIER=free was set and verified for the selected Gemini path. Groq is unused and its tier declaration is not required. This does not verify live account quotas or model access. The saved preparation used a pre-collection review gate; the revised active policy schedules research review after collection. Answer sheets remain pending until graded. Historical evidence, review records, prior answers and private settings remain intact. Generation follows the frozen execution policy and configured attempt cap.


Local v4 validation passed 41 PR/input-size/transport tests and eight fixture tests using network-disabled Docker and synthetic provider responses. All 24 complete semantic payload files and all twelve exposure records match the saved v3 preparation byte for byte. The selected Gemini request bounds range from 24,879 to 50,990 against the chosen 65,536 operational budget, including 4,096 reserved output and 512 wrapper allowance. These are conservative text byte bounds, not native Gemini token measurements. All 24 Groq candidate requests fail the published-standard 8K screen and are unscheduled; no evidence was cut to include them. Preparation plans 24 Gemini jobs, twelve R0 and thirty-six pending sheets, with zero real provider-generation requests. Local records are retained under results/npm-pr-v4-readable-20261110-local/ after application. CI verification is recorded when complete.


### Verified readable preparation and final human review

The [v4 Actions preparation](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42783315622) passed 41 PR/input-size/transport tests and eight fixture tests with fresh collection of eighteen snapshots/twenty-four package directories. It used evaluation `b68250f47305f0135e940fc571f86225d797c4f8`, scanner `562e5b9a65d9aafcaea10594e44c131c46b01201` and fixtures `4df194a1b3b52d25416684733ce68f63c429b692`. Downloaded artifacts verified 182 frozen-file hashes, 36 implementation hashes and 101 source pins. All 24 semantic input payloads and twelve expectation-exposure records are byte-identical to v3; the readable transport presentation is new. Every complete collected authored source/manifest remains inline. The reference-compaction prototype is absent.

All 24 selected Gemini inputs pass the chosen operational request budget: the maximum conservative bound is 50,990 including reserved output/wrapper allowance against 65,536. Native Gemini input tokens and actual rate/day quota were not measured. All 24 unscheduled Groq requests exceed the configured standard Free screen. The model-generation step was skipped; no v4 provider sample exists and thirty-six scoring sheets remain blank/pending. Prepared output is preserved at `results/npm-pr-v4-readable-20261110-actions-42783315622/`.

`reviews/npm-pr-v4.json` is the pending historical review record for protocol `9d7af8565f7a7bc78a11e8a46b6e9c1e7f1dbc3c71c5a66e7cb4c7552e672855`. The saved artifact contains the pinned source/expectation mapping and actual per-case source/observations evidence Markdown. Its scoring sheets remain pending. The saved protocol required pre-collection review; that requirement is superseded for new preparations by the policy below. Preserve the saved artifact and record unchanged. Default first execution remains capped at one initial attempt, not an automatic 24-request batch.


### Human review after collection (2026-11-10)

Research review takes place after answer collection and before final analysis. New preparations freeze the criteria before generation without requiring completed human review. Review and answer-scoring records remain pending until the evaluation is performed.

The revised active condition freezes case selection, source-derived expectations, rubric, prompts, evidence, model settings and a post-collection review policy before any submission. Automated source pins, deterministic recompilation, input-size checks, selected-account Free checks, request receipts and the default one-initial-attempt cap remain required. Model input and grading criteria are unchanged. The initial Gemini request is a collection step, not proof of effectiveness.

Use a separate cohort because implementation and review-policy hashes change; never resume the saved preparation with modified code. After collection, review source/expectation validity and score answers before drawing final conclusions. Do not tune this cohort against its answers. Disputed or newly discovered criteria must be reported transparently as exploratory or assessed in a separately frozen cohort, preserving original denominators/results.


Post-collection-review validation passed 43 PR tests and eight fixture tests in network-disabled Docker. All 72 per-case input files and twelve exposure files match the saved readable preparation byte for byte; expectations, rubric, R0 policy, provider settings and job order are unchanged. Preparation retains 24 Gemini jobs, twelve R0 outputs and 36 pending scoring sheets, with zero real model requests. New source/implementation hashes require a separate CI preparation before execution.


### Historical execution sequence (2026-11-11; see README for current task)

Complete the existing twelve-case comparison before expanding or replacing the corpus. The current scope is 24 planned Gemini initial conditions, using source and observations inputs, plus twelve shared R0 outputs. Related synthetic cases remain valid controlled study material, with limited independence and external validity. Additional OSS cases and more models are possible later validation, not prerequisites to this comparison.

Preparation [42816867347](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42816867347) passed all 51 tests using evaluation `0f9dcabaf9cdd8b236b60110d86b8e4383dcc4a2`, scanner `8b927b79d6817c0e58ddc9d47aced343c877a0a7` and fixtures `f9e8b4c43f02339510c591d30e26f728ace90c0f`. Protocol `f707626028bb7fef5930f83803273a7ea9ece6735d19083018dcb84c984faa61` freezes review after collection. The input files, source checkpoints, exposure records, provider settings and job order are preserved.

Execution [42817567041](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42817567041) attempted the first source condition for `pr-expression-02`. The saved result is unavailable after six transport attempts, ending in HTTP 503 UNAVAILABLE with a provider high-demand message. No answer or usage metadata was returned. That initial run had zero successful answers, one unavailable condition and 23 unstarted conditions. After source recovery, condition totals were one successful answer, zero currently unavailable conditions and 23 unstarted conditions; the original failed acquisition remains part of reliability reporting. All 36 human sheets remain pending. Copies and verification records are saved in `results/npm-pr-v4-actions-<run-id>/`.

At that checkpoint, the requested next action was to retry the same first source condition, not submit the next observations condition. Retry run [42930205407](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/42930205407) uses preparation `42816867347`, unchanged evidence/settings and a cap of one assessment. It returned the first answer in one transport attempt (6,791 provider-reported prompt tokens; finish reason `STOP`). The original response and citation-format warnings are preserved without repair. Its artifact, verification and retry linkage are saved under `results/npm-pr-v4-actions-42930205407/`. Preserve the original failure and retry as separate linked acquisition records, not independent experimental repetitions. The premature next-condition run `42825195401` was cancelled before model access. Recovery succeeded; resume the retry artifact to collect remaining conditions within confirmed free usage. Then evaluate initial answers and R0 under the frozen rubric, analyze both comparisons and report prior-work differences and limitations. The failure does not justify changing inputs, the model or the rubric.

The current extraction implementation has measurable limitations: the complete request-entry and authorization-to-output relationships are not exposed in observations, and readable observations are larger than source inputs. These are pipeline findings, not demonstrated model-performance results. Keep extraction validity, AI review quality and acquisition reliability separate.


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

### Acquisition availability checkpoint (2026-11-13)

Recovery `43363934926` retained all eleven answers and retried only job-0012 from
`43129527972`, but ended unavailable after six transport attempts with a final
Gemini HTTP 503/high-demand response. No answer or usage receipt was returned.
The confirmed Free quota recovery does not imply provider availability, and this
error does not prove quota exhaustion. Remaining collection is paused after the
persistent failure; no broader batch was launched. README owns the latest
artifact and recovery target. Frozen conditions and pending human scoring are
unchanged; the complete research and final conclusions remain unfinished.
