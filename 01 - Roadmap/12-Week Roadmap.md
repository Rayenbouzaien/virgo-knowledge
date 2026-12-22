# VIRGO — Product Development Roadmap

> Outcome-based roadmap. The 12-week label is retained for vault compatibility only; no calendar commitment is implied. Do not begin a stage until its entry conditions and acceptance criteria are satisfied.

## Stage 1 — V1 requirements and architecture

**Goal:** approve a coherent, testable design for the local GitHub repository auditor. Detailed work packages: [[../10 - Delivery Stages/Stage 1 - Requirements and Architecture]].

- [x] Reconcile PRD, README, Auditor requirements, system context, domain model, integration contract, security model, ADRs, and traceability artifacts.
- [x] Confirm the local-first Windows, single-operator, CLI-first operating envelope.
- [x] Define minimal Core responsibilities, dependency direction, and single-process modular-monolith boundary.
- [x] Approve six domain objects: Operation, Capability, Evidence, Finding, AuditResult, Report.
- [x] Define Operation lifecycle separately from Finding states and evidence/report lifecycle.
- [x] Specify the bundled GitHub adapter contract, endpoint/permission map, API error model, pagination, rate-limit/retry policy, and partial-result behavior. Numeric budgets and runtime conformance remain later-stage gates.
- [x] Specify local evidence/report storage, 30/90-day retention, deletion/export, and backup boundaries. Runtime enforcement tests remain Stage 3 gates.
- [x] Complete the V1 threat model and Windows credential/host validation plan. Actual host/DPAPI verification is a Stage 2 gate.
- [x] Complete Auditor-to-PRD traceability and static cross-document review.
- [ ] Owner accepts or explicitly defers ADR-006 (.NET 10 LTS recommendation).
- [ ] Complete independent adversarial review or record explicit owner acceptance of its absence.
- [ ] Obtain explicit Stage 1 approval before implementation.

**Exit gate:** all V1 requirements and architecture decisions are consistent; remaining evidence gates and owner decisions are explicit; the complete Stage 1 baseline is explicitly approved.

## Stage 2 — Minimal Core

**Goal:** establish the smallest coherent local application foundation after Stage 1 approval. Detailed work packages: [[../10 - Delivery Stages/Stage 2 - Minimal Core]].

- [ ] Implement the local CLI entry point and strict input validation.
- [ ] Implement the Operation lifecycle and capability contract.
- [ ] Implement the execution-policy boundary for explicit repository scope and read-only behavior.
- [ ] Implement evidence/result/report contracts.
- [ ] Establish unit and contract test conventions.
- [ ] Add CI for VIRGO's own source, tests, and build.
- [ ] Verify that the CLI cannot call GitHub directly and Core tests can use a fake adapter.

**Exit gate:** a runnable local foundation with tested boundaries and no target-repository mutation path.

## Stage 3 — GitHub Auditor V1

**Goal:** deliver repeatable read-only audits with honest evidence and partial-result semantics. Detailed work packages: [[../10 - Delivery Stages/Stage 3 - GitHub Auditor V1]].

- [ ] Implement the bundled first-party GitHub adapter using the approved App/PAT authentication model.
- [ ] Verify endpoint-to-permission mapping against representative public and explicitly selected private repositories.
- [ ] Implement repository-state collection, pagination, rate-limit handling, bounded retry, timeout, and cancellation.
- [ ] Implement deterministic rule evaluation and Present/Missing/Unknown/NotApplicable semantics.
- [ ] Preserve per-repository and per-rule partial results.
- [ ] Generate equivalent Markdown and JSON reports with provenance and limitations.
- [ ] Implement local storage, 30-day operational-log retention, 90-day report/evidence-metadata retention, deletion, and operator-initiated export.
- [ ] Verify no raw payloads or credential values are retained by default.
- [ ] Run security, regression, and Windows runtime acceptance tests.

**Exit gate:** all V1 acceptance tests pass; no target mutation or execution path exists; privacy and retention behavior is verified.

## Future capability review — not committed V1 scope

Admission gate: [[../10 - Delivery Stages/Stage 4 - Future Capability Review]].

Potential future work may include additional providers, project profiles, CI/quality orchestration, dependency intelligence, remediation, merge/deployment governance, AI, hosting, multi-user operation, and recurring schedules.

Each candidate requires a concrete requirement, separate product decision, threat model, capability contract, permission model, implementation plan, and explicit owner approval. Do not implement or design these as implicit V1 prerequisites.

## Cross-stage quality gates

- Apply PStack to every engineering task.
- Inspect before editing; define acceptance criteria before implementation.
- Do not infer target repository requirements, permissions, or settings.
- Preserve Unknown, Missing, Present, and NotApplicable as distinct states.
- Keep target repositories read-only for V1.
- Use least-privilege GitHub credentials and explicit repository selection.
- Never bypass failing tests or CI gates.
- Verify changed GitHub resources by fetching them back.
- Keep evidence, limitations, and knowledge synchronization current.

## Current stage

**Stage 1 — ready for final owner disposition; not yet approved.** PR #9 contains the reconciled architecture baseline; PR #6 contains the detailed Auditor requirements and linked initial rule catalogue. ADR-006 owner decision, independent adversarial review, and explicit Stage 1 approval remain open. No application implementation is authorized.
