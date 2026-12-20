# VIRGO Platform — Product Requirements and Architecture

**Status:** READY FOR PRODUCT DEFINITION; implementation not authorized until architecture decisions are approved.

## Objective

Build VIRGO as the engineering operations, repository governance, and CI/CD platform for the 13-project collection. It must audit, verify, maintain, update, and safely remediate the target projects while preserving their independence and preventing unverified changes from breaking existing functionality.

The authoritative product mission and safety invariants are in `Rayenbouzaien/virgo/README.md`.

## Required product capabilities

1. Repository discovery and project-specific technical profiles.
2. Evidence-backed code, architecture, dependency, configuration, and security audits.
3. Per-project CI/CD orchestration using verified commands and project-specific policies.
4. Dependency/runtime/action/tool update intelligence and compatibility assessment.
5. Defect detection, risk classification, and remediation planning.
6. Isolated, reviewable fixes with regression and compatibility verification.
7. Controlled merge/deployment gates and explicit approval boundaries.
8. Post-change health verification, monitoring, and recovery support.
9. Consolidated reporting with traceable evidence and honest unknown states.

## Architecture questions to resolve

- GitHub App, OAuth, fine-grained PAT, or another integration model; permissions and installation boundaries.
- Control-plane architecture and target-project execution isolation.
- Project profile schema and evidence/finding data model.
- Plugin/adapter interface for heterogeneous languages and build systems.
- Policy engine, risk tiers, approval model, and audit trail.
- Workflow triggering/observation and runner strategy.
- Secret storage, credential rotation, and least privilege.
- Scheduling, event processing, retries, idempotency, and rate-limit handling.
- Reporting, notifications, and operational observability.
- Recovery model, retention, and data deletion.
- Implementation language, framework, database, hosting, and cost constraints.

Do not choose technologies before comparing them against the requirements and operating constraints.

## First bounded deliverable

Produce a product requirements document and architecture decision set covering:
- Actors and core use cases.
- Functional and non-functional requirements.
- Trust boundaries and threat model.
- Project onboarding/profile lifecycle.
- Audit and evidence lifecycle.
- CI/CD and remediation lifecycle.
- Risk tiers and human approvals.
- Failure isolation, recovery, and reliability.
- Stack options and a reasoned selection.

## Acceptance criteria

- Every requirement is testable or explicitly marked as a decision.
- Every capability has a clear boundary and evidence model.
- Target projects remain independent and are never assigned an assumed stack.
- Default integration behavior is read-only.
- Write automation is opt-in, risk-tiered, isolated, and reviewable.
- High-impact actions require explicit human authorization.
- No technology stack or implementation architecture is silently invented.
- Architecture decisions identify trade-offs, failure modes, and recovery behavior.

## PStack controls

Use PStack requirements/interrogation and architecture playbooks, followed by blast-radius and verification reviews. Inspect the current VIRGO repository, open PRs/issues, and relevant existing decisions before drafting. Do not duplicate or silently supersede an existing proposal; reconcile it with the new product mission and record the disposition.

## Next action

Inspect the existing VIRGO issue/PR state and the prior read-only auditor specification. Determine which parts remain valid, which conflict with the platform mission, and whether a new PRD/architecture document should supersede them. Do not merge or close existing GitHub items without explicit authorization.
