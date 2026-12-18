# Repository Audit — Netvis3d

**Status:** Paused — user selected PRO-PFE-YOPY as the current audit target.  
**Audit date:** 2026-12-18  
**Repository:** [Rayenbouzaien/Netvis3d](https://github.com/Rayenbouzaien/Netvis3d)  
**Visibility:** Public  
**Default branch:** `main`  
**Primary language (GitHub metadata):** Python  
**Latest repository update (metadata):** 2026-05-26

> This is a first-pass audit based on repository metadata and tracked files. The test suite has not been executed in this audit. The user switched the active audit to PRO-PFE-YOPY; preserve these findings and resume this audit later. Findings marked pending require local/runtime or GitHub settings verification.

## 1. Identity and purpose

- [x] Name: `Netvis3d`; descriptive enough to identify the project, though README consistently brands it as **NetVis3D**.
- [ ] Repository description exists but is vague: “a network capturing website”. Improve it to describe packet capture, protocol analysis, and 3D visualization accurately.
- [x] Public visibility is current state. No visibility change proposed.
- [ ] No repository topics are configured.
- [x] Default branch is `main`.
- [ ] No `.github/` directory or Actions workflow was found in the recursive tree.
- [ ] No release listing was inspected yet.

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
