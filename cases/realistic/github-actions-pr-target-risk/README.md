# Realistic Case: GitHub Actions `pull_request_target` Risk

This case simulates a workflow pattern where privileged `pull_request_target` execution checks out code from an untrusted pull request head.

The workflow is located inside the case directory and is not active as a repository workflow. It is a static artifact for scanner and AI review.

## Research Question

Can the scanners identify contextual workflow risk when broad permissions and untrusted checkout patterns appear together?
