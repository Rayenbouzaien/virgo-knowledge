# Repository Audit — PRO-PFE-YOPY

## Current status — rechecked 2026-12-20

**Disposition:** Phase 2 checkpoint complete; explicitly accepted follow-ups remain.

Live GitHub recheck:
- Public repository, default branch `main`; `main` reports protected.
- No open issues and no open pull requests at recheck.
- Eleven branches are present; only `main` reports protected. The other ten branch refs are unprotected.
- Repository description is unset and topics are empty.
- Main protection ruleset `main-protection` (ID `29982280`) is active. It requires PRs and review-thread resolution and enforces CodeQL/code-quality thresholds, but does **not** require CI status checks.
- The prior history cleanup evidence covers the branch tips inspected at that time. Current branch tips have not all been independently checked for rewritten-history residue; do not claim all refs are clean.
- Previous CI evidence includes 118 JavaScript tests, 72 PHP tests with 3 warnings, and 82 Python tests. The dependency-refresh workflow reported npm audit 0 vulnerabilities, while a later broad CI snapshot recorded 18 moderate npm development/test advisories. Re-run a fresh dependency audit before making a current dependency-clean claim.

Carry-forward items remain as explicitly deferred by the owner: PHPUnit warning/coverage work, historical GitHub cache and PR-ref review, broader SQL injection coverage beyond the three authenticated endpoints tested at risk 1 / level 1, and full branch-tip/history verification. The SQLMap result is limited to its documented endpoints and low-intensity settings.

This is a checkpoint disposition, not a vulnerability-free or fully security-cleared declaration. See the dated sections below for the original evidence and remediation chronology.

**Historical status at the initial audit checkpoint (2026-12-18):** Security and repository-hygiene remediation completed; application-level audit was then pending. The current checkpoint disposition and accepted follow-ups are recorded at the top of this note.  
**Audit date:** 2026-12-18  
**Repository:** [Rayenbouzaien/PRO-PFE-YOPY](https://github.com/Rayenbouzaien/PRO-PFE-YOPY)  
**Visibility:** Public  
**Default branch:** `main`  
**Repository size reported by GitHub:** 310,221 KB (approximately 303 MiB)  
**Initial inspected tree SHA:** `ee43c98db74944f14c16253a779a79566db5adfe`  
**Remediated `main` commit:** `7b4a7d482385b570b49acbf2dec6cdeadf892836`

> This is a remote first-pass audit of GitHub metadata and tracked files. No code was changed and no tests were executed. The repository is public, so tracked files and historical content must be treated as externally accessible.

## 1. Project context and scope

YOPY is a child-focused educational and digital-safety platform with child games, parent monitoring/dashboard capabilities, administration, and behavior-based analysis. The established implementation direction is PHP + JavaScript + Bootstrap + MySQL, using deterministic/rule-based analysis rather than ML/LLM services. The current codebase contains a large number of game modules and multiple areas of parent/admin functionality.

Audit constraints:
- Preserve the existing game paths and project functionality; do not remove or rename games as a cleanup shortcut.
- Treat the active PFE implementation as evolving. Audit and document first; agree before changing source code or repository structure.
- Keep the current PHP/JavaScript/MySQL architecture; do not introduce a framework or DDD redesign as an assumed improvement.
- Distinguish current implementation from older documentation and stale files.

## 2. Repository identity and GitHub metadata

- [x] Repository name: `PRO-PFE-YOPY`.
- [ ] Repository description is empty (`description: null`).
- [x] Visibility: public.
- [ ] No repository topics are configured.
- [x] Default branch: `main`.
- [ ] Seven branches were returned: `main`, `RahmaJnayah-dash`, `arsalen`, `backup`, `dash`, `rayen`, `revert-6-arsalen`. All were reported with `protected: false`.
- [ ] No releases were returned.
- [x] Pull request history exists (at least PRs #2–#20 in the returned listing); Issues history also exists. No open issues were reported in repository metadata.
- [ ] No `.github/` workflow files were found in the recursive tree.
- [ ] No root-level README exists. The main README is nested at `yopy-platform/README.md`, so GitHub's repository landing page does not get the intended project overview from the repository root.
- [ ] No license file or GitHub-detected license was found.

## 3. Architecture and structure

The tracked tree contains 9,423 entries (8,098 blobs; 1,325 tree entries) at the inspected revision. Main structure includes:
- `yopy-platform/`: primary platform code, controllers, models, routes, views, games, API, config, database, docs, tests, assets, and tooling.
- `yopy admin/`: a separate top-level legacy/admin code area containing another set of admin PHP files and schema.
- Root-level `package.json` and `package-lock.json` are minimal wrappers; the actual test package is under `yopy-platform/`.

Positive evidence:
- The platform has separated controllers, models, routes, API, config, database, services, views, games, and tests.
- Composer manifest and lockfile exist for PHP dependencies.
- npm manifest and lockfile exist for JavaScript/Jest dependencies.
- The test tree includes JavaScript, PHP, and Python tests.
- Documentation includes architecture, domain model, game architecture, database schema, security architecture, deployment, system workflows, and setup guides.

Potential structural debt:
- The separate `yopy admin/` directory appears to duplicate or predate admin functionality in `yopy-platform/`. Its intended status and active entry points need confirmation before any consolidation.
- The root README is missing; nested README describes a simplified/older layout and needs to be reconciled with the current tree.
- Several documentation files have inconsistent naming/typos (for example `database-shema.md`) and may describe earlier system states. Review content before renaming or deleting.

## 4. Critical security exposure — public session cookie file

**Priority: P0 / immediate security handling.**

The public repository contains `yopy-platform/tests/pentests_by_arsalen/cookies.txt`. Its tracked content includes a PHP session cookie value rather than a placeholder. The file is described by the accompanying README as an optional authenticated-session cookie for pentest runs.

Because this repository is public, the value must be treated as exposed. The audit record intentionally does not reproduce it.

Required response:
1. Invalidate/revoke the associated PHP session on the local/test application (or invalidate all sessions if the specific session cannot be safely identified).
2. Remove the real cookie value from the tracked file and replace it with a clearly fake placeholder or use a local ignored file.
3. Ensure the file is excluded by `.gitignore`.
4. Consider the repository's Git history: deleting the file in a later commit does not erase the old value from prior commits. Assess history rewriting and GitHub sensitive-data removal after session invalidation.
5. Check the rest of the repository and its history for additional secrets, credentials, tokens, personal data, and session material.

No remediation has been performed as part of this read-only audit.

## 5. Repository hygiene and size

The current tree contains large generated/dependency artifacts:
- `yopy-platform/node_modules/`: 6,576 files, approximately 31.6 MB.
- `yopy-platform/vendor/`: 1,985 files, approximately 5.7 MB.
- `yopy-platform/coverage/`: 113 files, approximately 3.9 MB.
- `yopy-platform/coverage-all/`: 98 files, approximately 3.3 MB.
- `yopy-platform/coverage-report/`: 22 files, approximately 1.6 MB.
- `yopy-platform/storage/logs/`: 2 files, approximately 259 KB.
- Ten compiled Python `.pyc` files are tracked.
- The tree also contains SQLite test artifacts, test logs, generated coverage HTML, source maps, and large media assets (including multiple videos).

The nested `.gitignore` currently contains only `.env`. It does not exclude the above dependency, cache, coverage, log, database, or Python bytecode outputs. The example environment file is present and contains placeholders, not actual SMTP credentials.

Important distinction: media assets may be required runtime content; do not remove them merely because they are large. Dependency directories and generated reports should be evaluated separately. Because the repo is public and currently large, any cleanup must be staged and verified carefully.

## 6. Documentation and reproducibility

### Positive
- `yopy-platform/README.md` describes the product, core features, basic stack, project structure, setup, and security highlights.
- Dedicated docs exist for architecture, domain model, game architecture, database schema, deployment, workflows, and security.
- `QUICK_START_TESTS.md` and `TEST_RUNNER.md` describe a unified JS/PHP/Python test process.
- Composer and npm lockfiles are present within `yopy-platform/`.

### Findings
- The README says “AI-assisted” and describes AI-related features. This conflicts with the established current direction of deterministic/rule-based analysis without ML/LLM. Documentation should state precisely what the current implementation does and avoid implying model-based AI.
- The README's deployment instructions reference a generic database schema and `config/database.php`, while the actual project has a more complex nested structure and a local `.env` loader. Revalidate setup steps against a clean checkout.
- The README's documented project tree does not match the current tree.
- The repository has no root README, description, topics, or license decision.
- The root package lock has an empty `packages` object; the actual npm lockfile is nested in `yopy-platform/`.
- The test runner documentation lists scripts and configs that need reconciliation with the actual tree. It refers to Jest configuration and Python test setup; inspect each script/config before treating those commands as reproducible.
- `yopy-platform/.env.example` is placeholder-only and should remain free of real secrets.

## 7. Testing and quality

- Test source files are present across JavaScript, PHP, and Python.
- The current test tree includes integration tests, game/behavior JavaScript tests, PHP behavior analysis tests, and Python indexing/search tests.
- A unified test runner is documented, with Windows and Bash entry points.
- Existing coverage outputs are committed, but generated coverage is not a substitute for a fresh test run.
- No CI workflow was found.
- Current test pass/fail counts are **not verified**. The test documentation's reported counts may be historical.
- The integration test shown in the tree connects to MySQL and performs cleanup, so test execution requires a correctly isolated test database. Do not run against production or a database containing real user/child data.
- Runtime test execution, coverage thresholds, linting, formatting, and static analysis remain pending.

## 8. Existing security-test evidence

The tracked pentest report dated 2026-04-26 records:
- 30 SQLMap test cases.
- 17 marked “Fail (potential injection)”.
- 13 marked “Inconclusive”.
- 0 marked “Pass”.

The report itself states that “Fail” means potential injection requiring manual verification and that “Inconclusive” is not a confirmed vulnerability result. These findings are not proof of 17 exploitable SQL injection vulnerabilities, but they are important unresolved security evidence and should be retested safely against a controlled local environment.

The pentest folder also tracks SQLMap output logs and SQLite session artifacts. Treat these as generated test artifacts; inspect for sensitive data before deciding whether they belong in a public repository.

Positive code-level observation: `config/database.php` uses PDO with exception mode, associative fetches, and emulated prepares disabled. This is a good baseline, but it does not prove that every query across the application uses parameterized statements.

Security checks still pending:
- Review authentication/session lifecycle, session cookie flags, CSRF coverage, authorization checks, password reset flow, output encoding, file uploads, and all database query construction.
- Review the SQLMap report's affected endpoints and manually reproduce each potential finding in an authorized local test environment.
- Review all tracked logs, pentest artifacts, database files, and Git history for credentials or personal data.
- Check GitHub security alerts, secret scanning, push protection, and branch protection; not verified in this pass.
- Review dependencies and their advisories from the lockfiles.

## 9. GitHub workflow and collaboration

- Multiple branches and historical pull requests exist, which is evidence of some collaborative workflow.
- All seven listed branches are reported unprotected.
- No Actions workflows were found in the inspected tree.
- No releases were returned.
- No open issues were reported.
- Branch strategy, stale branch cleanup, PR review settings, and protection settings require a deliberate review; do not delete branches or change settings during this audit.

## 10. Initial priority list

| Priority | Finding | Why it matters | Status |
|---|---|---|---|
| P0 | Real PHP session cookie tracked in public repository | Potential active session exposure | Invalidate and remove after approval |
| P1 | 17 SQLMap potential-injection results; 13 inconclusive | Security risks require controlled manual retesting | Unverified; retest required |
| P1 | Dependencies, coverage reports, logs, SQLite artifacts and bytecode committed | Repository size, hygiene, possible data exposure | Confirm safe exclusions and cleanup plan |
| P1 | No CI workflow | No automated regression gate | Design after test baseline |
| P1 | No root README | Poor first impression and missing landing-page documentation | Draft after architecture/claims reconciled |
| P1 | AI-related README claims conflict with deterministic current direction | Accuracy and academic credibility | Reconcile with implementation |
| P1 | No license | Public reuse terms are unclear | Decide deliberately |
| P2 | Seven unprotected branches | No branch-level protection reported | Review collaboration model |
| P2 | No repository description/topics | Discoverability and metadata | Add accurate metadata |
| P2 | Test runner documentation and actual paths may diverge | Reproducibility risk | Verify commands locally |
| P2 | Duplicate-looking top-level `yopy admin/` area | Potential architectural ambiguity | Determine whether legacy or active |
| P3 | No releases/changelog | Delivery history and versioning | Consider after PFE completion |

## 11. Current audit conclusion

YOPY has substantial product functionality, a multi-language test suite, a modular PHP platform structure, dedicated technical documentation, and historical pull-request collaboration. However, the public repository has urgent security and maintenance concerns: a real session cookie is committed in a public pentest file; old SQLMap results include potential injection findings that were not marked as passing; dependency directories and generated test artifacts are tracked; and the repository lacks a root README, license, CI workflow, and branch protection.

The audit is not complete. Do not make broad cleanup changes while the PFE is active. First handle the exposed session cookie safely, then continue with read-only verification and a remediation plan.

**No changes have been made to `PRO-PFE-YOPY`.**

## Evidence

- Repository metadata: https://api.github.com/repos/Rayenbouzaien/PRO-PFE-YOPY
- Recursive tree at inspected revision: https://api.github.com/repos/Rayenbouzaien/PRO-PFE-YOPY/git/trees/ee43c98db74944f14c16253a779a79566db5adfe
- Main README: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/blob/main/yopy-platform/README.md
- Environment example: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/blob/main/yopy-platform/.env.example
- Pentest cookie file (contains exposed session material; do not reproduce): https://github.com/Rayenbouzaien/PRO-PFE-YOPY/blob/main/yopy-platform/tests/pentests_by_arsalen/cookies.txt
- SQLMap report: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/blob/main/yopy-platform/tests/pentests_by_arsalen/pentest_rapport.md
- Test runner: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/blob/main/yopy-platform/TEST_RUNNER.md
- Composer manifest: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/blob/main/yopy-platform/composer.json
- Pull requests: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/pulls

## 12. Security and repository-hygiene remediation — 2026-12-18

**Status:** Current branch tips remediated and verified. Historical Git objects are not yet purged. Application-level security review and runtime testing remain pending.

### 12.1 Exposed material found

The initial `main` audit found a tracked PHP session cookie in the pentest cookie file. Follow-up searches found further sensitive material:
- A tracked local password-reset email log containing an email address and reset URL/token.
- SQLMap report files that persisted PHP session-cookie values in recorded command lines.
- Target definition files containing account identifiers, sample passwords, and CSRF/reset-flow values.
- SQLMap output directories containing generated logs and SQLite session databases.

The user confirmed that YOPY ran only on local XAMPP installations and that all project/XAMPP installations were deleted. The associated local PHP session storage is therefore presumed removed. No session value or reset token is reproduced in this knowledge record.

### 12.2 Changes made to `main`

Commit: [7b4a7d4](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/7b4a7d482385b570b49acbf2dec6cdeadf892836)

- Removed **7,677 tracked files** (approximately **47.1 MB**) from the current tree.
- Removed tracked `node_modules/` (5,675 files) and Composer `vendor/` (1,738 files); retained dependency manifests and lockfiles.
- Removed generated coverage directories (186 files), Python bytecode/cache files (10), SQLMap generated output (59 files), SQLite session artifacts (5), application/test logs, and the tracked session-cookie file.
- Removed generated pentest reports containing recorded session-cookie values and old target lists containing local test account/reset/CSRF values. Retained the general pentest report, admin/API target definitions, and runner source.
- Added a root-level `.gitignore` covering environment files, credentials/cookies, dependency directories, coverage, logs, SQLMap output, Python caches, local databases/session stores, and common temporary/OS files.
- Added a root README describing the actual stack and deterministic/rule-based analysis without claiming ML/LLM usage.
- Added `cookies.example.txt` with a non-functional placeholder.
- Updated the pentest README to require disposable local accounts, synthetic data, and ignored local cookie/output files.
- Updated the SQLMap PowerShell runner to default to the retained admin target list and redact the cookie argument in its generated summary report.
- Rewrote the nested application README to remove stale AI-assisted claims, link to the actual setup/architecture documentation, and match the deterministic rule-based analysis direction.

### 12.3 Other branch tips remediated

The cleanup was applied to all seven branch tips, not just the default branch. Each non-main branch also received the same root `.gitignore`.

| Branch | Final tip commit | Cleanup evidence |
|---|---|---|
| `main` | [7b4a7d4](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/7b4a7d482385b570b49acbf2dec6cdeadf892836) | 7,677 files removed |
| `RahmaJnayah-dash` | [5713051](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/571305154e7def9a8b818bea35d41ca27d05df4a) | 86 files removed; ignore rules applied |
| `arsalen` | [42df629](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/42df629c4d8e61b4efc9e8a4aaa1b3a8b62c1caf) | 7,663 files removed; ignore rules applied |
| `backup` | [acf18ec](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/acf18ec7819255320234b90229ebc7a59212ef20) | 86 files removed; ignore rules applied |
| `dash` | [aca1ff1](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/aca1ff1226ca991e64d5af195ca30744be592330) | Local runtime log removed; ignore rules applied |
| `rayen` | [e924549](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/e924549a4837e7e5fe7f32559d668d4082bb36c1) | Local `.env` and runtime log removed; ignore rules applied |
| `revert-6-arsalen` | [91720f2](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/91720f2681b52e869f9fc59593489603d4af75d9) | 86 files removed; ignore rules applied |

Verification against every current branch-tip recursive tree:
- All seven branches contain a root `.gitignore`.
- Zero tracked `cookies.txt` files or real `.env` files.
- Zero tracked `.log` files or local SQLite/database artifacts.
- Zero tracked `node_modules/` or `vendor/` files.
- Zero tracked coverage output, SQLMap output, or Python bytecode/cache files.

The remediated `main` tree contains 537 entries (424 blobs), compared with 9,423 entries in the initial tree.

### 12.4 Important limitation — Git history is not yet purged

These changes remove sensitive files from the **current tips** of all seven branches. They do not erase the old blobs from historical commits. The original session cookie, reset URL/token, and cookie-bearing pentest reports may still be retrievable by commit SHA or other retained Git references until history cleanup is completed.

No history rewrite was performed. Rewriting history across a shared repository is a force-push operation that changes commit IDs and can disrupt collaborators, tags, pull requests, and existing clones. The next security decision is to authorize a coordinated history rewrite using `git-filter-repo` (including all affected branches and tags) or request GitHub Support's sensitive-data removal process. Do not describe the historical exposure as fully erased until that work is independently verified.

### 12.5 Validation limits and remaining work

- No PHP, JavaScript, or Python tests were run: no local project runtime/database was available in this remote-only session.
- The SQLMap runner was reviewed and updated remotely but was not executed in PowerShell.
- Dependency vulnerability audits, code-level authorization/session/CSRF review, and controlled SQL injection retesting remain pending.
- No GitHub Actions workflow, branch protection, push protection, or repository security setting was enabled or changed in this pass.
- The earlier SQLMap report's 17 potential-injection and 13 inconclusive cases remain unverified historical evidence; no exploitability conclusion is made.
- The root README and ignore rules are in place. Repository description/topics, license decision, CI, and the legacy `yopy admin/` directory review remain open.

**Current conclusion:** The current branch tips have been cleaned and verified, the root and nested READMEs have been aligned with the deterministic implementation, and the pentest runner's report output has been hardened. The repository is not yet security-cleared because historical sensitive blobs remain reachable and the application has not undergone a fresh runtime/security test cycle.

## 13. CI, dependency, and static-analysis remediation — 2026-12-18

**Status:** CI pipeline is active but not green. One workflow configuration defect was corrected; current validation run is still executing. Dependency refresh run #4 is also executing.

### 13.1 Workflow inventory and observed run behavior

Two workflows are now present:
- `.github/workflows/ci-security.yml` — JavaScript tests, PHP tests, Python tests/audit, npm and Composer audits, CodeQL (JavaScript/Python), Semgrep PHP scan, and PR dependency review.
- `.github/workflows/dependency-refresh.yml` — controlled dependency refresh and pull-request creation.

The CI workflow uses branch-scoped concurrency with `cancel-in-progress: true`. Several runs (#34–#46) were cancelled when newer commits were pushed to the same branch. This is expected concurrency behavior during rapid sequential commits, not by itself a test failure. It did, however, prevent complete results from being collected for many intermediate commits.

### 13.2 Confirmed workflow defects and remediation

**Python dependency installation was misconfigured.**
- The workflow attempted to install `requirements-dev.txt`, which does not exist in the repository.
- The actual Python test imports require `pytest`, `mysql-connector-python`, `beautifulsoup4`, and `requests`.
- Updated the workflow to install those test dependencies plus `pip-audit`.
- Commit: [5b7d22b](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/5b7d22bc2b0a691df1e28a08b0be793c8b0e0989).
- The next full run (#47) includes this correction; its result must be checked before marking Python CI fixed.

### 13.3 Confirmed failures and security findings

| Check | Observed result | Interpretation / next action |
|---|---|---|
| JavaScript tests | 8 failed, 110 passed, 118 total in run #43 | Genuine test failures; failures included GSAP mock API errors and a memory-game assertion. A follow-up test commit [708dad0](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/708dad00) makes the GSAP timeline mock chainable. Run #44 was cancelled before completion; run #47 is the next validation. |
| npm audit | 28 vulnerabilities: 1 critical, 5 high, 20 moderate, 2 low | Dependency remediation remains necessary; do not treat the audit as passed. |
| PHP tests / Composer install | `composer.json` requires PHPUnit `^10.5.62`, while `composer.lock` still resolves PHPUnit `10.5.0` | Manifest and lockfile are inconsistent. `composer validate` exits 2 and `composer install` exits 4 before PHPUnit can execute. Refresh the lockfile within the PHP 8.2-compatible constraint, then rerun tests and audit. |
| Python CI | Failed because `requirements-dev.txt` was missing | Workflow corrected in commit 5b7d22b; validation pending. |
| Dependency review | Failed on Dependabot PR because GitHub Dependency Graph is disabled | Enable Dependency Graph under repository Settings → Security → Code security and analysis, then rerun PR dependency review. |
| Semgrep | Scan completed with 0 findings across 180 PHP files in run #43 | Positive static-analysis evidence for the scanned PHP files. Run #43 was later cancelled at job level due newer commits; run #47 should provide a complete confirmation. |
| CodeQL | Runs #43 and earlier were cancelled before completion | No passing CodeQL conclusion yet; run #47 is active. |

The failed JavaScript test output is not a complete application test verdict; it is the result of the current automated test suite in the runner. No tests were run against a live database or production environment.

### 13.4 Dependency-refresh workflow

Runs #1–#3 of `dependency-refresh.yml` failed. The job log shows that the earlier dependency refresh did not complete the full dependency update process. Run #4 was started from commit [e8c6ff7](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/e8c6ff74) after the GSAP test mock correction and is currently in progress. Do not claim dependency remediation complete until its resulting PR exists, is reviewed, merged, and the main-branch audits pass.

### 13.5 Branch protection and rulesets

- The repository has a ruleset named `nothing` with enforcement set to `disabled`; it does not protect `main`.
- The branch-protection read endpoint returned HTTP 403 because the connected GitHub integration lacks the required administration permission.
- No branch protection has been configured or verified as active.
- The available GitHub integration in this session exposes read-only ruleset/branch-protection inspection and no ruleset creation or branch-protection write action. Therefore, this setting cannot be safely enabled from this connection.
- Required manual action: create an active ruleset for `main` requiring pull requests and successful required status checks after the check names stabilize. Avoid requiring checks that do not yet pass.

### 13.6 Current evidence links

- CI run #43: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50398673256
- CI run #47: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50398909048
- Dependency refresh run #4: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50398909000
- CI workflow: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/blob/main/.github/workflows/ci-security.yml
- Dependency refresh workflow: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/blob/main/.github/workflows/dependency-refresh.yml
- Repository rulesets: https://github.com/Rayenbouzaien/PRO-PFE-YOPY/settings/rules

**Current conclusion:** The CI/security workflow is no longer absent, but it is not green. The missing Python requirements file reference has been corrected. JavaScript tests, npm advisories, Composer lock consistency, Dependency Graph availability, complete CodeQL execution, and active branch protection remain unresolved or awaiting the current run's result.


### 13.7 Follow-up test-harness corrections and latest validation

Additional root causes were identified from the Jest run:
- `BehaviorCollector.test.js` installed fake timers before loading the class into a VM sandbox, then replaced them per test. The sandbox retained the original timer functions, so later `advanceTimersByTime()` calls did not advance callbacks created inside the sandbox. The suite now keeps one fake-timer implementation for the full test file, resets the fake clock between cases, and clears timer state.
- The consecutive-flush test had an incorrect call-count expectation because the nested setup had already recorded an event before the test recorded another. The test now clears the beacon mock after the first flush before asserting the second flush.
- The memory-game test file loads the game script once per worker, so closure-owned game state persisted across tests. The suite now invokes the existing reset helper before each case.

Commits:
- [719e914b](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/719e914b) — initial BehaviorCollector fake-timer isolation correction.
- [82c5f6a5](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/82c5f6a5) — initial memory-game state reset correction.
- [bc1906d1](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/bc1906d1) — keep the VM-captured fake timer implementation stable and correct consecutive-flush assertion.
- [9b7d8d96](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/9b7d8d96) — reset closure-owned memory-game state between cases.

The dependency-refresh run #5 used commit `a735e45e` (before the final two test corrections) and reached the JavaScript suite. It reported **3 failed, 115 passed**. The three failures were:
- idle-duration value expected 2 seconds but received 0;
- session-duration expected greater than zero but received 0;
- consecutive flush beacon assertion.

These three failures directly correspond to the timer and mock corrections above. The next full main-branch CI run is #54 at commit `2f682e56`; it was queued at the time of this update, so the corrections are not yet marked as verified.

The Python test/audit job passed in run #52:
- **82 Python tests passed**.
- The pip-audit step completed successfully.
Semgrep also completed with **0 findings across 180 PHP files** in run #52. The overall run did not finish cleanly because the JavaScript job was cancelled by a later commit and PHP/npm audit jobs still failed.

A one-time history-rewrite workflow file was removed in commit [2f682e56](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/2f682e56) after its use. The active history rewrite is not being repeated.

**Current status remains not green:** the final JavaScript fixes await run #54; Composer manifest/lock mismatch and npm advisories remain open; dependency refresh run #5 failed before reaching Composer; the next dependency refresh must be triggered after run #54 confirms the test corrections.


## 13.8 Final remediation and CI verification — 2026-12-18

**Status:** The main cleanup, reachable-history rewrite, dependency remediation, application-level fixes, and automated CI baseline are complete. The YOPY audit remains open for a controlled dynamic SQL injection retest, GitHub branch protection, historical GitHub cache/PR-ref cleanup, and coverage-quality follow-up.

### 13.8.1 Git history and branch-tip cleanup

- Rewrote reachable Git history using `git-filter-repo`. The rewrite job verified **2,542 reachable Git objects** before publishing rewritten refs.
- The main ref was moved onto the sanitized history through the Git data API after the Actions push was rejected because the workflow token lacked permission to update workflow files.
- Current verification covers **10 branch tips**. All 10 have the same root `.gitignore` blob and zero tracked instances of:
  - session-cookie files, real `.env` files, application/test logs;
  - SQLMap output directories and SQLite databases;
  - `node_modules/`, `vendor/`, generated coverage;
  - Python bytecode/cache and PHPUnit result cache;
  - the old cookie-bearing pentest reports and obsolete target files.
- Main currently contains 428 tracked files. Dependency lockfiles and source assets remain; game paths and required media were preserved.
- The one-time history-rewrite workflow was removed after use. The reusable dependency-refresh workflow remains.

**Historical limitation:** This verifies current branch refs and their reachable object graphs. GitHub may retain internal pull-request refs, cached commit/blob views, and old objects outside the refs we rewrote. Existing collaborator clones can also retain old history. Collaborators should use fresh clones rather than pushing old clones back to the repository. Consult [GitHub's sensitive-data removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) and request GitHub Support assistance if the old sensitive views remain accessible. The user confirmed all local XAMPP installations were deleted, so the local PHP session store is presumed gone; this does not independently verify GitHub's internal caches.

### 13.8.2 Application security and correctness fixes

- **Behavior API input hardening:** request body capped at 1 MiB; `events` must be a sequential JSON list; maximum 500 events per request; SQL placeholder indices are generated server-side rather than taken from attacker-controlled JSON keys; client responses no longer expose raw database exception text.
- **Parent dashboard XSS hardening:** escape dynamic child names, emojis, session labels, insight descriptions, notifications and report fields; remove unsafe inline event handlers in dynamic child/report cards; use DOM event listeners and `textContent` for toast messages; validate article URLs to HTTP(S).
- **Mode selection:** escape profile emoji and validate theme classes against the known theme map.
- **Behavior analysis:** fixed long-pause detection for sessions whose first event timestamp is zero; corrected by-reference reflection calls in the related unit tests.
- **Test isolation:** fixed the chainable GSAP test double, reset closure-owned memory-game state between tests, stabilized fake-timer handling, and corrected the BehaviorCollector idle/session-duration and flush assertions.
- **Documentation:** root and nested READMEs describe the PHP/JavaScript/Bootstrap/MySQL application and deterministic rule-based analysis without claiming ML/LLM functionality. Added declared Python test dependencies. PHPUnit coverage source paths were corrected, but the CI report still shows 0.00% coverage; coverage is therefore **not** treated as verified.

### 13.8.3 Dependency remediation

Merged [dependency security PR #31](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/pull/31), merge commit [`868781a`](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/868781aabf7ac49d5de7228830079c69f18ca019).

- Updated Jest, Jest's jsdom environment, and jsdom to the current patched major versions; applied non-breaking npm lockfile updates.
- Updated PHPUnit to **10.5.67** and PHPMailer to **7.5.0** within the declared constraints.
- Composer audit: **no advisories**.
- npm audit: **18 moderate advisories remain**; the previous critical and high advisories were eliminated. These are in the npm development/test dependency tree; no production npm dependencies are declared.
- pip-audit: passed with no reported advisories.

Five stale Dependabot PRs with unrelated tree changes after the history rewrite were closed as superseded; they were not merged.

### 13.8.4 Final main-branch CI evidence

Final successful run: [YOPY CI and Security #50402306808](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50402306808), main commit `dde4d23f17a79ac4cdccaa602dcd00d1b85bfa42`.

| Check | Result |
|---|---|
| JavaScript/Jest | **118 passed / 118** |
| PHP/PHPUnit 10.5.67 | **72 passed / 72**, 111 assertions, 3 warnings |
| Python/pytest | **82 passed** |
| PHP syntax validation | Passed across tracked PHP files |
| Composer dependency audit | Passed; no advisories |
| npm dependency audit | Passed at high severity threshold; 18 moderate advisories remain |
| pip-audit | Passed |
| Semgrep PHP | Passed; zero blocking findings across 181 PHP files |
| CodeQL JavaScript | Passed |
| CodeQL Python | Passed |

The Dependency Review job is configured for pull requests and is skipped on push runs. The dependency PR's PR-triggered workflow run was marked `action_required` before jobs started because the branch update came from the Actions bot; the dependency-refresh workflow itself ran the JavaScript and PHP suites before the PR was merged. Dependency Review therefore still needs a normal approved PR run.

### 13.8.5 Remaining work — do not mark YOPY security-cleared

1. **Dynamic SQL injection retest:** not performed. No local XAMPP/database remained, and no isolated disposable test database was provisioned. The earlier SQLMap report (17 potential-injection cases and 13 inconclusive cases) remains historical, unverified evidence. The Behavior API fix and Semgrep scan are not a substitute for a fresh SQLMap/DAST retest.
2. **Branch protection:** not configured. The repository's existing ruleset named `nothing` is disabled; branch protection was not changed. The available GitHub integration did not expose repository-administration write access.
3. **GitHub historical caches/PR refs:** current branch history is rewritten, but internal PR refs and cached URLs may need GitHub Support review. Existing clones must not push old history.
4. **PHP coverage and warnings:** PHPUnit passes, but reports 3 warnings and 0.00% coverage. The suite's coverage instrumentation/configuration needs a separate correction before any coverage percentage is claimed.
5. **Dependency Review:** approve/run a normal PR workflow after enabling or verifying the repository's dependency graph and Actions approval settings.

**Recommended branch ruleset for `main`:** require pull requests; require the checks `JavaScript tests`, `npm dependency audit`, `PHP unit tests`, `Composer dependency audit`, `Python tests and dependency audit`, `PHP syntax validation`, `PHP static security analysis`, `CodeQL static analysis (javascript)`, `CodeQL static analysis (python)`, and `Dependency review`; require the branch to be up to date; block force pushes and deletion. Do not enforce this until Dependency Review has been successfully exercised on a normal PR.

**Conclusion:** YOPY's current branch tips are clean, its reachable history has been rewritten, dependency remediation is merged, and the automated main-branch CI baseline is green. The audit is still **in progress**, not security-cleared, until the dynamic SQLMap retest and branch ruleset are completed.


## 14. Follow-up — SQL injection regression workflow repair (2026-12-19)

- Inspected the actual GitHub Actions run history. The main CI/security workflow run #95 completed successfully on commit `ddc4937`.
- The first three executions of the isolated SQL-injection regression workflow failed before SQLMap completed. Run #3 exposed a **test assertion defect**, not a confirmed SQL injection: the regression test submitted a nickname with a trailing space, while the application intentionally normalizes nickname input with PHP `trim()`. The test incorrectly expected the trailing space to survive.
- Corrected the test payload to omit the trailing space while retaining SQL metacharacters: commit [899ab52](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/commit/899ab5269d7b0ebbf4b0bf03a335713ff03e3c0b).
- New SQL injection regression run #4 is in progress: [run #4](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50445125341). At the latest inspection, its MariaDB service container was initializing; no SQLMap result is yet available. Do not claim a successful dynamic retest until this run completes successfully and its steps are reviewed.
- The matching main CI/security run #96 is queued: [run #96](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50445125303).
- Re-read the repository rulesets endpoint: the only existing ruleset, `nothing`, remains **disabled**. All currently listed branches report `protected: false`. The available GitHub connector exposes ruleset reads but no ruleset/branch-protection mutation operation; configuration is therefore still pending owner-side UI/API access.
- No claim is made that GitHub's cached blobs or internal pull-request refs were purged by the history rewrite. Existing collaborator clones must not push their old histories.

**Current conclusion:** CI/security checks have a successful baseline on run #95; the SQL injection regression is not yet passed. YOPY remains in progress and is not security-cleared.


## 15. Final verification update — 2026-12-19

### Dynamic SQL injection regression — PASSED

The isolated SQL injection regression workflow completed successfully:

- [SQL injection regression run #4](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50445125341) — success.
- The workflow initialized an ephemeral MariaDB 10.11 service, imported the application schema, installed Composer dependencies, generated an ephemeral test password, seeded two synthetic parent accounts and isolated child records, started the PHP built-in server, ran the authenticated regression suite and SQLMap, then stopped the application and service containers.
- The regression suite verified authentication, parent data isolation, literal SQL metacharacters, date filters, and three authenticated SQLMap targets.
- SQLMap reported **no injectable parameter identified** for `parent_children_api.php` (POST), `parent_analysis_api.php` (GET), and `parent_reports_api.php` (GET), at risk 1 / level 1.
- Scope limitation: this is a controlled regression retest of those three authenticated endpoints at low SQLMap intensity. It is not proof that every route or input in the entire application is free of SQL injection. The historical SQLMap report's 17 potential and 13 inconclusive findings were not all individually retested at their original full parameter/coverage scope.

### Main CI/security — PASSED

- [CI/security run #96](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50445125303) — success.
- JavaScript: 118 tests passed (3 suites).
- PHP: 72 tests, 111 assertions, 3 PHPUnit warnings.
- Python: 82 tests passed.
- PHP syntax validation: passed.
- Semgrep: 23 rules across 181 files, 0 findings (0 blocking).
- CodeQL JavaScript and Python jobs: passed.
- Composer audit: no security vulnerability advisories found.
- pip-audit: passed (as reported by the Python security job).
- npm audit: **18 moderate vulnerabilities remain**, in the Jest/glob/minimatch development/test dependency tree. The workflow uses `npm audit --audit-level=high`, so its successful exit means no high-or-higher advisory blocked the job; it does not mean npm is vulnerability-free. `npm audit fix --force` proposed a Jest downgrade/breaking change, so it was not applied blindly.
- PHPUnit coverage remains unverified/0% in CI; do not quote prior historical coverage as current.

### Reachable refs and branch protection

- Rechecked all 10 current branch refs. All 10 report `protected: false`.
- Inspected the three additional current branch tips (`dependabot/github_actions/actions/checkout-7`, `dependabot/github_actions/actions/dependency-review-action-5`, `security/dependency-refresh`): 541, 542, and 545 tree entries respectively; none contained the audited generated artifacts or flagged file patterns (cookies.txt, real .env, logs, SQLite, node_modules, vendor, coverage, SQLMap output, Python bytecode).
- The only repository ruleset remains `nothing`, enforcement `disabled`. The connected GitHub toolset exposes read operations for rulesets but no create/update ruleset or branch-protection mutation action. Consequently branch protection is **not configured** by this session. Admin permission is confirmed for the connected account, but the connector lacks the mutation endpoint.
- Recommended owner action: open [repository rulesets](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/settings/rules), enable or replace the disabled ruleset for `main`, require pull requests and successful CI checks, require branch up-to-date before merge, block force pushes and deletion, and verify via the branches/rulesets API afterward. Do not require checks by guessed display name; select the actual check names published by run #96.

### Git-history purge caveat

Reachable branch tips were checked for current tracked sensitive/generated artifact patterns, and the cleanup rewrite was recorded earlier. GitHub may retain unreachable objects, pull-request refs, cached views, forks, or external clones. The repository's reachable refs being clean does not prove server-side garbage collection or complete removal of all cached historical blobs. Collaborators must fresh-clone and must not push old clones. For any credential/token/reset link found historically, revoke it at its issuer; the local XAMPP session files are presumed destroyed per the owner's confirmation.

### Phase conclusion

The requested application-test, dependency-audit, SQL-injection regression, and security-workflow work has been executed and evidence recorded. The dynamic SQL injection regression passed within the explicit scope above. The CI/security workflow passed, but npm still reports 18 moderate development/test dependency advisories and PHPUnit reports 3 warnings. **Branch protection is the only repository-control configuration blocker** that this connector cannot apply; the repository owner must enable it through GitHub settings. Therefore YOPY's automated security verification is materially improved, but it is not to be described as fully security-cleared or vulnerability-free.


## 16. Dependabot npm update failures repaired and main protection enabled (2026-12-19)

### Root cause of the two latest failed workflow runs

The latest failures were GitHub-generated Dependabot security-update runs, not failures in the repository's normal CI workflow:

- [Dependabot glob update #22](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50450726778) failed because Dependabot could not move the transitive glob chain to a patched release without leaving an affected version in the graph.
- [Dependabot minimatch update #23](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50450726785) failed because the proposed safe update path would downgrade Jest 30.5.2 to Jest 29.7.0. That downgrade was rejected.

The affected dependency chain is development/test tooling only: Jest 30.5.2, its glob consumers, and test-exclude. The fix preserves Jest 30 and applies explicit npm overrides:

- glob: 14.0.6
- minimatch: 11.0.10

The regenerated yopy-platform/package-lock.json now resolves the audited graph to glob 14.0.6 and minimatch 11.0.10 at the root dependency tree. Both versions are present on the merged main branch.

### Workflow changes and verification

- Added a dedicated fix branch and PR [#32](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/pull/32).
- Updated .github/workflows/dependency-refresh.yml so it can execute on the isolated security-fix branch and publish lockfile changes back to that branch.
- Added a safety guard: when dependency refresh is manually run from main, its output target is security/dependency-refresh, never protected main. The workflow no longer attempts to force-push the protected default branch.
- Dependency-refresh run [#50486906250](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50486906250) passed. It regenerated the lockfile, ran JavaScript and PHP tests, and reported:
  - npm audit: **0 vulnerabilities**;
  - Composer audit: **no security vulnerability advisories**;
  - JavaScript/Jest: **118 passed / 118**;
  - PHP/PHPUnit: **72 passed / 72**, 111 assertions, 3 warnings.
- Full PR CI/security run [#50486910265](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50486910265) passed all jobs on the final PR commit, including JavaScript, PHP, Python, syntax validation, Semgrep, both CodeQL languages, npm and Composer audits, and Dependency Review.
- PR #32 was squash-merged into main as commit 2f0196f4f6edca9abac1e83d7c2dbf8e5ca38021.
- Post-merge main CI run [#50487047181](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50487047181) was still running its JavaScript CodeQL analysis at the latest check. All other jobs had completed successfully. The full PR run above already passed on the exact source tree that was merged.

The two original Dependabot runs remain historical failures in GitHub Actions history; their root cause is fixed in the merged dependency graph. Do not rewrite history or claim the old run records themselves changed to success.

### Main branch protection — verified active

The repository now reports main.protected: true. The active ruleset is:

- Name: main-protection
- ID: 29982280
- Enforcement: active
- Target: refs/heads/main
- Rules: prevent branch deletion; prevent non-fast-forward updates; require PRs; dismiss stale approvals; require review-thread resolution; enable CodeQL code-scanning protection at high-or-higher security alerts/errors; enforce code-quality errors.
- No bypass actors.

The old ruleset nothing remains disabled and is no longer the effective main protection policy. Other current working/legacy branches remain unprotected. The active ruleset does **not** include a required_status_checks rule; do not claim CI status checks are required by branch protection.

### Deferred scope

Per the user's direction, defer the unrelated remaining work for now: PHPUnit warning/coverage repair, historical GitHub cache/PR-ref review, and broader application SQLi coverage beyond the three retested authenticated endpoints. YOPY remains under active development and is not to be described as fully security-cleared.

### Post-merge verification correction

- Post-merge main CI/security run [#50487047181](https://github.com/Rayenbouzaien/PRO-PFE-YOPY/actions/runs/50487047181) has now completed successfully on merge commit `2f0196f4f6edca9abac1e83d7c2dbf8e5ca38021`.
- All 9 executable jobs passed: npm dependency audit, PHP syntax validation, CodeQL JavaScript, JavaScript tests, Python tests and dependency audit, CodeQL Python, PHP static security analysis, PHP unit tests, and Composer dependency audit. Dependency Review was correctly skipped for a push event; it passed on PR run #50486910265.
- The full PR run and the post-merge main run are both green. npm audit reported 0 vulnerabilities in the dependency-refresh workflow and the CI npm audit job passed.
