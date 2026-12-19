# Virgo — Dashboard

> A practical operating system for improving the user's real GitHub presence, repositories, engineering practices, and mastery of GitHub through implementation and verifiable evidence.

## Current phase

**Phase 2 — Repository audits (in progress)**

Phase 1 is complete. The user chose to audit all eight retained repositories sequentially. Current repository: `PRO-PFE-YOPY`; its initial audit and a substantial security/repository-hygiene remediation are recorded in [[../03 - Repository Operations/PRO-PFE-YOPY Audit|its audit record]]. The reachable histories have been rewritten and the cleanup record covers the previously audited branch tips. Current repository inspection shows 10 branch refs, including Dependabot and security-update branches; their tip/history status must be checked before claiming every current ref is clean. The SQL injection regression workflow has passed on run #4: it exercised authentication, parent isolation, literal SQL metacharacters, date filters, and SQLMap against three authenticated endpoints, with no injectable parameter identified at risk 1 / level 1. Main CI/security run #96 also passed (118 JS, 72 PHP with 3 warnings, 82 Python; Semgrep 0 findings; Composer and pip audits passed; npm retains 18 moderate dev/test advisories). The `Netvis3d` audit is paused after its initial remote inspection. The `cryptanalysis-toolkit` audit is also paused while the user completes active development there next week.

The repository inventory and approved cleanup are complete: 30 repositories inventoried, 19 deleted, 3 archived, and 8 retained (5 Keep, 3 Improve).

The public special profile repository `Rayenbouzaien/Rayenbouzaien` contains a CV-based profile README. Content is restricted to information supported by the CV or the user's actual GitHub presence, plus a short section describing the planned 13-project collection. Do not add individual projects or claims that the user has not explicitly confirmed. The README uses a compact language table and a repository-generated contribution graph.

### Contribution graph — verified

The graph workflow issue is resolved. The profile repository uses Git's SHA-256 object format, so the workflow now initializes the checkout with `git init --object-format=sha256`, fetches `main`, and checks it out. It then generates both light and dark SVGs and commits/pushes them explicitly with `git push origin HEAD:main` rather than relying on an auto-commit action's upstream-branch detection.

- Latest workflow run: [Run #5 — successful](https://github.com/Rayenbouzaien/Rayenbouzaien/actions/runs/50333523526).
- Run ID: `50333523526`; commit: `67874a6de0bed29a9f3502721db698349f331144402fc6fc1f245dade3186caa`.
- Verified all job steps passed: setup, SHA-256 checkout, graph generation, and commit/push.
- Verified both files exist on `main`: `dist/github-contribution-grid-snake.svg` and `dist/github-contribution-grid-snake-dark.svg`.
- Earlier failed runs remain in Actions history; they are superseded by the successful run.
- Visual review completed by the user. The profile layout and graph were accepted; the streak card's current streak, longest streak, and total contribution numbers were adjusted to near-white (`EAF6FF`) for readability.

Next: enable and verify the `main` branch ruleset through GitHub repository settings; the connected GitHub integration can inspect but cannot mutate rulesets. All 10 current branch refs report `protected: false`, and the only ruleset (`nothing`) is disabled. Review GitHub historical PR/cache references and complete npm moderate advisory remediation/PHPUnit warning follow-up. The SQLMap run passed within its documented endpoint and low-intensity scope. Do not describe YOPY as vulnerability-free or fully security-cleared. Resume `cryptanalysis-toolkit` after the user's current development work finishes. `Netvis3d` remains paused. Do not start the Repository Auditor or Taurus yet; both remain deferred.

## Relevant profile context

- Current status: third-year Computer Science / Software Engineering student at ESST, expected to graduate in **June 2027**.
- The CV reports TryHackMe global Top 3%, Vecn'a Algorithm 2.0 Hackathon first prize, cybersecurity/GRC experience, software testing, networking, and software engineering projects. Treat CV claims as user-provided evidence until independently verified where necessary.
- The user is developing a collection of 13 projects inspired by the zodiac: Virgo is the first; Taurus is planned next but deferred; Didymoi is used instead of Gemini; Ophiuchus is the 13th sign.
- The collection will have a shared umbrella identity, while each project retains its own identity. The umbrella name and visual system are not yet decided.
- Keep the collection as a secondary portfolio identity. The GitHub profile must communicate the user's real technical work and current student status clearly.

## Execution strategy

- [[Execution Strategy and Operating Rules|Read the execution strategy and mandatory operating rules]]
- [[Virgo Project Map|Open the project map]]
- [[../01 - Roadmap/12-Week Roadmap|12-week roadmap]]

## Main workstreams

### 1. Improve the real GitHub account and repositories — primary
1. Review and improve the GitHub profile.
2. Inventory repositories and record the user's classifications.
3. Execute approved cleanup and verify repository states.
4. Select and improve a flagship repository.
5. Apply repository standards, security, collaboration, CI/CD, releases, and advanced GitHub capabilities.

### 2. Build useful software and automation — supporting
- Build the GitHub Repository Auditor later, after manual audit criteria have been applied and validated.
- Build automation when it solves a demonstrated recurring need.

## Knowledge navigation

- [[02 - GitHub Domains/Domain Map|GitHub domain map]]
- [[03 - Repository Operations/Repository Audit|Repository audit checklist]]
- [[04 - Automation and CI-CD/Workflow Catalogue|CI/CD catalogue]]
- [[05 - Security/Security Baseline|Security baseline]]
- [[06 - Learning/Official Resources|Official resources]]
- [[07 - Templates/Repository README Template|README template]]
- [[08 - Work Items/GitHub Repository Auditor|Repository Auditor work item]]

## Weekly review

- What real GitHub profile or repository improvement was completed?
- What evidence verifies it?
- What remains insecure, undocumented, or poorly maintained?
- What is the next action in the current phase?
- Were decisions and progress recorded in this knowledge base?

## Status

The Obsidian knowledge base and Virgo software repository are separate. The initial inventory covered 30 repositories (21 public, 9 private). Cleanup is complete: 19 deleted, 3 archived, and 8 retained (5 Keep, 3 Improve). CV and profile screenshot received; initial profile assessment completed. The profile README is published. The contribution graph workflow is now verified successful, and both generated SVGs are present on `main`. Phase 1 is complete: the user confirmed the live profile visual review, and streak-stat number contrast was corrected and verified in the README. Current phase: sequential manual audits of all 8 retained repositories; `PRO-PFE-YOPY` remains active. Its reachable Git history and current branch tips were checked, dependency remediation is merged, and main protection is active. Dynamic SQLMap regression passed for three authenticated endpoints at risk 1 / level 1. The latest full PR CI/security run passed: 118 JS, 72 PHP (3 warnings), 82 Python; Semgrep, both CodeQL jobs, Dependency Review, Composer audit, pip-audit, and npm audit all passed. npm audit now reports 0 vulnerabilities after the glob/minimatch overrides. Main protection is active via `main-protection`; CI status checks are not yet required by that ruleset. Post-merge main CI/security run #50487047181 is now fully green, including both CodeQL jobs. Historical GitHub cache/PR-ref review and PHPUnit coverage/warning follow-up remain deferred. `Netvis3d` is paused, and `cryptanalysis-toolkit` is paused during active development. The Repository Auditor and Taurus remain deferred.

## Graph navigation

- [[Virgo Project Map]]
- [[Execution Strategy and Operating Rules]]
