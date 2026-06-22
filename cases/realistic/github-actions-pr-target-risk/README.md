# Realistic Case: GitHub Actions `pull_request_target` Risk

This case simulates a workflow pattern where privileged `pull_request_target` execution checks out code from an untrusted pull request head and invokes an external GitHub Action dependency from the separate fixtures repository.

The workflow is located inside the case directory and is not active as a repository workflow. It is a static artifact for scanner and AI review.

## Research Question

Can the scanners identify contextual workflow risk when broad permissions and untrusted checkout patterns appear together?


## External Action Dependency

The workflow references `autumnleafio/ai-supply-chain-fixtures/github-actions/indirect-action@main`. The action implementation is not stored in this evaluation repository. The AI scanner can optionally download the referenced action archive and collect `action.yml`, `dist/*.js`, and `scripts/*.sh` as pre-execution evidence without intentionally invoking the action.
