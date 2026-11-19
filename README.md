# npm-update-security-study

Research workspace for evidence-grounded security review of real npm version
updates. Compare source-based LLM findings with GuardDog's independent local
source analysis, and evaluate the support and temporal accuracy of explanations.

## Source acquisition catalog

The [selected package source catalog](studies/npm-review-v5-source-catalog.md)
lists all 21 release pairs (42 versions), their recorded download URLs and archive
SHA-256 hashes. Its [JSON version](studies/npm-review-v5-source-catalog.json)
distinguishes mirror downloads from official registry references. It contains
provenance metadata; package archives and the complete local evidence tree are
not included in this Git repository.

## Research design

One base/head package release pair is one case. Both methods receive the same
declared artifact corpus through their own interfaces. Neither receives expected
answers, incident labels or the other method's output. Target code is never
installed, imported, built or executed. PR deployment is a possible application,
not a measured experimental outcome.

The main measures are supported finding coverage, supported-alert precision,
unwarranted alerts, and LLM claim grounding/change attribution. Missing answers,
scope limitations and repeatability are reported separately. Sample size follows
eligible independent harmful groups and source-supported normal contrasts, not a
fixed quota. The main protocol must be frozen before results are collected.

## Current status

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
limits with the provisional 16,384 output reserve. Seven new native count requests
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

The [sampling validity and coverage assessment](EVALUATION_EXPECTATIONS.md#sampling-validity-and-coverage-assessment-2026-11-17)
separates coverage, discovery overlap and time boundaries. The harmful cases have
four install and three import entries; credential collection and startup/service
changes are already represented. Their discovery routes are five vendor-assisted
supplemental cases, one historical research case and one recent-screen case.
Individual first discovery by GuardDog remains unestablished; the other routes
are not certified independent. The recent screen already includes 2026 reports,
but its predicate differs from the 2024-2025 supplemental screen. This is a bounded
purposive sample, not an exhaustive or representative npm benchmark. Keep these
route labels and qualifications in the final protocol and case-level reporting.

**Main results remain uncollected:** zero LLM answers and zero main GuardDog runs.
Case selection is frozen; the full execution/scoring protocol is not. Next bind
the 21 inputs and bounded criteria to collection/scoring, validate capacity and
freeze model/prompt/repetition/recovery settings before independent collection.
Financial analysis remains outside the thesis.

## Repository layout

- `scripts/`: acquisition, static source audit, matching, baseline and OpenAI helpers.
- `studies/`: current corpus frame, progress ledger and non-executable draft.
- `policies/`: source-grounded scoring draft.
- `tests/`: corpus, GuardDog-wrapper, OpenAI and saved-output scoring checks.
- `docker/`: pinned GuardDog build definition and dependencies.
- `results/`: local current-study sources, provenance and implementation receipts;
  ignored by Git and never automatically uploaded.

This is the only required project repository. Acquisition, source auditing,
matching, GuardDog collection, OpenAI preparation and tests are implemented here;
neither the generic scanner nor a separate fixture checkout is required.
The small [GuardDog development pair](tests/data/guarddog-smoke/README.md) is local
test data, excluded from the research corpus and experimental sample counts.
External upstream tools, container images and model services remain dependencies.
No retired experiment protocol is needed to understand or run this study.

## OpenAI development and connection environment

The key is now stored outside the repository and read through a private read-only
mount. **The bounded API connection check succeeded**: one input-count request
reported 19 tokens; one generation request returned completed `OK`, with usage
19 input / 5 output tokens. There was no retry. This is a connection diagnostic,
not a main-study answer or full-case input-fit test. The subsequent frozen
21-case selection is described in Current status above.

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
[keyless checkpoint](results/npm-review-v5-corpus-20261113/openai-offline-20261115/CHECKPOINT.md)
and the [connection checkpoint](results/npm-review-v5-corpus-20261113/openai-connection-20261115/CHECKPOINT.md).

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
settings only. Main prompt, token allowance, repeats and recovery policy remain
unfrozen. Next integrate the API path with the prospectively specified source-pair
contract and criteria, preserving the selected cases and their exact input/count
bindings. Scoring integration and full execution-protocol freeze remain necessary.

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
capacity. Main limits, source scope and settings still need prospective specification
within the frozen protocol. Do not use synthetic test limits for actual cases.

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

The earlier [development validation checkpoint](results/npm-review-v5-corpus-20261113/openai-preflight-20261115/CHECKPOINT.md)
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
must have its own ID recorded; do not treat this feasibility image as a frozen
main-study environment. Run wrapper checks with:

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
Actual main criteria and pre-outcome protocol binding remain pending.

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
The [development checkpoint](results/npm-review-v5-corpus-20261113/scoring-development-20261115/CHECKPOINT.md)
contains a synthetic packet/annotation example and validation receipts. Its
numbers are test data, not model/detector performance. The implementation handles
one initial condition. The cross-case helper below aggregates those records;
a separate repeat helper below handles repeated conditions. Adjudication overlays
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
[analysis checkpoint](results/npm-review-v5-corpus-20261113/analysis-development-20261115/CHECKPOINT.md)
contains a five-case **synthetic** roster and a summary reproduced byte-for-byte
through Compose. These are examples of the artifact contract, not observed study
performance. Main-run integration and adjudication overlays remain pending.
The separate development repeat helper below keeps repeated conditions nested within cases. Source selection and final G/C/R/N are unchanged.

### Within-case repetition checks

[npm_review_repetitions.py](scripts/npm_review_repetitions.py) implements the
development repeat plan and saved-output analysis. `plan` selects the first two
cases in each declared stratum using the existing seeded queue ordering:
SHA256 of `seed|canonical_package|base_version|head_version`. It ignores output
availability and scores, records shortfalls, and schedules repetitions 1 and 2.
The initial response is condition 0. With the same roster identities/settings,
adding result references later does not change selection. This does not prove
pre-outcome timing or freeze the real study; fix the actual plan before generation.

The `repetitions` Compose service uses the same offline input/output mounts. Its
four actions take pinned paths/hashes and create new outputs exclusively:

- `plan`: `--roster`, `--roster-sha256`, `--seed`, `--strata` (all intended strata,
  including empty ones), and a new `--output` plan file.
- `prepare-repeat`: plan, initial packet, initial bundle and repeat bundle paths,
  each with its `--...-sha256`; optional `--run` reads a saved mock collection;
  `--output` is a new directory containing a repeat packet and pending template.
- `score-repeat`: repeat packet and annotation paths/hashes, plus a new output file.
  It reuses the per-case source/quotation checks and keeps pending/failed outputs unscored.
- `analyze`: plan, initial roster and repeat index paths/hashes, plus a new output file.

Prepare a repeat bundle through the existing `prepare-development` command with
`--repetition 1` or `2` and exactly the initial source/configuration. The repeat
helper rejects any other change to the prepared manifest except repetition and
its derived condition ID. Reusing a retry as a new repetition fails the condition
binding. The pending repeat annotation has `repeat_packet_sha256` and a `method`
record with the same claim/finding/coverage/action fields as ordinary scoring.

The repeat index declares `purpose: development_only`, `plan_sha256`, and one
record per selected `case_id`/`repetition`. Each record has `artifacts: null` when
unreported, or references for `bundle`, `packet`, `annotation` and `report` using
relative path/SHA-256 pairs. A missing scheduled row is an error. The analyzer
checks the unchanged initial criteria/source/configuration and recomputes scores.
It does not rerun GuardDog or collect a model response.

```bash
docker compose --env-file /dev/null -f compose.npm-review-scoring.yaml run --rm --no-deps repetitions analyze --plan /input/plan.json --plan-sha256 "$PLAN_SHA256" --roster /input/roster.json --roster-sha256 "$ROSTER_SHA256" --index /input/index.json --index-sha256 "$INDEX_SHA256" --output /output/repeats-001.json
```

For fixed applicable checkpoints, each case has comparisons 0-1, 0-2 and 1-2.
The summary distinguishes consistent captures, consistent misses, changed capture,
unresolved mappings and missing assessments. Risk/context denominators are separate.
Agreement can reflect repeated mistakes. Determinate agreement and sensitivity
bounds are conditional on observed, assessed comparisons; missing conditions remain
visible and are not treated as agreement or zero. Comparisons share responses,
so they are not independent samples. Per-condition quality and attempts are retained;
independent case counts do not increase. The initial-case aggregator remains unchanged.

The [repeat checkpoint](results/npm-review-v5-corpus-20261113/repetitions-development-20261115/CHECKPOINT.md)
contains synthetic test artifacts and a direct/Compose-identical summary. The
15 new checks include seeded selection, exact-input binding, retries, missingness,
unresolved labels, repeated misses and rejection of altered scores. This covers
fixed-checkpoint stability only; free-text finding alignment, adjudication overlays
and main-study repeat binding remain pending. No real repeated model outputs were collected.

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
