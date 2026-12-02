# Development and implementation reference

For completed results and current status, start with [README.md](README.md).
The study is complete; no command on this page is a pending execution task.
This page retains implementation commands and dated preparation checks previously
listed there. Test counts describe those checkpoints, not a new validation run or
research performance. Historical missing-output checks and development drafts do
not indicate uncollected or unscored main cases. All 21 primary and 21 supplementary
answers have been assessed; no collection or annotation batch remains.

Paths beginning `results/` refer to files inside the extracted
[research-data-v3 archive](RESEARCH_DATA.md), not files browsable in the GitHub tree.
Some development-only receipts are excluded from that archive. See the
[authoritative artifact index](RESEARCH_DATA.md#authoritative-artifact-index)
for the frozen policy and current analyses. API commands below are implementation
references, not steps needed to reproduce saved results; use `REPRODUCE.py` for that.

## Selected-study binding

The [offline binding helper](scripts/npm_review_study_binding.py) prepares and
verifies all selected cases without API access or target execution. The
checkpoint (`results/npm-review-v5-corpus-20261113/main-binding-20261117/CHECKPOINT.md`)
and its validation.json bind 21 exact source-only requests, 42 original baseline
state directories and 21 private scoring workbenches. All saved count receipts
were rechecked against current limits without new requests. Input bytes and the
frozen roster are unchanged. Host and network-disabled Docker each pass 18 tests;
the Docker binding reproduces on the host.

The current execution schedule is **21 cases, one LLM assessment per case**.
The earlier six-case repetition proposal was removed at the user's request before
main outcomes. The historical binding remains evidence of source/request checks;
its repeat conditions are superseded by the
single-pass schedule (`results/npm-review-v5-corpus-20261113/single-pass-20261117/schedule.json`).
Use [npm_review_single_pass.py](scripts/npm_review_single_pass.py) to verify that
schedule. Its requests are byte-identical to the original 21 initial inputs.
The main collector rejects nonzero repetition indices. Failed-call recovery stays
within the same condition and cannot regenerate a completed answer.

The comparison covers detected findings, errors and explanatory grounding in this
one execution per case. It does not estimate response stability or expected quality
across repeated generations. GuardDog still receives both base and head sources:
42 state scans for 21 case comparisons, not 42 independent cases.

`prepared/requests/` contains model inputs only. `prepared/scoring/` and binding.json
contain private criteria and labels and must not be submitted to either method.
Workbenches index existing evidence and remain immutable. They have now been
converted into a separate main criterion set, described below. The binding helper
itself cannot collect or score results; the separate current execution protocol is frozen.
Use [the offline Compose configuration](compose.npm-review-study-binding.yaml)
with an existing absolute `NPM_REVIEW_BINDING_OUTPUT`, the pinned Python image and
UID/GID settings. To verify the saved preparation:

```bash
docker compose --env-file /dev/null -f compose.npm-review-study-binding.yaml run --rm --no-deps binding verify --root /evaluation --directory /output/prepared --expected 751bf0c4a72853635e94c6e2a1ba27f18811feb6871e04d53b9a699fecdc7358
```

## Main criteria and collection integration

The integration checkpoint (`results/npm-review-v5-corpus-20261113/main-integration-20261117/CHECKPOINT.md`)
records 21 converted source criteria: **16 risk checkpoints and 49 supplementary
LLM context items**. All 495 citation references match the saved source text.
Original source records, source inventories and exact request bytes remain bound.
Citation matching validates provenance, not semantic entailment or reviewer agreement.

[Collection](scripts/npm_review_main_collection.py) sends one frozen source-only
request per condition through the existing OpenAI transport. It journals failures,
requires an explicit reason for a permitted retry, never resends completed conditions
and refuses uncertain-outcome retries. Incomplete/refused responses retain failure
metadata but are not saved as answers or scored. No live main request had been made at this integration checkpoint; main collection and scoring subsequently completed.

[Scoring](scripts/npm_review_main_scoring.py) consumes verified saved outputs and
explicit annotations. Shared risk coverage is separate from LLM context, grounding,
change attribution and review actions. GuardDog receives no prose/action penalty;
missing outputs have null metrics and zero denominators remain undefined. Synthetic
fixtures are marked as simulations and are not research findings.

Host and network-disabled Docker each pass 34 collection/scoring tests; the 18
binding regression tests also pass. Docker and host reproduce the same 21-case
criterion validation. All 21 actual bundles also pass scoring-packet preparation;
the current 21-condition schedule validates and missing answers retain null scores.
The single-pass validation (`results/npm-review-v5-corpus-20261113/single-pass-20261117/validation.json`)
passes 40 tests on host and Docker and preserves the criterion contents under the
[pre-freeze development policy](policies/npm-review-scoring-v5-single-pass.json).
The [offline Compose file](compose.npm-review-main-validation.yaml)
mounts no credentials. With the pinned Python image and UID/GID variables set:

```bash
docker compose --env-file /dev/null -f compose.npm-review-main-validation.yaml run --rm --no-deps tests
```

The development response/annotation exercise and output-setting validation are
complete. The current frozen protocol retains the 16,384-token allowance and all
21 cases. This does not guarantee complete outputs on every large input or estimate
human review throughput. No main criterion or prompt was tuned using outcomes.

## Main aggregation and annotation revisions

The 2026-11-18 checkpoint (`results/npm-review-v5-corpus-20261113/main-analysis-20261118/CHECKPOINT.md`)
connects all 21 single-pass cases to [saved-output aggregation](scripts/npm_review_main_analysis.py).
The roster includes every scheduled case, including unreported results. Before
aggregation, each supplied packet is reconstructed from the frozen source bundle,
criterion set, collection contract and saved method outputs. Every supplied score
is recomputed from its annotation. Rehashing an invented packet or altered score
cannot make it eligible for aggregation.

Reports retain case-level results, strata and source-route summaries. Missing,
unknown and pending assessments remain separate; undefined ratios are not zeros.
Defined case ratios receive equal case weight. Paired risk differences require
both methods to be acquired and assessed on the same applicable checkpoints.
LLM context and review-action metrics remain separate from common risk capture.

The `revise` action creates a new annotation, score and revision receipt with reasons
for changed methods; it never overwrites the parent. Aggregation verifies the chain
and recomputes its before/after metrics. This is an auditable annotation revision,
not evidence of independent adjudication or reviewer agreement. The commands
`prepare`, `aggregate` and `revise` expose their arguments with `--help`.

**54 tests pass on host and network-disabled Docker.** All 21 actual cases pass
packet reconstruction and aggregation; host/Docker summaries are byte-identical.
These are missing-output checks, not experiment results: every quality metric is
undefined; no main response had been collected at that checkpoint and no target was executed.
The collector-to-scorer mapping now preserves an unknown transport outcome as
`unknown`, rather than grouping it with unavailable output. Original receipts and
older scoring packets remain historical; new packets record the corrected code.

For Docker aggregation, set `NPM_REVIEW_ANALYSIS_OUTPUT` to an existing directory
and run the `analysis` service in `compose.npm-review-main-validation.yaml`.
It has no network or API credential mount. The subsequent development exercise and protocol freeze are recorded below; no
human annotation-rate estimate is inferred.

## Frozen execution and completed main collection

The output validation (`results/npm-review-v5-corpus-20261113/output-validation-20261118/CHECKPOINT.md`)
used the retained six-file development pair, not a selected case. One real API
request completed with 1,088 input and 485 output tokens under the exact proposed
model/prompt/settings and a 16,384 output allowance. Four source expectations were
written before the request; 14 answer claims and four checkpoints then passed the
saved-annotation scoring workflow. Its approximately 107-second elapsed workflow
is not a human labor estimate or a capacity estimate for large cases. No main-case
accuracy claim follows from this exercise. 60 host/Docker tests pass.

The frozen contract (`results/npm-review-v5-corpus-20261113/protocol-freeze-20261118/collection-contract.json`)
uses gpt-6.1-sol, medium reasoning, 16,384 output tokens, one case at a time and a
600-second timeout. Each case permits at most two attempts: no automatic retry,
an explicit reason for eligible failures, no unknown-outcome retry and no regeneration
of a completed answer. Partial answers are not stored as answers or scored. Settings,
criteria and source scope remain fixed after main outcomes.

GuardDog 3.2.0 uses the pinned unchanged 55-rule image, the package root as scan
root, Docker isolation, no network, and a 300-second timeout per state. Both states
are scanned once per case. No target package code is installed or executed.
The [collection Compose file](compose.npm-review-main-collection.yaml) mounts only
code, the frozen contract, source-only requests, an output parent and the read-only
API key. Criteria and baseline results are not mounted into that container.

All 21 cases now have one complete LLM answer and complete baseline base/head
outputs. Each case passed collection verification, scoring-packet reconstruction
and inclusion in the complete 21-case roster. All 21 cases (G=7, C=7, R=7) are now
assessed for both methods. The active analysis-roster-v5/summary-v5 reconstruct all
packets, retaining earlier corrections and the new is mechanism verification.
LLM claim groups now number 238 supported, 2 contradicted and none unresolved; prior aggregates remain available. Original
outputs and frozen criteria are unchanged. The LLM fully captures 14/16 shared
mechanism checkpoints; GuardDog fully captures 0/16 but provides supported adverse
alerts in four of seven harmful cases. These are different measures: zero full
mechanism capture does not mean no useful warning or zero case detection. LLM
context coverage is 40/49. A separately labelled post-hoc input-availability
analysis excludes two items requiring unsupplied verification and gives 40/47.
This does not replace the primary measure or remove compound-item limitations. One baseline claim group remains unresolved. The
current assessment and audit (`results/npm-review-v5-corpus-20261113/is-mechanism-audit-20261130/CHECKPOINT.md`)
records all counts, source-conflicting claims, uncertainty and sampling limits.
The research design, scoring criteria and evidence map remain in
[EVALUATION_EXPECTATIONS.md](EVALUATION_EXPECTATIONS.md). No case collection or
annotation batch remains. Do not regenerate completed conditions.

## Research data and reproduction

[RESEARCH_DATA.md](RESEARCH_DATA.md) describes the GitHub research-data release,
including all 42 selected source archives, the 338 candidate dispositions, frozen
conditions, saved outputs, annotations and the offline reconstruction procedure.
The thesis, submission guide and their snapshots are excluded from that release.
Original experimental artifacts and earlier annotations are preserved; corrected
judgments are recorded in append-only revisions.

The [notice supplement](notices/README.md) preserves original declarations and
includes separately labelled ISC/Unlicense reference texts. Missing package-specific
notices remain disclosed; no owner/year was invented.

## OpenAI development and connection environment

The key is now stored outside the repository and read through a private read-only
mount. **The bounded API connection check succeeded**: one input-count request
reported 19 tokens; one generation request returned completed `OK`, with usage
19 input / 5 output tokens. There was no retry. This is a connection diagnostic,
not a main-study answer or full-case input-fit test. The subsequent frozen
21-case selection is described in the [current README](README.md#current-status).

- [Development runner](scripts/npm_review_openai.py): prepares readable base/head
  files, line citations and ordinary diffs; freezes inputs/settings with SHA-256;
  rejects modified bundles and records separate mock attempts. Partial/refused
  answers are not saved as scored text; failure metadata is retained. Recovery is
  explicit, bounded and never resends a complete condition.
- [API adapter](scripts/npm_review_openai_transport.py): implements fixed-origin
  Responses and native input-count HTTP requests, key validation, safe diagnostics,
  no redirects or implicit retries, and separate input/context limit checks.
  It accepts an owner-only key file via `OPENAI_API_KEY_FILE` (or one explicit
  environment credential; configuring both is rejected). It is connected to the
  separate diagnostic CLI and explicit development input-count preflight; the
  source-pair generation runner remains mock-only.
- [Docker Compose](compose.npm-review-openai.yaml): runs as a non-root user with
  no network, read-only code/root filesystem and no API credentials. It uses a
  locally available immutable image; no package installation or image pull occurs.
- [Offline lifecycle check](scripts/check_npm_review_openai.py): creates inert
  synthetic text, then exercises preparation, incomplete-output rejection,
  recovery, completed-condition resume and saved-output summarization. It does
  not install, import, build or execute the synthetic package.

Validation: **67 tests pass**, including 18 prepared-input preflight checks. Direct Docker and Docker Compose produce the same
prepared bundle hash on the verified Linux arm64 image. Mock output/usage is
synthetic and cannot be reported as model results or native input measurements.
The later real diagnostic verifies access only for its short fixed request; it
does not validate a GitHub Actions launch or the eventual source-pair requests.
Receipts and implementation snapshots are in the preserved
keyless checkpoint (`results/npm-review-v5-corpus-20261113/openai-offline-20261115/CHECKPOINT.md`)
and the connection checkpoint (`results/npm-review-v5-corpus-20261113/openai-connection-20261115/CHECKPOINT.md`).

Run from this repository, using a new output subdirectory on each exercise:

```bash
mkdir -p results/openai-development/inputs results/openai-development/outputs
export NPM_REVIEW_PYTHON_IMAGE=sha256:233de06753d30d120b1a3ce359d8d3be8bda78524cd8f520c99883bfe33964cf
export NPM_REVIEW_UID="$(id -u)" NPM_REVIEW_GID="$(id -g)"
export NPM_REVIEW_DEVELOPMENT_INPUT="$PWD/results/openai-development/inputs"
export NPM_REVIEW_DEVELOPMENT_OUTPUT="$PWD/results/openai-development/outputs"
docker compose --env-file /dev/null -f compose.npm-review-openai.yaml config --quiet
docker compose --env-file /dev/null -f compose.npm-review-openai.yaml run --rm --no-deps tests
docker compose --env-file /dev/null -f compose.npm-review-openai.yaml run --rm --no-deps development-check --output /output/check-001
```

The image ID identifies the locally verified Python 3.11 image, not a universally
available image on every host. A different host must verify and record its own
immutable image/architecture before claiming equivalent execution. The runner
also has `prepare-development`, `verify`, `collect-mock` and `summarize` commands
through the `offline` service. Supply the preparation receipt's bundle hash when
verifying/collecting; do not recompute a trusted hash from changed data.

The development renderer retains every readable UTF-8 file in the supplied
directories; non-text content is explicitly marked omitted with hashes. Its
64 MiB per-state limit fails rather than trimming. This is not final common-scope
selection or blinding, and it must not be used to submit the unselected corpus.
The sample's 4,096 output-token allowance and three-attempt ceiling are development
settings only. Those historical development defaults are superseded by the frozen single-pass
main contract above; do not use them for main collection.

### Prepared-input count preflight

The [preflight CLI](scripts/npm_review_openai_preflight.py) can send the exact
`token-request.json` from a verified development bundle to the input-count endpoint.
It does not generate an assessment. The separately recorded output allowance is
included when checking the combined context limit; the input limit is checked
independently. Nothing is shortened to make it fit.

Provide a limits JSON file with exactly `schema_version` (1), `model`, positive
integer `input_limit` and `context_limit`, and a nonempty `reference` identifying
the source of those limits. The model must match the prepared request. Supply
the previously recorded SHA-256 values of both the preparation manifest and the
limits file. These are caller-supplied limits, not automatically verified provider
capacity. Main limits, source scope and settings were subsequently specified
in the separate frozen protocol. Do not use synthetic test limits for actual cases.

The separate [preflight Compose configuration](compose.npm-review-openai-preflight.yaml)
mounts the prepared bundle and limits read-only. Its `verify` service has no key,
no network and a read-only receipt mount. Set `NPM_REVIEW_PREFLIGHT_BUNDLE`,
`NPM_REVIEW_PREFLIGHT_LIMITS` and `NPM_REVIEW_PREFLIGHT_OUTPUT` to existing absolute
paths (the output path is a parent directory). Use the immutable image and UID/GID
variables above. With `BUNDLE_SHA256` and `LIMITS_SHA256` from trusted preparation:

```bash
# Offline: inspect a previously saved receipt, including an interrupted attempt.
docker compose --env-file /dev/null -f compose.npm-review-openai-preflight.yaml run --rm --no-deps verify verify --bundle /bundle --bundle-sha256 "$BUNDLE_SHA256" --limits /limits.json --limits-sha256 "$LIMITS_SHA256" --output /output/count-001
```

For an intentionally authorized development count, configure the private key path
as above and use the `input-count` service with action `count`, the same arguments
and `--allow-api`, under `--profile api`. This sends the whole prepared input and
makes at most one count request. It requires a new receipt directory. Existing,
failed and interrupted directories are never resent or overwritten automatically;
an interrupted submission remains unknown. The mock generation policy in the
development bundle is unchanged; this separate opt-in is count-only.

The earlier development validation checkpoint (`results/npm-review-v5-corpus-20261113/openai-preflight-20261115/CHECKPOINT.md`)
uses synthetic replies in network-disabled Docker. It verifies exact-input
binding, independent limits, failure handling, no automatic resubmission and
offline Compose receipt verification. **No new API request or real native token
measurement was made in that development checkpoint.** A successful count establishes fit only
for that exact request under the recorded limits, not generation access, corpus
eligibility or main-protocol readiness. The subsequent count checks (104 attempts including the additive extension) and
21-case selection above supersede its historical pending gate counts.

### Private credential and bounded connection check

The credential is stored at `~/.config/ai-supply-chain-eval/openai-api-key`, with
directory mode 700 and file mode 600. Keep the key out of chat, source code,
repository `.env` files and run artifacts. Docker receives only a path to a
read-only file; the credential value is not an environment entry. The services
run with the host user's UID/GID so the private file stays readable without
broadening its permissions. The existing offline services do not mount this file.

Use the separate [API Compose configuration](compose.npm-review-openai-api.yaml):

```bash
export NPM_REVIEW_PYTHON_IMAGE=sha256:233de06753d30d120b1a3ce359d8d3be8bda78524cd8f520c99883bfe33964cf
export NPM_REVIEW_UID="$(id -u)" NPM_REVIEW_GID="$(id -g)"
export NPM_REVIEW_OPENAI_KEY_FILE="$HOME/.config/ai-supply-chain-eval/openai-api-key"
export NPM_REVIEW_API_OUTPUT="$PWD/results/openai-connection"
mkdir -p "$NPM_REVIEW_API_OUTPUT"
# Reads and validates the key locally; networking is disabled.
docker compose --env-file /dev/null -f compose.npm-review-openai-api.yaml run --rm --no-deps credential-check
```

The following command makes actual API requests. The completed diagnostic is
already saved, so another run is unnecessary unless investigating a new issue.
It requires a new output subdirectory and explicit `--allow-api`; existing runs
are never overwritten or retried automatically.

```bash
docker compose --env-file /dev/null -f compose.npm-review-openai-api.yaml --profile api run --rm --no-deps connection-check --output /output/check-001 --allow-api
```

[The diagnostic](scripts/check_openai_connection.py) accepts no corpus paths or
arbitrary prompts. It sends a fixed short request, counts its native input tokens,
then makes at most one generation request with a 512-token output allowance.
Count failure, a diagnostic count above 1,024, or an uncertain transport result
stops the sequence. Those bounds are diagnostic controls, not model limits or
main-study settings. Partial/refused answers are not saved as completed text.
Provider request IDs, input count, response status, usage and implementation
hashes are recorded. Unknown outcomes are retained without an automatic retry.

## Independent GuardDog baseline preparation

Upstream pin: `e5271b716a8e2d1fa80a9b24ae9932b91d4ae51f` (3.2.0).
A local immutable-image collector is implemented in
[scripts/run_guarddog_pair.py](scripts/run_guarddog_pair.py). It scans both
states independently and records hashes and raw reports; it does not invent
semantic changes from rule-match differences. No API key is required.

For the verified local feasibility image, the command is:

```bash
python3 scripts/run_guarddog_pair.py \
  --base tests/data/guarddog-smoke/base \
  --head tests/data/guarddog-smoke/head \
  --image sha256:c3a5a9139dbb6bb1d1cb5ed4d32eabf90a2ea3420f04b29138ee62d9ba82ee3e \
  --isolation docker \
  --output results/guarddog-development-new-run
```

This image ID is local to the validated build, not a public registry identifier.
The stdlib-only launcher invokes Docker; it installs no host dependencies. Output
must be a new directory. `kernel` is the default isolation profile; `docker` is
explicit because the host's Docker kernel does not support GuardDog's internal
sandbox. Both profiles disable container networking and target execution. No
automatic downgrade occurs. Source-only scanning still attempts metadata cache
refresh at startup; blocked attempts are retained in stderr, not hidden.

Rebuild instructions and captured dependency versions are in
[docker/guarddog.Dockerfile](docker/guarddog.Dockerfile) and
[docker/guarddog-constraints.txt](docker/guarddog-constraints.txt). A rebuilt image
must have its own ID recorded. The current protocol pins the verified local image;
it identifies the main-study environment. Run wrapper checks with:

```bash
python3 -m unittest discover -s tests/guarddog -v
```

## Saved-output scoring development

[npm_review_scoring.py](scripts/npm_review_scoring.py) imports saved outputs without
calling a model or scanner. `prepare-development` verifies the prepared source
bundle, pinned criteria/policy files, complete LLM answer integrity and GuardDog's
base/head inventories/report hashes. It writes `packet.json` and a pending
`annotation-template.json`; no correct/incorrect judgments are filled in automatically.
Missing or failed collection is retained as unavailable/unknown, not an empty
negative prediction. The first completed LLM attempt is retained with its failure
history; a retry does not add a case.

The input criteria must be explicitly authored **development** criteria with
`purpose: development_only`, a `case` containing the scoring policy's case fields,
and `checkpoints`. Each checkpoint has the policy's fields plus `kind` and
`applicability` for both methods (an `applicable` boolean and a `rationale`).
`archive_and_file_hashes.files` must map both states' complete paths to their hashes.
The existing bulk candidate criteria are not silently converted to this contract.
Main criteria and pre-outcome binding were pending at this development checkpoint; the later frozen protocol supersedes that preparation status.

`score-development` accepts a packet and a separately saved annotation file with
their recorded SHA-256 values. It validates exact response quotations and source
citations before calculating per-case metrics:

| Annotation component | Required operational record |
| --- | --- |
| Claims | Policy claim fields; `response_location` with document ID and zero-based start/end character offsets (end exclusive); separate `temporal_status` |
| Source citations | `state`, relative `path`, file `sha256`, one-based inclusive `line_start`/`line_end`, and `quote` matching those lines joined with newlines |
| Findings | `finding_id`, `deduplication_group`, `role`, `support_status`, referenced `claim_ids`, rationale and a reason for unresolved judgments |
| Coverage | Every `checkpoint_id`, status, rationale and `element_claim_ids` mapping each required element to supported claim IDs when captured |
| Review action | Status, referenced claim IDs and rationale; explicit `not_applicable` when absent, including GuardDog |

LLM quotation offsets refer to the verified `answer` text; GuardDog offsets refer
to the unchanged `base` or `head` JSON report text in the packet. Supplied labels
and mappings require source-based judgment: byte/line validation is not a semantic
judge or proof that every claim was annotated. Conflicting duplicate judgments
are rejected. Marking a method `pending` withholds all quality metrics, including
when draft annotations have been started. No independent adjudication is claimed.

Risk capture and normal-context coverage have separate denominators. Claim support,
adverse-alert precision, temporal correctness and review action remain distinct.
Unresolved labels retain counts and sensitivity bounds; zero denominators produce
`null`. Capability observations do not automatically become adverse alerts.
Missing GuardDog explanation/action fields receive no invented penalty. Paired
quality is reported only when both methods are acquired and fully assessed, on
their common risk scope; availability remains visible for both methods.

Run the [offline Compose services](compose.npm-review-scoring.yaml) with the immutable
image and UID/GID variables documented above. `tests` requires no workspace or key:

```bash
docker compose --env-file /dev/null -f compose.npm-review-scoring.yaml run --rm --no-deps tests
```

For `scoring`, set `NPM_REVIEW_SCORING_INPUT` and `NPM_REVIEW_SCORING_OUTPUT` to
existing absolute input/output parent directories. The input mount is read-only;
use `/input/...` and `/output/...` in CLI arguments. `prepare-development` requires
`--bundle`, `--bundle-sha256`, `--criteria`, `--criteria-sha256`, `--policy`,
`--policy-sha256` and a new `--output` directory. Optional `--llm-run` imports a
saved mock run; `--guarddog-run` requires `--guarddog-manifest-sha256`. Absent runs
remain missing. Copy and complete the annotation template separately, retaining
the packet hash. For scoring:

```bash
docker compose --env-file /dev/null -f compose.npm-review-scoring.yaml run --rm --no-deps scoring score-development --packet /input/scoring/packet.json --packet-sha256 "$PACKET_SHA256" --annotation /input/annotation.json --annotation-sha256 "$ANNOTATION_SHA256" --output /output/report-001.json
```

Outputs are created exclusively; prior scores and raw outputs are not overwritten.
**56 scoring/analysis tests pass** (25 per-case, 16 cross-case and 15 repetition checks).
Direct Docker/Compose reports match byte for byte.
The development checkpoint (`results/npm-review-v5-corpus-20261113/scoring-development-20261115/CHECKPOINT.md`)
contains a synthetic packet/annotation example and validation receipts. Its
numbers are test data, not model/detector performance. The implementation handles
one initial condition. The cross-case helper below aggregates those records;
the historical repeat helper is excluded from the current study. Adjudication overlays
remain unimplemented. The initial scorer still rejects main criteria and nonzero
repetition indices. Main-case scoring and the source-selection queue remain unchanged.

### Cross-case descriptive aggregation

[npm_review_analysis.py](scripts/npm_review_analysis.py) reads an explicit pinned
development roster, revalidates each available case against its prepared input,
and recomputes its scores from the packet and annotations. It checks that LLM
settings, GuardDog image/profile/isolation and the scoring policy agree with the
roster. It rejects duplicate case IDs, package/version pairs and declared groups.
Declared group uniqueness does not prove real independence or close case eligibility.

The roster has `schema_version: 1`, `purpose: development_only`, `repetition: 0`,
`policy_sha256`, `llm_configuration_sha256`, `guarddog_configuration_sha256` and
`cases`. The LLM configuration hash covers canonical JSON containing
`request_settings` (all prepared request fields except input) and `max_attempts`.
The GuardDog configuration hash covers `image_id`, `profile` and `isolation`.
These bind declared configurations; they do not establish prospective main freeze.

Each case declares `case_id`, `stratum`, `campaign_or_package_group`,
`canonical_package`, `base_version`, `head_version` and `artifacts`. For a reported
case, artifacts contains `bundle`, `packet`, `annotation`, `report` and
`guarddog_manifest`; each reference has a relative `path` and recorded `sha256`.
The bundle path names a directory and its hash identifies `manifest.json`.
`guarddog_manifest` is null only when no baseline receipt exists in the packet.
Paths are relative to the roster and may not escape it or traverse symlinks.

An entirely unreported scheduled case uses explicit `artifacts: null`. It stays in
the denominator as `not_reported`, distinct from a known failed or unknown API
attempt. For known acquisition status but pending scoring, include the per-case
scorer's pending report. A missing file in a declared artifact set fails validation;
it is never silently skipped. Inspect failures instead of dropping those entries.

The output keeps every case and stratifies summaries. Conditional distributions
use equal weight per case with a defined value, with defined/undefined case IDs,
counts, mean, median and range. Status totals supplement these distributions;
claims are not treated as independent experimental cases. Unresolved bounds remain
sensitivity bounds. Paired risk differences use only cases with both complete
assessments and applicable common risk checkpoints. The difference is LLM minus
GuardDog; its sensitivity bounds are LLM lower minus GuardDog upper and LLM upper
minus GuardDog lower. Undefined paired differences remain null, not ties.

Using the same input/output environment variables as the scoring service:

```bash
docker compose --env-file /dev/null -f compose.npm-review-scoring.yaml run --rm --no-deps analysis --manifest /input/roster.json --manifest-sha256 "$ROSTER_SHA256" --output /output/analysis-001.json
```

This service is network-disabled and keyless. The
analysis checkpoint (`results/npm-review-v5-corpus-20261113/analysis-development-20261115/CHECKPOINT.md`)
contains a five-case **synthetic** roster and a summary reproduced byte-for-byte
through Compose. These are examples of the artifact contract, not observed study
performance. Main-run integration and adjudication overlays were pending at this development checkpoint; subsequent integration and annotation revisions are recorded in the current study.
### Historical repetition validation

The synthetic repetition helper and its immutable development receipts are retained
for audit only. They are excluded from the current study, have no main-study binding
task, and must not supply an execution schedule. No real repeated answers were
collected. Use the 21-condition single-pass schedule above.

## Offline implementation checks

Run these from this repository in the pinned network-disabled Python container;
no sibling repository, package installation or API key is needed:

```bash
python -m unittest discover -s tests/corpus -v
python -m unittest discover -s tests/guarddog -v
python -m unittest discover -s tests/openai_runner -v
python -m unittest discover -s tests/scoring -v
```

These are container commands, not a requirement to install host dependencies.
The verified suites comprise 68 corpus, eight GuardDog-wrapper, 67 OpenAI and
56 saved-output scoring/analysis checks. They test implementation behavior, not main-case detector performance.
