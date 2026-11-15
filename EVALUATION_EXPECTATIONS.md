# Evaluation Plan: Evidence-Grounded Review of npm Package Updates

This document defines the current research questions, methods and claim boundaries.
The README and progress ledger record execution status. Criteria and incident
reports are kept out of model and baseline inputs.

## Research purpose

**Working title: Evidence-Grounded Security Review of npm Dependency Updates:
An Empirical Comparison of an LLM and an Open-Source Static Analyzer.**

The study evaluates which source-supported security findings an LLM identifies
on real npm version updates, compared with GuardDog's independent local source
analysis, and how accurately the LLM explains the changes and their implications.
It evaluates findings and explanations on a bounded corpus; it does not propose
a new malware detector or assume that the LLM will outperform the baseline.

One package's base/head release pair is the experimental unit. PR review is a
possible application, not an experimental factor or a measured prevention benefit.
The candidate provider/model is OpenAI gpt-6.1-sol with medium reasoning. A minimal
connection diagnostic succeeded; full-case fit and the main configuration remain
unfrozen. Socket is related technology, not an experimental condition.

Monetary cost, API prices, purchased credits and cost-effectiveness are excluded
from the thesis. Operational controls remain separate. Technical token limits,
failures, actual exclusions and methodological limits must still be reported.

## Research questions and testable contribution

| Question | Measurement | What a negative or equal result can show |
| --- | --- | --- |
| RQ1: Which source-supported security review findings does the LLM identify, compared with GuardDog's local source analysis, on the same real updates? | Matched checkpoint capture, supported finding precision, missed findings and unwarranted alerts, separated by case stratum and supported tool scope | Whether the LLM adds useful findings, merely duplicates the analyzer, or introduces additional errors |
| RQ2: Does the LLM correctly explain the change and its security relevance? | Support for individual claims, base/head temporal accuracy, localization, justified uncertainty and appropriateness of the proposed review action | Correct classification can coexist with misleading explanations; reliable limits are useful even without a detection gain |
| RQ3: How consistently can the review procedure produce complete, repeatable assessments? | Complete/missing answers, technical input/output limits, latency including retries, and agreement on a predetermined repeated subset | Where input size, service availability or response instability limits the procedure; no production reliability claim without supporting data |

The intended contribution is an independently sampled, reproducible evaluation
that connects **finding an issue, explaining the actual change, and supporting
the explanation**. Novelty is not assumed: npm version-diff detection, input
preprocessing and LLM explanation evaluation already have close prior work.
The literature review below must support the final, narrower contribution claim.
No claim of human time savings, better merge decisions, comprehensive attack
coverage, cross-model superiority or ecosystem-wide detection performance is
supported by this design alone.

## Main experimental conditions

| Condition | Input and execution | Role |
| --- | --- | --- |
| LLM-source | One readable base/head package pair, ordinary source diff, package manifests, and explicit base/head version identifiers; one fixed OpenAI API model/configuration | Main review condition; no custom observation extractor and no scanner findings in the prompt |
| GuardDog-local | The identical immutable base and head package directories, scanned independently with unchanged upstream local npm source rules | Established free static-analysis comparator; preserve both raw reports |

The experimental unit is a pinned package release pair, not a pull request.
Both states and their ordinary source diff support change attribution. A real PR,
application manifest patch or synthetic PR wrapper is not required. Do not infer
application reachability from package code. If a checkpoint relies on a transitive
package, retain its explicit dependency path and necessary artifacts or record
the unsupported part before selection. PR review is a possible application only;
reviewer benefit, merge-time prevention and live deployment effectiveness are not
measured.

Both conditions have access to the same collected artifact corpus. Their
interfaces differ by design. Neither receives incident reports, benchmark labels,
reputation, expected conclusions or the other's output. Use consistent neutral
package aliases in displayed LLM evidence; keep original bytes and a reversible
state-specific citation map for audit. Do not rewrite executable semantics or
URLs that are necessary to understand the behavior. Known-incident recognition
and model training contamination remain limitations despite aliases.

Source inventory and omission policy must be frozen before main collection.
Do not silently clip files, omit an inconvenient dependency, or replace readable
code with reference dictionaries. An input too large for the selected model and account limits
is recorded as ineligible before selection or unavailable if discovered later;
report the excluded-size distribution and GuardDog-only coverage separately.
Full source means the complete *declared collected text scope*, not proof of
complete installed-system coverage. Binary/unavailable artifacts remain explicit.

### Comparator feasibility and fairness

GuardDog upstream commit `e5271b716a8e2d1fa80a9b24ae9932b91d4ae51f`
identifies itself as version 3.2.0. Its local-directory path without `--metadata`
runs source rules only. In this version they use YARA, not the older Semgrep
implementation. Registry/reputation rules and dynamic execution are outside this
profile. Coverage is per rule and relative path, not a global file-suffix policy.
The pinned implementation gives explicit path_include precedence over default
suffix exclusions. A development path-contract check verifies 55 rules: two visit
root package.json, while three additional hook rules require */package.json.
Most JavaScript rules also visit declaration files through *.ts; only specific
rules exclude dist/build paths. The legacy self.exclude list does not govern this
YARA walk. Per-rule max_hits is consumed across the package walk, and comment
filtering applies. These are coverage constraints, not detector outcomes.
Keep each package at the fixed scan root and map checkpoints prospectively from
declared rule purposes and path coverage, never from whether the main case matches.
Do not tune paths/rules to rescue a missed result or call unsupported checkpoints
primary detection failures. Manifest findings can be supported by particular
rules; a JSON extension alone cannot justify excluding a whole case.
Report results on the jointly supported code-analysis scope and separately on the
complete review scope. The latter measures coverage boundaries, not fair product
ranking. Artifact equality does not imply identical internal parsing.

Use upstream rules/settings without tuning to test outputs. Preserve capabilities,
threat findings, correlated risks, rule IDs, paths, excerpts and errors. A
capability match alone is not a malicious verdict. Freeze the mapping from actual
rule outputs to review alerts on development data, before the main corpus is run.
Do not treat risk-score scale values as equivalent to LLM risk words or optimize a
threshold on the main cases. Case-level accuracy/F1 requires a separately fixed
verdict mapping and determinate case labels; it is not the primary metric here.

Base/head finding differences are candidate changes, not proof of newly introduced
behavior: renames, line movement and unchanged helper code can change matches.
The collection wrapper deliberately does not synthesize semantic change claims.
Scoring establishes which reported head finding supports each checkpoint. A
correct head finding can count for detection even without an introduction claim;
LLM-specific temporal/explanation scores are reported separately. GuardDog is not
penalized for lacking prose or a review-action field that it does not produce.

The upstream Dockerfile failed because its ignored `.github` directory contained
an installation requirements file it referenced. The feasibility build changes
only this installation step to `pip install .` inside Docker. No analysis rule was
modified. On this Docker Desktop host, GuardDog's kernel sandbox is unavailable;
the explicit Docker isolation profile uses no network, read-only input/root,
non-root user, dropped capabilities, resource limits and no target execution.
There is no automatic sandbox downgrade. Startup metadata-cache refresh attempts
are blocked and retained in stderr; registry metadata is not an evaluated input.
The successful two-state smoke test is software feasibility, not detection evidence.

Primary implementation references: [GuardDog repository](https://github.com/DataDog/guarddog),
[pinned local scan implementation](https://github.com/DataDog/guarddog/blob/e5271b716a8e2d1fa80a9b24ae9932b91d4ae51f/guarddog/scanners/scanner.py),
[pinned CLI](https://github.com/DataDog/guarddog/blob/e5271b716a8e2d1fa80a9b24ae9932b91d4ae51f/guarddog/cli.py).
The independent baseline and source-based LLM path are both implemented in this
evaluation repository, with separate inputs and outputs. `scripts/run_guarddog_pair.py` collects immutable-image reports and
inventories independently of the LLM path.

## Corpus selection and sample-size justification

This is a paired comparison on a defined, accessible corpus. Each selected release
pair is assessed by both methods. Group related compromises/shared payloads so
copies, files, claims and repeated answers do not inflate independent sample size.
Legitimate-use and routine updates are contextual contrasts, not randomized
treatments. Matching alone does not establish that maliciousness caused a difference.

Candidate frames are the pinned RAID 2025 update dataset, the bounded recent
OpenSSF report frame, and the dated popular-package release frame. Sources,
boundaries and access outcomes are recorded in
`studies/npm-review-v5-corpus-progress.json`. Recent reports without acquired pairs
remain a separate ledger; normalized candidate rows are not a count of every lead.
Published cases may overlap model training data and baseline development data.
Record this overlap and do not claim detection of previously unseen attacks.

Apply the same provenance standard to every frame. Distinguish checksum integrity,
declared name/version, corroboration as an original release, and source-supported
behavior. A valid research-copy checksum does not establish original-release
identity. Source gaps and unresolved provenance require explicit holds; do not
repair code, invent missing dependencies or borrow behavior from another variant.
Scientific verification takes priority over arbitrary deadlines or sample quotas.

### Eligibility: apply the same recorded rules before model or detector outputs

| Requirement | Evidence needed | Handling if unmet |
| --- | --- | --- |
| Existing-package update | Identifiable base/head releases and release chronology | Exclude first-release-only malware, pure typosquatting and unrelated version pairs |
| Source authenticity and completeness | Archive identity, provenance and file hashes; sufficient base/head evidence for the claimed change | Hold or exclude with the exact missing material; ordering alone does not establish an uncompromised base |
| Source-supported mechanism or normal purpose | A change, entry/condition, data or control flow and effect supported by citations; legitimate use supported by code and purpose | Keep ambiguous labels unresolved; absence of a public advisory is insufficient for a normal label |
| Independent contribution | Documented campaign/shared-payload grouping and canonical package identity | Choose one primary representative per group; do not count copies as independent attacks |
| Comparable declared scope | Both tools can inspect the required code; dependency paths and omitted artifacts are explicit | Separate scope-only findings; exclude only when the primary checkpoint cannot be judged within the declared scope |
| Reproducible input | Access/license record, complete readable input and native token fit | Record exclusions before outputs; do not shorten a case to fit or select by detector success |

For the working eligibility ledger, `criteria=verified` means that a bounded
source-supported checkpoint, citations and interpretation limits have been
reviewed. It does not mean that the protocol is frozen or that every other
eligibility gate has passed. `predecessor_validity=verified` is issue-specific:
the selected base is suitable for this reported change, not proven universally
uncompromised. Normal-purpose classification concerns the reviewed update and
declared source scope, not absence of every possible vulnerability.

### Derive the number from eligible independent groups and explicit contrasts

Let G be the number of verified, source-accessible independent harmful-update
groups in the closed candidate frame. Prefer to include all eligible groups,
one representative per group, rather than choose an arbitrary eight. Within a
group, use the smallest SHA-256 key of
`npm-review-20261113|canonical-package|base-version|head-version` among fully
eligible members. No rule match, model answer, simplicity preference or desired
result participates in this choice. Show the actual mechanism/trigger/date/size
coverage matrix; there is no invented quota per attack category and no claim of
mechanism saturation.

For each harmful representative, seek one distinct legitimate risk-looking update
and one distinct routine update. These answer two different questions: can the
method distinguish a risky capability's legitimate use, and does it raise alerts
on an ordinary change? The 1:1:1 allocation gives equal case-review effort to
these questions; it is a resource/contrast choice, not a statistically optimal ratio.
If every contrast is available, total N = 3G. If contrasts are missing, report N=G+C+R and the missing matches explicitly.

Match legitimate-use candidates first by the source-supported primary capability.
Use the current matching-alignment record to distinguish filesystem enumeration,
deletion, content overwriting and source rewriting; do not collapse these into the
older data_reading_output label. Function construction has one canonical category
across the reviewed template compilers, distinct from retrieved-code execution.
Then match execution entry (install, import, explicit call or CLI), then
whether the relevant capability is introduced/modified/pre-existing. Allow multiple
descriptive tags, but record the primary comparison rationale before outputs.
Within an equally matched tier, prefer closest log2 total readable source size,
then closest log2(1 + changed text bytes), then the fixed hash key. Process harmful
representatives in hash order; do not reuse a normal package or dependency group.
Select routine cases from source-reviewed ordinary changes by the same size/change
distance and hash tie-break, without inventing a dangerous capability match.
The implementation is `scripts/npm_review_matching.py`. Complete legitimate-control matching
in harmful hash order before allocating any routine controls, so an earlier
routine match cannot consume a later legitimate control's group. The primary
capability, entry and temporal values require source-supported rationales and
evidence references; additional tags do not silently change the ranking.

For reproducibility, `paired_utf8_bytes` is the sum of complete readable UTF-8
artifact byte lengths in both states. `changed_text_bytes` is the sum of complete
UTF-8 artifact lengths on both sides of added, removed or modified files, counting
each changed artifact once per state. It is an affected-file footprint, not a
minimal line/character edit count; minification and repackaging can affect it.
Non-UTF-8 sides contribute no readable bytes and remain explicit scope limits.
These measures are selection covariates, not native token counts.

The matcher validates keys, eligibility gates, matching fields and source sizes;
it blocks pending candidates and requires an explicitly closed frame. References
are audit pointers, not automatic proof that a label is correct. Missing pairs
in the recent report frame must receive explicit decisions before closure.
Its output is a preview and never freezes or authorizes a model run. The current corpus suite has 68 passing tests, including pair-suitability
blocking, missing contrasts, stale review metadata and outcome independence. Source-derived
fields, final control suitability and main eligibility still require review. A lowest rank
is not proof of an informative contrast: if all capability matches fail, shared
entry/timing or similar size may otherwise favor an unrelated operation. Before
freezing an assignment, record a source-supported pair-specific rationale showing
which legitimate use tests a relevant distinction. Otherwise retain a missing
contrast. The v2 preview helper now requires a reviewed suitability record for every
potential legitimate-control pair of each selected harmful representative before
allocation. Missing or pending reviews block the preview; unsuitable controls are
filtered before the unchanged rank function. If none is suitable and unused, the
harmful case remains with a missing contrast. This does not require identical
capability/entry/temporal labels: a suitable imperfect contrast needs an explicit
source-supported rationale and limitations.

### Size adequacy, coverage and a stopping rule

The design justification is coverage of a specified accessible frame plus explicit
contrast cases and measured source-review capacity. It is not a census of all npm
attacks. [Lakens (2022)](https://doi.org/10.1525/collabra.33267) distinguishes
resource, precision and power justifications; the inference sought must determine
which is appropriate. Case selection and limits must be explicit; see
[Runeson and Hoest (2009)](https://doi.org/10.1007/s10664-008-9102-8).
Those sources do not prescribe 24 cases or this matching ratio.

Before freezing, record G/C/R, supported mechanism coverage, a timed development
scoring exercise, estimated scoring hours, exact input token counts and generation
settings, including repetitions and retry limits. OpenAI is the intended provider;
gpt-6.1-sol/medium has passed a minimal connection diagnostic but is not a frozen main configuration. Financial
execution safeguards are maintained separately and are not thesis variables.

If all eligible groups exceed the measured source-review capacity, report the
shortfall and amend the sampling cap and ordering before any main outcome. Do not
silently select easy cases. Freeze sample size once eligibility, matching
and feasibility are resolved, and never stop or add cases based on significance.
Review unresolved eligibility explicitly rather than treating time elapsed as
approval. Lack of coverage requires a narrower claim or a prospectively documented
frame extension, not another package from the same attack.

For transparency, assess attainable precision/sensitivity under stated assumptions
before generation. As an illustration only, a binomial result of 4/8 has a 95%
Wilson interval of about 22%-78%, and 12/24 about 31%-69%. These are neither observed
results nor valid npm-population intervals for this purposive sample. Adding normal
controls does not increase the harmful-case denominator, and repeated LLM calls
do not increase independent G. The [NIST interval discussion](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)
provides the binomial calculation. Power for a paired method difference requires
a meaningful target difference and assumptions about method discordance; do not
infer those without evidence or calculate power for pooled claims.
If evidence remains sparse, report a bounded descriptive comparison, not equivalent
performance or statistically established superiority.

Keep the prospective repeatability check separate: first two selected cases per
stratum by fixed key, two extra LLM calls each, subject to the frozen execution plan.
If a stratum has fewer than two cases, use all of it and report the shortfall.
Freeze this subset before generation. Retries are not independent repetitions.

## Scoring and analysis

Freeze the rubric and case-level expectations before main generation. For each review checkpoint, record the changed
behavior, the evidence that establishes it, its security consequence, relevant
normal-purpose context, and an acceptable review action or justified uncertainty.
A label of "harmful incident" does not imply that every capability in its source
is harmful. Published incident consequences are not evidence of runtime observation
by this experiment.

1. **Finding coverage:** supported expected checkpoints identified / applicable
   expected checkpoints. Report per-case and per-package summaries, alongside
   totals; large cases and duplicated claims must not dominate the result.
2. **Supported finding precision and alert burden:** supported review findings /
   unique review findings, plus unwarranted alerts per evaluated update. Keep
   incorrect, unresolved and out-of-scope findings separate. Zero denominators are
   undefined. An unanticipated correct finding is reviewed and added through a
   versioned adjudication record applied symmetrically to both methods; do not
   count a correct discovery as false merely because the draft rubric omitted it.
3. **LLM grounding:** each substantive claim is supported, contradicted,
   unsupported or unresolved. A correct citation path is not proof of entailment.
   Report claims per answer and rates per case, not only a pooled percentage.
4. **Change accuracy:** newly introduced, pre-existing, removed and unknown
   behavior must match both states. Separate claims of capability/reachability
   from claims that an action actually executed or succeeded.
5. **Review action:** distinguish a justified request to inspect/block a risky
   change, a justified ordinary update assessment and appropriate abstention.
   An overall correct decision does not erase a wrong reason. No-action is not a
   certification of package safety.
6. **Practical limits:** report acquisition completion over all scheduled cases,
   latency, retries and measured usage. Conditional quality covers complete
   answers only; availability is a separate denominator. All failed attempts and
   input exclusions remain visible. Usage means technical token counts where
   relevant to input fit or truncation, not monetary expenditure. Repeated outputs
   remain clustered by case.

Scoring requires checking the source and explanations, not accepting an automatic
judge as truth. Keep evidence quotations, judgments and disagreements auditable.
Randomize/anonymize answer presentation where practical; formatting may reveal
method identity, so do not promise complete scorer blinding. A second independent
rater on a predefined stratified subset is desirable if available; do not invent
agreement statistics or make this an extra permission gate. With a single rater,
report that limitation and conduct a delayed blinded rescore of the predetermined
stratified subset where feasible, reporting any smaller available subset. Sensitivity analyses must retain unresolved labels.

Use paired case tables and distributions, not a single "AI wins" percentage.
Show strata and capability-scope breakdowns, package/campaign clustering, all
missingness, and failures with exact supporting evidence. For the final group-derived corpus, prioritize descriptive estimates and
case-level disagreement; its size is currently unset.
Do not claim population prevalence or statistically powered superiority. A formal
paired test or confidence interval requires its assumptions and the small number
of independent groups to be stated; individual claims are not independent samples.

## Execution design independent of CI (2026-11-15)

Use one experiment implementation with three explicit stages: preparation,
collection and scoring/analysis. Local Docker is the default workspace for source
inspection and analysis; manual GitHub-hosted Actions is an optional unattended
collection runner using the same commands. A dedicated persistent VM is not required.
Do not put substantive experiment behavior exclusively in workflow YAML.
All required project code lives in this evaluation repository. No sibling generic
scanner or fixture repository is needed for preparation, collection or tests.
The local GuardDog development pair is retained only for implementation checks;
its six files are byte-identical to the earlier feasibility inputs. This migration
does not add a main case or change a criterion, source artifact or detector rule.

- Preparation records exact source inventories, base/head versions, diffs, aliases,
  omissions, prompt/configuration hashes and the out-of-band criteria. A package
  release pair is the unit; no fabricated application PR or lockfile is needed.
- Collection verifies the frozen inputs and uses separate method tasks. The offline
  GuardDog task has no API key or network. The API task receives rendered evidence
  and its own key, but no answer key, incident report or GuardDog output. Neither
  task installs, imports, builds or runs target code. Treat model text as data.
- A condition ID binds the case/input hash, method/configuration, implementation
  and repetition index. Save complete outputs and attempt metadata incrementally;
  resume only missing/failed conditions under the fixed retry policy. Unknown
  submission outcomes are recorded, not promised exactly-once API calls. Never
  select the best retry or mix repetitions with transport recovery.
- Scoring consumes saved outputs and frozen criteria. Analysis changes do not
  require model regeneration. Keep unresolved judgments, failures and exclusions.
- Pin image digests and tool/Action revisions, record host/architecture and API
  model identifiers/settings, and retain raw responses and technical usage metadata.
  API model behavior cannot be made immutable merely by fixing a container.
- Validate preparation/verification in each launch environment used for collection on
  development data; validate Actions before adopting it. Compare artifact hashes, not exact repeated model text.
  Main execution must wait for validation of its chosen runner and the independent protocol freeze.
- Copy run artifacts to a durable research archive with checksums; Actions retention
  is not long-term preservation. Keep unsafe third-party material out of automatic
  public uploads. Do not auto-post PR comments, merge or publish anything.

GitHub documents job isolation and artifact expiry; neither establishes scientific
validity: [hosted runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners),
[secure workflow use](https://docs.github.com/en/actions/reference/security/secure-use),
[artifact retention](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).
The overall main protocol remains unfrozen. A development-only implementation now
validates input hashing, readable source/diff rendering, mock response handling and
saved-output summaries in network-disabled Docker. All 49 tests pass; direct Docker
and Compose generate identical input bundles on the recorded arm64 image. The API
adapter now reads a private read-only key file and is wired to a separate bounded
connection diagnostic; the source-pair runner remains mock-only. After the user
saved the key, one count request reported 19 input tokens and one generation to
gpt-6.1-sol/medium returned completed OK (19 input / 5 output tokens), without
retry. This verifies access for that fixed short request only. No research sources
were submitted. Full-case native fit, main scoring/collection and a GitHub-hosted
launch remain unvalidated. The earlier keyless checkpoint is preserved.

The development artifact contract records all readable UTF-8 files, explicit
non-text omissions, source hashes, a readable ordinary diff, request/configuration
hashes and a repetition index. It rejects altered inputs and main-study manifests.
It preserves completed outputs and separate failure receipts; incomplete/refused
text is not retained as an answer. Unknown submission outcomes require an explicit
recovery decision. Its synthetic usage counts are not native measurements. Main
case provenance, aliases/common scope, frozen-criteria binding and scoring still
need integration. Development output/retry settings must not silently become the
main protocol. See the preserved [keyless implementation checkpoint](results/npm-review-v5-corpus-20261113/openai-offline-20261115/CHECKPOINT.md)
and the later [connection diagnostic](results/npm-review-v5-corpus-20261113/openai-connection-20261115/CHECKPOINT.md).
The latter is an operational validation record, not a scored main result.

The API interface follows the official [Responses reference](https://developers.openai.com/api/reference/resources/responses/methods/create)
and [input-token count reference](https://developers.openai.com/api/reference/resources/responses/subresources/input_tokens/methods/count),
checked on 2026-11-15. Prepared requests disable automatic truncation and tool use,
set `store=false`, and share the model, instructions, input and reasoning settings
with the count request. The [GPT-6.1 Sol model page](https://developers.openai.com/api/docs/models/gpt-6.1-sol)
documents the candidate model and reasoning settings; this is not evidence of this
account's access or a validated main configuration. A successful input count alone
does not establish generation availability. No Actions Secret is needed for the
offline checks. The minimal diagnostic used local Docker. Subsequent source-pair
integration/native fit can use either authorized launch environment; Actions is
not a prerequisite.

## Static data handling and preservation

Use Docker. Never install, import, build, or execute the package under review;
archive extraction is bounded and rejects traversal, links and special files.
No secrets or authenticated application environment are mounted into scan
containers. Keep acquisition separate from offline analysis, and preserve the
original archive and provenance. Historical attack material is research data,
not a runnable experiment; it must not be mixed with local development test data
or automatically published. Verify redistribution rights and submission access
before bundling third-party data. The small synthetic development pair in
tests/data/guarddog-smoke is distinct from the acquired research corpus. Its code
is inspected as text only and is not installed, imported or run.

Preserve current-study source/provenance records, frozen criteria, complete
responses and failure metadata. Do not erase unfavorable main-study results or
change selection, prompts or rules after seeing outcomes. Third-party research
material and private credentials must not be automatically uploaded or committed.

## Focused related-work comparison (updated 2026-11-15)

This is a first critical comparison of five close papers, not an exhaustive or
systematic literature review. The abstracts, specified methods/evaluation sections
and available publication records were checked. Different datasets, units and
missing-response policies prevent direct comparison of published scores with this
study. The distinctions below are interpretations of the inspected methods, not
proof that no earlier work shares this design.

| Prior work and inspected sections | What overlaps with this project | Consequence for this study's contribution |
| --- | --- | --- |
| Zahan, Burckhardt, Lysenko, Aboukhadijeh and Williams, *Leveraging Large Language Models to Detect NPM Malicious Packages* (ICSE 2025), [publication](https://doi.org/10.1109/ICSE55347.2025.00146), [public manuscript v4](https://arxiv.org/html/2403.12196v4), Sections II-D, III-C4, IV-A, VI and VII-B | Evaluates SocketAI against 39 CodeQL queries on 5,115 packages; reviews model reports and discusses hallucination. Section IV-A explicitly excludes differential analysis from its setting. | LLM detection, analyzer comparison and explanation review are established. Our emphasis is base/head temporal support and legitimate-use contrasts with a separately declared common source scope. Replacing CodeQL with GuardDog alone is not novelty. Published package-level scores are not directly comparable with our checkpoint metrics; neither the commercial Socket service nor its reported performance is evaluated here. |
| Wyss, Tassio, De Carli and Davidson, *Evaluating LLM-Based Detection of Malicious Package Updates in npm* (RAID 2025), [author PDF](https://ldklab.github.io/assets/papers/raid25-llmdetection.pdf), Sections IV-A and V-A–C; [conference programme](https://raid2025.github.io/program.html) | Compares package versions through preprocessed smart-diffs, uses LLM output in a classification pipeline, and examines correctness, efficiency and evasion. Its evaluation includes historical malicious updates and typical updates. | npm update review, input preprocessing and reasoning limitations are already studied. The revised emphasis is source-supported findings, legitimate risk-looking controls, and temporal accuracy of individual update-review claims against an independent static baseline; these distinctions still require careful prior-work comparison. We have neither its deployment-scale corpus nor evidence of superior detection. |
| Ryan et al., *An Evaluation of Large Language Models for Detection of Malicious Python Packages*, [arXiv v3](https://arxiv.org/html/2602.16304v3), Sections IV-E–G and VII | Separates package classification from identifying malicious indicators and examines missing and absent indicators in outputs. A 4,070-package source corpus is not the binary-task evaluation size: Section IV-E samples 103 packages for Task 1; Task 2 uses 385 files from 370 malicious packages. | Separating an overall verdict from detailed evidence correctness is not new. Our application concerns paired npm changes and whether support was present in each supplied input. Preserve the distinction between corpus size, evaluated cases and successfully parsed outputs in our own reporting. |
| Noirot Ferrand, Adei, Møller and Kapravelos, *CASHEWS: Source Preprocessor for LLM-based Malicious Package Detection*, [arXiv v1](https://arxiv.org/html/2609.18862v1), Sections 4–6 | Uses decoding, extraction and slicing, and compares original/preprocessed inputs across detectors. Its main evaluation selects 512 large files from a larger corpus. Coverage is file analyzability; uncovered files are treated as benign for its deployment-oriented false-negative measure. | Preprocessing effects are already investigated. This study does not evaluate preprocessing methods. Its checkpoint coverage is a different quantity, and unavailable answers remain missing rather than receiving an inferred verdict. |
| Guo et al., *Bridging Expert Reasoning and LLM Detection: A Knowledge-Driven Framework for Malicious Packages* (IntelGuard, WWW 2026, pp. 3554–3565), [publication](https://doi.org/10.1145/3774904.3792083), [inspected manuscript v1](https://arxiv.org/html/2601.16458v1), Sections 4.2, 5 and Appendix A.2–A.3 | Uses sensitive-code slicing, retrieved threat examples and expert reasoning; evaluates GuardDog as well as a reproduced SocketAI pipeline. Package verdicts aggregate slice judgments. | LLM-versus-GuardDog comparison and contextual explanations already exist. Our contribution must rest on paired-update claim support, temporal accuracy and legitimate-use contrasts, not the comparator choice. Its package-level results do not establish performance under our pinned source-only profile. |

The reviewed work rules out broad novelty claims such as first using LLMs on npm
updates, first preprocessing code, or first noticing unsupported security claims.
The main study evaluates source-supported findings on matched real package updates,
including whether review claims correctly distinguish introduced behavior from
pre-existing capabilities and configuration-driven changes. Common-scope detection
and LLM-specific explanation measures remain separate. This combined design is a
candidate empirical contribution, not proof of unprecedented methodology. Equal or negative
main results can still characterize review limitations; actual results are pending.

Before finalizing the literature chapter, follow the closest papers' citations
on static package analysis and security-explanation evaluation; record inclusion
reasons and distinguish peer-reviewed publications from the particular preprint
versions used. The CSC40100 feedback and supervisor-approved scope have not been
provided, so their incorporation remains unverified. Do not describe this focused
review as a completed comprehensive literature search.

### IntelGuard publication and design implications

Guo, W., Song, S., Guo, J., Xu, Z., Liu, C., Ou, H., Ge, M. and Liu, Y.
(2026). *Bridging Expert Reasoning and LLM Detection: A Knowledge-Driven Framework
for Malicious Packages*. In *Proceedings of the ACM Web Conference 2026*,
3554–3565. [https://doi.org/10.1145/3774904.3792083](https://doi.org/10.1145/3774904.3792083).
The publisher record confirms the venue and pagination; method observations here
refer specifically to the [public v1 manuscript](https://arxiv.org/html/2601.16458v1),
not an assertion that the published full text was compared line by line.

Its slices retain data/control dependencies; this study does not reproduce or evaluate that preprocessing. Appendix A.3's temporal test
concerns later-published packages; our temporal measure concerns whether a claimed
behavior was introduced, modified or already present in the supplied pair.
These are different questions. The paper describes other baselines as using
default configurations; equivalence to our pinned local source profile is unproven.

For this study, keep threat reports and labels out of model input, preserve
campaign/group constraints, and score explanations separately from capability
findings. A useful legitimate capability must not become an automatic false alert.
No IntelGuard reproduction, additional detector arm or RAG condition is added.
The existing five-paper comparison is strengthened, not expanded by a duplicate.

## Why npm is the primary ecosystem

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
controlled thesis evaluation feasible within the available source-review capacity. npm is a threat-relevance and scope choice, not an assertion that
other ecosystems are safe. Findings must not be generalized to PyPI or GitHub
Actions without separate validation.

## Current status and completion sequence

All 137 acquired pairs have bounded source criteria (88 normal-purpose candidates
and 49 reported-harmful candidates, including documentary exclusions). This does
not establish final labels or eligibility. The current v27 queue has 249 rows:
115 primary exclusions, 134 pending and zero selected. Main LLM answers and main
GuardDog runs remain zero. Final G/C/R/N are unset.

1. Resolve remaining original-release/incident consistency, common scope,
   dependence/access closure and source-supported contrast suitability.
2. Complete rule-output mapping, source-pair API/criteria/scoring integration and
   native input measurement on the exact proposed inputs. Validate the chosen
   runner and the development scoring procedure.
3. Freeze cases, source scope, aliases, criteria, prompt, model/settings,
   repetitions and failure/recovery policy before main outcomes.
4. Collect both methods independently, retaining complete outputs and failures.
5. Score saved results, report uncertainty and matched-case disagreements, and
   evaluate repeatability on the predetermined subset.
6. Complete the report, reproducibility materials and recorded/live demonstration.

The active queue is
`results/npm-review-v5-corpus-20261113/pending-source-review-20261115/selection-review-queue-v27.json`.
Detailed source-review receipts remain in the corpus workspace; the progress
ledger owns current gates. No main performance result follows from software tests
or from the successful short API connection diagnostic.

## MSc assessment alignment and completion work (2026-11-13)

The supplied CSC40098 evaluation guide and both sample marksheets support the
research-focused route for the current question. This is a fit assessment, not
confirmation of an administrative project-type decision or a predicted mark.
The product comprises the evidence pipeline, reproducible review cases and auditable
analysis; the process comprises design choices, implementation, evaluation and
reflection. A separate end-user application is not required by these materials.

The research-focused report weights are below. These total 100% of the report,
which contributes 80% of the module. The system-development alternative has
separate requirements/design, implementation and testing sections; it is not an
additional checklist to impose on the research route.

| Report section / assessed criterion | Weight | Existing evidence to use | Work required before claiming completion |
| --- | ---: | --- | --- |
| Introduction and specification | 5% | Scoped npm dependency-update review question and explicit comparison conditions | State objectives and bounded contribution consistently with the actual cases |
| Literature review | 15% | Focused related-work comparison and npm threat-context sources | Synthesize the closest work critically, extend citation coverage, and address any available CSC40100 feedback |
| Methodology | 30% | Real-update design, shared source pins, independent baseline and scoring plan | Explain sampling, exposure judgments, scoring procedure, ethical boundaries and validity threats; distinguish software validation from validity of the research |
| Results and discussion | 30% | Main real-update results remain to be collected | Complete the separately frozen main study, resolve or explicitly retain scoring uncertainty, and connect each finding to a research question and related work |
| Conclusion | 5% | Real-update review questions and demonstrated limitations | Answer the objectives within demonstrated limits; do not claim general malware detection or human decision improvement |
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
