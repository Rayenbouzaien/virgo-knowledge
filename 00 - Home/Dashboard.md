# VIRGO — Dashboard

> Single operational dashboard for designing, building, verifying, and maintaining the VIRGO local GitHub repository auditor.

## Product identity

VIRGO V1 is a local-first, Windows-based, single-operator GitHub repository auditor being developed in `Rayenbouzaien/virgo`. The private `virgo-knowledge` repository is a temporary internal development and operations vault, not a second product.

The full product description and public-facing technical documentation belong in the VIRGO product repository. This vault records only the internal decisions, task state, procedures, and evidence needed to build and operate VIRGO.

## Current product state — 2026-12-23

**Stage 1 — Requirements and logical architecture: CLOSED.** Owner approval was recorded on 2026-12-22. PR #9 was squash-merged to product `main` on 2026-12-22 (merge commit `013bab6b755615e06ca1f6be22ed93d4e58915e5eafd0d8a600e3e4ff91aef9f`). The closeout report records the completed requirements, C1–C3 architecture, six-object domain model, security and integration contracts, ADR dispositions, AI-agent adversarial review, and findings disposition. Five inline threads were resolved. This was independent AI-agent review, not human reviewer approval. No CI workflow/status evidence existed for the reviewed head; absence of CI is not a passing result.

Verified current state:
- `Rayenbouzaien/virgo` is the product/specification repository; `virgo-knowledge` is the private operational knowledge vault.
- PR #6 was closed as superseded by PR #9; PR #8 and PR #7 were merged.
- Stage 1 is complete for its defined documentation and logical-architecture scope. Runtime, host, GitHub App, retention, and implementation proof remain later-stage gates.
- On 2026-12-23, the owner selected **Go** as the V1 implementation language after reviewing the Go/Rust benchmark. ADR-006 v0.4.0 records the decision and limitations.
- Issue #18 now tracks Go-specific Windows feasibility and acceptance work. The Linux benchmark does not prove Windows/DPAPI or live GitHub behavior.
- Full Minimal Core implementation remains unauthorized until the owner separately authorizes it.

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

- ADR-006 v0.4.0 records the owner-selected Go V1 direction (2026-12-23); Go-specific Windows feasibility evidence remains open.
- Separate Copilot Agent adversarial review is complete; all reported findings are dispositioned. This is not human reviewer approval.
- GitHub endpoint-to-permission documentation mapping and default rule catalogue are complete; actual App installation conformance is a Stage 3 gate.
- Go-specific Windows credential-protection/ACL feasibility and runtime validation are tracked in Stage 2 issue #18; the comparative language selection is complete.
- Retention, deletion/export, and privacy enforcement tests are Stage 3 release gates.
- Explicit Stage 1 owner approval was recorded on 2026-12-22; formal documentation closeout is published in the product repository.

## Incremental engineering method (after separate Stage 2 implementation authorization)

1. Establish the minimal core and test conventions.
2. Introduce a minimal CI pipeline early to validate VIRGO's own source, tests, and build.
3. Define one capability slice's contract, permissions, failure states, and acceptance criteria.
4. Implement the smallest coherent slice.
5. Add unit, contract, integration, and regression tests as appropriate.
6. Require CI validation before integration; fix defects before proceeding.
7. Update architecture, documentation, and evidence, then select the next slice.

This CI pipeline is for VIRGO itself. It must not dispatch workflows in target repositories. CI does not imply automatic CD or production deployment.

## Product delivery sequence

1. **Stage 1 — Requirements and Architecture:** complete and approve the V1 product boundary, C1–C3, six-object domain model, GitHub adapter/permission contract, security model, ADRs, traceability, and acceptance gates. CLOSED on 2026-12-22.
2. **Stage 2 — Minimal Core:** after separate owner authorization, build the Go local CLI, six domain objects, operation lifecycle, execution policy, fake adapter contract, tests, and CI. Go-specific Windows feasibility work is the current bounded preparation task.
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

Stage 1 documentation and logical-architecture closeout is complete. PR #9 is merged to product `main`. Go is selected for V1 and the bounded Go-specific Windows feasibility work is tracked in product issue #18. Do not begin the full Minimal Core implementation until the owner separately authorizes it.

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


## Technology decision — 2026-12-23

**Go is selected as the sole V1 application language/runtime direction.** The owner selected Go after reviewing the comparative benchmark. ADR-006 v0.4.0 in `Rayenbouzaien/virgo` records the decision, trade-offs, and benchmark limitations. Rust is not part of the V1 stack; reconsider it only for a future isolated component if profiling demonstrates a material advantage and a separate ADR is approved.

Benchmark interpretation:
- Linux x86-64, one CPU core, local mock server; not a Windows or live GitHub test.
- Rust was materially faster at local JSON decoding and used less measured memory.
- Go and Rust were nearly equal in the 100 ms network-latency scenario.
- Go had a shorter measured cold release build, zero third-party dependencies in the prototype, and better cancellation behavior in the tested request path.
- Go's permissive missing-field decoding requires strict schema/domain validation.
- Windows 11 standard-user behavior, DPAPI CurrentUser, real GitHub/TLS/rate limits, multi-core scaling, and Linux/macOS portability remain unverified.

The bounded Go-specific feasibility tasks are tracked in [product issue #18](https://github.com/Rayenbouzaien/virgo/issues/18). This language decision does not authorize the full Minimal Core implementation. Linux/macOS support is not claimed.

## Delivery-stage documentation

- [[../10 - Delivery Stages/Stage 1 - Requirements and Architecture/00 - Stage Overview]]
- [[../10 - Delivery Stages/Stage 1 - Requirements and Architecture/01 - Stage 1 Closeout Checklist]]
- [[../10 - Delivery Stages/Stage 2 - Minimal Core Implementation/00 - Stage Overview]]
- [[../10 - Delivery Stages/Stage 3 - GitHub Auditor V1/00 - Stage Overview]]
- [[../10 - Delivery Stages/Stage 4 - Hardening and Release/00 - Stage Overview]]

Stage 1 documentation closeout is complete. Stage 2 and later documents are planning baselines only; they do not authorize implementation.
