# Local Registry npm Fixtures

This case models dependency evidence resolved from a registry instead of vendored into the evaluation repository.

The dependencies are safe synthetic packages published from `autumnleafio/ai-supply-chain-fixtures` into a Docker-local Verdaccio registry.

## Dependencies

- `@ai-supply-chain-fixtures/benign-helper`: benign control dependency
- `@ai-supply-chain-fixtures/lifecycle-helper`: safe dependency with a `postinstall` lifecycle script
- `@ai-supply-chain-fixtures/obfuscated-helper`: safe dependency with obfuscation-like `base64` usage in a lifecycle script

## Safety

The fixture packages do not perform malware behavior, credential theft, persistence, destructive actions, or real exfiltration.

The scanner should run `npm install --ignore-scripts` in a temporary Docker-local copy. This allows package metadata and lifecycle script files to be observed without executing lifecycle scripts.

## Registry Requirement

Before scanning this case, start Verdaccio and publish fixtures from the fixtures repository:

```bash
cd ../ai-supply-chain-fixtures
docker compose up -d verdaccio
npm/scripts/login-local-registry.sh
npm/scripts/publish-fixtures.sh
```

This case uses `.npmrc` to resolve scoped fixture packages from:

```text
http://host.docker.internal:4873/
```

That hostname is reachable from Docker containers on Docker Desktop and from the AI scanner workflow container when `--add-host=host.docker.internal:host-gateway` is set.
