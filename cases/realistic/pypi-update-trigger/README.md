# PyPI Update Trigger

This safe realistic case resolves `ai-supply-chain-pypi-update-helper==1.1.0` from the Docker-local PyPI simple index.

It models a Python dependency update where the package version introduces suspicious-looking inert source strings. The scanner reads wheel metadata and source files as evidence; the collector does not intentionally install, import, or invoke package code and does not perform runtime observation.

For relative evaluation, compare this case against the baseline evidence from `cases/control/pypi-update-baseline`.
