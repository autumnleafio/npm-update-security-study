# ai-supply-chain-eval-targets

Research workspace for evidence-grounded security review of real npm version
updates. Compare source-based LLM findings with GuardDog's independent local
source analysis, and evaluate the support and temporal accuracy of explanations.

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

| Item | Status |
| --- | --- |
| Acquired source pairs | 137; bounded criteria recorded for all, final eligibility pending |
| Candidate queue | v27: 249 rows, 115 primary exclusions, 134 pending, zero selected |
| Main outputs | Zero LLM answers and zero main GuardDog runs |
| Final sample size | G/C/R/N not yet fixed |
| OpenAI access | Minimal gpt-6.1-sol/medium diagnostic succeeded; full-case fit pending |
| API integration | Credential and connection diagnostic ready; source-pair runner remains mock-only |

The [research plan](EVALUATION_EXPECTATIONS.md) defines methods, related work and
MSc assessment alignment. The [progress ledger](studies/npm-review-v5-corpus-progress.json)
and [draft manifest](studies/npm-review-v5-draft.json) own current gates/settings;
the [scoring policy](policies/npm-review-scoring-v5-draft.json) defines judgments.
Continue from
`results/npm-review-v5-corpus-20261113/pending-source-review-20261115/selection-review-queue-v27.json`.
The separate recent-report ledger includes leads without acquired pairs.

Next resolve provenance/incident consistency, common scope, dependence/access
closure and control suitability; complete the source-pair API/scoring contract
and native fit checks before freezing the main study. Original-release holds,
incomplete source paths and missing contrasts must not be silently cleared.

## Repository layout

- `scripts/`: acquisition, static source audit, matching, baseline and OpenAI helpers.
- `studies/`: current corpus frame, progress ledger and non-executable draft.
- `policies/`: source-grounded scoring draft.
- `tests/`: corpus, GuardDog-wrapper and OpenAI development checks.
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
not a main-study answer or full-case input-fit test. Queue v27 remains current
with no selected main cases.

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
  separate diagnostic CLI, while the source-pair runner remains mock-only.
- [Docker Compose](compose.npm-review-openai.yaml): runs as a non-root user with
  no network, read-only code/root filesystem and no API credentials. It uses a
  locally available immutable image; no package installation or image pull occurs.
- [Offline lifecycle check](scripts/check_npm_review_openai.py): creates inert
  synthetic text, then exercises preparation, incomplete-output rejection,
  recovery, completed-condition resume and saved-output summarization. It does
  not install, import, build or execute the synthetic package.

Validation: **49 tests pass**. Direct Docker and Docker Compose produce the same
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
contract and criteria, then measure native fit for those exact requests. Main
provenance, scope, matching, scoring and final protocol freeze remain necessary.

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

## Offline implementation checks

Run these from this repository in the pinned network-disabled Python container;
no sibling repository, package installation or API key is needed:

```bash
python -m unittest discover -s tests/corpus -v
python -m unittest discover -s tests/guarddog -v
python -m unittest discover -s tests/openai_runner -v
```

These are container commands, not a requirement to install host dependencies.
The verified suites comprise 68 corpus, eight GuardDog-wrapper and 49 OpenAI
checks. They test implementation behavior, not main-case detector performance.
