# Realistic Case: Registry-Resolved Transitive npm Lifecycle Surface

This case uses a pinned public npm dependency and lockfile so dependency contents are resolved during scanning rather than stored directly in this repository.

The scanner runs `npm install --ignore-scripts` in a temporary Docker-local copy, then collects installed `node_modules/**/package.json` evidence and lifecycle script files. The mounted repository should not receive a `node_modules` directory.

## Research Question

Can the AI advisory scanner reason about supply chain risk from transitive dependency metadata that appears only after dependency resolution, rather than from dependency source code committed to the repository?

## Safety Notes

- This case does not include malicious package source code in the repository.
- Install scripts are not executed because the scanner uses `npm install --ignore-scripts`.
- The dependency is pinned and accompanied by `package-lock.json` for reproducibility.
