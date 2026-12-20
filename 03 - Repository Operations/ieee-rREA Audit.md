# ieee-rREA Audit

**Status:** Initial audit checkpoint — remediation not started  
**Audit date:** 2026-12-20  
**Repository:** [Rayenbouzaien/ieee-rREA](https://github.com/Rayenbouzaien/ieee-rREA)  
**Classification:** Improve  
**Default branch:** `main`  
**Visibility:** Public  
**Reviewer:** Virgo repository audit workflow

## Scope and verified repository state

- Repository ID: `1114527649`; created 2025-12-11; latest recorded push 2025-12-27 (GitHub timestamps are ahead of this audit date in the connected API response; preserve the source timestamp and do not infer a local event date).
- Description: unset; topics: none; homepage: unset.
- License: MIT (`LICENSE` present; copyright line names IEEEssthsCS, 2025).
- Default branch `main`, head `906166e3a37ed6aedbbbbc7fb67f130984ffacad`; branch protection disabled. A second branch, `fontend`, exists and is also unprotected.
- Rulesets endpoint returned an empty list. No GitHub Actions workflow runs exist; no `.github` directory is present in the default-branch tree.
- One pull request exists: PR #1, “Add files via upload”, merged into `main` at commit `906166e3a37ed6aedbbbbc7fb67f130984ffacad`. No other PRs were returned.
- Issues endpoint contains only the PR #1 issue record; no standalone issues are open or recorded. Default GitHub labels exist (bug, documentation, duplicate, enhancement, good first issue, help wanted, invalid, question, wontfix).
- No releases were returned.
- Root README is only 14 bytes and contains `# Night-storms`, which does not describe the ReportAssist application.
- Repository tree is a static multi-page HTML/SCSS/CSS prototype. It includes generated CSS and source maps, but no JavaScript source files, test suite, package/build manifest, or CI configuration. The root `index.html` is a separate React/TypeScript scaffold that references `/index.css` and `/index.tsx`, neither of which exists in the tree.

## Findings — initial static review

### Critical / high priority

1. **Authentication is not implemented; the UI bypasses it.** Both login and registration forms in `pages/signup.html` call `event.preventDefault()` and their submit buttons navigate directly to the dashboard. The form does not authenticate, register, or persist an account. Other pages reference `../auth.js`, but `pages/auth.js` does not exist. Treat all protected-page UI as unauthenticated and do not use this prototype with real accounts or sensitive content.
2. **Public credential material is weak and unsuitable for authentication.** `pages/users.json` exposes two usernames and unsalted SHA-256 password digests. The digests correspond to trivial values (`admin` and `secret`); SHA-256 is not a password-hashing function. Remove this file from any real authentication design and rotate/revoke any reused credentials. Do not deploy this as an authentication system.
3. **The report editor's runtime implementation is absent from the tracked tree.** `pages/main/projet.html` calls functions such as `exportPDF()`, `logout()`, `formatDoc()`, `loadSection()`, and LaTeX modal handlers, but the repository contains no JavaScript source file defining them. The editor's Save button has no handler. The advertised editor workflow is therefore incomplete from the repository evidence.

### Medium priority

4. **Broken internal references.** Static path resolution found:
   - `pages/dashboard/dashboard.html` → missing `pages/main/index.html` (“New Report”).
   - `pages/index.html` → missing `pages/style.css`.
   - `pages/main/projet.html` → missing `pages/main/help.html`.
   - `pages/profile/profile.html`, `pages/settings/settings.html`, and `pages/templates/templates.html` → missing `pages/auth.js`.
   - `pages/templates/templates.html` redirects to `index.html?template=...`, but `pages/templates/index.html` is absent.
5. **The root entry point is inconsistent with the actual project.** Root `index.html` is titled “ReportGenius AI” and expects a React/TypeScript app with external ESM imports, but the referenced `index.tsx` and `index.css` are absent. The rest of the site is ReportAssist static HTML pages.
6. **Documentation and repository identity are misleading.** README title “Night-storms” is inconsistent with ReportAssist / ReportGenius AI. No description, topics, setup instructions, feature list, limitations, or security statement are present.
7. **No automated quality gates.** No tests, linting, build/test scripts, or GitHub Actions workflows were found. No release history.
8. **Third-party runtime dependencies are loaded from public CDNs** (Tailwind CDN, Google Fonts, Font Awesome, GSAP, KaTeX, and others). This introduces external availability/supply-chain dependencies; no lockfile, integrity metadata, or dependency inventory exists for all loaded resources. The root entry also imports React and `@google/genai` from `esm.sh`.
9. **No branch governance.** Both current branches are unprotected; no repository rulesets exist. Main branch can receive direct pushes and has no required checks.

## Positive baseline

- Public visibility and MIT license are confirmed.
- The site has a coherent parchment/archive visual identity across several HTML/SCSS pages.
- The repository has a small, inspectable footprint and no server-side code or backend secrets were found in the tracked tree during this pass.
- The only PR was merged, and the default branch tree is available for review.

## Prioritized remediation proposal — not yet approved or implemented

1. Decide whether this is a visual prototype or an application intended to manage real academic reports. Keep the current static prototype clearly labeled if no backend/authentication is planned.
2. Remove the misleading credential JSON and eliminate fake login/register behavior; never present client-side navigation or SHA-256 hashes as authentication.
3. Choose one coherent entry point and remove/fix the orphaned React/TypeScript scaffold or supply the missing application files.
4. Repair every broken internal link and either implement or remove dead editor controls and missing page references.
5. Replace README with accurate project documentation; set a concise repository description and relevant topics.
6. Add a reproducible static validation workflow (HTML/link checks, JavaScript syntax checks if JS is added, and CSS/SCSS checks), then introduce tests for actual implemented behavior.
7. Add a main-branch ruleset requiring successful CI and preventing force pushes/deletion; review whether `fontend` should be deleted after confirming it is no longer needed.
8. Review CDN usage, pin/version dependencies where practical, add integrity attributes for script/style assets that support them, and document privacy/network behavior.

## Evidence and limitations

- Repository metadata: https://api.github.com/repos/Rayenbouzaien/ieee-rREA
- Recursive tree at audit: https://api.github.com/repos/Rayenbouzaien/ieee-rREA/git/trees/main?recursive=1
- Main branch: https://github.com/Rayenbouzaien/ieee-rREA/tree/main
- PR #1: https://github.com/Rayenbouzaien/ieee-rREA/pull/1
- Actions runs query returned `total_count: 0`; rulesets query returned `[]`.
- Source review was remote/static. No browser execution, deployment check, accessibility review, dynamic security test, or local test suite was run.
- Advanced Security settings (secret scanning, push protection, Dependabot alerts, code scanning) were not independently verified. No claim is made that a secret scan or vulnerability scan passed.
- No code or repository settings were changed during this initial checkpoint.

## Audit record

- Highest-risk finding: fake authentication flow combined with publicly exposed weak credential digests.
- Highest-value improvement: establish an explicit prototype-vs-production scope, then remove fake authentication and repair the broken application entry/navigation.
- Next gate: confirm intended product scope before implementation. No remediation PR should be created until that scope is clear.
