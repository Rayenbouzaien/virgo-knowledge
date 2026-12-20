# Repository Audit — Netvis3d
<!-- knowledge-state: audit_status=baseline_complete; dependabot_prs=decision_required; vulnerability_reporting=unknown -->

## Current status — rechecked 2026-12-20

**Disposition:** Baseline audit complete; follow-up backlog carried forward.

Live GitHub recheck:
- Public repository; default branch `main` reports protected.
- Active ruleset `main-ci-protection` ID `29993079` was previously independently verified with six exact required CI/security contexts.
- Owner confirmed secret scanning and push protection are enabled. Treat these as owner-confirmed, not API-verified.
- Windows/Npcap runtime harness passed on the owner's Windows 11/Python 3.14 host. Preserve the report's `api_exit_code: 3` observation; shutdown assertions passed, but the raw server log was not independently reviewed.
- MIT license is present on `main`.
- Five Dependabot update PRs are currently open: #3 pydantic-settings, #4 httpx, #5 rich, #6 pytest, and #7 pytest-asyncio. The later live review dated 2026-12-20 supersedes the earlier `mergeable: false` observation: all five are now reported `mergeable: true`, with successful CI and Security runs on each current PR head. They remain open and unmerged pending explicit owner authorization.
- Issue #2 remains open for private vulnerability-reporting availability/enabled state. The connected API path could not read the setting; its state is `unknown`, not assumed disabled.
- The five Dependabot PRs plus issue #2 account for the six open issue/PR entries returned by GitHub.
- Main branch is protected; other current branches are not individually protected.

The source remediation, CI, ruleset, owner-confirmed secret-scanning/push-protection, Windows runtime, and licensing gates are complete. Remaining repository maintenance is limited to the five open dependency PRs (technically green/mergeable but awaiting owner authorization) and the private vulnerability-reporting setting. Do not merge PRs without explicit authorization and do not claim the repository is vulnerability-free.

**Historical status at the initial audit checkpoint (2026-12-19):** Remediation merged; CI, dependency audit, and CodeQL passed; local runtime validation and remaining hardening were then pending. The current runtime and dependency-PR state is recorded at the top of this note and in the dated checkpoints below.  
**Audit dates:** 2026-12-18 to 2026-12-19  
**Repository:** [Rayenbouzaien/Netvis3d](https://github.com/Rayenbouzaien/Netvis3d)  
**Visibility:** Public  
**Default branch:** `main`  
**Primary language (GitHub metadata):** Python  
**Latest repository update (metadata):** 2026-05-26

> This audit combines repository metadata, the complete current main tree, selected source/test files, and GitHub repository activity/settings that the connected integration could read. It is a remote/static audit only: tests and dependency scanning have not been executed. No software-repository files or settings were changed. Findings requiring runtime or unavailable GitHub administrative access remain explicitly pending.

## 1. Identity and purpose

- [x] Name: `Netvis3d`; descriptive enough to identify the project, though README consistently brands it as **NetVis3D**.
- [ ] Repository description exists but is vague: “a network capturing website”. Improve it to describe packet capture, protocol analysis, and 3D visualization accurately.
- [x] Public visibility is current state. No visibility change proposed.
- [ ] No repository topics are configured.
- [x] Default branch is `main`.
- [ ] No `.github/` directory or Actions workflow was found in the recursive tree.
- [x] No releases were returned by the GitHub releases query on 2026-12-19.

## 2. Documentation

### Strengths
- A dedicated README describes features, Python support, installation, launcher behaviour, dashboard, API endpoints, WebSocket, configuration, and tests.
- Architecture and directory layout are explained.
- `.env.example` provides a configuration template and explains localhost binding and token configuration.
- README identifies the main operational requirement for live Windows capture (Npcap) and administrator execution.
- The README describes demo replay, which provides a way to explore the application without live packet capture.

### Findings
- [ ] README displays an MIT license badge, but the recursive repository tree contains no root `LICENSE` file. Confirm intended licensing and add the actual license text only after confirming authorship/permission.
- [ ] Quick-start clone command uses placeholder `git clone <repository-url>`; replace with the actual repository URL.
- [ ] The README says “112 tests, all passing”; this is a claim to verify against the current checkout and current test output.
- [ ] No contribution guide, code of conduct, or changelog was found in the inspected tree. Add only if appropriate for intended collaboration.
- [ ] Clarify supported platform claims and capture limitations with tested evidence, not only feature assertions.

## 3. Engineering structure and reproducibility

- [x] Clear Python modules for packet capture, protocol dissectors, TCP reassembly, API/WebSocket bridge, configuration, replay tools, and tests.
- [x] A `requirements.txt` exists and lists application and test dependencies.
- [x] `pytest.ini` defines test discovery and asyncio mode.
- [x] `.gitignore` excludes Python bytecode, virtual environments, `.env`, pytest/coverage artifacts, packet captures, logs, and Node dependencies.
- [x] `.env.example` is present; no real `.env` file appears in the tracked tree.
- [ ] Dependencies use lower-bound ranges (for example `fastapi>=0.115.0`, `pydantic>=2.11.0`) without a Python lockfile or constraints file. Reproducible installs may vary over time.
- [ ] README says the launcher creates a virtual environment, installs dependencies, runs tests, starts the API server and packet sniffer, and opens the dashboard. Verify this flow in a clean environment and confirm failure handling/cleanup.
- [ ] The repository root contains a `netvis3d_improved/` project directory. The naming may reflect an earlier version; decide whether it is intentional before considering structural changes.

## 4. Security and privacy

### Positive controls observed
- Configuration defaults the API host to `127.0.0.1`, which limits the development server to loopback by default.
- The README and `.env.example` warn that binding to `0.0.0.0` should be paired with an API token.
- The API server implements optional token verification for REST routes and WebSocket connections.
- The API token is not committed in the example configuration.
- CORS is not configured with a wildcard origin in the inspected API server.

### Findings requiring review
- [ ] Authentication is disabled when `API_TOKEN` is empty. This is documented as localhost development mode, but confirm the launcher warns or blocks unsafe non-local binding without a token.
- [ ] Browser dashboard and WebSocket authentication pass the token in a URL query parameter. Query tokens can be exposed through browser history, server/proxy logs, copied URLs, and other URL-handling surfaces. Assess whether a safer session/bootstrap design is appropriate; do not change the API without tests and a design decision.
- [ ] Packet capture can collect sensitive traffic. Document lawful/authorized use, scope capture filters narrowly, and avoid storing or committing real packet captures.
- [ ] The `/api/inject` endpoint allows frame injection. It is protected by the same optional token dependency; verify validation, size limits, and behaviour when auth is disabled.
- [ ] No dependency vulnerability scan or GitHub security-alert status has been verified.
- [ ] No secret-scanning, push-protection, or branch-protection settings have been verified.

## 5. Testing and CI/CD

- [x] Six test modules are visible: API, HTTP dissector, JSON dissector, integration, pipeline, and TCP reassembler.
- [x] `pytest.ini` provides explicit test discovery settings.
- [ ] Run `pytest tests/ -v` from `netvis3d_improved/` and capture Python version, dependency versions, pass/fail/skip counts, and duration.
- [ ] No GitHub Actions workflow was found. Add CI only after establishing a reliable local test baseline.
- [ ] Check whether tests require Scapy, elevated permissions, live network access, or external services; CI should use deterministic fixtures and not sniff real interfaces.
- [ ] No linting, formatting, type-checking, or coverage configuration was found in the inspected paths.

## 6. Initial priority list

| Priority | Finding | Rationale | Status |
|---|---|---|---|
| P1 | MIT badge but no LICENSE file | License claim is not backed by an actual license text | Confirm intent and ownership |
| P1 | Optional auth disabled by default | Ensure non-local exposure cannot silently run without authentication | Inspect launcher and deployment behaviour |
| P1 | Token in URL query parameter for browser/WebSocket | URL-based secrets have exposure risks | Security design review |
| P1 | Packet capture privacy and authorization guidance | Captured traffic may contain sensitive data | Documentation review |
| P2 | No CI workflow | No automatic regression gate | After local test baseline |
| P2 | No lockfile/constraints | Dependency resolution can drift | Decide reproducibility strategy |
| P2 | Vague repository description and no topics | Discoverability and project identity | Draft metadata |
| P2 | Placeholder clone URL | Quick-start is not directly copyable | Documentation fix |
| P3 | No contribution guide/changelog | Collaboration and release maturity | Depends on intended project audience |

## 7. Current conclusion

NetVis3D has a coherent Python architecture, meaningful tests, explicit configuration, a useful demo replay path, and several sensible security defaults. The most important questions are licensing correctness, safe authentication behaviour when binding beyond localhost, handling of API tokens in URLs, and the privacy implications of packet capture. CI and dependency reproducibility are the main engineering maturity gaps visible from the remote tree.

**No changes have been made to Netvis3d.** This record captures initial observations only.

## Evidence sources

- Repository metadata: https://api.github.com/repos/Rayenbouzaien/Netvis3d
- Recursive tree: https://api.github.com/repos/Rayenbouzaien/Netvis3d/git/trees/main?recursive=1
- README: https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/README.md
- Dependencies: https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/requirements.txt
- Configuration: https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/config.py
- API server: https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/bridge/api_server.py
- API tests: https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/tests/test_api.py


## 8. Remote inspection continuation — 2026-12-19

### Repository state verified

- Repository remains public, active (not archived), default branch main, primary GitHub language metadata Python, repository size 59 KB.
- Latest push and latest commit are from 2026-05-26. The repository currently has two commits: initial commit and the single project-introduction commit. There is no subsequent maintenance history.
- The root directory contains only .gitattributes and the netvis3d_improved/ directory. There is no root README, LICENSE, or .github/ directory. The only README is nested under netvis3d_improved/README.md, so GitHub's repository landing page does not automatically display the project documentation.
- Current branch listing contains only main; GitHub reports protected: false.
- No releases were returned. The all-state pull-request and issue queries both returned empty collections.
- No repository topics are configured. Description remains the vague text "a network capturing website ".
- Recursive tree is complete (not truncated). It contains the expected app modules, six test modules, configuration, launcher, and frontend. No tracked real .env, packet capture, virtual environment, or generated log was observed in the tree.
- The .github/contents lookup returned 404, consistent with the recursive tree showing no workflow directory. The workflow-list endpoint was not accessible through the connected integration; no Actions workflow files are present in the current tree.
- Direct branch-protection settings lookup returned 403 because the integration lacks that administrative permission. The branch listing itself reports protected: false; no further protection-rule details can be asserted.

### Documentation and discoverability

- The nested README is detailed and explains the architecture, setup, endpoints, demo replay, tests, and operational requirements.
- The root README omission makes the repository look nearly empty on its main GitHub page and hides the nested project documentation from the default landing view.
- The README's clone command is still a placeholder (git clone <repository-url>).
- The README advertises MIT, but no LICENSE file exists anywhere in the current tree. The license claim is therefore unsupported. Do not add an MIT license without confirming the intended license and that the user has the authority to apply it to all included work.
- The README claims 112 tests all pass. Static counting of test functions across the six test modules yields 112 (32 API, 17 HTTP dissector, 24 JSON dissector, 13 TCP reassembler, 14 pipeline, 12 integration). This confirms the count of test functions, not that they pass.
- The README also makes quantitative performance claims (10,000+ frames/s, approximately 50 MB per 1,000 frames, 60 FPS, and under 50 ms API latency) without a benchmark script, test output, environment, or measurement method visible in the repository. Treat them as unverified marketing claims until benchmarked.
- README dependency version labels appear to describe particular resolved versions, while requirements.txt only declares lower bounds. They can drift independently and should not be presented as guaranteed installed versions.

### Code and runtime design observations

- The architecture is sensibly separated into capture, reassembly, protocol dissectors, API/WebSocket bridge, replay tooling, frontend, and tests.
- config.py defaults to loopback (127.0.0.1), which is a safe default for local development.
- The launcher starts Uvicorn, while the FastAPI lifespan independently starts a capture thread. The launcher then also starts a separate python -m capture.sniffer process. Therefore the normal launcher path appears to start two independent sniffers on the same configured interface: one whose frames populate the API process's in-memory store, and a second standalone process that only prints its own capture output. This is unnecessary duplicate capture work and must be corrected or architecturally clarified before release.
- The launcher test function explicitly invokes pytest with --ignore=tests/test_api.py. The excluded API module contains 32 test functions, so the default launcher path runs only the other 80 of the 112 statically counted test functions. The README's 112-test claim and launcher's default test command are inconsistent.
- If the launcher's test command fails, run_tests() only logs a warning; main() proceeds to launch the application. Tests are therefore not a release/startup gate.
- The TCP reassembler bounds each stream buffer to 1 MiB and the stream count to 4,096, with a 120-second idle TTL. There is no aggregate byte budget visible. The theoretical per-stream cap multiplied by the stream cap is approximately 4 GiB, before Python object overhead. Consider an aggregate memory budget and explicit backpressure/eviction policy for hostile or high-volume traffic.
- /api/inject accepts an untyped dictionary, has no explicit request-body size limit, and converts any exception into a 400 response containing the exception text. If the API is reachable by an untrusted client, this creates an avoidable resource-exhaustion surface and may disclose internal validation details. It is protected only when a non-empty API token is configured.
- The production dashboard in visualization/web/public/index.html escapes packet-derived values before inserting them into HTML and uses text nodes for detailed values. However, the inline fallback dashboard embedded in bridge/api_server.py inserts packet-derived method/URI and frame fields directly into innerHTML. A crafted captured HTTP request URI or JSON-RPC method can therefore become stored/reflected script markup if the fallback UI is served. This is a latent XSS issue in the fallback implementation even though the current static dashboard normally takes precedence.
- Packet capture and protocol parsing retain application-layer HTTP headers and bodies in memory. The ring buffer is bounded by frame count, but captured content can contain credentials, session identifiers, personal data, or API payloads. The README should prominently explain authorization, sensitive-data handling, and the fact that capture is intended only for traffic the operator is permitted to inspect.
- API token authentication is optional. The launcher does not enforce a non-empty token when API_HOST is set to a non-loopback address; when a .env already exists, setup accepts it without an interactive security check. Since _verify_token returns immediately for an empty token, a misconfigured externally bound instance exposes frame data and capture-control/injection endpoints without authentication. The warning in .env.example is documentation, not an enforced safeguard.
- REST and WebSocket browser authentication accept tokens in URL query parameters. The dashboard carries the token in its page URL and WebSocket URL. Query-string secrets can leak through browser history, access logs, proxy logs, copied URLs, and telemetry. Prefer a short-lived, scoped browser session or another design that avoids reusable secrets in URLs; if query tokens remain, explicitly document and mitigate the exposure.
- The default dashboard is served over plain HTTP and constructs the WebSocket URL with ws://. This is appropriate for loopback development but not a secure remote deployment. Remote use should require TLS/WSS and a documented reverse-proxy/deployment model.
- No dependency lockfile or constraints file exists. A dependency vulnerability scan was not run, so no claim about current package vulnerability status is justified.

## 9. Revised findings and priorities

| Priority | Finding | Evidence / impact | Recommended disposition |
|---|---|---|---|
| P1 | External bind can run with authentication disabled | config.py defaults safely to loopback, but launcher accepts external API_HOST with blank API_TOKEN; API auth dependency bypasses checks when token is empty. This can expose captured traffic and remote capture-control/injection endpoints. | Enforce fail-closed startup: reject non-loopback bind without a strong token; add tests for launcher/config combinations. |
| P1 | MIT license claim without a LICENSE file | README badge and license section claim MIT, but no license text exists in the tree. | Confirm intended license and ownership first; then add the actual license text or remove the claim. |
| P1 | Packet capture privacy and authorization controls are under-documented | HTTP headers and bodies are parsed and retained in memory; captured traffic may include secrets and personal data. | Add explicit authorized-use, data minimization, retention, and export guidance; assess redaction of sensitive headers/bodies. |
| P1/P2 | Reusable API token in query strings | HTTP query auth and WebSocket auth place the token in URLs, which are routinely logged and retained. Severity depends on deployment exposure. | Redesign browser authentication or use short-lived scoped credentials; require TLS/WSS for remote deployments. |
| P2 | Launcher starts two independent sniffers | FastAPI lifespan starts a sniffer thread and launcher separately starts the standalone sniffer process. | Choose one capture lifecycle and remove duplicate process startup; verify shutdown and restart behaviour. |
| P2 | Default test command omits API tests and is not a gate | Launcher ignores tests/test_api.py (32 of 112 test functions); test failures only warn and do not stop launch. | Run the full suite or document justified exclusions; fail startup/CI when required tests fail. |
| P2 | Inline fallback dashboard has packet-data XSS sinks | Embedded fallback uses unescaped packet-derived values in innerHTML; current static UI has safer handling. | Use DOM APIs/textContent or context-correct escaping throughout fallback UI; add regression tests with malicious URI/method values. |
| P2 | No aggregate TCP reassembly memory budget | 4,096 streams × 1 MiB per stream permits roughly 4 GiB of buffered payload before overhead. | Add a global byte budget, bounded stream lifecycle, and stress tests. |
| P2 | /api/inject has no explicit body-size/schema bounds | Arbitrary dictionary input can carry large nested content; broad exception response exposes details. | Define a strict request model, body-size cap, field constraints, and generic client error messages. |
| P2 | No CI workflow or dependency lock | No .github/workflows files; dependency versions resolve from lower bounds. | Establish a repeatable local baseline, then add CI, pinned/locked dependency resolution, and dependency auditing. |
| P2 | No branch protection | Branch listing reports protected: false. | Configure PR and status-check protections after CI exists. Administrative ruleset detail could not be read by the connector. |
| P2 | No root README | Only nested project README exists; repository landing page lacks project introduction/setup. | Add a concise root README or move the primary README to root, preserving internal project paths. |
| P2 | Placeholder clone command and vague metadata | Clone command is not executable; description is vague; no topics. | Fix clone command and add accurate description/topics after content is finalized. |
| P2 | Unverified benchmark and test-pass claims | Performance claims lack benchmark evidence; 112 test functions are counted but not executed in this audit. | Add reproducible benchmarks and record actual runtime/test evidence before retaining claims. |
| P3 | No release history, changelog, or collaboration policy | No releases, PRs, or issues were returned; no contribution guide/changelog was found. | Add release/changelog/contribution practices only if the project is intended for ongoing collaboration. |

## 10. Verification limits and current disposition

- No tests were executed. A direct clone attempt from the audit runtime failed because outbound DNS/network access to GitHub is unavailable. The GitHub connector supplied file contents for static inspection only.
- No dependency vulnerability scan was executed; no current resolved dependency set or lockfile is present.
- No live packet capture, API server launch, launcher end-to-end run, browser test, memory stress test, or security test was executed.
- Direct branch-protection details could not be read (GitHub API returned 403 to the connected integration); branch listing reports protected: false.
- The current remote tree and GitHub metadata were inspected on 2026-12-19. Repository state may change after this snapshot.
- No changes were made to the Netvis3d software repository. The audit is ready for findings review and prioritization; implementation requires an explicit approval of the proposed changes.

## 11. Evidence references

- [Repository metadata](https://api.github.com/repos/Rayenbouzaien/Netvis3d)
- [Root contents](https://github.com/Rayenbouzaien/Netvis3d/tree/main)
- [Recursive tree](https://api.github.com/repos/Rayenbouzaien/Netvis3d/git/trees/main?recursive=1)
- [Current main branch](https://github.com/Rayenbouzaien/Netvis3d/tree/main)
- [README](https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/README.md)
- [Requirements](https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/requirements.txt)
- [Configuration](https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/config.py)
- [Launcher](https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/start.py)
- [API server](https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/bridge/api_server.py)
- [TCP reassembler](https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/capture/tcp_reassembler.py)
- [Primary dashboard](https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/visualization/web/public/index.html)
- [API tests](https://github.com/Rayenbouzaien/Netvis3d/blob/main/netvis3d_improved/tests/test_api.py)


## 12. Remediation implementation — 2026-12-19

The user authorized implementation of the high-priority audit findings. Changes were made on branch `security/runtime-audit-remediation` and submitted as [PR #1](https://github.com/Rayenbouzaien/Netvis3d/pull/1).

### Implemented in PR #1
- Fail-closed API binding policy: unauthenticated operation is allowed only on loopback; non-loopback binds require an API token of at least 32 characters.
- Added regression tests for loopback, external bind, and token-length policy.
- Escaped packet-derived values in the inline fallback dashboard and constrained dynamic color values.
- Removed the duplicate standalone sniffer process; the FastAPI lifespan already starts the sniffer attached to the API's in-memory FrameStore.
- Launcher now runs the full test suite, including API tests, and stops on test failure.
- Added per-stream oversized-segment rejection and a 16 MiB aggregate TCP reassembly buffer budget with regression tests.
- Added a root README and corrected the nested README's clone command, test-count claim, performance claims, and unsupported MIT license assertion.
- Added pull-request/push CI, scheduled pip-audit, CodeQL analysis, and weekly Dependabot updates.
- Updated Actions references to checkout/setup-python v7 and CodeQL v4.

### Verification state
- PR: https://github.com/Rayenbouzaien/Netvis3d/pull/1
- PR head commit: `3982e60b7d9ef4dfd9a3099c46625b6af6939237`
- CI run #1: `50489995275` — **completed successfully**; dependency installation and the complete pytest suite both passed.
- Security run #1: `50489995258` — **in progress** at the latest check. The pip-audit dependency audit job completed successfully; CodeQL analysis was still running.
- GitHub Actions successfully checked out the PR source. Full test execution and dependency audit are green; CodeQL remains the outstanding automated gate.
- Local clone and runtime execution remain unavailable in the audit environment because outbound DNS resolution for github.com fails. No local test pass is claimed.
- Do not merge until all PR checks complete successfully and any failures are repaired.

### Remaining audit items
1. Resolve all PR CI/security failures, if any, then merge only after green checks.
2. Perform runtime validation on the user's actual supported environment, including launcher lifecycle and live/demo capture.
3. Redesign browser/WebSocket authentication to avoid reusable query-string tokens.
4. Add strict request schema and body-size enforcement to `/api/inject`.
5. Configure branch protection after the actual required check names are available.
6. Confirm the intended license and ownership before adding a LICENSE file.
7. Verify secret scanning/push protection and repository ruleset settings through GitHub settings.

At the time this section was written, the remediation PR was still open. That state was superseded by Section 13 after the PR merged. Keep Netvis3d active until target-environment runtime validation is evidenced.


### Verification update — latest observation
- Complete pytest suite: **passed** in GitHub Actions run `50489995275`.
- pip-audit: **passed** in Security run `50489995258`.
- CodeQL: **passed**.
- PR #1 was subsequently merged; see Section 13.


## 13. Remediation merged — 2026-12-19

- PR [#1](https://github.com/Rayenbouzaien/Netvis3d/pull/1) was squash-merged into `main`.
- Merge commit: `018bc44fdd398a035c7e2b77d35bcec8558f8c2e`.
- CI run [#50489995275](https://github.com/Rayenbouzaien/Netvis3d/actions/runs/50489995275): complete pytest suite passed.
- Security run [#50489995258](https://github.com/Rayenbouzaien/Netvis3d/actions/runs/50489995258): pip-audit passed and CodeQL passed.
- Added issue [#2 — Complete runtime validation and remaining security hardening](https://github.com/Rayenbouzaien/Netvis3d/issues/2).

The source remediation checkpoint is complete and merged. The Netvis3d audit itself remains **open** because runtime validation on the target Windows environment has not been performed, and issue #2 contains remaining security and repository-control work. Do not describe the repository as fully security-cleared.


## 14. Browser-session and injection hardening — 2026-12-19

A second remediation/automation PR was opened as [PR #8](https://github.com/Rayenbouzaien/Netvis3d/pull/8), branch `security/browser-session-and-injection-guardrails`; it has since been squash-merged. See Section 15 for the final merge and verification checkpoint.

### Implemented in PR #8
- Replaced reusable query-string API tokens with a 10-minute HMAC-SHA256-signed browser session cookie (`HttpOnly`, `SameSite=Strict`; `Secure` for non-loopback binds).
- REST APIs accept the API key in `X-API-Key` or the short-lived browser cookie. URL query-string tokens are rejected.
- WebSocket connections authenticate using the session cookie and close when the session expires.
- Updated both the primary dashboard and embedded fallback UI to prompt for the API token and exchange it for a browser session without putting the token in the URL.
- Added a strict top-level Pydantic schema, typed nested frame models, generic validation errors, and a 256 KiB request cap for `/api/inject`.
- Restored HTTP/JSON-RPC details when replaying summary frames; updated the replay tool to send `X-API-Key` from the project configuration.
- Documented authorized capture, sensitive packet data, in-memory retention, and remote TLS/WSS requirements.
- Expanded CI to Windows and Ubuntu on Python 3.11 and 3.14, with weekly scheduled CI.
- Pinned checkout, setup-python, and CodeQL actions to verified full commit SHAs; Dependabot remains enabled.

### Automated verification
- Initial CI attempts `50509233357` and `50509341749` each had **129 passed, 1 failed**. The WebSocket test used `secret-token` while the module-level fixture configured `test-token`; the test was corrected to use the configured token.
- Final PR CI run `50509462616`: **all four matrix jobs passed** (Ubuntu/Windows × Python 3.11/3.14).
- Final PR Security run `50509462586`: **pip-audit and CodeQL passed**.
- PR #8 squash-merged as `1f894fd0a7050a35d3aac9d889133a2b9cfe6b2b`.
- Post-merge push runs `50509579874` (CI) and `50509579866` (Security) were queued at the latest check.

### Remaining gates
- Verify the post-merge push workflows complete successfully.
- Run the launcher on the actual supported Windows environment with Npcap; verify exactly one sniffer, demo replay, REST/dashboard updates, and clean shutdown.
- Verify secret scanning/push protection and configure main branch ruleset through GitHub settings. The connected GitHub integration exposes no settings mutation action for these controls.
- Confirm license ownership/terms before adding a LICENSE file.

Issue [#2](https://github.com/Rayenbouzaien/Netvis3d/issues/2) remains open. Netvis3d is not fully audited or security-cleared until runtime and repository-control gates are evidenced.


## 15. Automation PR merged — 2026-12-19

- PR [#8](https://github.com/Rayenbouzaien/Netvis3d/pull/8) squash-merged into `main` as `1f894fd0a7050a35d3aac9d889133a2b9cfe6b2b`.
- Pull-request CI run [#50509462616](https://github.com/Rayenbouzaien/Netvis3d/actions/runs/50509462616): all four jobs passed across Ubuntu/Windows and Python 3.11/3.14.
- Pull-request Security run [#50509462586](https://github.com/Rayenbouzaien/Netvis3d/actions/runs/50509462586): pip-audit and CodeQL both passed.
- Post-merge CI run [#50509579874](https://github.com/Rayenbouzaien/Netvis3d/actions/runs/50509579874): **all four jobs passed** across Ubuntu/Windows × Python 3.11/3.14.
- Post-merge Security run [#50509579866](https://github.com/Rayenbouzaien/Netvis3d/actions/runs/50509579866): **pip-audit and CodeQL passed**.
- Issue [#2](https://github.com/Rayenbouzaien/Netvis3d/issues/2) remains open. Completed: browser query-token removal/session cookie, WebSocket expiry, strict `/api/inject` schema/body cap, and packet-data retention/handling review documentation. Outstanding: clean Windows/Npcap runtime validation, secret scanning/push protection settings, main branch ruleset, and license ownership confirmation.
- The repository is **not** fully audited or security-cleared until those remaining gates are evidenced.


### Branch-protection check-name candidates

The current job contexts to select in a `main` ruleset are `CI / Python 3.11 / ubuntu-latest`, `CI / Python 3.11 / windows-latest`, `CI / Python 3.14 / ubuntu-latest`, `CI / Python 3.14 / windows-latest`, `Security / Python dependency audit`, and `Security / CodeQL analysis`. These are workflow/job names only; the ruleset remains unconfigured.


**CI closure update (2026-12-19):** Both GitHub Actions workflows are confirmed active. Cross-platform CI passed on Ubuntu/Windows with Python 3.11/3.14; pip-audit and CodeQL passed in PR and post-merge runs. Dependabot weekly pip/Actions updates are configured. Added live CI and Security badges to the Netvis3d root README (commit `e319a7eec2eb58b7503632de4e71579de83cb0e0`). GitHub rulesets GET returned an empty list (no rulesets). Legacy branch-protection GET returned 403 due to integration permissions. The connected GitHub toolset exposes no settings-write action, so no `main` ruleset or branch-protection change was made. Six verified required-check contexts are recorded in Netvis3d issue #2. CI implementation is complete; GitHub repository governance settings remain a separate unresolved gate.


## CI and governance closure checkpoint — 2026-12-19

### CI evidence

- Latest main CI run `50512308558`: all four jobs passed — Python 3.11/3.14 on Ubuntu/Windows.
- Latest main Security run `50512308514`: pip-audit and CodeQL both passed.
- `.github/workflows/ci.yml` and `.github/workflows/security.yml` are active; CI runs on pushes, PRs, and weekly schedule. Dependabot weekly updates are configured for pip and GitHub Actions. Actions are pinned to verified full commit SHAs.
- README badges are present for CI and Security.

### Active main ruleset — independently verified

- Ruleset: `main-ci-protection`, ID `29992385`, enforcement `active`, target `refs/heads/main`.
- Six required status contexts: `CI / Python 3.11 / ubuntu-latest`, `CI / Python 3.11 / windows-latest`, `CI / Python 3.14 / ubuntu-latest`, `CI / Python 3.14 / windows-latest`, `Security / Python dependency audit`, `Security / CodeQL analysis`.
- Strict up-to-date policy enabled; branch deletion and non-fast-forward updates blocked; CodeQL threshold high-or-higher; code-quality errors enforced; no bypass actors.
- Ruleset API detail was fetched and inspected after the user imported it. Do not report this as merely prepared or pending.

### Documentation PR #9

- PR [#9](https://github.com/Rayenbouzaien/Netvis3d/pull/9) documents CI/governance gates in the root README and refreshes the detailed README's stale May 26, 2026 date to December 19, 2026.
- Latest observed runs at last poll: CI `50513321201` (four jobs in progress), Security `50513321177` (two jobs in progress), Advanced Security dynamic scan `50513326534` (in progress). No merge performed; wait for checks and inspect failures.

### Remaining audit gates

- Target Windows/Npcap runtime: clean install, launcher, one managed sniffer, demo replay/dashboard/API, clean shutdown; capture actual environment and test evidence.
- GitHub secret scanning and push protection: settings not yet verified. Advanced Security dynamic AI scan being run on PR #9 is not evidence that secret scanning or push protection is enabled.
- License and ownership: no LICENSE file; do not add one until owner confirms intended terms and rights.
- Keep issue #2 open until runtime and security settings are verified or explicitly deferred.


## Ruleset merge-gate defect — 2026-12-19

- Attempted to merge documentation PR #9 only after its initial CI, Security, and Advanced Security runs passed. GitHub rejected the merge with `6 of 6 required status checks are expected`.
- Diagnosis: imported ruleset check contexts had workflow prefixes (`CI / ...`, `Security / ...`) that did not match the actual check-run names returned by GitHub's Checks API.
- Actual check-run names observed on PR head `7dd009d2e69b1fe18d1c811b378d49326a205709`: `Python 3.11 / ubuntu-latest`, `Python 3.11 / windows-latest`, `Python 3.14 / ubuntu-latest`, `Python 3.14 / windows-latest`, `Python dependency audit`, `CodeQL analysis`. All six were green. GitHub Advanced Security dynamic scan was also green; CodeRabbit was skipped and is not required.
- Prepared corrected import file `netvis3d-main-ruleset-corrected.json` with exact contexts. The current ruleset remains active but misconfigured until replaced; this is the immediate blocker. No merge bypass was attempted.
- PR #9 was updated to document exact check names and the discovered gate issue. A new CI/Security run is expected for the updated head commit `67fe6186d0d11a72c9775db8f83ca3a05ed2be7c`.


## PR #9 latest commit validation — 2026-12-19

- PR head updated to `67fe6186d0d11a72c9775db8f83ca3a05ed2be7c` to correct README check names.
- Latest CI run `50513517936`: all four matrix jobs passed.
- Latest Security run `50513517962`: pip-audit passed; CodeQL was still in progress at the last poll.
- GitHub Advanced Security dynamic scan `50513520415` was still in progress at the last poll.
- Issue #2 records the same state. PR #9 stays open; required-check context correction in the actual ruleset is the user-side action that blocks final merge validation.


## Ruleset correction and PR #9 merge — 2026-12-19

- Current active ruleset is `main-ci-protection`, ID `29993079`, targeting `refs/heads/main`; verified directly through GitHub API.
- Six required contexts are exact: `Python 3.11 / ubuntu-latest`, `Python 3.11 / windows-latest`, `Python 3.14 / ubuntu-latest`, `Python 3.14 / windows-latest`, `Python dependency audit`, `CodeQL analysis`.
- Strict up-to-date policy, deletion and non-fast-forward protection, CodeQL high-or-higher, code-quality errors, and no bypass actors are confirmed.
- PR #9 passed all six required checks on head `67fe6186d0d11a72c9775db8f83ca3a05ed2be7c`, plus CodeQL and GitHub Advanced Security, then squash-merged as `8d1601b7b5b789d6ddfe5bf60d0fb11542430db6`.
- Earlier pending/misconfigured ruleset notes are historical and superseded. Issue #2 remains open for Windows/Npcap runtime validation, secret scanning/push protection settings, and license/ownership confirmation.


### Post-merge verification — 2026-12-19

- Main CI run [#50514705498](https://github.com/Rayenbouzaien/Netvis3d/actions/runs/50514705498): all four Ubuntu/Windows × Python 3.11/3.14 jobs passed.
- Main Security run [#50514705465](https://github.com/Rayenbouzaien/Netvis3d/actions/runs/50514705465): pip-audit and CodeQL both passed.
- PR #9 is merged as `8d1601b7b5b789d6ddfe5bf60d0fb11542430db6`; active ruleset `main-ci-protection` ID `29993079` is verified with all six exact required contexts.
- The Netvis3d audit remains open only for target-Windows/Npcap runtime validation, secret scanning/push protection verification, and license/ownership confirmation.


## Netvis3d security policy PR — 2026-12-19

- No pull requests were open after PR #9 had merged. Opened PR [#10](https://github.com/Rayenbouzaien/Netvis3d/pull/10), `docs(security): add vulnerability reporting policy`, adding root `SECURITY.md`.
- The policy explains private vulnerability reporting, safe disclosure, and why packet captures/credentials/personal data must not be attached to public issues. It does not claim that secret scanning, push protection, or private vulnerability reporting settings are enabled.
- PR CI run #50515317131 passed all four Ubuntu/Windows × Python 3.11/3.14 jobs. Security run #50515317129 passed pip-audit and CodeQL. GitHub Advanced Security run #50515320166 passed.
- PR #10 was squash-merged as `874d662dbfb9147ac0f4841b6acdb5564a700d39`.
- Post-merge main CI run #50515431207 and Security run #50515431179 were still running at the latest poll; verify before recording post-merge success.
- Issue #2 was rewritten to remove contradictory historical checklist states and now records the current ruleset ID `29993079`, completed automation/governance work, PR #10 merge, and remaining acceptance criteria.
- Remaining: target Windows/Npcap runtime validation; verify secret scanning and push protection in Settings → Advanced Security; confirm license and ownership before adding a LICENSE file.


### Post-merge verification — PR #10

- Main CI run [#50515431207](https://github.com/Rayenbouzaien/Netvis3d/actions/runs/50515431207) completed successfully: all four Ubuntu/Windows × Python 3.11/3.14 jobs passed.
- Main Security run [#50515431179](https://github.com/Rayenbouzaien/Netvis3d/actions/runs/50515431179) completed successfully: pip-audit and CodeQL passed.
- PR #10 is merged and post-merge CI/security are green. The security-reporting policy is now on `main`.


## Netvis3d security-settings confirmation — 2026-12-19

- The repository owner explicitly confirmed that **secret scanning** and **push protection** are enabled in GitHub Settings → Advanced Security.
- Updated Netvis3d issue [#2](https://github.com/Rayenbouzaien/Netvis3d/issues/2): both controls are now checked off, with the evidence correctly labeled as owner-confirmed rather than independently API-verified (the connected GitHub integration does not expose these settings).
- The active `main-ci-protection` ruleset (ID `29993079`) and its six required CI/security checks were already independently verified.
- Remaining Netvis3d audit gates: clean Windows/Npcap runtime validation; verify whether private vulnerability reporting is available/enabled; confirm license terms and ownership before adding a LICENSE file.
- Do not mark the repository fully audited until those remaining gates are completed or explicitly deferred.


## Netvis3d Windows/Npcap runtime harness — 2026-12-19

- Added `netvis3d_improved/tools/validate_windows_runtime.py` and documented its use in `netvis3d_improved/README.md` through PR [#11](https://github.com/Rayenbouzaien/Netvis3d/pull/11).
- Harness checks elevated Windows execution, Npcap service presence, Scapy interface enumeration, a single API-lifespan-managed sniffer startup, authenticated API/session access, dashboard availability, synthetic demo replay visibility through REST, and graceful API/capture shutdown. It writes `logs/windows-runtime-validation.json` and `logs/windows-runtime-validation-server.log`.
- Corrected the README demo replay count from 13 to 11, matching the current `DEMO_EXCHANGES` list.
- PR #11 checks passed: CI run #50516113636 (all four Ubuntu/Windows × Python 3.11/3.14 jobs), Security run #50516113648 (pip-audit and CodeQL), and GitHub Advanced Security run #50516117557.
- PR #11 squash-merged as `a9de33b8f159aea500aab671ac47d81a1cda25aa`.
- Post-merge main CI run #50516279694 passed all four matrix jobs. Post-merge Security run #50516279663 passed pip-audit and CodeQL.
- Important boundary: this harness has **not** been run on the user's actual Windows/Npcap host. GitHub-hosted Windows unit tests do not prove Npcap/live-capture operation. The runtime acceptance gate remains open until the user runs the harness from an elevated PowerShell and its JSON report/server log are reviewed.
- Netvis3d issue [#2](https://github.com/Rayenbouzaien/Netvis3d/issues/2) now records the merged harness and post-merge evidence. Remaining gates: actual target-host runtime report, private vulnerability reporting availability, and license/ownership confirmation.


## Target Windows/Npcap runtime acceptance passed — 2026-12-19

- The owner ran `tools/validate_windows_runtime.py` from elevated PowerShell on Windows 11, Python 3.14.0, with Npcap installed.
- Report timestamp: `2026-12-19T18:32:27.894125+00:00`; overall status: **passed**.
- Passed: administrator, Npcap service, Scapy interface enumeration (12 interfaces), dashboard HTTP, API session/stats, single managed sniffer startup, demo replay to authenticated REST, dashboard after replay, and graceful API/capture shutdown.
- Replay exited 0 and 13 demo frames were visible. Shutdown assertions confirmed both `Capture stopped.` and `Application shutdown complete`.
- The report records `api_exit_code: 3`. The harness accepts shutdown based on the explicit capture-stop and Uvicorn-shutdown log assertions; preserve this nonzero exit code as an observation rather than calling it zero. The raw server log has not been uploaded for independent review; the generated JSON was pasted by the owner.
- PR #12 merged as `aa66671bc854488b6d6ab116e673a32814c2fbdc`; PR #13 merged as `63891999820a6c12c4a5a64bae31a422ab7f6ecf`. PR #13 CI matrix, pip-audit, and CodeQL all passed.
- Netvis3d issue [#2](https://github.com/Rayenbouzaien/Netvis3d/issues/2) updated: Windows/Npcap runtime criterion checked off. Issue remains open for private vulnerability reporting availability and license/ownership confirmation.
- The Windows/Npcap runtime acceptance gate is complete. Do not yet describe the entire repository audit as closed or fully security-cleared.


## MIT license merged — 2026-12-19

- Owner confirmed authorship and intent to allow broad reuse, modification, and redistribution; educational/research is the project's purpose, not a restriction on downstream use.
- Added the standard MIT License with copyright attribution to Rayen Bouzaien (2026).
- Updated the root README to identify MIT licensing, clarify that MIT permits non-educational and commercial reuse, and retain authorized-traffic guidance plus warranty/liability language.
- PR [#14](https://github.com/Rayenbouzaien/Netvis3d/pull/14) squash-merged successfully as `bde5be3322338006d33d66c8b25f96a5e2bbcdaf`.
- Verified the root `LICENSE` and README MIT reference on the default branch after merge.
- License/ownership acceptance criterion is complete.
- Remaining audit gate: independently verify whether GitHub private vulnerability reporting is available/enabled. The connected GitHub integration cannot read that setting.
- Netvis3d issue [#2](https://github.com/Rayenbouzaien/Netvis3d/issues/2) updated; it remains open for the private vulnerability reporting setting only.


## Phase 3 dependency-maintenance review — 2026-12-20

A fresh live GitHub review supersedes the earlier checkpoint that reported all five Dependabot PRs as non-mergeable.

| PR | Dependency update | Current mergeability | CI | Security |
|---|---|---|---|---|
| #3 | `pydantic-settings` `>=2.7.0` → `>=2.16.4` | Mergeable | Passed | Passed |
| #4 | `httpx` `>=0.27.2` → `>=0.29.0` | Mergeable | Passed | Passed |
| #5 | `rich` `>=13.7.1` → `>=15.0.0` | Mergeable | Passed | Passed |
| #6 | `pytest` `>=8.2.0` → `>=9.2.0` | Mergeable | Passed | Passed |
| #7 | `pytest-asyncio` `>=0.23.6` → `>=1.5.0` | Mergeable | Passed | Passed |

Each PR remains open and unmerged. The current PR head SHAs were fetched, GitHub reported `mergeable: true` for all five, and the associated pull-request CI and Security workflow runs both completed successfully for every head. This is current workflow evidence, not a substitute for owner approval or a claim that the updates have been merged into `main`.

**Disposition:** review checkpoint complete; all five updates are technically eligible for owner decision based on current mergeability and green CI/Security runs. No PR was merged. Await explicit user authorization before merging any of them.

**Supersession:** this 2026-12-20 checkpoint replaces the earlier statement in the current-status summary that all five PRs were `mergeable: false`; that was accurate at the earlier observation time but is no longer current.