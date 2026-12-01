# Policy roles and frozen study configuration

The main experiment is complete. Its policy was frozen before main outcomes;
`draft_not_frozen` in this directory refers to retained development templates.
Do not change those templates to imply they were the frozen execution artifacts.

| File | Role |
| --- | --- |
| `npm-review-scoring-v5-draft.json` | Historical development scoring contract; also used by development validation |
| `npm-review-scoring-v5-single-pass.json` | Pre-freeze single-pass template used during integration |
| `npm-review-input-v5-candidate.json` | Candidate input preparation policy |
| `npm-review-gpt-6.1-sol-limits-20261117.json` | Recorded input/context limits; not the complete execution protocol |

The actual main scoring policy is in the public
[research-data-v3 archive](../RESEARCH_DATA.md#authoritative-artifact-index):

`results/npm-review-v5-corpus-20261113/protocol-freeze-20261118/scoring-policy.json`

Its `policy_id` is `npm-review-scoring-v5-single-pass-frozen`, its `status` is
`frozen_before_main_outcomes`, and its SHA-256 is
`4b5d5d996947ecd1369a34689d87486bf6a06f225cd314d2c854ca3193e6cc8b`.
The same directory holds `protocol.json`, `collection-contract.json` and
`criteria-manifest.json`. The tracked [study ledger](../studies/npm-review-v5-draft.json)
records their paths and hashes under `execution_protocol`.

The [current artifact index](../RESEARCH_DATA.md#authoritative-artifact-index)
identifies the final annotation rosters and aggregates. Later scoring amendments
preserve the frozen criteria and original outputs; they do not retroactively
rewrite the policy or supersede it with a development draft.
