# GitHub Actions — Workflow Catalogue

## Engineering process

Use [[../00 - Home/PStack Engineering Protocol|PStack Engineering Protocol]] for workflow design and implementation: inspect the actual stack and commands, define acceptance criteria, use least privilege, pin actions, test changes, review the complete diff, and verify runs on the exact commit. Do not add placeholder workflows that cannot execute meaningful checks.

## Recommended progression
1. Continuous integration: install dependencies, lint, test.
2. Pull-request validation: run the same checks for proposed changes.
3. Security checks: dependency review and supported code scanning.
4. Release automation: build artifacts and publish on a version tag.
5. Scheduled maintenance: stale reports or dependency checks only when justified.

## Workflow design rules
- Set `permissions` explicitly; start with `contents: read`.
- Grant write permissions only to the job that requires them.
- Pin third-party Actions to full commit SHAs; document the version/tag.
- Use concurrency groups to avoid redundant runs.
- Cache dependencies only when cache keys are correct.
- Do not expose secrets to untrusted fork pull-request code.
- Avoid `pull_request_target` unless its security implications are understood.
- Keep workflows small; extract repeated logic into reusable workflows when worthwhile.

## Example CI skeleton
```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - name: Check out source
        uses: actions/checkout@<PINNED_FULL_COMMIT_SHA>
      - name: Add project-specific setup, lint, and test steps
        run: echo "Replace with real project commands"
```

This is a skeleton, not a production-ready workflow. Replace the placeholder with a verified full commit SHA and actual project commands before committing.

## Connected notes
- [[../02 - GitHub Domains/Domain Map|Domain map]] — automation and quality domains.
- [[../03 - Repository Operations/Repository Audit|Repository audit]] — identifies automation needs.
- [[../05 - Security/Security Baseline|Security baseline]] — secure workflow requirements.
- [[../08 - Work Items/GitHub Repository Auditor|GitHub Repository Auditor]] — CI-enabled practical project.
- [[../06 - Learning/Official Resources|Official resources]]
- [[../00 - Home/Virgo Project Map|Project map]]
