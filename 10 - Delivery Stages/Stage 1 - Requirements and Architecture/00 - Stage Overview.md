# Stage 1 — Requirements and Architecture

**Status: CLOSED — 2026-12-22**
**Product:** VIRGO V1 — local-first Windows GitHub repository auditor.
**Authority:** Product requirements and architecture are authoritative in `Rayenbouzaien/virgo`; this file records operational status.

## Objective and disposition

Stage 1 established the owner-approved, implementation-ready, technology-neutral V1 requirements and logical architecture. It did not implement the application.

**Stage 1 is complete for its defined documentation and logical-design scope.** Owner approval was recorded on 2026-12-22. Product PR #9 was squash-merged to `main` on 2026-12-22 (merge commit `013bab6b755615e06ca1f6be22ed93d4e58915e5eafd0d8a600e3e4ff91aef9f`). The formal closeout report records the acceptance matrix, review provenance, findings disposition, and deferred evidence gates.

## Completed deliverables

- Owner-approved V1 product boundary, goals, non-goals, and requirements.
- C1 System Context, C2 Container, and C3 Component logical architecture; C4 deferred until source code exists.
- Six-object domain contract: Operation, Capability, Evidence, Finding, AuditResult, Report.
- Core/adapter dependency direction and GitHub read-only integration contract.
- Default rule catalogue and endpoint/permission mapping.
- Error taxonomy, unknown semantics, and partial-result behavior.
- Security/threat model, Windows credential/host assessment, retention and privacy design.
- ADRs, requirements traceability, decision disposition register, and Stage 2 sequence.
- Owner policy decisions ratified.
- Separate Copilot Agent adversarial review completed; findings dispositioned and all five PR inline threads resolved. This is AI-agent review, not human reviewer approval.
- Closeout report published and PR #9 merged. No CI workflow/status evidence existed for the reviewed head; no CI pass is claimed.

## Historical Stage 1 technology disposition

At Stage 1 closeout, ADR-006 deliberately deferred language selection to Stage 2. That was correct for the 2026-12-22 closeout record. On 2026-12-23, the owner selected **Go** after reviewing the comparative benchmark. The current decision is recorded in product ADR-006 v0.4.0. This later decision does not reopen or invalidate Stage 1.

## Deferred evidence gates

These were intentionally outside Stage 1 acceptance and remain later-stage work:
- Go Windows 11 x64 standard-user runtime and packaging validation.
- DPAPI CurrentUser and filesystem ACL validation behind platform interfaces.
- GitHub App permission/token conformance and real API behavior.
- Retention/deletion/export enforcement.
- Runtime, contract, integration, negative-permission, pagination, rate-limit, cancellation, and partial-result tests.
- Distribution signing, SBOM, release provenance, and future Linux/macOS portability evidence.

## Authoritative tracking

- [Product repository](https://github.com/Rayenbouzaien/virgo)
- [Stage 1 closeout report](https://github.com/Rayenbouzaien/virgo/blob/main/docs/architecture/reconciliation/07-stage-1-closeout-report.md)
- [Merged Stage 1 PR #9](https://github.com/Rayenbouzaien/virgo/pull/9)
- [Go feasibility issue #18](https://github.com/Rayenbouzaien/virgo/issues/18)

**Exit result:** Stage 1 CLOSED. Stage 2 implementation is not authorized by Stage 1 closeout. The owner-selected Go direction and bounded Go feasibility work are recorded separately; full Minimal Core implementation requires separate explicit owner authorization.
