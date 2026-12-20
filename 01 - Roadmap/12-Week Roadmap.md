# 12-Week GitHub Mastery Roadmap
<!-- knowledge-state: project_phase=3; phase_status=in_progress -->

The roadmap is outcome-driven. It prioritizes improving the user's real GitHub profile and repositories before building supporting automation. Adjust pacing to repository complexity and actual evidence. Do not skip foundational phases to start a tool prematurely.

## Current status — 2026-12-20

**Current phase: Phase 3 — Repository Improvement & Engineering Standards — IN PROGRESS.** Phase 1 (profile, inventory, and approved cleanup) is complete. Phase 2 (manual repository audits) is **closed with controlled exceptions**. The current status is maintained in [[../00 - Home/Dashboard|Dashboard]] and the authoritative [[../03 - Repository Operations/Phase 2 Closeout and Exception Register|Phase 2 Closeout and Exception Register]]. All engineering work follows [[../00 - Home/PStack Engineering Protocol|PStack Engineering Protocol]]. The 12-week table below is a capability roadmap, not a live phase tracker or a claim that every listed week is complete. Dated progress checkpoints later in this file are historical evidence; they must not override the current dashboard/closeout record.

| Week | Focus | Current outcome / remaining scope |
|---|---|---|
| 1 | Profile and account presentation | **Complete:** profile README, contribution graph, and presentation accepted by the user. |
| 2 | Repository inventory and classification | **Complete:** original 30-repository inventory and user classifications recorded. |
| 3 | Approved cleanup and prioritization | **Complete:** 19 deletions and 3 archives verified; later retirement of `ieee-rREA` recorded. Historical inventory counts remain preserved. |
| 4 | Repository standards | **In progress in Phase 3:** apply PStack and fit-for-purpose README, setup, testing, maintenance, and contribution standards to existing repositories. Do not impose identical scaffolding. |
| 5 | Git workflow, Issues and Projects | **Practiced:** real branches, PRs, reviews, merges, and issue work completed. Remaining project-board workflow is tracked in Virgo issue #4; do not repeat completed Git exercises. |
| 6 | Security governance | **Partially completed:** YOPY and Netvis3d controls were configured/verified to the documented extent; audio and Virgo retain plan-limited or owner-decision exceptions. Use the closeout register; do not claim a portfolio-wide security baseline. |
| 7 | GitHub Actions and CI | **Applied where meaningful:** YOPY, Netvis3d, and audio have verified CI/security workflows. Virgo has no application stack or meaningful test commands yet, so no placeholder workflow is to be added. |
| 8 | Testing and quality | **Applied per repository:** use existing test/quality evidence and only address documented carry-forwards. No flagship repository is being selected. |
| 9 | Releases and publishing | **Not started as a portfolio objective:** add releases or publishing only where a repository has a release-worthy artifact and a verified delivery process. |
| 10 | GitHub CLI and APIs | **Not started:** select a repeatable real maintenance task before introducing automation. |
| 11 | Repository Auditor | **Deferred:** requirements PR #6 is open for owner review; implementation is not authorized. |
| 12 | Open source and final review | **Future:** pursue a suitable contribution when scope and timing permit; verify improvements from existing evidence rather than restarting all audits. |

## Completion criteria

A week or phase is complete only when:
- The capability or improvement has been applied to the real GitHub account or a real repository.
- The result is verified (profile review, repository state, settings evidence, workflow run, test output, etc.).
- The relevant note records decisions and lessons.
- Remaining limitations are explicit.

## Strategy

1. Complete the profile, inventory, approved cleanup, and manual repository audit outcomes — already completed/closed as recorded above.
2. Continue from the Phase 2 closeout register; do not repeat inventory, cleanup, audits, or baseline exercises.
3. Apply remaining approved improvements and fit-for-purpose engineering standards to suitable repositories.
4. Address collaboration, security governance, CI/CD, delivery, and automation capabilities in the later phases where they are not already implemented.
5. Build the Repository Auditor only after the manual audit process has established useful, evidence-based rules and only when explicitly authorized.

The schedule is a guide, not a reason to skip prerequisites. If a phase takes longer, continue until its outcome is verified.

## Progress checkpoint — 2026-12-18

- Repository inventory and user classification: completed (30 repositories).
- Approved cleanup: completed and independently verified (19 deleted, 3 archived).
- Remaining inventory: 8 repositories (5 Keep, 3 Improve).
- CV and GitHub profile screenshot received; initial profile assessment completed.
- Profile README: published to `Rayenbouzaien/Rayenbouzaien`. Its content is constrained to CV/GitHub-backed information and the explicitly requested planned 13-project collection.
- Contribution graph: fixed and verified. The repository uses Git SHA-256 object format; workflow checkout now initializes with `git init --object-format=sha256`, configures the Actions token, fetches `main`, and checks out `FETCH_HEAD`. The generated light and dark SVGs are staged, committed only when changed, and pushed with an explicit `git push origin HEAD:main`.
- Verification evidence: workflow run #5 / ID `50333523526` completed successfully. All steps passed, including checkout, generation, and commit/push. Both `dist/github-contribution-grid-snake.svg` and `dist/github-contribution-grid-snake-dark.svg` were confirmed present on `main`. Commit: `67874a6de0bed29a9f3502721db698349f331144402fc6fc1f245dade3186caa`.
- Earlier failed runs remain in Actions history but are superseded; do not treat them as the current workflow status.
- **Phase 1 closure:** user confirmed the visual review. The streak card was adjusted so current streak, longest streak, and total contribution numbers use `EAF6FF`; README changes were committed and fetched back for verification (commits `7edab02` and `54ae600`).
- **Phase 2 start:** user selected a sequential audit of all eight retained repositories, one by one. First active audit: `PRO-PFE-YOPY`; initial remote findings are recorded in [[../03 - Repository Operations/PRO-PFE-YOPY Audit|the audit record]]. The `Netvis3d` audit is paused after its initial remote inspection. The `cryptanalysis-toolkit` audit is paused until the user's active development there finishes next week. Repository Auditor remains deferred until manual audit criteria are validated.
- Do not repeat repository cleanup or ask for repository classifications again. Do not start the Repository Auditor or Taurus.

## Connected notes

- [[../00 - Home/Execution Strategy and Operating Rules|Execution strategy and operating rules]] — priorities and mandatory assistant workflow.
- [[../02 - GitHub Domains/Domain Map|Domain map]] — capabilities covered by the roadmap.
- [[../03 - Repository Operations/Repository Audit|repository audit]] — practical baseline assessment.
- [[../04 - Automation and CI-CD/Workflow Catalogue|workflow catalogue]] — automation and quality milestones.
- [[../05 - Security/Security Baseline|security baseline]] — security workstream.
- [[../06 - Learning/Official Resources|official resources]] — primary references.
- [[../00 - Home/Virgo Project Map|project map]]


## Phase 2 checkpoint — 2026-12-19

- `PRO-PFE-YOPY` audit and the user-approved remediation checkpoint are complete for now. PR #32 resolved the glob/minimatch Dependabot failures; npm audit reports 0 vulnerabilities. Full PR CI/security and post-merge main CI/security both passed.
- Main protection is active through ruleset `main-protection`. It requires pull requests and blocks deletion/non-fast-forward updates, with CodeQL and code-quality thresholds. CI status checks are not currently required.
- The user explicitly deferred PHPUnit warning/coverage work, historical GitHub cache/PR-ref review, and broader SQLi coverage.
- **Current active audit: `Netvis3d`.** Remote/static inspection is complete; runtime validation remains pending. No software changes have been made.
- `call_safra` is deferred until February 2027. Keep `cryptanalysis-toolkit` paused until the user's active development work finishes. Treat `virgo-knowledge` as internal assistant context rather than a user-facing audit deliverable.


## Scheduling update — 2026-12-19

- The user deferred the `call_safra` repository audit to **February 2027**. Do not begin it before February unless the user explicitly changes the schedule.
- `Netvis3d` is active now at the user's direction; remote/static inspection is complete and runtime validation remains pending. `cryptanalysis-toolkit` remains paused pending completion of the user's active development.


## NetVis3D remediation execution — 2026-12-19

- Opened [PR #1](https://github.com/Rayenbouzaien/Netvis3d/pull/1) from `security/runtime-audit-remediation`.
- Implemented fail-closed external API binding, fallback dashboard XSS escaping, removal of duplicate sniffer process, full-suite launcher gating, TCP reassembly memory caps, README corrections, CI, pip-audit, CodeQL, and Dependabot.
- Added regression tests for API bind policy and TCP reassembly memory limits.
- CI run `50489995275` and Security run `50489995258` were still running at the latest check.
- Do not count this repository as audited/closed yet. Merge requires green checks; closure additionally requires runtime validation.


## NetVis3d merge checkpoint — 2026-12-19

- PR #1 merged to `main` as `018bc44fdd398a035c7e2b77d35bcec8558f8c2e`.
- Full pytest CI passed: run #50489995275.
- pip-audit and CodeQL passed: Security run #50489995258.
- Follow-up issue #2 tracks target-environment runtime validation, browser token/session redesign, API injection bounds, secret-scanning/push-protection verification, and main branch protection.
- Static remediation is merged; do not close the Netvis3d audit until runtime validation is recorded.


## Netvis3d automation checkpoint — 2026-12-19

- PR [#8](https://github.com/Rayenbouzaien/Netvis3d/pull/8) is open for short-lived browser sessions, query-token removal, WebSocket expiry, strict injection validation/body cap, replay authentication, capture-privacy documentation, SHA-pinned Actions, and a Windows/Ubuntu × Python 3.11/3.14 CI matrix with weekly CI.
- Initial CI attempts had 129 passing tests and one WebSocket fixture-token mismatch; the test was corrected and the final matrix passed.
- PR #8 merged as `1f894fd0a7050a35d3aac9d889133a2b9cfe6b2b`. PR CI `50509462616` passed all four matrix jobs; PR Security `50509462586` passed pip-audit and CodeQL.
- Post-merge CI `50509579874` passed all four matrix jobs; Security `50509579866` passed pip-audit and CodeQL. Runtime and repository-settings gates remain open.


## Netvis3d automation merged — 2026-12-19

- PR #8 merged as `1f894fd0a7050a35d3aac9d889133a2b9cfe6b2b` after green PR checks.
- CI verified Ubuntu and Windows on Python 3.11 and 3.14; pip-audit and CodeQL passed.
- Browser sessions, WebSocket session expiry, strict injection validation/body cap, replay authentication, capture privacy documentation, SHA-pinned workflows, and weekly CI are now on `main`.
- Remaining gates are target-Windows/Npcap runtime validation, GitHub secret scanning and push protection, main branch ruleset, and license ownership confirmation. Keep issue #2 open until evidenced.


### Required check contexts for the pending main ruleset

`CI / Python 3.11 / ubuntu-latest`; `CI / Python 3.11 / windows-latest`; `CI / Python 3.14 / ubuntu-latest`; `CI / Python 3.14 / windows-latest`; `Security / Python dependency audit`; `Security / CodeQL analysis`. These names are confirmed from the green jobs, but no ruleset was configured through the available connector.


**CI closure update (2026-12-19):** Both GitHub Actions workflows are confirmed active. Cross-platform CI passed on Ubuntu/Windows with Python 3.11/3.14; pip-audit and CodeQL passed in PR and post-merge runs. Dependabot weekly pip/Actions updates are configured. Added live CI and Security badges to the Netvis3d root README (commit `e319a7eec2eb58b7503632de4e71579de83cb0e0`). GitHub rulesets GET returned an empty list (no rulesets). Legacy branch-protection GET returned 403 due to integration permissions. The connected GitHub toolset exposes no settings-write action, so no `main` ruleset or branch-protection change was made. Six verified required-check contexts are recorded in Netvis3d issue #2. CI implementation is complete; GitHub repository governance settings remain a separate unresolved gate.


## Netvis3d CI/governance checkpoint — 2026-12-19

- CI workflow implementation and automation complete; latest main matrix run `50512308558` passed all four Ubuntu/Windows × Python 3.11/3.14 jobs. Latest main Security run `50512308514` passed pip-audit and CodeQL.
- User imported the `main-ci-protection` ruleset. GitHub API independently confirms active enforcement on `main`, six required check contexts, strict up-to-date policy, deletion/force-push protection, CodeQL and code-quality thresholds, and no bypass actors.
- PR #9 opened for README documentation of the controls and correction of the detailed README's stale date. Its CI, Security, and Advanced Security scan were still in progress at last poll.
- Netvis3d remains the active Phase 2 audit. Do not close it yet: Windows/Npcap runtime evidence, secret-scanning/push-protection settings, and license/ownership confirmation remain outstanding.


**Supersession notice:** Older CI closure notes stating that no `main` ruleset was configured predate the user's import. The active `main-ci-protection` ruleset is now verified on GitHub (ID `29992385`); see the checkpoint above.


## Ruleset required-check validation — 2026-12-19

- Real PR merge validation exposed a check-context mismatch: GitHub reported all six required checks as expected despite green jobs because ruleset contexts included workflow prefixes not present in actual check-run names.
- Corrected exact contexts and generated `netvis3d-main-ruleset-corrected.json`. PR #9 remains open; do not merge until user imports the corrected ruleset and GitHub recognizes all six checks.


## Netvis3d governance milestone — 2026-12-19

- Corrected active `main-ci-protection` ruleset verified as ID `29993079`, with the six exact required check contexts, strict up-to-date policy, deletion/force-push protection, CodeQL and code-quality thresholds, and no bypass actors.
- Documentation PR #9 merged successfully after all six required checks passed; merge commit `8d1601b7b5b789d6ddfe5bf60d0fb11542430db6`.
- This closes the CI/governance documentation and ruleset configuration milestone for Netvis3d. It does not close the full repository audit: Windows/Npcap runtime validation, secret-scanning/push-protection verification, and license/ownership confirmation remain open.


## Phase 3 kickoff — Repository Improvement & Engineering Standards (2026-12-20)

**Status: IN PROGRESS — explicitly authorized by the user.**

### Purpose in plain language
Phase 2 already examined the repositories and completed real remediation work. Phase 3 continues from those results: finish approved improvements that remain, and make engineering practices more consistent across repositories where they are useful. We are not starting the audits over.

### Scope
1. Use the Phase 2 closeout register and individual audit notes as the existing backlog and evidence.
2. Select the next actionable item already recorded there; refresh only the live GitHub state needed to confirm it is still open.
3. Apply approved improvements in small, reviewable changes.
4. Establish fit-for-purpose standards for documentation/setup, tests and quality gates, security/maintenance, and collaboration. Standards must match each repository; do not copy identical scaffolding everywhere.
5. Keep items requiring a user decision, blocked by plan/permissions, or explicitly deferred separate from approved work.
6. Verify each result and append dated evidence to the relevant audit note and dashboard.

### Explicit exclusions
- No repeat profile optimization, inventory, classification, cleanup, full repository audit, flagship-selection exercise, or baseline exercise.
- No Repository Auditor implementation and no Taurus.
- Do not resume `cryptanalysis-toolkit` until the user confirms its active development is finished.
- Do not start the `call_safra` full audit before February 2027 unless the user changes that schedule.
- Preserve user-deferred YOPY work and do not merge Netvis3d Dependabot PRs without review and explicit authorization.

### Entry rule
Phase 2 findings and carry-forwards are the starting point. The next task must come from that existing register, not from a newly invented selection process. The user has already authorized Phase 3; do not ask them to repeat that instruction.


## Phase 3 progress checkpoint — 2026-12-20

- Added [[../00 - Home/PStack Engineering Protocol|PStack Engineering Protocol]] as the mandatory engineering lifecycle and playbook-routing standard; linked it from the Project Map, Execution Strategy, and Dashboard.
- Corrected the Phase 3 definition across Dashboard, Execution Strategy, and this roadmap: it now continues from Phase 2 evidence and approved carry-forwards; it does not restart audits or require a flagship-selection/baseline exercise.
- Reviewed Netvis3d Dependabot PRs #3–#7 against live GitHub state. All five are currently mergeable, and each has successful CI and Security workflow runs.
- All five PRs remain open and unmerged. Merge authorization is still required from the user.
- Evidence and supersession notes are recorded in the Netvis3d audit and Phase 2 closeout register.