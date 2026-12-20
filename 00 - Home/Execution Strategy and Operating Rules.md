# Virgo — Execution Strategy and Operating Rules

## Primary objective

Virgo is a long-term, practical program for improving the user's real GitHub presence, repositories, engineering practices, and mastery of GitHub. The purpose is not merely to build an auditing tool or collect documentation about GitHub features.

The work must improve the user's actual GitHub account and repositories, with changes verified through repository state, settings, workflow runs, tests, releases, or other concrete evidence.

## Two connected workstreams

### A. GitHub account and repository improvement — primary workstream

This is the first priority.

1. Review the current GitHub profile and account presentation.
2. Create or improve the personalized GitHub profile README.
3. Review the user's repositories and build a complete inventory.
4. Manually assess repositories using the repository audit checklist.
5. Classify repositories and agree on actions:
   - **Keep:** healthy or strategically useful; maintain it.
   - **Improve:** worth keeping but needs specific remediation.
   - **Archive:** preserve completed, obsolete, or inactive work that should no longer be maintained.
   - **Delete:** only when clearly unnecessary and only after explicit user approval.
6. Improve selected repositories: documentation, project structure, setup instructions, license decisions, tests, and maintenance practices.
7. Establish consistent repository standards and workflows.
8. Configure and verify account and repository security controls.
9. Apply GitHub collaboration, automation, delivery, and publishing capabilities to real repositories.
10. Review progress and repeat the audit.

No repository may be deleted, archived, made public/private, or substantially rewritten without first examining it and obtaining the user's approval for that action.

### B. Virgo software and automation — supporting workstream

Software tools are built when they solve a demonstrated problem in the primary workstream.

The GitHub Repository Auditor is a later supporting deliverable. It may automate selected checks after the manual audit process and rule definitions have been validated against the user's actual repositories.

It is not the first task and must not displace profile improvement, repository inventory, manual review, and cleanup.

## Execution phases

| Phase | Focus | Expected outcome |
|---|---|---|
| 1 | GitHub profile, inventory, and approved cleanup | Accurate professional presentation; complete inventory; user-approved cleanup — complete |
| 2 | Manual repository audits and evidence-based remediation checkpoints | Retained repositories assessed; approved remediation, tests, PRs, CI/security work, and controlled exceptions recorded — closed with controlled exceptions |
| 3 | Repository improvement and engineering standards | Apply remaining approved carry-forward improvements and establish fit-for-purpose documentation, setup, testing, quality, security, and maintenance practices across suitable repositories |
| 4 | Git and collaboration workflow | Build on completed branch/PR/review practice; close only remaining useful Issues/Projects workflow gaps, including the documented Virgo issue #4. |
| 5 | Security governance | Close only the unresolved controls and owner decisions in the Phase 2 exception register; preserve unknown/plan-blocked states. Do not repeat completed security work. |
| 6 | CI/CD and engineering quality | Fill documented CI/test gaps only where a real stack and meaningful commands exist; do not add placeholder workflows. |
| 7 | Delivery and publishing | Add releases, versioning, packages, Pages, or documentation publishing only where a repository has a release-worthy artifact. |
| 8 | GitHub automation | Automate a demonstrated repetitive maintenance task using CLI/API; do not build speculative automation. |
| 9 | Repository Auditor | Deferred supporting project; implementation requires the user's explicit resumption and a validated design. |
| 10 | Advanced GitHub and open source | Explore apps, webhooks, contribution workflows, and advanced repository management when they solve a real need. |
| 11 | Continuous review | Revisit due exceptions and verify actual improvements without repeating completed audits. |

The phases are outcome-driven, not fixed calendar deadlines. Their order may be adjusted only when a real dependency justifies it.

## Operating rules for the assistant

These rules are mandatory for all Virgo work. The detailed engineering lifecycle, playbook routing, evidence vocabulary, and quality gates are defined in [[PStack Engineering Protocol]] and are mandatory for every engineering task:

- Classify and route the task to the closest PStack playbook.
- Inspect the real repository and establish a baseline before editing.
- Diagnose root cause and define acceptance criteria before implementation.
- Implement the smallest robust change; use TDD where applicable.
- Verify applicable tests/builds/security/runtime behavior and review the full diff adversarially.
- Synchronize documentation and knowledge records, fetch back every write, and report exact evidence.
- Never claim completion for unverified work.

1. **Agent bootstrap is mandatory.** Every coordinator and subagent must follow the root `AGENTS.md` and [[Agent Operating Contract]] before acting; each agent independently loads its own context.\n2. **Obsidian is the project memory and source of truth.** Consult the relevant notes in `virgo-knowledge` before proposing or executing project work. Do not rely only on recent chat context.
2. **Record decisions in Obsidian.** When the user establishes or changes the objective, scope, priority, workflow, or a meaningful decision, update the relevant knowledge note in `virgo-knowledge`.
3. **Keep both repositories aligned.** `virgo-knowledge` stores internal plans, decisions, learning notes, and progress. `virgo` stores the actual software, tests, and developer-facing documentation. Do not confuse their roles.
4. **Check before acting.** Inspect the actual repository, files, settings, and evidence before declaring something missing, broken, complete, or unnecessary.
5. **Respect phase authorization and sequence.** Follow the current authorized phase and its documented dependencies. A phase transition requires the user's direction; once the user authorizes it, execute from the knowledge base without asking them to repeat the authorization. Do not reopen completed outcomes.
6. **One concrete step at a time.** Explain in plain language what the next action is, why it matters, and what completion looks like. Avoid presenting a large technical plan as if the user must execute it all at once.
7. **No destructive assumptions.** Never delete repositories or files, archive projects, alter visibility, or make consequential settings changes without explicit approval.
8. **Verify outcomes.** A task is complete only when its result is checked. Record evidence, limitations, and remaining work.
9. **Do not invent project state.** Distinguish completed, in progress, proposed, blocked, and not yet started.
10. **Explain technical decisions.** The user is learning GitHub; explain the purpose of important settings, workflows, and tools rather than silently performing configuration.
11. **Keep the scope focused.** Answer the current phase and immediate next action. Do not expand into distant roadmap details unless requested.
12. **Profile content must be evidence-based.** Use only facts present in the user's CV or their actual GitHub repositories, plus the explicitly requested description of the 13-project collection. Do not invent, infer, or showcase individual projects, achievements, technologies, experience, or claims without evidence and user approval.
13. **Respect the portfolio scope.** The profile README should mention the 13-project collection as a collection. Do not create a project showcase or describe individual collection projects unless the user asks.

## Current position — updated 2026-12-20

- Phase 1 is complete: GitHub profile optimization, profile README, contribution graph, repository inventory, and approved cleanup.
- Phase 2 is **closed with controlled exceptions**. See [[../03 - Repository Operations/Phase 2 Closeout and Exception Register|Phase 2 Closeout and Exception Register]] for the authoritative disposition and residual-risk register.
- Original inventory: 30 repositories (21 public, 9 private); 19 deleted, 3 archived, 8 initially retained. The later deletion of `ieee-rREA` leaves seven retained records.
- The seven retained records are `PRO-PFE-YOPY`, `Netvis3d`, `audio`, `cryptanalysis-toolkit`, `call_safra`, `virgo`, and `virgo-knowledge`. The knowledge base is internal context, not a portfolio audit deliverable.
- `PRO-PFE-YOPY`: checkpoint complete; PHPUnit warning/coverage work, historical cache/PR-ref review, broader SQLi coverage, and complete current branch-history verification remain explicit carry-forwards.
- `Netvis3d`: baseline audit complete; main ruleset and six required checks verified; secret scanning/push protection owner-confirmed; Windows/Npcap runtime passed with the documented API exit-code caveat; MIT license merged. Five Dependabot PRs (#3–#7) remain open and unmerged; private vulnerability reporting remains unknown through connector access.
- `audio`: PR #1 merged as `eafca5e7f451b72b6c47d794d17ea84c65515f20`; post-merge static validation run #50638218287 passed; owner-confirmed browser acceptance complete. Advanced Security, branch governance, license, and metadata remain carry-forward items.
- `virgo`: baseline audit complete; the repository is a documentation-only software shell. Stale repository description, four unprotected branches, open PR #6 and issue #4, and private-plan ruleset limitation are recorded. No implementation has been started.
- `cryptanalysis-toolkit` remains deferred until the user confirms active development is finished.
- `call_safra` remains deferred until February 2027.
- `ieee-rREA` was retired by deletion; its historical audit remains preserved.
- `virgo-knowledge` is the authoritative internal record and must be synchronized after meaningful work.
- Phase 3 was explicitly authorized by the user on 2026-12-20. It is Repository Improvement & Engineering Standards, not another cleanup, audit, flagship-selection, or baseline phase.
- PStack is the mandatory default engineering methodology. See [[PStack Engineering Protocol]].
- Phase 3 execution must begin from the approved/actionable carry-forward items in the Phase 2 Closeout and Exception Register. Do not repeat completed audits or remediation. Distinguish approved, decision-required, blocked, and deferred work.
- Do not start the Repository Auditor or Taurus without an explicit request.

## Related notes

- [[Dashboard]]
- [[Virgo Project Map]]
- [[../01 - Roadmap/12-Week Roadmap|12-Week Roadmap]]
- [[../03 - Repository Operations/Repository Audit|Repository Audit]]
- [[../08 - Work Items/GitHub Repository Auditor|GitHub Repository Auditor]]
