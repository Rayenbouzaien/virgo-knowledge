# VIRGO — Software Repository Baseline

**Repository:** `Rayenbouzaien/virgo`  
**Ref inspected:** `main`  
**Date:** 2026-12-20  
**Status:** Documentation-only baseline; product definition has been updated.

## Verified baseline

- Repository is private and uses `main` as its default branch.
- Current root contains `README.md` and `AGENTS.md`.
- README now defines VIRGO as the engineering operations, repository governance, and CI/CD platform for the 13-project collection.
- Root agent instructions require the product README, VIRGO knowledge entrypoint, Agent Operating Contract, Dashboard, and PStack bootstrap.
- No application source code, automated test suite, or CI workflow exists on `main`.
- No implementation stack or runtime has been approved.

## Product boundary

VIRGO manages engineering health and delivery of independent target projects. It must not own their product goals or impose a common stack. Each target requires a verified profile, explicit integration scope, risk policy, and project-specific quality gates.

## Open questions

- Inspect existing open issues and pull requests and reconcile legacy read-only auditor requirements with the expanded platform mission.
- Define product requirements, threat model, GitHub permission model, project profile schema, execution isolation, policy engine, and recovery model.
- Select the implementation stack only after architecture trade-offs are documented.

## Verification boundary

This is a repository metadata and file-tree baseline. No source build, test suite, CI run, deployment, or runtime behavior could be verified because those artifacts do not yet exist on `main`.
