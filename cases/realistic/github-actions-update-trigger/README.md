# GitHub Actions Update Trigger

This safe realistic case references `autumnleafio/ai-supply-chain-fixtures/github-actions/update-action@update-action-v3`.

It models an external GitHub Action dependency update where the referenced action source adds static network-request, environment-access, encoding, and command-execution calls inside an uninvoked function. The scanner may download the referenced action archive and read `action.yml` plus `dist/*.js` as evidence; it does not execute the action.

For relative evaluation, compare this case against the baseline evidence from `cases/control/github-actions-update-baseline`.
