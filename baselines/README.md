# Baselines

This directory stores reviewed artifact-group `evidence.json` files used for relative AI advisory comparisons.

Default mapping:

```text
target_path=cases/<group>/<case>
  baselines/cases/<group>/<case>/evidence.json
```

For `target_path=.`, each emitted artifact group is compared against the corresponding path under this directory when it exists. Create baseline files manually from reviewed GitHub Actions artifacts. Do not let the self-hosted AI workflow commit generated baselines automatically.
