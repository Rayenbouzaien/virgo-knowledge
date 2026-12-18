# 12-Week GitHub Mastery Roadmap

The roadmap is outcome-driven. It prioritizes improving the user's real GitHub profile and repositories before building supporting automation. Adjust pacing to repository complexity and actual evidence. Do not skip foundational phases to start a tool prematurely.

| Week | Focus | Required outcome |
|---|---|---|
| 1 | Profile and account presentation | **In progress:** profile README content tightened to CV/GitHub-backed facts and the planned 13-project collection only; language layout changed to a compact table; contribution graph checkout and SVG generation now succeed, but publishing failed because the auto-commit action required an upstream branch. It was replaced with a direct commit and explicit `git push origin HEAD:main`. Verify a fresh run, pushed SVGs, and rendered README before marking complete. |
| 2 | Repository inventory and classification | **Completed:** 30 repositories inventoried and user-classified. |
| 3 | Approved cleanup and prioritization | **Cleanup completed:** 19 deletions and 3 archives independently verified; 8 repositories retained (5 Keep, 3 Improve). |
| 4 | Repository standards | README and setup quality improved; license decisions documented; contribution guidance and templates added where appropriate |
| 5 | Git workflow, Issues and Projects | Branching, commits, pull requests, reviews, labels, milestones, and project tracking practiced |
| 6 | Security baseline | Account 2FA and relevant repository security controls reviewed, configured where available, and verified |
| 7 | GitHub Actions fundamentals | Suitable CI workflow runs on pushes and pull requests |
| 8 | Testing and quality | Automated tests, linting, and appropriate quality gates applied to the flagship repository |
| 9 | Releases and publishing | Versioning, changelog, release process, and GitHub Pages or documentation publishing applied where useful |
| 10 | GitHub CLI and APIs | Repeatable task using GitHub CLI, REST API, or GraphQL API |
| 11 | Repository Auditor | Build a read-only auditor based on audit rules validated during manual repository reviews |
| 12 | Open source and final review | One contribution or documented contribution attempt; repeat repository audit and record verified improvements |

## Completion criteria

A week or phase is complete only when:
- The capability or improvement has been applied to the real GitHub account or a real repository.
- The result is verified (profile review, repository state, settings evidence, workflow run, test output, etc.).
- The relevant note records decisions and lessons.
- Remaining limitations are explicit.

## Strategy

1. Improve the GitHub profile first.
2. Inventory and manually audit repositories.
3. Agree on repository classifications and cleanup actions.
4. Select one flagship repository and improve it end-to-end.
5. Apply proven standards and controls to other repositories.
6. Build the Repository Auditor only after the manual audit process has established useful, evidence-based rules.

The schedule is a guide, not a reason to skip prerequisites. If a phase takes longer, continue until its outcome is verified.

## Progress checkpoint — 2026-12-18

- Repository inventory and user classification: completed (30 repositories).
- Approved cleanup: completed and independently verified (19 deleted, 3 archived).
- Remaining inventory: 8 repositories (5 Keep, 3 Improve).
- CV and GitHub profile screenshot received; initial profile assessment completed.
- Profile README: published to `Rayenbouzaien/Rayenbouzaien` and verified by fetching the committed file. Next step is a visual review of the rendered GitHub profile.
- User context for accurate profile wording: third-year Computer Science / Software Engineering student; expected graduation June 2027.
- Portfolio context: the published README introduces a long-term collection of 13 zodiac-inspired projects. Virgo is first and Taurus is planned next. Didymoi replaces Gemini; Ophiuchus is the 13th. The collection is clearly marked as planned scope rather than completed work.
- Contribution graph: the first two GitHub Actions runs failed during checkout. Logs identified the cause: checkout attempted to fetch the event commit SHA as a remote ref, but Git could not find that ref. Run #3 then revealed the deeper incompatibility: `actions/checkout` initialized a SHA-1 repository, but the remote requires SHA-256 (`fatal: mismatched algorithms: client sha1; server sha256`). The workflow was updated to initialize with `git init --object-format=sha256`, configure the Actions token, fetch `main`, and check out `FETCH_HEAD`. The SHA-256 checkout succeeded and both SVGs were generated. The auto-commit action then failed because the manually created `main` branch had no upstream. The workflow now configures the bot identity, stages the SVGs, commits only when changed, and explicitly pushes `HEAD:main` to `origin`. This fix is committed; a fresh run must verify the push and rendered profile.
- Do not repeat repository cleanup or ask for repository classifications again. Do not start the Repository Auditor or Taurus.

## Connected notes

- [[../00 - Home/Execution Strategy and Operating Rules|Execution strategy and operating rules]] — priorities and mandatory assistant workflow.
- [[../02 - GitHub Domains/Domain Map|Domain map]] — capabilities covered by the roadmap.
- [[../03 - Repository Operations/Repository Audit|Repository audit]] — practical baseline assessment.
- [[../04 - Automation and CI-CD/Workflow Catalogue|workflow catalogue]] — automation and quality milestones.
- [[../05 - Security/Security Baseline|Security baseline]] — security workstream.
- [[../06 - Learning/Official Resources|Official resources]] — primary references.
- [[../00 - Home/Virgo Project Map|Project map]]
