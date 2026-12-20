# ieee-rREA Audit

**Status:** Initial audit checkpoint — remediation not started  
**Audit date:** 2026-12-20  
**Repository:** [Rayenbouzaien/ieee-rREA](https://github.com/Rayenbouzaien/ieee-rREA)  
**Classification:** Improve  
**Default branch:** `main`  
**Visibility:** Public  
**Reviewer:** Virgo repository audit workflow

## Scope and verified repository state

- Repository ID: `1114527649`; created 2025-12-11; latest recorded push 2025-12-27.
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


## Deep inspection — complete `pages/` tree (2026-12-20)

The complete recursive tree was inspected, not only the page entry points. `pages/` contains **38 tracked files**:
- 7 HTML pages: landing, combined login/register, dashboard, editor, profile, settings, templates.
- 8 SCSS source files.
- 14 CSS files (including duplicated `dist/` outputs).
- 8 source maps.
- 1 public `users.json` file.
- There are **no standalone JavaScript or TypeScript files anywhere in the repository**. The behavior that exists is limited to inline scripts in HTML pages.

### Page-by-page behavior and routing

| Page | Intended role | Observed implementation | Result |
|---|---|---|---|
| `pages/index.html` | ReportAssist landing page | Feature/marketing content and links into the auth page. Loads both `style.css` (missing) and `landing.css` (present). | Landing page can receive styling from `landing.css`, but also requests a broken stylesheet. |
| `pages/signup.html` | Login and registration | Two cards switched by inline JS. Both forms prevent normal submission; buttons redirect directly to the dashboard. No form action, backend request, account creation, session, or persistence. | Visual-only authentication mock. |
| `pages/dashboard/dashboard.html` | Project dashboard | Hard-coded project cards and user identity; GSAP animations. Cards link to the editor. Search, project management and account state are not implemented. “New Report” links to missing `pages/main/index.html`. | Static dashboard mock. |
| `pages/main/projet.html` | Academic report editor | Static editor layout, outline, toolbar, sample media, LaTeX modal markup. Calls undefined `exportPDF`, `logout`, `loadSection`, `formatDoc`, `openLatexModal`, `closeLatexModal`, and `insertLatex`. Save has no handler; Image/Table controls have no implementation. KaTeX CSS is loaded, but KaTeX JavaScript is not. | Editor is not functionally implemented. |
| `pages/templates/templates.html` | Template gallery | Hard-coded PFE, internship, and IEEE-paper cards. Filter buttons have no listeners. `startWithTemplate` exists, but redirects to missing `pages/templates/index.html?template=...`. Calls missing `../auth.js` / `checkLogin()`. | Gallery renders, but filter/use-template flow is broken. |
| `pages/profile/profile.html` | User profile and writing statistics | Hard-coded “Student User” profile, statistics and recent activity. Calls missing `../auth.js` / `checkLogin()`. Edit Profile and Change Password buttons have no handlers. | Static profile mock; no account data or editing. |
| `pages/settings/settings.html` | Report preferences | Static settings controls. Calls missing `../auth.js` / `checkLogin()`. `saveSettings()` only displays an alert and stores nothing. | Settings are not persisted or applied to the editor. |

### Routing and asset resolution — expanded result

The following internal targets do not exist in the committed tree:
- `pages/index.html` → `pages/style.css`.
- `pages/dashboard/dashboard.html` → `pages/main/index.html` (“New Report”).
- `pages/main/projet.html` → `pages/main/help.html`.
- `pages/profile/profile.html`, `pages/settings/settings.html`, `pages/templates/templates.html` → `pages/auth.js`.
- Template selection redirects to `pages/templates/index.html`, which is absent.
- Root `index.html` requests `/index.css` and `/index.tsx`; neither exists.

The login/register redirect to `pages/dashboard/dashboard.html` and dashboard project-card links to `pages/main/projet.html` do resolve, but that only proves navigation between static pages, not authentication or report functionality.

### Security and data review

- `pages/users.json` is served from the public repository and contains two demo usernames with unsalted SHA-256 digests. The digests match the trivial strings `admin` and `secret`; SHA-256 is not a password-storage scheme. There is no code consuming this JSON, so it is not an operative authentication database. Nevertheless, it must not be repurposed as one, and neither demo password should be reused anywhere.
- All profile, role, account, project, activity and statistics values are hard-coded demonstration content. No user-specific access control exists. Every HTML page can be opened directly.
- No backend, API endpoint, database, server-side session, cookie handling, authorization check, or data persistence layer exists in the repository.
- No API key or backend secret was identified in the inspected tracked files. This is a source-tree observation, not a credential-scanning result.
- External runtime resources include Google Fonts, Font Awesome, GSAP, Tailwind CDN, KaTeX, ESM.sh React/ReactDOM and `@google/genai`, UI Avatars, Picsum and Transparent Textures. Availability and integrity therefore depend on third parties. The root React scaffold's imports do not make it a working application because its entry modules are absent.

### Frontend quality and build hygiene

- Only `settings.scss` and `templates.scss` define explicit responsive breakpoints. The other six SCSS files have no `@media` rules; mobile behavior needs a deliberate pass.
- The source SCSS and checked-in CSS are not governed by a build script, package manifest, lockfile, or documented Sass command.
- Multiple alternate `dist/` CSS files are committed alongside the CSS actually referenced by pages. Their blob hashes and byte lengths differ from the corresponding non-dist files; the HTML pages inspected reference the non-dist files. Treat the alternate outputs as duplicate/unverified build artifacts until a single authoritative build process is defined.
- Source maps are committed for several CSS files. The repository also contains a zero-byte root `test.drawio` file.
- Form labels are not programmatically associated with their inputs, and the form fields lack `name` attributes. The UI should receive a semantic/accessibility review if retained.

### Revised product conclusion

The evidence supports classifying this repository as an **unfinished static frontend prototype for an academic report assistant**, not as a functioning platform and not as an application with implemented AI. The root `ReportGenius AI` React scaffold and the `ReportAssist` static pages are two inconsistent entry-point concepts. The visible pages communicate a useful product idea—academic report drafting with templates, LaTeX, profile/preferences and PDF export—but most of those workflows are mock UI.

**Recommended direction for this audit:** retain it as a frontend prototype and make that scope explicit. Do not introduce a backend, authentication service, database, or AI integration merely to make the UI appear complete. First consolidate the entry point and branding, remove the unused credential file, repair navigation, either implement or clearly disable dead controls, document the prototype boundary and external dependencies, establish one Sass/CSS build path, and add static validation plus branch governance. A production platform would be a separate, explicitly scoped engineering project with its own requirements and threat model.

### Verification boundaries

This was a complete remote source-tree/static review of all 38 files under `pages/` plus root README, root entry point and license. It was not a browser execution, accessibility audit, dynamic penetration test, deployment test, dependency vulnerability scan, or secret scan. The findings describe committed source, not a claim about any local uncommitted copy or external deployment.


## Repository retirement — deletion verified (2026-12-20)

- The owner clarified that the original objective was a LaTeX-focused academic report editor, not the static ReportAssist prototype represented by the repository. The owner decided to replace the project rather than continue remediation and subsequently confirmed: “it gone.”
- A fresh GitHub REST repository lookup for `Rayenbouzaien/ieee-rREA` returned HTTP 404 / Not Found. This is consistent with the repository having been deleted and aligns with the owner's confirmation.
- Final disposition: **Deleted / retired**. Do not resume remediation, recreate the repository, or treat it as an active retained repository.
- Preserve this audit as a historical record of the 38-file `pages/` investigation and the reasons the prototype was not suitable as the intended LaTeX project. The audit is closed by retirement, not by remediation or production acceptance.
- The replacement LaTeX project is a separate future project and must be scoped independently; no replacement architecture or implementation is implied by this deletion.
