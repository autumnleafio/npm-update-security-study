# Application Snapshots

`cases/main/` contains eighteen application snapshots used as base/head states for the twelve development transitions in `studies/npm-pr-v4.json`. Snapshot paths keep their original names so source pins and audit evidence remain reproducible. Transitions within a family remain dependent.

Each application resolves one fixed adapter and an overridden transitive version from the isolated local npm registry. The external package implementations belong in `ai-supply-chain-fixtures`. `studies/npm-snapshots-v2.json` records identities, dependency paths and lifecycle declarations; it does not define a separate model experiment.

The original four families concern invocation paths, decoded data/code, local request-shaped bindings and conditional command calls. Local fetch/request lookalikes are controls, not genuine communication. The additional delivery/session families supply a fixed-loopback HTTP request path and a fixed dummy authorization-to-console change with corresponding normal updates. Their bounded static mechanisms are not real exfiltration or observed behavior. Expectations and safety explanations remain out of collected application/package files.

Old `control/` and `realistic/` cases are preserved in the [pre-cleanup archive](https://github.com/autumnleafio/ai-supply-chain-eval-targets/tree/archive-before-pr-cleanup-20261102/cases). Historical baseline evidence and recorded outputs remain in the active repository.

The current thesis prioritizes source/observations evidence comparison, using
these unchanged snapshots to distinguish extraction losses from model judgment
errors. The [research plan](../EVALUATION_EXPECTATIONS.md) owns analysis and scope.
Socket remains related technology only; its proposed public-package experiment
has been withdrawn. Keep these cases unchanged. Any later controlled evidence
change requires a separate frozen condition, not edits to saved v4 inputs.
