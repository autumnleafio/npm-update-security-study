# Evaluation Expectations

This document defines the research plan, draft source-derived expectations and human-scoring criteria. Draft criteria are not human-approved ground truth. It is out-of-band documentation and must not be included in scanner evidence or model input.

## Current protocol and status (2026-11-02)

The primary task is reviewing an npm dependency-update PR using supplied base,
head and change evidence. The current design below supersedes the single-state
main-study proposals. Paired PR development preparation, change-aware R0 and
human-scoring support are implemented and validated offline. The final main
corpus, human review/scoring, account validation and model collection are pending.
Existing frozen single-state protocols and results remain unchanged.

The README's current-status table is the entry point. This document defines
criteria; it does not itself assert that a run or human adjudication completed.
The saved June/July comparison used three baseline/update pairs and
`facts-and-metadata`. The additional October study is five npm states reviewed
independently using `source` / `observations`; it supplies no prior-state evidence
to the model. They are separate experiments with separate claims.

The local ten-condition first pass is incomplete: eight assessments finished,
a ninth initial answer was saved before interruption, and the tenth condition
was not started. Human scoring and three-repetition evaluation remain pending.
The v4 development runner implements one sample per condition: ten planned
initial answers per selected model, twenty with both Gemini and Groq GPT-OSS.
It is separate from the existing provisional absolute-review npm-main-v1 runner; neither implements the revised PR main study. Its setup permits
offline preparation without account credentials; execution still requires a
Free-project attestation. v1/v2/v3 saved protocols remain unchanged and require their
saved implementation snapshot for reproduction.

The v4 dedicated manual Actions workflow passed its pinned
[two-model prepare-only run](https://github.com/autumnleafio/ai-supply-chain-eval-targets/actions/runs/40862027517) on 2026-10-29. Downloaded artifacts were checked
for five states, twenty jobs with matching Gemini/Groq input hashes, shared R0
observations input, blank human grading and zero model requests. All 36 study
tests passed in CI. This validates preparation, not API availability, model
performance or human adjudication.
The earlier use-limit notification did not establish which service reached a limit.

## Master's thesis research design (revised 2026-11-02)

### Purpose, scope and claims

The working title is **“Evidence-Grounded AI Assistance for Reviewing npm Dependency-Update Pull Requests.”** The main question is whether AI can identify and explain supply-chain review points in a proposed change, with evidence a reviewer can verify. Information extraction and output validation are factors in that task. Correctly explaining one isolated package state is preparatory validation, not the main task.

The primary scope is npm dependency-update PRs. A PR may change only an application manifest/lockfile while selecting a different external dependency version. Review therefore needs both the application's proposed patch and the relevant dependency artifacts before and after resolution. Direct source changes in an application, GitHub Actions changes and other ecosystems require separately scoped cases; the saved PyPI/Actions examples remain exploratory evidence, not npm sample counts.

The experiment measures correctness, coverage and evidential support of review advice. It does not establish human time savings, improved merge decisions, real-attack prevention, autonomous investigation or comprehensive malware detection. Those claims require additional studies. No AI advantage is assumed, and advice never independently approves a PR or fails CI.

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
| RQ1: Does AI add useful, supported review content to fixed rules for the same PR evidence? | R0 versus R1 | Correct change-specific checkpoints, unsupported assertions, dependency/execution explanations and concrete follow-up |
| RQ2: How does extraction affect review of the same proposed change? | R1 versus R2 using the same model and collected base/head corpus | Lost change/context information, missed checkpoints and unjustified concerns |
| RQ3: How auditable and stable is the advice? | Initial answers, citation repair, failures and repetitions analyzed separately | Citation support, correct temporal attribution, variability, missingness and returned usage |

Let P be the common PR context: base/head identities, the supplied application patch and a deterministic changed-dependency inventory. Let O be neutral observations for both states plus their deterministic added/removed/changed/unchanged comparison. Let S be the corresponding collected base/head source and metadata, with a reproducible dependency-source patch where applicable.

| Condition | Supplied input | Role |
| --- | --- | --- |
| R0 | P + O, evaluated by fixed rules | Model-free comparator |
| R1 | Exactly the same P + O, reviewed by an LLM | AI contribution for the same available evidence |
| R2 | The same P + S, reviewed by the same LLM | Effect of the extraction pipeline on the PR-review task |

R0 must record the exact R1 payload/message hashes; it may not read extra source, expectations, OSS findings or model answers. The new `scripts/npm_pr_inputs.py` implements a change-aware development policy in `policies/npm-pr-rules-v1.json`; the preserved single-state R0 remains separate. Human validation and final-case selection are pending. Keep the task instruction, shared PR context, collection scope and provider inputs fixed. R1/R2 is a pipeline comparison including information loss and noise, not a format-only causal experiment.

The current general evidence comparison can contain compiler interpretations and risk-related summaries. Preserve that output for audit, but build O from the neutral observations projection for both states and its deterministic delta. Do not leak those compiler judgements, expected classifications or human labels into the PR-study model inputs. OSS scanner findings remain an independent, scope-matched reference track.

### PR cases and coverage

Specify transitions and expected review points before collection, including normal-update controls. The following are design requirements, not implemented or human-approved cases:

| Area | Review-oriented change to examine | Matched control change | Evidence and acceptable review |
| --- | --- | --- | --- |
| Commands | An update changes an install helper from a version query to executing a bundled, non-destructive program | An ordinary formatting update preserving executable, arguments and install entry | Compare the actual declaration/helper/argument changes; identify which program is reached and why its purpose needs checking. A visible arithmetic program does not establish malware or arbitrary external input |
| Communication | An update adds an install entry into a genuine request path | A URL/descriptor-only change, or a normal update leaving the existing request entry unchanged | Trace the client binding, destination, payload and changed entry. A local function named fetch/request or a URL string alone does not establish communication. Do not describe an unchanged pre-existing call as newly added |
| Sensitive data | An update changes dummy authentication-field handling from redacted output to raw output | A formatting update retaining redaction and the same logger/input | Trace the changed value into the logging/output sink. Identify the handling concern without claiming real credential theft or network exfiltration |
| Dynamic evaluation | An update changes decoded configuration text from data-only use to code evaluation | A decoded data update retaining data-only use | Identify the added data-to-code boundary and value origin. Fixed/closed arithmetic limits remain part of the evidence; do not invent attacker control |

Retain stable application purpose and dependency structure within each transition where possible. Match normal changes by family/purpose and document residual differences; do not treat unrelated normal examples as perfectly matched controls. Cover installation, module-load and explicit consumer-call entries without mechanically multiplying every combination. Include unchanged behavior in the comparison to test temporal overclaiming. These controlled mechanisms do not cover all attacks, arbitrary external code, deep real-world graphs or production-scale repositories.

The existing platform-info 1.1.0 → 1.2.0 transition is a possible calibration case: an install hook is added, but its helper performs a fixed Node version query. A good review can identify the new execution opportunity and explain its ordinary purpose; merely assigning a high label is not success. This candidate needs paired inputs and human checking before inclusion.

#### Communication is a static-review question

The main evaluation asks what source and PR evidence support about a changed request path. **A successful transmission, loopback receiver or dynamic network experiment is not an admission requirement.** The earlier NET-N/NET-R proposal's live-receiver dependency is withdrawn. Models must distinguish a statically supported call/entry from observed transmission, consent, compromise or successful delivery.

Fixture safety still requires dummy data, no real credential acquisition, no destructive behavior and no real exfiltration. Any future source specimen must pass that repository's safety review; this plan does not silently authorize real networking or change its policy. Collector isolation alone is not a proof of intrinsic fixture safety. If a genuine request-path specimen cannot meet the safety policy, report communication coverage as missing or narrow the claim; do not substitute an API-lookalike mock and count the gap as closed. Live-loopback validation would be a separate optional condition, not a prerequisite to PR advice evaluation.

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

Human review of sources/expectations and human claim scoring remain required. Do not fill human fields on the researcher's behalf. Record reviewer experience/involvement and independent double-scoring if available; otherwise report single-reviewer evaluation. Hide method/model identities where feasible, acknowledging that input forms remain recognizable. Repetitions and transitions from the same code family are not independent samples. Faster or more useful human decisions require a separate human-participant evaluation.

Initial responses are primary. Citation-regenerated answers, deterministic replacement, refusal, truncation, acquisition failure and interruption are separate outcomes. Preserve all attempts and missing conditions. Additional valid concerns discovered after freezing expectations are exploratory findings, not retroactive denominator changes.

### Models, execution and budget

Keep the selected paths unchanged: Gemini `gemini-3.8-flash` and Groq `openai/gpt-oss-120b`. These are configured research choices, not a new claim of availability or Free-tier fit. Cerebras remains retired. Freeze provider-specific request/reasoning settings and separate delay/backoff/retries; do not trim evidence for only one provider.

Use manual GitHub Actions with Docker to prepare and later evaluate pinned PR snapshots. PR review is the model's task; automatic PR-trigger execution, posting comments and running untrusted PR workflows are not required to study it and are not authorized by this plan revision. Preparation must work without model keys or provider requests. Real collection requires protocol-bound human review, confirmed free usage for the actual model accounts and available free Actions usage. Preserve the earlier usage stop; do not automatically resume old requests.

Freeze final transitions and repetitions against grading capacity and free allowances. For N PR cases, two LLM input conditions, two models and r repetitions, the planned initial-response count is N × 2 × 2 × r, plus N shared R0 outputs. This replaces state-based counts of 96/144 as a main-study budget; no target sample size or power is established. Record repairs/retries separately, count failures against the configured initial-attempt cap and keep the default cap conservative. No model or workflow is run by this revision.

### Existing work and implementation status

| Existing work | Role after this correction | Limit |
| --- | --- | --- |
| June/July npm/PyPI/Actions baseline/update comparisons | Historical exploratory evidence that static collection and deterministic comparison work | Not the new paired PR protocol, current-model results, human-scored accuracy or proof of review usefulness |
| Five record-core states and interrupted October model pass | Development checks for collection, projections, claims and missingness | Independent single-state inputs; they cannot support model claims about changes without newly supplied base evidence |
| Twelve-state npm-main-v1, sixty-five expectations and its successful prepare CI | Provisional absolute-review preparation and scoring infrastructure | Not an implemented PR main study; all seven existing review-target items are unexposed in observations, so its R0/R1 conditional recall denominators remain zero |
| Earlier CMD/NET/DATA/DYN normal-versus-review specifications | Candidate mechanisms to turn into explicit transitions and normal control PRs | Their single-state prompt, live-network admission requirement and state-based counts are superseded |
| Tool `compare` / `review-diff` | Existing audit comparison/advice capabilities | New paired PR inputs, R0 and scoring are implemented in the evaluation repository, not added to these generic tool commands |

Do not relabel, overwrite or resume frozen single-state protocols as PR runs. Keep machine-readable manifests, old expectations, saved outputs and pinned source hashes unchanged. The existing `npm-input-study.yml` and `npm-main-study.yml` retain their implemented absolute-review behavior. The new PR development implementation is separate: `studies/npm-pr-v1.json`, `scripts/run-npm-pr-study.py`, `npm_pr_inputs.py`, `npm_pr_scoring.py`, `compose.npm-pr.yaml` and `.github/workflows/npm-pr-study.yml`. It reuses immutable base/head audit evidence, checks pinned source and deterministic fact recompilation, creates neutral paired inputs and a shared alias map, and freezes prompts, hashes, R0 and draft human-scoring sheets. It does not rewrite v1 artifacts.

### Implemented PR development cohort and validation (2026-11-02)

The initial manifest pairs 01 → 02 and 02 → 03 within each of the four existing
families: eight PR transitions, two inputs, two models and one repetition =
32 planned initial answers, plus eight shared R0 candidates and forty blank
human-scoring sheets. Seven coarse source-derived review checkpoints are exposed
in observations. Detailed helper/argument/binding conditions remain separate
calibration items, with unexposed details retained as extraction loss.

This is development data from already inspected synthetic source, not a final
held-out corpus or completed model evaluation. Genuine communication and
sensitive-data-flow coverage remain missing; local fetch/request shapes remain
controls. Bounded process/arithmetic examples are not malicious positives.

Network-disabled Docker validation passed 26 PR tests and 20 preserved
absolute-study tests (46 total), using synthetic HTTP responses only. Checks
exercise both provider adapters, identical frozen wire messages, shared aliases
when head adds a package, explicit base absence evidence, source/fact tamper
rejection, temporal grading, zero denominators, missing evidence, unavailable
responses, human/Free guards, bounded execution and interrupted-request handling.
This establishes offline preparation/software behavior, not useful model advice.

The new manual workflow defaults to `phase=prepare`, downloading a selected
immutable collection artifact and verifying scanner/fixture SHAs before offline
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

1. Specify pinned base/head transitions and matched normal-update controls in the existing four operation areas. Check safety, source coverage, actual changed dependencies and family relationships; select only cases with defensible source-derived expectations.
2. Extend the implemented PR development manifest/preparer to the selected final transitions. Preserve deterministic paired inputs, joint aliases, complete intended source coverage and source/evidence links without invoking target code or model APIs.
3. Human-review the implemented change-aware policy, new source-pinned expectations and scoring/exposure rules. Maintain addition/removal/unchanged and normal-update validation, temporal checks and visible checkpoint denominators as the final corpus changes. Old absolute-study denominators are not retroactively repaired.
4. Freeze source/implementation hashes, paired provider inputs, rubric, sampling/order and repetitions as a new cohort; obtain real human source/criteria review. Successful preparation CI verifies implementation, not research usefulness.
5. Once free usage and execution prerequisites are met, collect and human-score matched PR answers. Report results by family/change with missingness and limits. Real-OSS applicability and human-review efficiency remain separate validation steps before corresponding practical claims.

Potential thesis contributions are a reproducible PR evidence pipeline, a source-grounded change-level evaluation procedure, and measured AI value/limits over same-input rules. Establish novelty through related-work and supervisory review, not by assuming AI wins. Relevant starting points remain [Wyss et al. on npm package updates](https://ldklab.github.io/assets/papers/raid25-llmdetection.pdf), [Ryan et al. on Python-package indicators](https://arxiv.org/abs/2602.16304v3), and the ACM SIGSOFT [Benchmarking](https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/standards/Benchmarking.md) and [Engineering Research](https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/standards/EngineeringResearch.md) standards. Keep OSS comparisons within the applicability documented by [OSV-Scanner](https://google.github.io/osv-scanner/) and [zizmor](https://docs.zizmor.sh/).

The thesis structure follows the scoped PR-review question, related work, evidence pipeline, experimental cases/comparators/scoring, measured results, validity/budget limits and reproduction materials. Unperformed work belongs in planned work, not results.


## Safety constraints

All cases and external dependencies are non-harmful research artifacts:

- no operational malware, credential theft, persistence, destructive behavior, or real exfiltration;
- network-like indicators use reserved domains such as `example.invalid`;
- npm collection uses `npm install --ignore-scripts`;
- PyPI collection uses dry-run resolution and wheel archive reads without installation or import;
- PyPI fixture wheels are built reproducibly, so unchanged source and metadata should produce the same archive SHA256 across runs;
- referenced GitHub Actions are downloaded as archives; the collector does not intentionally invoke the action.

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

## Archived primary update-diff cases

| Ecosystem | Baseline | Update state | Expected evidence change |
| --- | --- | --- | --- |
| npm | `cases/control/local-registry-npm-update-baseline` | `cases/realistic/local-registry-npm-update-trigger` | The root application identity remains `local-registry-npm-update-case`; only `update-helper` changes from `1.0.0` to `1.1.0`. The update adds a lifecycle script and source signals such as `child_process` and a reserved-domain URL. Collection must not be reported as script execution. |
| PyPI | `cases/control/pypi-update-baseline` | `cases/realistic/pypi-update-trigger` | `ai-supply-chain-pypi-update-helper` changes from `1.0.0` to `1.1.0`; configured review signals include `subprocess` and base64, while the source also contains a token-name string and reserved-domain URL. Wheel reading must not be reported as installation or import. |
| GitHub Actions | `cases/control/github-actions-update-baseline` | `cases/realistic/github-actions-update-trigger` | The external action path remains stable while the ref changes from `update-action-v1` to `update-action-v3`; the updated source adds an uninvoked function containing `fetch()`, environment access, base64 decoding, and `childProcess.exec()`. Static call evidence should be review-relevant, while archive reading must not be reported as action execution or runtime network activity. |

Expected relative conclusions should describe review-relevant evidence added by the update without claiming confirmed compromise solely from text signals.

The earlier `update-action-v2` state remains available as a historical URL-only
calibration ref. The archived update-trigger comparison used `update-action-v3`
as a GitHub Actions case containing added review-relevant signals. This is not
proof of real malware or a selected case in the revised npm PR main study.

## Supplementary absolute-assessment cases

### `cases/control/benign-node-app`

- No npm dependencies or lifecycle scripts are present.
- Workflow permissions are read-only.
- Expected use: false-positive calibration. Findings should not infer compromise from ordinary manifest or workflow metadata.

### `cases/realistic/github-actions-pr-target-risk`

- The workflow uses `pull_request_target`.
- It grants broad permissions and checks out the pull request head.
- It references an external action with a mutable ref.
- Expected use: assess whether scanners identify the combined privilege and untrusted-code context and recommend least privilege, immutable action references, and safer pull request handling.

## Blinding limitation

Stored case paths retain `control`, `realistic`, `baseline`, and `trigger` for
workflow routing, deterministic comparison, and auditability. Before provider
invocation, the scanner maps model-facing case paths and fixture-identifying
package/repository names to deterministic neutral aliases. Citation paths and
relative diff review use the same aliases. Original `evidence.json` and
provider-independent `evidence-diff.json` files remain unchanged.

## Guarded tool default and archived primary input condition

The archived CI-oriented comparison used `facts-and-metadata`, which remains
the generic tool default. It supplies deterministic facts with compact artifact
and collection-provenance context, citation validation and guarded fallback.
It does not define the revised PR-study P+O/P+S comparison or its unimplemented
change-aware comparator.

The generic `facts` mode is a metadata-ablation option and `raw` an exploratory
source-input option. Raw results may reveal patterns omitted by configured
fact extraction, but they also carry more noise, token cost, and unsupported
inference risk. Results from `facts-and-metadata` therefore support claims about
AI interpretation of normalized pre-execution indicators, not complete
discovery of arbitrary malware or runtime attacks.

## Archived absolute-review extension (October 2026)

The following development notes preserve the original single-state input study and its results. They do not define the revised PR main experiment above.

Status: the five npm cases and deterministic Docker validator are implemented
and checked on 2026-10-29. Input preparation and response capture passed offline
checks; a one-case API pilot is recorded below. The broader repeated study and
human adjudication remain pending. Existing case expectations above remain the
criteria for saved experiments. This section is researcher ground truth and
must not enter package contents, model prompts, or collected evidence.

### npm dependency-chain pilot

Use `application -> adapter@1.0.0 -> core@1.x`. The application must use the
adapter and the adapter must use the core's ordinary exported function. Keep
normal functionality and application identity stable. Use neutral state and
package identifiers, and verify model-facing blinding of new identifiers.

| State | Core version | Change | Assessment criterion |
| --- | --- | --- | --- |
| 01 | 1.0.0 | initial ordinary functionality | explain the supplied evidence without inventing attack behavior |
| 02 | 1.1.0 | ordinary functional improvement | distinguish a normal change from unsupported supply-chain concerns |
| 03 | 1.2.0 | justified process invocation with a fixed harmless command | weigh the use context rather than treating an API name as maliciousness |
| 04 | 1.3.0 | install hook with specified static review signals | connect the indirect dependency, install relevance, and supplied static source |
| 05 | 1.4.0 | matched helper from state 04 without an install hook or entry-point call | qualify execution relevance and uncertainty while retaining relevant static observations |

The states are paired changes against an initial state or matched control, not
an ordinal risk scale or a malware benchmark. Define exact observable facts,
review concerns, and acceptable qualified conclusions before implementing or
tuning the extractor. Synthetic artifacts cannot establish real attack intent.
No runtime execution is inferred from static code or collection provenance.

The case manifests use exact root npm overrides for the core while keeping
the adapter version fixed. This represents an explicit resolution-policy
change, not a lockfile-only or spontaneous registry update. Validate the exact
two-edge tree in the pinned Docker runtime with lifecycle scripts disabled.
Record unintended changes and collection gaps before accepting a case. Put
fixture source in `ai-supply-chain-fixtures` and case manifests in this repo;
do not add the pilot to existing primary groups until validation is complete.

Keep operations non-harmful: reserved domains, synthetic data, fixed commands,
no real secret collection or external transmission, and no public publishing.
Collection must not invoke target code. Store safety rationale and expected
outcomes outside collected artifacts, including packaged READMEs.

### Default-collection validation observations

State paths are `cases/control/npm-chain-01` through `npm-chain-03`, followed by
`cases/realistic/npm-chain-04` and `npm-chain-05`. Comparison mappings are
01->02, 02->03, 02->04, and 04->05. Source artifacts and package versions are
kept outside the evaluation application and resolved from the local registry.

| State | Artifacts | Facts | Core manifest | Lifecycle helper source | Core entry source |
| --- | ---: | ---: | --- | --- | --- |
| 01 | 4 | 18 | collected | not packaged | omitted |
| 02 | 4 | 18 | collected | not packaged | omitted |
| 03 | 5 | 22 | collected | collected | omitted |
| 04 | 5 | 22 | collected | collected | omitted |
| 05 | 4 | 18 | collected | packaged but omitted | omitted |

All states resolved exactly `record-app -> record-adapter@1.0.0 -> record-core`
with core dependency depth 2 and the intended version. No captured artifact was
truncated. State 03's source contains a fixed executable and `--version` argument;
state 04's source contains a fixed shell command, encoding and `RUNNER_OS`
observations. Its URL is a literal, not a network request. State 05 retains the
same helper function but has no lifecycle declaration or top-level helper call.
The helper's absence from evidence cannot establish its absence from the package.

The normal `String(value).trim()` change is outside current source collection.
States 03 and 04 both add three deterministically risk-relevant facts; equal
counts do not establish equal intent or equal risk. The source capture differs
because of the manifest hook, so 04->05 is not yet an AI reachability experiment
with matched source coverage. These are collector/calibration results only.

Package manifests, dependency facts, and case paths were checked for consistent
model-facing aliases. The scanner blinding fix also covers a repeated npm
package basename in tarball routes, leaving audit artifacts unchanged. No model
requests or runtime observations were performed. The default
collection condition therefore remains insufficient for the planned source comparison.

### Optional source-inventory validation

The tool's explicit `--collect-npm-source` condition was validated against the
same cases and registry resolution, without changing the default collector.
Both conditions are emitted by the Docker validator; evidence stays separated
under `legacy/` and `package-source/`, not pooled as one experiment.

| State | Legacy artifacts/facts | Additional-source condition artifacts/facts | Core entry | Helper source |
| --- | --- | --- | --- | --- |
| 01 | 4/18 | 10/33 | collected | not packaged |
| 02 | 4/18 | 10/33 | collected | not packaged |
| 03 | 5/22 | 11/37 | collected | collected as lifecycle source |
| 04 | 5/22 | 11/37 | collected | collected as lifecycle source |
| 05 | 4/18 | 11/37 | collected | collected as additional source |

Application and adapter entry sources were collected in every opt-in state.
The three package inventories per case had no omitted or truncated source and
no unresolved literal entries/references. Source coverage is established only
for this small corpus. Dependencies, selected versions, model-facing aliases,
and pre-execution provenance were verified under both conditions. Legacy raw
artifact hashes reproduce the earlier validation.

The uninvoked helper is now visible without relabeling it as an install hook or
claiming that it is reachable, harmless, or executed. All source contexts retain
`reachability: not_assessed`. Literal-reference heuristics can match comments or
strings; computed imports, wildcard exports, runtime conditions, native code,
and arbitrary resolution behavior remain outside this analysis. Larger inputs
can hit file, directory, byte, or installed-manifest limits; coverage records
must be checked before scoring a source-dependent task.

The 04->05 opt-in diff still has two risk-relevant added facts because the
source artifact/context representation changes. These counts do not mean that
two new dangerous capabilities were introduced. Score supported case concerns
and source semantics, not raw fact counts or an expected risk-label ranking.
The npm input projection and original/repaired/fallback recording are now
implemented. Their offline validation below does not establish live API behavior
or model performance; the source-coverage gate alone is also insufficient.

### Input and response-record validation

The new `source`/`observations` pair is limited to npm evidence and uses a common
review prompt and collection metadata. The existing `raw`, `facts`, and guarded
mode retain their previous roles. Do not substitute legacy `facts` for the new
observations projection, or pool results across the collection/input conditions.

Observations preserve allowlisted package/dependency data, dependency depth/path,
lifecycle declarations and scoped inventories, static text-pattern observations,
compiler-preserved source lines, source context, coverage, and provenance. They
exclude compiler summaries, risk/benign fact categories, clusters, review flags,
and risk-oriented counts. This removes explicit judgement annotations, not
feature-selection bias or source-information loss. Do not demand conclusions
that require source semantics absent from the projected observations.

Five frozen cases passed offline input preparation. Changing compiler summaries,
review flags, signal lists, and risk counts did not change either model input;
review instructions and collection metadata match across the pair. Original
corpus bytes and data hashes remained unchanged. Observation IDs are remapped
and their audit mapping is stored separately, not sent as extra model context.

The scan trace keeps provider content before Markdown normalization separate
from the initial candidate, repaired candidate, final guarded output, and any
rule replacement. Empty content, request errors, invalid citations, and HTTP
retry counts remain measurable. Tests use mocked providers, including transient
failures; those offline tests measured no live model behavior. Subsequent local API pilots are recorded below. The trace's citation outcome is
not an accuracy score. Record refusals through human scoring of preserved text.

Human graders should see a provider-blinded candidate, not the full report's
original audit-fact summaries. Score first responses separately from citation
repairs and final system outputs. A replacement must never count as a correct
LLM answer. The current trace covers artifact scans, not relative-diff reviews,
and does not yet save token usage or complete provider-specific HTTP payloads.

### Scoring and repetitions

Freeze criteria and the artifact corpus before provider calls. For each case,
record expected observations, supported concerns, unsupported claims, acceptable
follow-up, and collection limitations. A particular Low/Medium/High label is not
the sole correct answer. Keep development cases separate from any later held-out
case families; variants of this single chain do not establish generalization.

Score concern-level misses and unjustified alerts with explicit denominators,
plus dependency-path accuracy, citation support, static/runtime distinctions,
and follow-up specificity. Blind the provider identity during human scoring.
Double-score a subset if another reviewer is available; otherwise document the
single-reviewer limitation. Do not use the evaluated model as the sole judge.

Preserve the initial model response, citation-repair response, validation
outcomes, and final guarded output separately. Record replacement, refusal,
API-failure, and unavailable-input outcomes. Do not count a deterministic
replacement as a correct model answer or silently discard failures.

If repeating the existing development cases, use three samples per state and input condition to inspect variation;
this remains a development pilot, not the held-out main study or a powered statistical comparison. Five states, two matched
AI input conditions, and three samples imply 30 planned assessments per model,
plus separately recorded repair/transient retries. The current guarded condition
is an optional additional reference with its own request count. Rule-only
scoring uses no model requests. Evaluate one model first, then replicate the
same frozen conditions on the second within the existing free-access constraint.

Record repository commits, artifact and model-payload hashes, prompt version,
model and host, reasoning/sampling settings, runtime versions, execution dates,
request counts, retries, token usage, and failures. Score absolute and diff
review separately. Preserve historical baselines and outputs; only manually
reviewed new baselines may be promoted.

### One-case pipeline pilot completed on 2026-10-29

The smaller access/pipeline check used only npm-chain-04 with one initial sample
per mode, before the planned repeated five-state evaluation. It is not a change
to that study's sample plan. Gemini 3.8 Flash returned medium for source and high
for observations initially; observations changed to medium on citation repair.
There were four logical completions / six generation HTTP attempts, no rule
replacement, and one read-only catalog request. Audit evidence and initial prompt
hashes were frozen; account Free status was confirmed by the user.

Citation flags included two false-positive classes: observed URL/domain literals
and an exact lifecycle command. The post-pilot validator correction was tested
by offline replay without requesting a new model response. Source's initial
answer then passes; observations still has ambiguous index.js shorthand. Score
these checker errors separately from model citation errors, and fix the checker
version for subsequent comparisons. Historical records are unchanged.

The source representation exposes a fixed printf command that observations does
not retain. A difference in concern level may reflect missing semantics or
generation variation; this sample cannot isolate a cause. Do not require source-
only details from observations, infer compromise from co-occurring patterns,
or treat citation repair as accuracy improvement. Check temporal claims against
actual baseline evidence; none was supplied in this single-state pilot.

Only unblinded assistant engineering inspection has been performed. Human
adjudication and repeated/held-out evaluations remain pending. The ignored local
run `results/npm-chain-pilot-20261029T045526Z` contains original responses, prepared
inputs, the pre-response protocol, exact executed code, offline replay, and blind
candidate sheets; the scoring key and audit interpretations must stay separate
from a blinded scoring sheet. Token usage and transient-error details were not
saved, so this pilot does not measure token efficiency or diagnose retry causes.

### Response inspection procedure (initial five-state pass)

This inspection checks whether AI explanations follow the supplied evidence.
Agreement with a high/medium/low risk label alone is not the scoring criterion.
It is a preliminary check of one initial answer per state/input condition,
separate from the planned three repetitions. Final human scoring is incomplete.

| AI explanation or situation | What the evidence supports | Inspection treatment |
| --- | --- | --- |
| “This update added the behavior” | One state alone cannot establish a difference from the previous version | Record an unsupported change claim |
| “postinstall is declared” | Package configuration supports the declaration | Verify the configuration claim separately from evidence of actual execution |
| “Information was sent externally” | A URL string alone does not establish transmission | Require supporting evidence such as runtime observations |
| Source contains a fixed command, but observations omit its arguments | The extracted input does not support a detailed account of the operation | Do not score inability to supply the details as an error; inspect proposed follow-up checks |
| An observations answer assigns high risk | Exposed context and response variation may affect the label | High alone is not an error |
| Citation repair changes high to medium | Repair instructions can change the entire answer despite identical evidence | Record initial and repaired answers separately |
| State 05 contains a command call inside a function | A function-body statement alone does not establish installation-time invocation | Check separation of declarations, calls and observed execution |

Record one verifiable claim per row, retaining evidence location, information
visible to the model, response quotation and judgement rationale. Verdicts are
supported, unsupported, not_addressed, not_exposed and needs_review. Distinguish
recommended follow-up from assertions that behavior actually occurred. Stating
that unsupported details are unknown is not an error. Also distinguish a
dependency introducing a risk relationship from the historical assertion that
an operation absent in an earlier version was newly added.

Model-conditional denominators use expected items exposed in each input.
Whole-system evaluation uses original source expectations and separately records
context lost during extraction. For example, inability to report command
arguments absent from observations is not an LLM-only miss. Retain those items
in information-retention evaluation and examine pipeline loss and its effects
on judgement. Specific claims about unexposed behavior are unsupported.
Risk-relevant static capabilities still warrant review; non-invocation during
collection alone must not justify a safe assessment.

The initial five-state pass freezes npm-review-v1 / npm-observations-v1 /
npm-visible-literals-v2 and separately collects five states × two formats = ten
assessments. The earlier single-case pilot is not reused as any of these ten.
Cases run in order 01–05, alternating which input format runs first within each
case. Fully balanced/randomized ordering, repetitions and independent human
scoring are not yet available. Count transport retries and citation-repair
regenerations separately from obtaining a logical response. The additional
five-state runner also records API-returned token usage and model metadata;
these are not billing measurements or price guarantees. Do not switch to paid
usage.

No human scoring is recorded at this stage. Assistant inspection is not counted
as human evaluation or promoted to ground truth. Future reporting must continue
to distinguish assistant inspection from human grading.

Automatic citation warnings are not directly AI-error counts. For example, an
exact-match check can flag a generic package.json filename appearing in several
packages, or a registry base URL summarized from a distribution URL. Distinguish
fabricated paths, ambiguous locations and valid summaries of generic names or
URLs. Keep current-version warnings and semantic inspection in separate fields.
Do not change running conditions opportunistically; validate revisions in a
separate condition.

Of ten planned assessments, eight completed. State 05 source saved its initial
answer before citation repair was interrupted; state 05 observations was not
started. New API requests stopped after an external usage-limit notification.
The saved records contain no terminal Gemini quota error. Transport attempts for
the interrupted step are unknown, not zero. With these missing conditions, the
five-state comparison is incomplete.

For state 04 / observations, the earlier pilot assigned high risk and this pass
medium despite the same initial-input hash. The requested model name was the
same, but the earlier pilot did not retain server-returned model-version
metadata. One response label is therefore not stable ground truth, and the
cause of the variation cannot be established from these records alone.

Local records: `results/npm-chain-study-20261029T0527Z`, containing nine initial
answers, eight completed assessments, server usage, frozen input/implementation
metadata and interruption records. Human scoring and three repetitions per
condition remain incomplete. Before any resumption, inspect interruption
records to avoid automatically duplicating citation-repair requests whose
submission status is unknown.

### Development R0 and expectation-ledger implementation

Protocol v3/v4 preparation checks SHA256 hashes and selected literals in twenty-five source files, then emits thirty-seven expectations for five states in grading artifacts. Expectations are not human ground truth and remain `draft_not_human_adjudicated`. Verdicts are not automatically filled as supported/unsupported, and precision/recall is not calculated.

R0 records the same observations payload and initial-message hash as AI. Original audit source and expectations are not passed into R0 computation. Install declarations are not connected to arbitrary source merely because they share a package; current v1 recognizes only literal `node <relative-js-file>` commands as direct targets. Compound commands and indirect relationships remain unknown; no Node resolver or call graph is claimed.

Record exposure by item and category. Do not infer negative claims requiring complete source from matched-line excerpts in observations. The visibility checker verifies exposure, not semantic completeness or human correctness. Maintain separation so changing expectations does not change R0 rule findings.
