# VIRGO — Dashboard

> Single operational dashboard for designing, building, verifying, and maintaining the VIRGO local GitHub repository auditor.

## Product identity

VIRGO V1 is a local-first, Windows-based, single-operator GitHub repository auditor being developed in `Rayenbouzaien/virgo`. The private `virgo-knowledge` repository is a temporary internal development and operations vault, not a second product.

The full product description and public-facing technical documentation belong in the VIRGO product repository. This vault records only the internal decisions, task state, procedures, and evidence needed to build and operate VIRGO.

## Current product state — 2026-12-22

**Stage 1 — requirements and logical architecture: CLOSED.** Owner approval was recorded on 2026-12-22. The default rule catalogue is approved (Metadata: read + Contents: read; Actions: read and Administration: read opt-in only). Neither C# nor .NET is preferred. ADR-006 defers stack selection to a comparative Stage 2 spike. A separate Copilot Agent review was completed, all findings were dispositioned, and five PR inline threads were resolved. This is independent AI-agent review, not human reviewer approval. PR #9 was squash-merged to product `main` on 2026-12-22 (merge commit `013bab6b755615e06ca1f6be22ed93d4e58915e5eafd0d8a600e3e4ff91aef9f`). No workflow runs or commit status checks existed for the reviewed head. **Stage 2 implementation is not authorized.**

Verified and owner-confirmed status:
- `Rayenbouzaien/virgo` is the product repository; `Rayenbouzaien/virgo-knowledge` is its temporary internal knowledge vault.
- The product repository's `main` baseline remains documentation-only; no application implementation has started. The PR #9 documentation branch is being reconciled to the ratified Auditor V1 identity and scope.
- PR #9 (Stage 1 product requirements/architecture) remains the active architecture proposal and must be checked live before consequential work.
- PR #6 (legacy read-only Auditor requirements) is closed as superseded by the consolidated v0.3.1 specification in PR #9.
- PR #8 (GitHub issue forms and triage guidance) was merged to product `main`; the owner confirmed that the forms render and work.
- The five V1 policy choices and the initial deployment direction were ratified by the owner on 2026-12-21.
- The incremental feature → tests → CI verification method was also confirmed by the owner.
- ADR-006 v0.3.1 deliberately defers language selection to a comparative Stage 2 feasibility spike. Neither C# nor .NET is preferred; Go, Rust, C++, Python, and justified alternatives receive primary consideration. C#/.NET may be included only as neutral comparators where technically justified. No language is selected in Stage 1.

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

- ADR-006 v0.3.1 deliberately defers language selection to a comparative Stage 2 feasibility spike; neither C# nor .NET is preferred.
- Separate Copilot Agent adversarial review is complete; all reported findings are dispositioned. This is not human reviewer approval.
- GitHub endpoint-to-permission documentation mapping and default rule catalogue are complete; actual App installation conformance is a Stage 3 gate.
- Windows credential-protection/ACL feasibility and comparative language/runtime prototypes are Stage 2 entry work after Stage 1 approval.
- Retention, deletion/export, and privacy enforcement tests are Stage 3 release gates.
- Explicit Stage 1 owner approval was recorded on 2026-12-22; formal documentation closeout is published in the product repository.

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

1. **Stage 1 — Requirements and Architecture:** complete and approve the V1 product boundary, C1–C3, six-object domain model, GitHub adapter/permission contract, security model, ADRs, traceability, and acceptance gates.
2. **Stage 2 — Minimal Core:** build the local CLI, six domain objects, operation lifecycle, execution policy, fake adapter contract, tests, and CI.
3. **Stage 3 — GitHub Auditor V1:** add GitHub authentication, read-only collection, deterministic rule evaluation, partial-safe results, Markdown/JSON reports, and retention enforcement.
4. **Stage 4 — Future Capability Review:** consider additional capabilities only through separate requirements, threat models, ADRs, and owner approval.

This sequence is authoritative for delivery planning. It does not authorize implementation before Stage 1 approval.

## Operating rules

1. Follow root `AGENTS.md`, the Agent Operating Contract, this Dashboard, and PStack before acting.
2. Inspect live source, repository, issue, PR, workflow, and permission state before consequential actions.
3. Maintain one canonical task state and avoid repeating completed work.
4. Distinguish verified, owner-confirmed, inferred, unknown, blocked, deferred, and decision-required facts.
5. Treat every target repository independently; audit only repositories explicitly selected by the operator.
6. Do not infer target-code, build, test, deployment, or source-analysis requirements; those are outside V1.
7. Use least privilege, reviewable changes, and recovery paths; preserve read-only Auditor V1 boundaries.
8. Never promote an unverified change or silently bypass a failing quality gate.
9. Never merge, deploy, delete, or alter consequential settings without the required authorization.
10. Fetch every changed GitHub resource again and record evidence.
11. Keep this vault exclusively about VIRGO. Other projects appear only as target systems where integration evidence is necessary.

## Current next action

Stage 1 documentation and logical-architecture closeout is complete. PR #9 is merged to product `main`; Stage 1 delivery is complete. Stage 2 begins only after separate owner authorization, starting with the comparative language/runtime feasibility spike. Do not begin application implementation before that authorization.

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


## Technology direction correction — 2026-12-22

**Supersedes the earlier ADR-006/C#/.NET recommendation recorded above:** the owner does not prefer C# and does not prefer .NET. Windows remains the initial V1 platform, but future Linux/macOS portability is a design constraint. Go, Rust, C++, Python, and justified alternatives receive primary consideration; C#/.NET may be included only as neutral comparators where technically justified. No language is selected in Stage 1. ADR-006 v0.3.1 deliberately defers selection to a comparative Stage 2 feasibility spike. Do not treat the previous .NET-specific proof-of-concept issue as current; issue #18 now specifies a multi-candidate comparison.

Large-repository suitability must be evaluated against the actual GitHub API workload: pagination, rate limits, network latency, bounded concurrency, streaming/large response parsing, memory limits, cancellation, and partial-result correctness. Windows DPAPI must remain behind a platform-specific credential boundary so it does not constrain the domain/Core architecture.

**Stage 1 is closed for requirements and logical-architecture scope.** Copilot Agent review findings are dispositioned, all five inline threads are resolved, and PR #9 is mergeable. No CI workflows/status checks exist for the current head. The comparative language spike is the first Stage 2 task, but Stage 2 is not authorized.


## Delivery-stage documentation

- [[../10 - Delivery Stages/Stage 1 - Requirements and Architecture/00 - Stage Overview]]
- [[../10 - Delivery Stages/Stage 1 - Requirements and Architecture/01 - Stage 1 Closeout Checklist]]
- [[../10 - Delivery Stages/Stage 2 - Minimal Core Implementation/00 - Stage Overview]]
- [[../10 - Delivery Stages/Stage 3 - GitHub Auditor V1/00 - Stage Overview]]
- [[../10 - Delivery Stages/Stage 4 - Hardening and Release/00 - Stage Overview]]

Stage 1 documentation closeout is complete. Stage 2 and later documents are planning baselines only; they do not authorize implementation.
