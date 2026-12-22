# Stage 1 — Product Requirements and Architecture

**Status:** Ready for final owner disposition; not approved  
**Authority:** Product owner decisions and the current PR #9/PR #6 documentation branches  
**Implementation:** Prohibited until explicit Stage 1 approval

## Objective

Freeze a coherent, bounded, testable V1 design for the local-first Windows GitHub repository auditor. Stage 1 is design, research, documentation, and review—not application implementation.

## Fixed V1 boundary

- Windows-first, local-first, one operator, local CLI.
- GitHub-only repository-state inspection.
- Explicitly selected public/private repositories.
- Read-only API operations; no target mutation, clone, source scan, project test, build, workflow dispatch, remediation, merge, or deployment.
- One bundled, reviewed first-party GitHub adapter, invoked in-process.
- Six approved domain objects: Operation, Capability, Evidence, Finding, AuditResult, Report.
- GitHub App preferred; constrained fine-grained PAT fallback; GitHub CLI diagnostic/bootstrap only; classic PAT prohibited.
- 30-day operational logs; 90-day reports/evidence metadata; no raw GitHub payload retention by default; operator-initiated export.
- No database, hosted service, dynamic plugin loader, multi-user service, AI, or distributed orchestration in V1.

## Work packages

### WP-01 — Product and requirements reconciliation

- [x] Align product identity and V1 scope in PRD and README.
- [x] Separate V1 requirements from historical/future platform candidates.
- [x] Reconcile PR #6 Auditor FR-01–FR-12 and QR-01–QR-09 with PRD FR-030–FR-041.
- [x] Define the initial rule catalogue with stable IDs and default/opt-in status.
- [ ] Final owner review of the complete requirements baseline.

### WP-02 — C4 architecture

- [x] C1 System Context diagram.
- [x] C2 Container diagram for the single Windows application process and local data boundary.
- [x] C3 Component diagram showing CLI, Operation Manager, Execution Policy, Auditor Capability, adapter contract/implementation, Evidence Manager, and Report Manager.
- [x] Explicitly defer C4 Code view until Stage 2 source code exists.
- [x] Record local modular-monolith direction and dependency boundaries.
- [ ] Final adversarial architecture review.

### WP-03 — Domain model and lifecycle

- [x] Six-object set accepted by owner.
- [x] Logical fields, relationships, invariants, and lifecycle semantics recorded.
- [x] Keep Operation lifecycle separate from Finding state and evidence/report lifecycle.
- [x] Exclude Project Profile, Approval, Workflow, Event, and other unnecessary V1 aggregates.
- [ ] Concrete language types and serializer fixtures belong to Stage 2, not Stage 1.

### WP-04 — GitHub integration and permissions

- [x] GitHub App preferred; constrained fine-grained PAT fallback.
- [x] CLI authentication diagnostic/bootstrap only.
- [x] Endpoint-to-permission documentation matrix.
- [x] Default permission union: Metadata: read + Contents: read.
- [x] Actions: read and Administration: read are opt-in only.
- [x] Initial rule catalogue defines default, optional, and threshold-dependent rules.
- [ ] Owner confirms default rule set and whether any opt-in rule should be enabled by default.
- [ ] GitHub App installation/runtime conformance belongs to Stage 3 release verification.

### WP-05 — Security, privacy, and Windows boundary

- [x] V1 trust boundaries and threat applicability documented.
- [x] Explicitly defer AI, write-capable operations, untrusted runner, multi-user and multi-provider threats.
- [x] DPAPI CurrentUser proposed for local private-key protection; no plaintext token persistence.
- [x] 30/90-day retention, local storage, export, and backup boundary specified.
- [ ] Windows ACL, DPAPI, crash-dump, and standard-user proof-of-concept belongs to Stage 2 entry verification.
- [ ] Retention, deletion, and export tests belong to Stage 3 implementation verification.

### WP-06 — Reliability and integration contracts

- [x] Error taxonomy, partial-result behavior, retry boundaries, and operation states documented.
- [x] Unknown is never converted to Missing due to access or collection failure.
- [x] Report-generation failure cannot erase a valid AuditResult.
- [x] No unbounded retries or hidden credential fallback.
- [ ] Numeric request/page/deadline/concurrency budgets require API/workload measurements in Stage 3.

### WP-07 — Reconciliation and independent review

- [x] Product, Auditor, domain, integration, security, and ADR documents reconciled.
- [x] Cross-document consistency report refreshed.
- [x] Stage 1 approval-readiness report refreshed.
- [x] ADR-006 compares .NET 10 LTS/.NET 11 STS, Go 1.27.5, and Python 3.15.3; recommends .NET 10 LTS.
- [ ] Owner accepts/rejects ADR-006 or explicitly defers to a bounded Stage 2 spike.
- [ ] Independent adversarial reviewer challenges requirements, C1–C3, domain invariants, permissions, and threat coverage.
- [ ] Owner explicitly approves the complete Stage 1 baseline.

## Parallel review workstreams

These are role definitions for independent work packages. They do not imply that separate human reviewers or autonomous agents have already executed them.

| Role | Responsibility | Required output |
|---|---|---|
| Product/Requirements Architect | V1 scope, FR/QR coverage, acceptance criteria | Requirement crosswalk and scope-conflict register |
| C4/Software Architect | C1–C3, module ownership, dependency direction | Architecture review and diagram findings |
| Domain Modeler | Six objects, state machines, invariants, serialization boundary | Domain consistency report |
| GitHub API Researcher | Endpoint documentation, permissions, API limits, App/PAT semantics | Rule-to-endpoint-to-permission matrix |
| Windows Security Analyst | DPAPI, ACLs, process/crash-dump exposure, local storage | Threat/control review and PoC checklist |
| Reliability Engineer | Errors, pagination, rate limits, retry, partial results | Failure matrix and conformance cases |
| Terminology/Technical Writer | Domain vocabulary, precise naming, cross-document consistency | Glossary and terminology corrections |
| Adversarial QA Reviewer | Challenge every accepted assumption and acceptance claim | Findings with reproducible evidence or explicit no-finding statement |

## PStack method

Apply the PStack Engineering Protocol in this vault. Relevant practices:
- Inspect before editing; trace the source and current PR state.
- Use /architect for boundaries and signatures.
- Use /arena for competing technical options.
- Use /swarm for independent bounded checks.
- Use /interrogate for adversarial review.
- Use /show-me-your-work to record decisions, evidence, and outcomes.
- Use /reframe for precise domain terminology.
- Use /technical-writing for document-specific review.
- Use the principles: model the domain, boundary discipline, attack the premise, fix root causes, prove it works, and sequence verifiable units.

The PStack reference used here is Timerring's “Taking Over a Codebase with pstack” (2026-12-06): https://blogs.timerring.com/posts/pstack-skills/. The PStack approach is a method, not a claim that multiple agents are available in every execution environment.

## Exit criteria

Stage 1 is complete only when:
1. All V1 product and architecture documents are mutually consistent.
2. Every Auditor FR/QR maps to the PRD, domain, adapter, security, and acceptance contracts.
3. The six-object logical domain model and V1 policy choices are owner-approved.
4. The initial default rule set and permission union are accepted.
5. ADR-006 is accepted or explicitly deferred to Stage 2 with a bounded proof-of-concept.
6. An independent adversarial review is completed or its absence is explicitly accepted as a risk.
7. Remaining implementation evidence gates have owners, stage assignment, and testable acceptance criteria.
8. The owner explicitly approves Stage 1 and authorizes Stage 2 entry.

## Current blockers

- ADR-006: recommended C#/.NET 10 LTS; owner decision required.
- Default rule catalogue: owner confirmation required.
- Independent adversarial review: not yet completed by a separate reviewer.
- Stage 1 approval: not yet granted.

No code is to be written before these blockers are dispositioned.
