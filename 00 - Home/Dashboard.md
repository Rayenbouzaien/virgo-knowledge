# Virgo — Dashboard

> Operating dashboard for improving the user's real GitHub presence, repository engineering, security practices, and GitHub mastery through verifiable work.

## Current state — 2026-12-20

**Phase 3 — Repository Improvement: IN PROGRESS.** Phase 2 (manual repository auditing) is closed with controlled exceptions.

Phase 1 is complete:
- GitHub profile and special profile README completed.
- Repository inventory, classification, and approved cleanup completed.
- Contribution-graph workflow and visual refinements verified.

Phase 2 is closed administratively. This does not certify every repository as secure or production-ready. The exact exceptions, limitations, and deferred work are in [[../03 - Repository Operations/Phase 2 Closeout and Exception Register|Phase 2 Closeout and Exception Register]].

## Repository audit register

| Repository | Current disposition |
|---|---|
| [[../03 - Repository Operations/PRO-PFE-YOPY Audit|PRO-PFE-YOPY]] | Audit checkpoint complete; user-approved testing/history/branch follow-ups carried forward |
| [[../03 - Repository Operations/Netvis3d Audit|Netvis3d]] | Baseline audit complete; five Dependabot PRs and private vulnerability-reporting verification carried forward |
| [[../03 - Repository Operations/audio Audit|audio]] | Implementation merged and owner-tested; private-repository governance/security/metadata exceptions carried forward |
| [[../03 - Repository Operations/virgo Audit|virgo]] | Baseline audit complete; documentation-only shell, metadata/governance follow-ups recorded |
| [[../03 - Repository Operations/cryptanalysis-toolkit Audit|cryptanalysis-toolkit]] | Deferred until user confirms active development is finished |
| [[../03 - Repository Operations/call_safra Audit|call_safra]] | Metadata snapshot recorded; full audit deferred until February 2027 |
| `ieee-rREA` | Retired by deletion; historical audit preserved |
| `virgo-knowledge` | Internal knowledge base; not a portfolio audit deliverable |

## Account and inventory snapshot

The original inventory covered 30 repositories (21 public, 9 private). Nineteen were deleted and three archived; eight were initially retained. The later deletion of `ieee-rREA` leaves seven retained records: six project repositories and this internal knowledge base.

The live connected-account listing on 2026-12-20 returned 11 repositories: seven retained, three archived, and the separate special profile repository `Rayenbouzaien/Rayenbouzaien`. The profile repository was created outside the original 30-repository snapshot.

See [[../03 - Repository Operations/GitHub Account Repository Inventory|GitHub Account Repository Inventory]] for the exact historical inventory and current reconciliation.

## Operating rules

1. Consult the relevant knowledge notes and current GitHub evidence before acting.
2. Treat `virgo-knowledge` as the source of truth for decisions, evidence, and status; treat `virgo` as the separate software repository.
3. Distinguish verified, owner-confirmed, inferred, unknown, deferred, and blocked states.
4. Never interpret unavailable permissions or API fields as proof that a security control is disabled.
5. Never delete repositories/files/branches, change visibility, or alter consequential settings without explicit approval.
6. Never merge a pull request without explicit authorization.
7. Preserve historical evidence; add dated corrections rather than silently rewriting the event chronology.
8. Verify every write by fetching the updated file or resource again.
9. Do not call a repository vulnerability-free or fully secure based only on passing CI or a limited scan.
10. Do not start the Repository Auditor or Taurus unless the user explicitly resumes those work items.

## Phase 3 — Repository Improvement

**Goal:** turn audit findings into measurable improvements in selected real repositories. This is not a new profile redesign, another inventory exercise, or the Repository Auditor software project.

**First milestone:** select one flagship repository using evidence-based criteria (project maturity, relevance to the user's target engineering profile, demonstrable functionality, maintainability, and realistic improvement scope). Then establish a baseline, agree on a bounded improvement plan, implement changes through reviewable commits/PRs, run tests and security checks, and verify the result. Only after the flagship improvement is accepted should proven standards be propagated to other suitable repositories.

Phase 2 exceptions remain tracked in the closeout register; Phase 3 does not erase or silently resolve them.

## Knowledge navigation

- [[Execution Strategy and Operating Rules]]
- [[Virgo Project Map]]
- [[../03 - Repository Operations/Repository Audit|Repository Audit checklist]]
- [[../03 - Repository Operations/Phase 2 Closeout and Exception Register|Phase 2 closeout]]
- [[../02 - GitHub Domains/Domain Map|GitHub domain map]]
- [[../04 - Automation and CI-CD/Workflow Catalogue|CI/CD catalogue]]
- [[../05 - Security/Security Baseline|Security baseline]]
- [[../06 - Learning/Official Resources|Official resources]]
- [[../08 - Work Items/GitHub Repository Auditor|GitHub Repository Auditor work item]]
