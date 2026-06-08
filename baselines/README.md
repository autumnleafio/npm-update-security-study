# Baselines

This directory stores reviewed baseline `evidence.json` files used for relative AI advisory comparisons.

Default mapping:

```text
target_path=.
  baselines/repository/evidence.json

target_path=cases/<group>/<case>
  baselines/cases/<group>/<case>/evidence.json
```

Create baseline files manually from reviewed GitHub Actions artifacts. Do not let the self-hosted AI workflow commit generated baselines automatically.
