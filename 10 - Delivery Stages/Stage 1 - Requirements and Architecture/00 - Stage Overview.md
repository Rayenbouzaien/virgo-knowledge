# Stage 1 — Requirements and Architecture

**Status:** Documentation baseline substantially reconciled; not approved or closed.  
**Product:** VIRGO V1 — local-first Windows GitHub repository auditor.  
**Authority:** Product decisions belong to the owner; the product repository is authoritative for public/product specifications.

## Objective

Establish an implementation-ready, technology-neutral foundation. Stage 1 defines what V1 does, its boundaries, domain contracts, architecture, GitHub access, security/reliability requirements, and verification strategy. It does not implement the application.

## Fixed decisions

- Windows first, one local operator, local CLI.
- Preserve a credible future path to Linux and macOS.
- Read-only GitHub API inspection of explicitly selected repositories.
- GitHub App preferred; constrained fine-grained PAT fallback.
- Six approved domain objects: Operation, Capability, Evidence, Finding, AuditResult, Report.
- 30-day operational logs; 90-day reports/evidence metadata; no raw payload retention by default.
- No target-code execution, source-tree scanning, repository mutation, hosted service, multi-user V1, or dynamic plugins.
- No language selected. ADR-006 defers selection to a comparative Stage 2 spike.

## Deliverables

- Approved PRD and Auditor requirements.
- C1 System Context, C2 Container, C3 Component diagrams; C4 deferred until source exists.
- Six-object logical domain contract and Core/adapter boundaries.
- Rule catalogue and endpoint/permission matrix.
- Failure/partial-result semantics.
- Windows security, credential, retention, and privacy design.
- ADRs, requirements traceability, and independent review.
- Stage 2 incremental build sequence.

## Current exit blockers

1. Independent adversarial review by a reviewer other than the author.
2. Owner confirmation of the default rule catalogue (Metadata: read + Contents: read; Actions/Admin remain opt-in).
3. Resolve/disposition review findings.
4. Final Stage 1 closeout report and explicit owner approval.

## Deferred to later stages

- Comparative language/runtime spike and Windows credential POC: Stage 2.
- Live GitHub App endpoint conformance and retention enforcement tests: Stage 3.
- C4 code-level diagram: after implementation structure exists.

## Authoritative tracking

- Product PR: https://github.com/Rayenbouzaien/virgo/pull/9
- Stage 1 acceptance issue: https://github.com/Rayenbouzaien/virgo/issues/17
- Technology feasibility spike: https://github.com/Rayenbouzaien/virgo/issues/18

No Stage 2 implementation begins before explicit Stage 1 approval.
