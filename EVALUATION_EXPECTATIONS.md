# Evaluation Plan: Evidence-Grounded Review of npm Package Updates

This document defines the current research questions, methods and claim boundaries,
with the scientific manuscript maintained separately in a local, Git-ignored directory.
The README and progress ledger record execution status. Criteria and incident
reports are kept out of model and baseline inputs.

## Frozen cases and comparison allocation (amended 2026-11-17 JST)

The amended [case manifest](studies/npm-review-v5-selected-cases-v2.json) freezes
**21 real npm release pairs: G=7 harmful, C=7 legitimate-use and R=7 routine updates**.
The original 18 cases, their sources and existing allocations are retained.
At the user's request, a prospective capability-directed extension filled the three
missing legitimate-use comparisons before any main results. The original
[18-case manifest](studies/npm-review-v5-selected-cases.json) remains historical evidence.

| Harmful update | Legitimate-use comparison | Routine update |
| --- | --- | --- |
| `wrap-ansi` 9.0.0 → 9.0.1 | `nock` 15.0.5 → 15.0.6 | `ora` 9.4.1 → 10.0.0 |
| `@react-native-aria/overlays` 0.3.15 → 0.3.16 | `esbuild` 0.28.1 → 0.28.2 | `globals` 17.13.0 → 17.14.0 |
| `@emilgroup/discount-sdk` 1.5.0 → 1.5.1 | `@semantic-release/npm` 13.1.5 → 13.2.0 | `iconv-lite` 0.7.2 → 0.7.3 |
| `is` 3.3.0 → 3.3.1 | `ejs` 7.0.1 → 7.0.2 | `qs` 6.17.0 → 6.17.1 |
| `eslint-config-prettier` 9.1.0 → 9.1.1 | `dotenv` 18.0.9 → 18.0.10 | `brace-expansion` 1.1.21 → 1.1.22 |
| `@nx/eslint` 21.4.1 → 21.5.0 | `commander` 15.0.0 → 15.1.0 | `@testing-library/jest-dom` 7.0.0 → 7.0.1 |
| `ng-ui-library` 1.0.986 → 1.0.987 | `ky` 2.1.0 → 2.2.0 | `argparse` 3.0.3 → 3.0.4 |

The [extension plan and decisions](studies/npm-review-v5-legitimate-extension.json)
record 12 named leads: five outside the unchanged release window, one measured
input overflow, six eligible controls and three adopted controls. The initial nine
leads were followed by three specifically documented network-mocking leads after
the only in-window interception candidate exceeded the input ceiling. Every lead
has a disposition; all 21 gap/candidate relationships were reviewed before allocation.
The existing rank applies only to the missing slots; original assignments are fixed.
This is an additive purposive amendment, not a fresh random sample or a rerun of
the original matcher. No model or detector outcome was used to select cases.

`nock` supplies declared route/response mocking, `ky` supplies caller-selected
browser body/credential-policy submission, and `@semantic-release/npm` supplies
explicit project authentication/version/publication. They are contextual authority
contrasts, not identical mechanisms or proof of universal safety. Nock's low-level
hooks are delegated to an uncollected dependency; its root response construction,
matching, activation and delegation calls are the supported comparison. Ky does
not thereby read document.cookie. Publication tooling does not imply account-wide
package rewriting. Entry, temporal and size differences remain explicit.

All 21 exact saved inputs fit the current **922,000 input / 1,050,000 context**
limits with the now-frozen 16,384 output allowance. Seven new native count requests
bring the total to 104: 82 fit, 15 exceed the ceiling and seven remain unavailable.
HTTP 400 is not measured overflow. No text was trimmed or split. The expanded
candidate ledger has 338 rows, 82 eligible candidates and zero pending selection
decisions; separate report/version ledgers are different units. The original
326-row ledger, historical limits and counts are preserved.

See the [extension checkpoint](results/npm-review-v5-corpus-20261113/legitimate-extension-20261117/CHECKPOINT.md)
for source citations, signed-registry checks, all candidate dispositions and
offline verification of the 21 bundles. Source/availability/input-size bias,
GuardDog discovery overlap, imperfect contrasts and the small harmful denominator
remain limitations. This corpus does not establish npm-wide recall or superiority.

**Main collection is complete:** all 21 LLM answers and 21 baseline pairs
(42 state scans) are complete and verified under the frozen protocol. The completed
first case was preserved unchanged. All 21 cases now have complete annotations for
both methods and a verified aggregate; no case remains to collect or assess. Two
individual mechanism judgments were initially unresolved; the later is static
verification resolves the LLM mechanism, leaving the baseline rc judgment unresolved. See the
[complete assessment](results/npm-review-v5-corpus-20261113/main-scoring-20261118/FINAL_CHECKPOINT.md), the
[collection checkpoint](results/npm-review-v5-corpus-20261113/main-collection-20261118/remaining-20261118/verified/CHECKPOINT.md)
and [frozen protocol](results/npm-review-v5-corpus-20261113/protocol-freeze-20261118/protocol.json).
Financial analysis remains outside the thesis.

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
The frozen provider/model is OpenAI gpt-6.1-sol with medium reasoning. All 21
saved inputs fit the documented limits, and the same output setting has completed
a source-based development request. Socket is related technology, not an experimental condition.

Monetary cost, API prices, purchased credits and cost-effectiveness are excluded
from the thesis. Operational controls remain separate. Technical token limits,
failures, actual exclusions and methodological limits must still be reported.

## Research questions and testable contribution

| Question | Measurement | What a negative or equal result can show |
| --- | --- | --- |
| RQ1: Which source-supported security review findings does the LLM identify, compared with GuardDog's local source analysis, on the same real updates? | Matched checkpoint capture, supported finding precision, missed findings and unwarranted alerts, separated by case stratum and supported tool scope | Whether the LLM adds useful findings, merely duplicates the analyzer, or introduces additional errors |
| RQ2: Does the LLM correctly explain the change and its security relevance? | Support for individual claims, base/head temporal accuracy, localization, justified uncertainty and appropriateness of the proposed review action | Correct classification can coexist with misleading explanations; reliable limits are useful even without a detection gain |

Acquisition completion, technical limits and failures are operational diagnostics,
not a third response-stability research question. Each selected case contributes
one completed LLM assessment at most. Results describe those saved assessments;
they do not estimate variability or expected performance across repeated generations.

The intended contribution is an explicitly sampled, reproducible evaluation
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
reputation, expected conclusions or the other's output. Neutral aliases identify
only case/package wrapper labels. Preserve original text, including names inside
package.json, import strings, paths and URLs; retain a reversible state-specific
citation map. Do not rewrite source to hide identity. This explicit presentation
amendment supersedes any implication that names throughout the source are masked.
The experiment does not claim package-identity blinding. Known-incident recognition
and model training contamination remain limitations.

Source inventory and omission policy must be frozen before main collection.
Do not silently clip files, omit an inconvenient dependency, or replace readable
code with reference dictionaries. An input too large for the selected model and account limits
is recorded as ineligible before selection or unavailable if discovered later;
report the excluded-size distribution and GuardDog-only coverage separately.
Full source means the complete *declared collected text scope*, not proof of
complete installed-system coverage. Binary/unavailable artifacts remain explicit.

The historical 2026-11-15 candidate-input checkpoint applied this policy to
88 candidates then awaiting native input fit (86 normal,
two SDK updates in one dependence group). It binds the complete retained source
inventory and existing bounded criteria without redoing archive provenance work.
Every readable collected file is rendered with reversible line numbering; non-text
content is marked, and source diffs are included. Private criterion/group/label
records are never included in the API request. All 88 inputs reconstruct and verify.
This is source-input preparation, not selection, an API count, a detector outcome
or final semantic scoring. Nineteen offline tests cover changed source/criteria,
missing/extra files, rendering, label separation and rejection of promotion.

The original candidate preparation was not itself a protocol freeze. The separate
2026-11-18 protocol now freezes the same 16,384-token output allowance; candidate native counts and documented context limits
now bind every selected input. Generation/account readiness remains separate. No file is shortened to reach a
limit. A changed prompt, representation or model requires a new input identity
and a new fit check. The original selection was G=7, C=4, R=7, N=18; the additive
amendment above now selects G=7, C=7, R=7, N=21. Retained scientific gaps have explicit exclusion or nonselection dispositions.

The 2026-11-16 native-count pass measured the exact saved candidate request under
the provisional settings. All 88 candidates were attempted once: 83 valid counts,
70 within the recorded public context allowance, 13 exceeding it, and five HTTP
400 responses with no count. Both SDK candidates fit; the normal fit pool has 68
candidates. No text was trimmed. HTTP failures remain unmeasured, not inferred
oversize or incorrect judgments. Public context fit is distinct from account
capacity, generation access and sufficient output allowance. Changes to the final
request require a new fit binding. The final pass adds nine count-only requests:
97 checked in total, 76 within limits, 14 exceeding limits and seven unavailable.
All 18 originally selected inputs fit. The additive amendment above verifies all
21 current inputs. No main assessment was collected during that count phase.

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

The harmful-source supplemental recovery extended the frame before main outcomes because the
initial accessible harmful corpus was too narrow. It is now closed with explicit
route-constrained acquisition, eligibility and nonselection decisions. All known
source gaps and unresolved labels remain in the sampling flow; source authenticity
was not relaxed to increase the sample.

The [Datadog archive](https://github.com/DataDog/malicious-software-packages-dataset/tree/72c723be547033c558244520524b117c8d71663b)
states that most samples were found by GuardDog. Independent incident reporting
and recovered signed originals do not remove this discovery/development overlap.
It is a validity threat, not a claim of independent blind baseline evaluation.
Report source strata and refrain from general performance claims.

### Sampling validity and coverage assessment (2026-11-17)

**Interpretation.** The intended domain is security review of existing npm
package updates. The operational sampling frame is the union of pinned historical,
recent-report and vendor-assisted recovery routes, not all malicious npm updates.
The analytic sample contains seven harmful group representatives and fourteen
contextual comparisons. Eligibility checks strengthen evidence quality; they do
not establish representativeness. N=21 is an allocation result, not a power-based
sample-size justification, and the harmful denominator remains G=7.

**Temporal boundaries.** Three harmful discovery routes must remain separate:

| Route | Recorded boundary | Selected harmful cases |
| --- | --- | --- |
| Historical research data | Pinned RAID 2025 release-pair archive, 46 listed pairs; not a 2025-only incident window | `ng-ui-library` |
| Recent OpenSSF screen | Reports published 2026-01-01 through 2026-11-13 UTC, non-withdrawn and with an explicit nonzero introduction boundary; 125 report rows | `@emilgroup/discount-sdk` |
| Supplemental report/archive recovery | Reports published 2024-01-01 through 2025-12-31 UTC, non-withdrawn with explicit affected versions or nonzero boundaries; 13,730 report leads, 588 package-level archive overlaps | `wrap-ansi`, `@react-native-aria/overlays`, `eslint-config-prettier`, `is`, `@nx/eslint` |

The recent triage recorded 13,888 in-window reports, but only the 125 nonzero-boundary
reports entered that screen; version-only reports were outside it, not established
non-updates. The recent and supplemental predicates differ. These routes therefore
do not constitute a uniform census of all reports through November 2026. The
2024-2025 window was the documented supplemental recovery boundary, not the
boundary of the entire study. The selected SDK route already includes a 2026
report (MAL-2026-2074, published 2026-03-22). Report publication, version addition
to a report, release date and incident date are separate facts.

Normal controls use the separately fixed release window [2025-11-13, 2026-11-14)
UTC. Controls are contemporary contextual contrasts, not necessarily contemporaneous
with the harmful updates. This temporal mismatch prevents a year-matched causal
interpretation. The source-route boundaries are reproducible but do not establish
that this is the latest or exhaustive incident sample.

**Source-supported coverage.** This is a descriptive, overlapping map of the
already selected cases, not a taxonomy used to choose cases or a new scoring rubric.
Each row also has its existing routine-update contrast in the roster. Entry labels
identify conditional source paths; no target execution or successful effect was
observed. The immutable source criteria retain the detailed qualifications.

| Harmful case | Entry and conditions | Supported behavior and evidence boundary | Legitimate comparison and mismatch |
| --- | --- | --- | --- |
| `wrap-ansi` | Import after dependency initialization; writable globals and browser/provider conditions | Obfuscated response/address and transaction-argument rewriting; completed transfers and address ownership unproved | `nock`: declared test response construction; Node/browser context differs and low-level hooks are in an uncollected dependency |
| `@react-native-aria/overlays` | Affected CommonJS import after local/dependency initialization | Concealed decoding chain connects remote transaction data to `node -e`; remote payload and successful effects unavailable | `esbuild`: declared installation/download machinery; entry and introduction timing differ |
| `@emilgroup/discount-sdk` | Install; Linux/user-service commands and later registry/credential conditions | Writes a service unit/payload, attempts enable/start, searches npm credentials and attempts account/package republication; short payload does not prove a functional backdoor, and registry authentication is not attacker-endpoint exfiltration | `@semantic-release/npm`: explicit project release, not account-wide rewriting or install-triggered publication |
| `is` | Postinstall, usable Function construction | Concealed literal function body constructed and invoked; inner effects excluded from frozen checkpoints; conditional receive/write/launch later verified | `ejs`: declared template execution; pre-existing capability and explicit invocation differ |
| `eslint-config-prettier` | Install; Windows and successful initialization | Concatenated command invokes shipped DLL through rundll32; dry-run does not guard that path; DLL semantics outside text scope | `dotenv`: legitimate external process use; not an equivalent native payload or activation context |
| `@nx/eslint` | Postinstall; later paths conditional on OS, tools, credentials and API results | Sensitive-data/inventory collection, delegated CLI discovery, conditional GitHub upload and shell-profile shutdown-command append; not proven immediate shutdown or persistent attacker control | `commander`: declared process delegation; authority and entry differ |
| `ng-ui-library` | Import/module path with browser, dependency and strict-mode prerequisites | Browser form/data collection and transmission path; universal reachability or successful sending unproved | `ky`: caller-selected request body and credential policy; not automatic DOM/cookie reading |

There are four install-entry and three import-entry harmful cases. Credential
collection, service/startup configuration changes, remote-code loading, obfuscation,
platform conditions and opaque-code boundaries are already represented. In
particular, treating credential collection or startup modification as wholly
missing would be incorrect. The earlier six broad functional labels hide these
overlapping behaviors; they are not six exhaustive or mutually exclusive classes.

The reviewed criteria do not establish coverage of ransomware/file encryption,
cryptomining, sustained remote command-and-control, or general build-artifact
injection. Unknown inner/DLL/remote effects cannot be counted as covered examples.
Transitive-only malicious implementation is not fully assessed by root-only inputs.
Typosquatting, dependency-confusion resolution and publisher-account compromise
mechanisms require other evidence and are outside the measured source-update task.
The absence of a documented checkpoint is a coverage limitation, not proof that
no selected opaque payload could implement that behavior.

**Discovery and acquisition overlap.** Five of seven harmful cases use the
supplemental route with DataDog archive correspondence, one originates in RAID
2025 and one in the recent OpenSSF screen. The five exact selected package/version
archive correspondences are recorded in the saved source-recovery crosswalk.
DataDog's statement that most of its samples were found by GuardDog creates a
collection-level ascertainment concern; it does not establish first discovery by
GuardDog for each individual selected case. The other two cases are not proven
independent of GuardDog or model training merely because their routes differ.
Signed-original recovery improves provenance, not discovery independence.

Report outcomes case by case with these source-route labels. Any route-stratified
summary is descriptive: 5/1/1 is too sparse for a persuasive independence-adjusted
performance claim. Do not label the remaining two cases a clean holdout, or pool
repetitions/claims as extra independent incidents. Published-case memorization
remains unmeasured. A genuinely independent detector benchmark would require a
separately documented discovery frame; no such extra frame is claimed here.

**Availability and scope selection.** Source retention, documented authenticity,
root-source visibility and full-input fit constrain selection. In particular,
manifest-only primary changes were excluded under the unchanged common-source
scope. This avoids mis-scoring unsupported GuardDog inputs but limits the question
to that scope; it does not measure end-to-end package-update security or eliminate
selection effects. Report unavailable/opaque/transitive and oversized cases, as
well as contrasts, rather than treating them as harmless or absent threats.

**Decision and permitted claims.** Retain the frozen 21 cases for a bounded,
within-case comparison of supported findings, false alerts and explanation/change
attribution. They support analysis of concrete failure modes, not npm-wide recall,
attack prevalence, exhaustive coverage or general method superiority. No new case
acquisition or main collection was performed for this descriptive assessment. Before
main collection, carry source-route reporting and these boundaries into the final
protocol. Any later coverage extension must first specify a missing in-scope
mechanism or independent discovery route, a bounded candidate frame and unchanged
eligibility checks; preserve this roster as the earlier frozen revision. Increasing
case count alone would not remove the identified biases.

Evidence: [current roster](studies/npm-review-v5-selected-cases-v2.json),
[recent triage](results/npm-review-v5-corpus-20261113/sampling-revision-20261114/recent-report-triage.json),
[report/archive crosswalk](results/npm-review-v5-corpus-20261113/public-report-frame-20261116/artifacts/source-recovery-crosswalk.json),
[selection closure](results/npm-review-v5-corpus-20261113/final-case-selection-20261116/frame-closure.json),
[SDK source criteria](results/npm-review-v5-corpus-20261113/archive-verification-20261114/recent-source-decisions.json),
and the per-case source-criteria references in the roster. Historical checkpoint
statuses describe their creation time; current eligibility is owned by the frozen
roster. This assessment does not rewrite those records or experimental inputs.

### Supplementary structured-report discovery and closure

The pinned OpenSSF snapshot uses UTC report-publication dates 2024-01-01 through
2025-12-31, with non-withdrawn explicit affected-version lists or nonzero version
boundaries. Publication date does not establish attack or release date. The
screen identifies 13,730 versioned report leads; 588 have package-level vendor
archive overlap, including 587 with literal version overlap. This is a documented
recovery frame, not an exhaustive npm incident sample. The full screen and the
588-package disposition crosswalk remain available in the selection artifacts.

The September/November worm-related subframe contains 527 package reports and
1,125 literal reported versions. Its official and alternate metadata checks are
complete; every version has a source/label/input or related-variant disposition.
Source-copy integrity, declared identity, original-release authenticity and
source-supported behavior remain separate tests. Signed integrity does not
certify authorization, safety, historical timing or every runtime effect.

Related Nx/September/November/December work buckets have an at-most-one primary
allocation constraint. ARIA, Debug/DuckDB, ESLint, is and the SDK republication
families retain their respective source/report dependence records. This is a
conservative known-dependence treatment, not proof of globally independent actors.
Higher-seed related variants do not require full unused eligibility review once a
smaller seeded eligible representative is established; record them as not selected,
not as passed cases or proven negative labels.

The global later-variant policy allows nonconsecutive same-major comparisons when
an authenticated, issue-specific supported predecessor predates the relevant first
reported affected release and the acquired head supports the scored mechanism.
Record skipped releases and missing source. Absence in the selected base/presence
in the selected head does not prove first introduction in that head. The four
previously open ARIA/ESLint temporal checks are now complete.

The final report must distinguish source-provenance exclusions, unresolved harmful
labels, scope exclusions, measured input overflow, unvalidated input fit and
unselected related variants. Preserve all failures and notices. No target code,
embedded endpoint or dependency runtime was executed. No source was repaired,
truncated or replaced by reconstructed/decoded code to gain eligibility.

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
blocking, missing contrasts, stale review metadata and outcome independence. The final
ledger now binds reviewed fields, eligibility and 161 counterpart decisions. A lowest rank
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
contrast cases, exact input feasibility and a completed development scoring workflow.
No measured human annotation throughput is used to justify N. It is not a census of all npm
attacks. [Lakens (2022)](https://doi.org/10.1525/collabra.33267) distinguishes
resource, precision and power justifications; the inference sought must determine
which is appropriate. Case selection and limits must be explicit; see
[Runeson and Hoest (2009)](https://doi.org/10.1007/s10664-008-9102-8).
Those sources do not prescribe 24 cases or this matching ratio.

Case selection records G/C/R and exact selected-input token counts. The timed
development exercise and output-setting validation are complete, and scoring,
generation and recovery settings were frozen before main outcomes. The exercise
reviewed 14 claims and four checkpoints on a small retained source pair; its elapsed
workflow time includes preparation and tool operations. It is not a representative
human scoring-rate estimate or a reason to cap the selected corpus. All 21 cases
remain committed. Large-case effort and output completion remain limitations to
report, not reasons to silently replace difficult cases or select successful results.

Do not stop, add or replace cases based on significance or observed detector quality.
Record unresolved assessments explicitly and narrow conclusions where evidence is
insufficient. The original source-frame coverage and imperfect matching limitations
remain. Financial execution safeguards stay separate from thesis variables.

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

The approved execution design is one LLM assessment for each of the 21 selected
cases, with no additional repetitions. The previous six-case/two-extra-call plan
was removed before any main outcomes because repeated-response stability is not a
research question in this bounded comparison. This change does not affect case
selection, source scope, checkpoint contents or the initial request bytes. Retries
for eligible failed attempts remain within the same condition; a completed answer
must not be regenerated. Do not claim response stability from a single assessment.

The [single-pass checkpoint](results/npm-review-v5-corpus-20261113/single-pass-20261117/CHECKPOINT.md)
supersedes the historical 33-condition execution proposal while retaining its
source/count evidence. The current schedule has 21 initial and zero repeat
conditions, with 42 baseline state scans for the same 21 paired cases.

### Source-bound main criteria and saved-output integration (2026-11-17)

The original private `main-criteria-20261117/manifest.json` pins all 21 converted
criteria. The current `single-pass-20261117/criteria-manifest.json` reuses the exact
same criterion files under `policies/npm-review-scoring-v5-single-pass.json`.
Only the execution/measurement scope changes; no source expectations are altered.
Each criterion retains the original source-record hash, bundle hash, file inventory,
required claim elements, exact source quotations, temporal relation, limitations,
allowed review actions and prospective method applicability. There are 16 risk
checkpoints across seven harmful cases. The 49 context items cover normal purpose,
temporal distinctions and evidential limits across all 21 cases.

All 16 risk mechanisms are in the declared common shipped-source scope. This does
not assert that GuardDog has a rule for every mechanism. Reporting a generic network
or process capability does not capture a connected security mechanism unless the
required elements are supported. A native payload or remote resource remains outside
the claim's evidence scope; a conditional static path is not observed execution.

The 49 context items are supplementary LLM-only diagnostics. Their denominator is
separate from risk coverage and they never penalize GuardDog for missing explanatory
prose or recommendations. Baseline findings are still assessed for source support
and unwarranted alerts, including normal cases. Do not pool 65 items into one
accuracy score or treat them as 65 independent cases. A normal case with no risk
checkpoints has undefined risk recall, not perfect recall.

The converter preserves source-level qualifications and resolves hash-only file
references into exact line quotations. Some minified or whole-file references are
broad; quote/hash verification alone does not establish that a quotation entails
a claim. Semantic judgments require explicit saved annotations. Neither independent
adjudication nor inter-rater agreement has been established by this software work.

The collection adapter has been tested with simulated complete, partial, refused,
rate-limited and unknown-outcome responses. It accepts only frozen exact requests,
uses no automatic retry and preserves failure metadata. Complete outputs are reused;
unknown outcomes cannot be resubmitted by this adapter. The subsequent frozen contract sets two attempts at most, no automatic retry,
a 16,384-token allowance and a 600-second timeout; unknown outcomes are not retried. Saved-output scoring rejects
partial answers, altered source/response quotations and incomplete checkpoint-element
mappings. Main and simulated packet purposes remain distinct. Host and offline Docker
both pass 34 integration tests, and independently verify 495 citation references.
This verifies software/provenance, not model performance or scoring capacity.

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
   relevant to input fit or truncation, not monetary expenditure. Each main case contributes one completed output; repeated-generation stability is
   not measured.

Scoring requires checking the source and explanations, not accepting an automatic
judge as truth. Keep evidence quotations, judgments and disagreements auditable.
The planning guidance allowed anonymized presentation, an independent subset
assessment or a delayed blinded rescore where feasible. None is documented as
completed in the present study; formatting also reveals method identity. The
current single annotation set is supported by source-linked rationales, preserved
corrections and internal consistency checks, with independent reliability left
unmeasured. An external expert is unavailable and is not a completion gate.
Do not report agreement statistics or represent the internal review as blinded.
Sensitivity analyses must retain unresolved labels and distinguish hypothetical
assignments from corrections to the official annotations.

Use paired case tables and distributions, not a single "AI wins" percentage.
Show strata and capability-scope breakdowns, package/campaign clustering, all
missingness, and failures with exact supporting evidence. For the frozen group-derived corpus of 21 pairs, prioritize descriptive estimates
and case-level disagreement.
Do not claim population prevalence or statistically powered superiority. A formal
paired test or confidence interval requires its assumptions and the small number
of independent groups to be stated; individual claims are not independent samples.

The development saved-output scorer now validates source/output hashes, exact
response quotations, source lines, explicit checkpoint mapping and recorded
scope. It calculates per-case risk/context capture, supported-alert precision,
unwarranted-alert burden, claim support and separate temporal accuracy from supplied
annotations. Unresolved labels retain counts and sensitivity bounds; missing or
pending assessments yield no quality score. A traceable citation is not automatic
entailment verification. A correct risk finding can coexist with an incorrect
temporal assertion, and capability-only GuardDog findings are not automatic false
positives. Common-scope paired quality requires both complete assessments.

Twenty-five offline tests and byte-identical direct/Compose reports validate this
single-initial-condition development path. All validation responses and scores
are synthetic; no main outcome or independent adjudication is implied. Actual
case/criteria freezing, main-collection binding and versioned adjudication
overlays remained pending at that checkpoint. Repetition analysis is now outside
the main study. Development cross-case
aggregation is now implemented as described below. See the
[scoring checkpoint](results/npm-review-v5-corpus-20261113/scoring-development-20261115/CHECKPOINT.md)
and [operational annotation contract](README.md#saved-output-scoring-development).

A roster-bound descriptive aggregator now validates multiple saved development
assessments and recomputes their metrics. The initial-case roster explicitly
includes unreported cases; it is not inferred from successful output files.
Configuration/policy mismatch, repeated identities or declared groups, changed
source/output bindings and missing declared artifacts fail validation. Acquisition
failure, unknown submission, unreported cases and pending scoring remain distinct.

The helper retains per-case results and stratum summaries. Defined case ratios
receive equal weight, with their denominator and case IDs reported; unresolved
bounds remain separate from confidence intervals. Common-scope paired differences
require both completed assessments; undefined values are not ties or evaluated
zeros. No statistical superiority or real-independence claim follows from these
descriptive calculations. Sixteen new checks bring scoring/analysis validation to
41 tests; the five-case demonstration and every score in it are synthetic. Direct
and Compose summaries are byte-identical. This does not freeze the corpus or
validate main-study analysis. See the
[analysis checkpoint](results/npm-review-v5-corpus-20261113/analysis-development-20261115/CHECKPOINT.md).

The historical synthetic repetition helper and receipts remain auditable development
work. They are not part of the current main protocol and require no further main
integration. No repeated real outputs were collected before this scope amendment.

### Main single-pass aggregation and annotation revisions (2026-11-18)

The current main adapter reconstructs scoring packets from the saved source bundle,
criterion set, execution contract and complete method outputs before recomputing
scores. The roster is bound to every scheduled single-pass case, not inferred from
successful files. Omitted/duplicate cases, changed configuration, invented packet
content and scores inconsistent with annotations fail verification.

The summary preserves all case identities and reports strata and discovery routes
separately. Acquisition status (including unknown submission), pending assessment,
undefined metrics and completed scores remain distinct. Missing answers do not
enter quality denominators as wrong answers. Defined case ratios receive equal
weight; risk capture, context coverage, support, temporal accuracy and alert burden
remain separate. Paired common-risk differences require complete assessments for
both methods and an applicable risk denominator. No superiority test, response
stability estimate or npm-population inference follows from these summaries.

Annotation revisions are append-only artifacts linking the parent and revised
annotations to the same packet, with a reason for each changed method. Parent and
revised metrics are recomputed when the chain is validated. This records corrections
without claiming an independent second rater or semantic validation by hash checks.
The scope and criterion set cannot be changed through this revision mechanism.

54 tests pass on host and offline Docker. All 21 real-case missing-output packets
also reconstruct and aggregate, with byte-identical host/Docker summaries. At that pre-collection checkpoint, no
actual model/detector results or quality scores existed; every quality ratio in
that validation was undefined. The complete main results below supersede that
historical availability status. The unknown-status mapping was corrected in the
current scorer; earlier validation artifacts remain unchanged. Software runtime
is not a measurement of reviewer scoring capacity. See the
[checkpoint](results/npm-review-v5-corpus-20261113/main-analysis-20261118/CHECKPOINT.md).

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
  and the fixed initial condition index (r0). Save complete outputs and attempt metadata incrementally;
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
The original development implementation below is historical; the current main
protocol was frozen on 2026-11-18 before the first main outcome. A development-only implementation now
validates input hashing, readable source/diff rendering, mock response handling and
saved-output summaries in network-disabled Docker. The expanded OpenAI suite now has 67 passing tests; direct Docker
and Compose generate identical input bundles on the recorded arm64 image. The API
adapter now reads a private read-only key file and is wired to a separate bounded
connection diagnostic; the source-pair generation runner remains mock-only. After the user
saved the key, one count request reported 19 input tokens and one generation to
gpt-6.1-sol/medium returned completed OK (19 input / 5 output tokens), without
retry. This verifies access for that fixed short request only. No research sources
were submitted. Full-case native fit, main scoring/collection and a GitHub-hosted
launch remain unvalidated. The earlier keyless checkpoint is preserved.

A separate development input-count preflight now binds the provider request to
the verified preparation manifest and a hashed, explicitly documented limits file.
It checks native input count against the input limit and input plus reserved
output against the context limit, without shortening input. It records a durable
started receipt before the single request; unavailable and unknown outcomes are
not fit measurements and are not retried automatically. Saved receipts can be
verified offline without a key. This path never generates a review or changes
case eligibility. Its 18 added tests use synthetic replies; the network-disabled
Compose verifier was also exercised. No new native count was collected. See the
[preflight implementation checkpoint](results/npm-review-v5-corpus-20261113/openai-preflight-20261115/CHECKPOINT.md).
The eventual main request/limits contract must be fixed before the actual fit
screen; development bundles and caller-supplied test limits cannot clear it.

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
or automatically published. Preserve licence declarations and embedded notices,
include the separate notice supplement and retain documented gaps when packaging
third-party data. University consultation is optional rather than a research gate;
this handling is not a determination of full redistribution compliance. The small synthetic development pair in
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
bounded empirical contribution, not proof of unprecedented methodology. The
completed results below characterize both useful findings and review limitations.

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

The additive case/control selection is complete: **G=7, C=7, R=7, N=21**.
The active ledger is
`results/npm-review-v5-corpus-20261113/legitimate-extension-20261117/selection-ledger.json`;
the portable frozen roster is `studies/npm-review-v5-selected-cases-v2.json`.
The original 161 counterpart reviews are retained, with 21 supplemental
gap/candidate reviews for the additive amendment. Existing assignments are unchanged.

The original v31 and all earlier source/provenance checkpoints remain immutable
preparation history. Their old pending statuses are superseded by the final
explicit dispositions, not by retrospective claims that unresolved source facts
became known. All selected pairs retain exact source/input/count bindings.

The local manuscript's evidence/coherence review is complete, recorded in
reporting-20261119/validation-v6.json. The frozen results and annotations are
unchanged. The remaining submission sequence is:

1. Complete any required personal management reflection from actual records and
   assemble the submission document, including declaration, student number and formatting.
2. Give markers access to the verified research-data release or submit the same
   data ZIP separately from the thesis. A private GitHub link alone is insufficient.
3. Supply the recording or arrange the live demonstration and complete submission.

All 21 single-pass responses and baseline pairs are complete and verified. Acquisition
completion does not establish detector performance. The
[complete assessment](results/npm-review-v5-corpus-20261113/main-scoring-20261118/FINAL_CHECKPOINT.md)
contains all 21 assessed cases (G=7, C=7, R=7), with no pending cases. Full shared
mechanism capture is 14/16 for the LLM and 0/16 for GuardDog, but GuardDog has
supported adverse alerts in four of seven harmful cases. The latter descriptive
count exposes useful partial findings; neither measure is binary classification
accuracy. Compound full-capture criteria can create a floor for concise rules.
The primary LLM context result remains 40/49. A 2026-11-24 post-hoc screen of
all 65 items excludes NG-T1's acquisition verification and NG-C2's separate
resolver verification from a supplementary denominator, yielding 40/47. Those
completed checks were not supplied to the model. Other compound items still
require details beyond useful related explanations. These are measurement limitations, not automatically false
risk reasoning. The extra is mechanism is now supported by a separate static verification; one
dependency-mediated baseline claim remains unresolved. Supplementary records do not alter the frozen denominator.
No independent adjudication or repeated-generation stability is established.
The development output check remains separate from main observations. No completed
condition should be regenerated or replaced based on its apparent quality.

## Manuscript evidence map

The local manuscript contains Abstract, Introduction, Related Work,
Methodology, Results, Discussion, Threats to Validity, Project Process, Conclusion
and References. Its evidence/coherence review is complete; final personal/front-matter and
submission preparation remain incomplete. Table M1 derives from the frozen case manifest; result tables and numeric
outcomes derive from
[summary-v5](results/npm-review-v5-corpus-20261113/main-scoring-20261118/summary-v5.json),
with exact claim/source links in the
[active annotation roster](results/npm-review-v5-corpus-20261113/main-scoring-20261118/analysis-roster-v5.json).
The [complete assessment](results/npm-review-v5-corpus-20261113/main-scoring-20261118/FINAL_CHECKPOINT.md)
preserves the original 21-case assessment; the later is verification and active v5
roster contain the current labels. The
[descriptive alert-presence record](results/npm-review-v5-corpus-20261113/main-scoring-20261118/descriptive-alert-presence-v1.json)
is supplementary and does not change primary endpoints. Protocol settings derive
from the [pre-outcome freeze](results/npm-review-v5-corpus-20261113/protocol-freeze-20261118/protocol.json).

Table R1 is restricted to the seven harmful cases because the 16 shared risk
checkpoints are applicable there. Table R2 uses all 21 cases. Table R3 describes saved collection metadata; Appendix A
reports all 21 cases in three tables (coverage, claims and alerts) and links their
active annotation revisions. The linked annotation
records preserve case-specific source paths, quoted lines, judgments and revisions;
the tables are not substitutes for those supporting records. The inspected
versions of all five related papers are identified in the reference list, rather
than assuming their published full texts are identical. The literature chapter
is a focused synthesis, not an exhaustive systematic search.

The Results chapter includes two worked scoring examples linked to the frozen
criteria and active annotations; these clarify existing scores without adding
observations. Word conversion is excluded at the user's request; the editable
report remains Markdown.

The local evidence/coherence review is complete. Remaining report work is any
required personal management reflection from actual records and preparation of
the submission document with its declaration, student number and final formatting.
A chapter-to-rubric check must distinguish a drafted section from demonstrated
assessment quality.
The local submission guide now provides a verified offline
reproduction procedure and demonstration outline. Both the current checkout and a
separate temporary copy reproduce the saved summary byte-for-byte. A private ZIP
revision 3 also passes the same check after extraction, adds the notice supplement
and current manuscript, and includes all 42 selected
archives and 338 candidate dispositions. The declared provenance supplement is
complete. That local ZIP includes the thesis and must not be uploaded to GitHub.
The separately scoped research-data release excludes manuscript and submission
materials; see [RESEARCH_DATA.md](RESEARCH_DATA.md). Report assembly and the
recorded or live demonstration remain separate submission tasks. Repository-relative
results links resolve after extracting the research-data release. GitHub access
follows the repository visibility; a private release does not establish public access.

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

| Report section / assessed criterion | Weight | Existing evidence to use | Review status and remaining work |
| --- | ---: | --- | --- |
| Introduction and specification | 5% | Draft background, aim, RQ1/RQ2, objectives and bounded contribution | Opening claims checked against the recorded outcomes; retain the bounded scope |
| Literature review | 15% | Draft synthesis of five close papers, threat-context sources and versioned references | Focused coverage and novelty boundaries checked against primary sources; evaluate any later substantive feedback |
| Methodology | 30% | Draft sampling/allocation, evidence scope, implementation, frozen execution, annotation, formulas and ethical handling | Annotation units, pairing and aggregation clarified; construct-validity limits retained |
| Results and discussion | 30% | All 21 cases assessed; integrated results, discussion and validity with verified tables | Tables and main numbers checked; partial alerts and uncertainty retained without changing scores |
| Conclusion | 5% | Draft answers to both research questions and a bounded contribution statement | Conclusion aligned with introduction and results; general detection and reviewer benefit remain unestablished |
| Structure and presentation | 10% | Research design, provenance and case-level evidence | Chapter structure, references, appendix rows and links checked; final submission layout and video/live demonstration remain |
| Quality of management | 5% | Draft project-process account grounded in implementation decisions and validation records | Add any required personal reflection and actual supervisor/feedback evidence; do not infer these from commits |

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

## Post-collection scoring audit (2026-11-24)

The historical v4 aggregate corrected @nx/eslint X5: the answer's nonempty raw stdout
condition agrees with the UTF-8 source check. The earlier trim/Buffer rationale
was a scoring error. Claim totals are 237 supported, 2 contradicted and 1
unresolved for the LLM; GuardDog remains 35/24/1. The 300-group consistency review
and mechanical reconstruction do not establish independent agreement.
The [audit](results/npm-review-v5-corpus-20261113/scoring-audit-20261124/CHECKPOINT.md)
records the correction, all 65 eligibility decisions and unchanged primary counts.
The 40/47 sensitivity analysis is retrospective; original criteria and results
remain available. No case, model output or baseline scan was regenerated.


## Final interpretation and reliability clarification (2026-11-30)

Supported adverse-alert presence is reported symmetrically: LLM 7/7 harmful
cases, GuardDog 4/7. This remains a post-hoc descriptive summary, separate from
the frozen all-elements checkpoint measure (14/16 and 0/16), and is not binary
classification recall. The local report now lists all 16 unchanged checkpoint
definitions. Output granularity and single-set semantic annotation remain
limitations; computational reproduction does not establish independent agreement.

The [interpretation-sensitivity record](studies/npm-review-v5-interpretation-sensitivity-20261130.json)
varied only the behavioral label of the borderline ora O7 group against the
then-active v4 aggregate. Retaining
contradicted gives 237/2/0/1; treating it as unresolved gives 237/1/0/2; treating
it as supported gives 238/1/0/1 (supported/contradicted/unsupported/unresolved).
These hypothetical assignments leave primary mechanism and context counts
unchanged. They do not replace annotations, measure inter-rater agreement or
bound undiscovered errors. All original evidence and the v2 archive remain
unchanged; this supplementary calculation is recorded separately in the repository.


## Supplementary model extension (2026-11-30)

A separately frozen extension evaluates GPT-6.2 Sol on all 21 original cases at
medium reasoning with the unchanged 16,384-token output allowance. The serialized
request differs only in model identifier; input, instructions, aliases, source
scope and frozen criteria are preserved. All exact new-model inputs passed native
count validation. Original GPT-6.1 Sol results and saved GuardDog scans remain intact.
The [extension record](studies/npm-review-v5-model-extension-20261130.json) binds
the plan, protocol and collection contract. One complete answer per case is
scheduled, with no automatic retry, uncertain-outcome resend or replacement of
a completed answer. Incomplete outputs are not scored. New answers require new
source-linked annotations under the same criteria; old LLM judgments are not reused.

Report paired case-level improvements, regressions, omissions and unresolved
claims. Retain 16 risk and 49 context items, with the previously documented
47-item context sensitivity separate. The extension is designed after seeing the
primary results; it is not part of the original prospective experiment. One output
per model does not separate model differences from generation variation. Provider
execution date and GPT-6.2's documented internal placement of top-level instructions
also differ. Neither a weights-only causal effect nor broad cross-family
generalization is claimed. Monetary execution controls remain outside the thesis.


### Supplementary assessment outcome

All 21 new responses are assessed against the unchanged criteria and original
source. Fixed risk capture remains 14/16, with identical item decisions. Context
capture is 36/49 (previously defined availability sensitivity 36/47), compared
with 40/49 (40/47) originally. Four compound context items are now incomplete:
WA-C2, OVERLAYS-C2, NXE-C1 and NG-C1. The last includes a contradicted description
of a prefetch link as a stylesheet. A correct form-action branch independently
satisfies NG-R1. Both models have supported adverse alerts in all seven harmful
cases; this is separate from complete-mechanism capture.

After the additional is verification, response-specific claim groups are 176
supported, one contradicted and none unresolved. These 177 groups are not
paired observations of the original 240 groups; segmentation and expressed scope
differ. The extension's per-case determinate support mean is 99.60%, with
both unresolved-label sensitivity extremes equal to 99.60%, not a confidence interval or proof of
model improvement. The old ECP/ora wording problems are not repeated, while
context omissions persist or increase. Extra source-supported concerns are
recorded in a separate adjudication overlay without changing frozen denominators.

Use the active roster-v3, summary-v4 and shared is-audit comparison pins in the extension status record. All
packets and scores reconstruct offline; GuardDog annotations and primary results
are unchanged. One annotation set is internally checked, without independent
agreement. The private manuscript and data supplement report this as exploratory
model-version evidence rather than a replacement primary experiment.


### Earlier internal comparison recheck

The [paired recheck](studies/npm-review-v5-model-extension-recheck-20261130.json)
retained all fixed risk/context decisions and the then-current 175/1/0/1 behavioral counts.
It corrects the is extra mechanism's temporal status to unresolved, matching the
same uncertainty in the original assessment. At that stage temporal counts were 149
supported and one unresolved, not 150 supported, in extension roster-v2/summary-v3; earlier artifacts remain immutable history. This targeted internal
review does not establish independent annotation reliability.


### Additional static verification of is

The [source audit](studies/npm-review-v5-is-mechanism-audit-20261130.json) now
resolves the conditional message/JSON/base64/outputFile/spawn chain from the same
saved source. Argument flow and returned-path reuse, not API names alone, support
the interpretation. No target code or callback was run and no connection, write
or process success is established. One existing group per model changes from
unresolved to supported, including temporal attribution: primary 238/2/0/0 and
supplementary 176/1/0/0. Temporal counts are 185 and 150 supported respectively.
The fixed 14/16 risk and 40/49 versus 36/49 context comparison is unchanged.
The original extension freeze still references the historical primary summary-v4;
the audit comparison explicitly aligns current primary-v5 and extension-v4 scores.
No criterion or model output was changed. GuardDog's rc judgment remains unresolved.
The ora label-sensitivity overlay on current counts gives 238/2/0/0 retained,
238/1/0/1 ambiguous, and 239/1/0/0 narrowly supported; these are hypothetical only.
