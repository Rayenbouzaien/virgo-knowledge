# VIRGO — Dashboard

> Single operational dashboard for designing, building, verifying, and maintaining the VIRGO local GitHub repository auditor.

## Product identity

VIRGO V1 is a local-first, Windows-based, single-operator GitHub repository auditor being developed in `Rayenbouzaien/virgo`. The private `virgo-knowledge` repository is a temporary internal development and operations vault, not a second product.

The full product description and public-facing technical documentation belong in the VIRGO product repository. This vault records only the internal decisions, task state, procedures, and evidence needed to build and operate VIRGO.

## Current product state — 2026-12-21

**Stage 1 — requirements and architecture: ready for final owner disposition, not approved.** Product/architecture documents are reconciled; ADR-006 stack decision, independent adversarial review, and explicit owner approval remain open. **Implementation is not authorized.**

Verified and owner-confirmed status:
- `Rayenbouzaien/virgo` is the product repository; `Rayenbouzaien/virgo-knowledge` is its temporary internal knowledge vault.
- The product repository's `main` baseline remains documentation-only; no application implementation has started. The PR #9 documentation branch is being reconciled to the ratified Auditor V1 identity and scope.
- PR #9 (Stage 1 product requirements/architecture) remains the active architecture proposal and must be checked live before consequential work.
- PR #6 (legacy read-only Auditor requirements) remains a separate capability specification requiring reconciliation with the platform PRD and architecture.
- PR #8 (GitHub issue forms and triage guidance) was merged to product `main`; the owner confirmed that the forms render and work.
- The five V1 policy choices and the initial deployment direction were ratified by the owner on 2026-12-21.
- The incremental feature → tests → CI verification method was also confirmed by the owner.
- ADR-006 recommends C#/.NET 10 LTS based on Windows support, DPAPI integration, typed domain contracts, and self-contained CLI packaging; the owner decision remains pending. No application implementation stack is approved until that decision is recorded.

## Ratified V1 owner decisions

1. **Deployment/operator model:** local-first on Windows, initially operated by one person. Hosted or multi-user operation is a future extension.
2. **Retention:** operational logs retained for 30 days; generated reports and evidence metadata retained for 90 days. Raw payload retention is not the default.
3. **Privacy boundary:** read-only inspection of explicitly selected private repositories, with minimal reports stored locally on the Windows device.
4. **Authentication:** GitHub App installed on selected repositories is preferred; a constrained fine-grained PAT is the fallback. GitHub CLI authentication is for diagnostics/bootstrap, not V1 runtime identity.
5. **Interface:** local CLI first.
6. **Export:** report export is initiated by the operator. Copies exported or backed up elsewhere are outside VIRGO's deletion control.
7. **Engineering cadence:** establish the core, add one capability slice at a time, test it, validate it in CI, integrate it, then repeat. Hosting, augmentation, multi-user operation, and deployment topology are later decisions.

These decisions constrain the V1 proposal. They do not prove implementation safety, Windows feasibility, API permission sufficiency, or authorize coding.

## Owner-accepted V1 architecture direction

- Local Windows application; single operator; no hosted service or inbound listener in V1.
- Local CLI as the first interface.
- GitHub-only, read-only repository-state inspection for Auditor V1.
- Manual/on-demand audits with bounded in-process concurrency.
- GitHub App preferred, constrained fine-grained PAT fallback; CLI session is not the runtime identity.
- Reviewed first-party GitHub adapter bundled in-process.
- No dynamic third-party plugin loader, target-code execution, local source scanning, AI, workflow dispatch, target-repository writes, merges, or deployments in Auditor V1.
- Proposed JSON Schema Draft 2020-12 for external JSON reports.
- Operation state in memory; reports in a per-user local application-data directory; operator-initiated export.
- Minimal allowlisted evidence; no raw payloads by default; no automatic backup or remote telemetry.

The owner accepted the single-process modular-monolith direction, the six-object logical domain contract, and the GitHub App preferred / constrained PAT fallback policy. Core module responsibilities and the adapter boundary are documented in C1–C3 and the integration contract. Concrete runtime behavior remains unverified.

## Architecture and evidence gates

- ADR-006 (.NET 10 LTS recommendation) awaits owner acceptance or explicit deferral to a Stage 2 feasibility spike.
- Independent adversarial review of the reconciled baseline remains pending.
- GitHub endpoint-to-permission documentation mapping and default rule catalogue are complete; actual App installation conformance is a Stage 3 gate.
- Windows DPAPI/ACL/standard-user proof-of-concept is a Stage 2 entry gate after Stage 1 approval.
- Retention, deletion/export, and privacy enforcement tests are Stage 3 release gates.
- Explicit Stage 1 owner approval remains required.

## Incremental engineering method (after Stage 1 approval)

1. Establish the minimal core and test conventions.
2. Introduce a minimal CI pipeline early to validate VIRGO's own source, tests, and build.
3. Define one capability slice's contract, permissions, failure states, and acceptance criteria.
4. Implement the smallest coherent slice.
5. Add unit, contract, integration, and regression tests as appropriate.
6. Require CI validation before integration; fix defects before proceeding.
7. Update architecture, documentation, and evidence, then select the next slice.

This CI pipeline is for VIRGO itself. It must not dispatch workflows in target repositories. CI does not imply automatic CD or production deployment.

## Product delivery sequence

0. **Architecture:** complete and approve the requirements, boundaries, threat model, domain model, integration contracts, and ADRs.
1. **Core:** establish the minimal local application foundation, lifecycle, configuration, policy/authorization boundaries, evidence primitives, and CLI skeleton.
2. **Repository discovery:** implement and verify the first independently useful GitHub capability.
3. **Auditor:** add read-only repository audit collection and evidence-backed results.
4. **Rules and findings:** add deterministic evaluation and explainable findings only after their contracts are defined.
5. **Evidence/reporting:** implement report generation, retention, deletion, and operator-initiated export.
6. **Further capabilities:** expand based on validated requirements.
7. **Future review:** consider hosting, augmentation, multi-user operation, and deployment only after the local product has matured and separate approval is obtained.

This is a sequencing proposal, not implementation authorization.

## Operating rules

1. Follow root `AGENTS.md`, the Agent Operating Contract, this Dashboard, and PStack before acting.
2. Inspect live source, repository, issue, PR, workflow, and permission state before consequential actions.
3. Maintain one canonical task state and avoid repeating completed work.
4. Distinguish verified, owner-confirmed, inferred, unknown, blocked, deferred, and decision-required facts.
5. Treat every target repository independently; discover its actual stack, commands, deployment, dependencies, and constraints.
6. Require an explicit project profile and risk policy before VIRGO automates anything against a target.
7. Use least privilege, reviewable changes, and recovery paths; preserve read-only Auditor V1 boundaries.
8. Never promote an unverified change or silently bypass a failing quality gate.
9. Never merge, deploy, delete, or alter consequential settings without the required authorization.
10. Fetch every changed GitHub resource again and record evidence.
11. Keep this vault exclusively about VIRGO. Other projects appear only as target systems where integration evidence is necessary.

## Current next action

Finish Stage 1 closure: owner disposition of ADR-006, independent adversarial review, and final approval. Stage-by-stage execution plans are in [[../10 - Delivery Stages/README]]. The six-object domain contract and GitHub authentication direction are already owner-accepted. Do not start Stage 2 or merge PR #6/#9 without the required owner decision.

## Knowledge navigation

- [[Agent Operating Contract]]
- [[Execution Strategy and Operating Rules]]
- [[PStack Engineering Protocol]]
- [[Virgo Project Map]]
- [[../01 - Roadmap/12-Week Roadmap|Product development roadmap]]
- [[../10 - Delivery Stages/README|Stage-by-stage delivery plans]]
- [[../10 - Delivery Stages/Architecture Vocabulary|Architecture vocabulary]]
- [[../02 - GitHub Domains/Domain Map|Capability domain map]]
- [[../03 - Repository Operations/Repository Audit|Target-project onboarding checklist]]
- [[../04 - Automation and CI-CD/Workflow Catalogue|CI/CD workflow catalogue]]
- [[../05 - Security/Security Baseline|Security baseline]]
- [[../06 - Learning/Official Resources|Official resources]]
