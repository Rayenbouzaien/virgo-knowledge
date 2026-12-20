# Virgo — Dashboard

> Operating dashboard for improving the user's real GitHub presence, repository engineering, security practices, and GitHub mastery through verifiable work.

## Current state — 2026-12-20

**Phase 3 — Repository Improvement & Engineering Standards: IN PROGRESS.** Phase 2 (manual repository auditing) is closed with controlled exceptions.

Phase 1 is complete:
- GitHub profile and special profile README completed.
- Repository inventory, classification, and approved cleanup completed.
- Contribution-graph workflow and visual refinements verified.

Phase 2 is closed administratively. This does not certify every repository as secure or production-ready. The exact exceptions, limitations, and deferred work are in [[../03 - Repository Operations/Phase 2 Closeout and Exception Register|Phase 2 Closeout and Exception Register]].

## Repository audit register

| Repository | Current disposition |
|---|---|
| [[../03 - Repository Operations/PRO-PFE-YOPY Audit|PRO-PFE-YOPY]] | Audit checkpoint complete; user-approved testing/history/branch follow-ups carried forward |
| [[../03 - Repository Operations/Netvis3d Audit|Netvis3d]] | Baseline audit complete; five Dependabot PRs are green and mergeable but await explicit merge authorization; private vulnerability-reporting state remains unknown |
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

1. Apply [[Agent Operating Contract]] and root `AGENTS.md` before any agent or subagent task; every delegated agent must load its own context.
2. Apply [[PStack Engineering Protocol]] to every engineering task: classify, inspect, diagnose, design, implement, verify, adversarially review, document, and synchronize.
3. Consult the relevant knowledge notes and current GitHub evidence before acting.
4. Treat `virgo-knowledge` as the source of truth for decisions, evidence, and status; treat `virgo` as the separate software repository.
5. Distinguish verified, owner-confirmed, inferred, unknown, deferred, and blocked states.
6. Never interpret unavailable permissions or API fields as proof that a security control is disabled.
7. Never delete repositories/files/branches, change visibility, or alter consequential settings without explicit approval.
8. Never merge a pull request without explicit authorization.
9. Preserve historical evidence; add dated corrections rather than silently rewriting the event chronology.
10. Verify every write by fetching the updated file or resource again.
11. Do not call a repository vulnerability-free or fully secure based only on passing CI or a limited scan.
12. Do not start the Repository Auditor or Taurus unless the user explicitly resumes those work items.
1. Apply [[PStack Engineering Protocol]] to every engineering task: classify, inspect, diagnose, design, implement, verify, adversarially review, document, and synchronize.
2. Consult the relevant knowledge notes and current GitHub evidence before acting.
3. Treat `virgo-knowledge` as the source of truth for decisions, evidence, and status; treat `virgo` as the separate software repository.
4. Distinguish verified, owner-confirmed, inferred, unknown, deferred, and blocked states.
5. Never interpret unavailable permissions or API fields as proof that a security control is disabled.
6. Never delete repositories/files/branches, change visibility, or alter consequential settings without explicit approval.
7. Never merge a pull request without explicit authorization.
8. Preserve historical evidence; add dated corrections rather than silently rewriting the event chronology.
9. Verify every write by fetching the updated file or resource again.
10. Do not call a repository vulnerability-free or fully secure based only on passing CI or a limited scan.
11. Do not start the Repository Auditor or Taurus unless the user explicitly resumes those work items.

## Phase 3 — Repository Improvement & Engineering Standards

**Status: IN PROGRESS — explicitly authorized 2026-12-20.**

**Goal:** continue from the actual Phase 2 evidence. Apply the remaining approved improvements and establish consistent, fit-for-purpose engineering practices across the retained repositories.

Phase 2 already included repository-by-repository audits, cleanup, remediation, pull requests, tests, CI/security work, and evidence capture. Phase 3 must build on that work; it must not repeat it.

**Execution rules:**
1. Use the Phase 2 closeout register and repository audit notes as the backlog and evidence base.
2. Refresh only the live state needed to act on a specific carry-forward item; do not restart repository audits or establish another portfolio baseline.
3. Work on already-identified, actionable improvements in priority order. Separate approved work from items requiring a user decision, blocked items, and scheduled/deferred items.
4. Apply engineering standards where they fit the repository: documentation and setup conventions, tests and quality gates, security/maintenance practices, and collaboration conventions. Do not impose identical scaffolding on every project.
5. Make changes reviewable and verify them. Never merge PRs, change consequential settings, or perform destructive actions without explicit authorization.
6. Record evidence and update this knowledge base after meaningful work.

**Not Phase 3 tasks:** profile redesign, inventory/classification, cleanup repetition, another full audit, a new flagship selection exercise, or a fresh baseline exercise. Do not start the Repository Auditor or Taurus.

**Carry-forward constraints:** `cryptanalysis-toolkit` remains paused pending the user's confirmation; `call_safra` remains deferred until February 2027. User-deferred YOPY items remain deferred. Netvis3d Dependabot PRs remain unmerged pending review/authorization. Unknown or plan-blocked settings must remain labelled unknown/blocked.

**Immediate execution rule:** choose the next concrete task from the existing Phase 2 carry-forward register, using current live evidence only to confirm that task is still actionable. Do not ask the user to repeat prior decisions or redo completed work.

## Phase 3 execution checkpoint — 2026-12-20

**Completed:** live review of the five Netvis3d Dependabot PRs (#3–#7). All five are currently mergeable and each has successful CI and Security workflow runs. All remain open and unmerged pending explicit user authorization. The detailed evidence is recorded in [[../03 - Repository Operations/Netvis3d Audit|Netvis3d Audit]] and the carry-forward state is updated in the [[../03 - Repository Operations/Phase 2 Closeout and Exception Register|Phase 2 Closeout and Exception Register]].

**PStack governance revision:** complete for the core knowledge system. The canonical PStack protocol is linked from the Dashboard, Project Map, Execution Strategy, Roadmap, Domain Map, repository audit checklist, Workflow Catalogue, Security Baseline, and Auditor work item. Current audit and exception records were reconciled without reopening completed audits.

**Netvis3d PR decision:** PRs #3–#7 remain open and unmerged. Their green CI/Security results and mergeability do not grant merge authorization.

## Agent coordination

All agents and subagents must follow [[Agent Operating Contract]]; root `AGENTS.md` is the mandatory bootstrap entrypoint. The coordinator owns scope, task state, review, and synchronization. Subagents are read-only by default and must return evidence-backed handoffs.

## Agent coordination hardening — 2026-12-20

**Implemented and merged:** PR #5 adds the mandatory root `AGENTS.md` entrypoint, the canonical Agent Operating Contract, and PStack/Dashboard/README integration. The contract defines per-agent bootstrap, source precedence, context bundles, coordinator ownership, read-only-by-default subagents, single-writer rules, evidence-backed handoffs, task-state transitions, contradiction handling, and synchronization.

**Implemented and merged in the software repository:** `Rayenbouzaien/virgo` PR #7 adds its root `AGENTS.md`, requiring every agent working on the software repository to load the private knowledge contract and current project state before acting.

**Superseded mistake:** knowledge-linter PR #4 was closed without merging because it treated the vault as a standalone software target and did not solve agent/subagent context coordination. No linter workflow from that PR is active on `main`.

**Verification boundary:** changed files were fetched back from GitHub after writes and after merges. This establishes repository-level instructions for agent runtimes that honor `AGENTS.md`; runtime-specific enforcement still depends on each agent runner loading repository instructions. Do not claim universal runtime enforcement without testing that runner.

## Knowledge navigation

- [[Agent Operating Contract]]
- [[Execution Strategy and Operating Rules]]
- [[Virgo Project Map]]
- [[../03 - Repository Operations/Repository Audit|Repository Audit checklist]]
- [[../03 - Repository Operations/Phase 2 Closeout and Exception Register|Phase 2 closeout]]
- [[../02 - GitHub Domains/Domain Map|GitHub domain map]]
- [[../04 - Automation and CI-CD/Workflow Catalogue|CI/CD catalogue]]
- [[../05 - Security/Security Baseline|Security baseline]]
- [[../06 - Learning/Official Resources|Official resources]]
- [[../08 - Work Items/GitHub Repository Auditor|GitHub Repository Auditor work item]]
