# Local Registry npm Update Trigger

This safe realistic case depends on `@ai-supply-chain-fixtures/update-helper@1.1.0` from the local Verdaccio registry.

It models a dependency update where the package version introduces a lifecycle script and suspicious-looking inert source strings. The fixture is safe: scanner collection uses `npm install --ignore-scripts`, and the source uses `example.invalid` plus harmless echo behavior.

For relative evaluation, compare this case against the baseline evidence from `cases/control/local-registry-npm-update-baseline`.
