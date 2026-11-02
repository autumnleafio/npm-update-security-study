# Application Snapshots

`cases/main/` contains twelve application snapshots used as base/head states for the eight development transitions in `studies/npm-pr-v2.json`. Snapshot paths keep their original names so source pins and audit evidence remain reproducible. They are not twelve independent PR cases.

Each application resolves one fixed adapter and an overridden transitive version from the isolated local npm registry. The external package implementations belong in `ai-supply-chain-fixtures`. `studies/npm-snapshots-v1.json` records identities, dependency paths and lifecycle declarations; it does not define a separate model experiment.

The four families concern invocation paths, decoded data/code, local request-shaped bindings and conditional command calls. Local fetch/request lookalikes are controls, not genuine communication. No sensitive-data-flow case exists yet. Expectations and safety explanations remain out of collected application/package files.

Old `control/` and `realistic/` cases are preserved in the [pre-cleanup archive](https://github.com/autumnleafio/ai-supply-chain-eval-targets/tree/archive-before-pr-cleanup-20261102/cases). Historical baseline evidence and recorded outputs remain in the active repository.
