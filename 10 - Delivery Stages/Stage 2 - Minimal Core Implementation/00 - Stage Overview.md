# Stage 2 — Minimal Core Implementation

**Status:** Planned; Go selected; full Minimal Core implementation awaits separate explicit owner authorization.
**Objective:** Build a small, tested, runnable Go local CLI/Core foundation before implementing the full GitHub Auditor.

## Entry state

- Stage 1 requirements and logical architecture are CLOSED and owner-approved.
- Go was selected by the owner on 2026-12-23; see product ADR-006 v0.4.0.
- The supplied Go/Rust benchmark is Linux x86-64/local-mock evidence only. It does not validate Windows runtime, DPAPI, or live GitHub behavior.
- Bounded Go-specific feasibility and Windows acceptance work is tracked in [product issue #18](https://github.com/Rayenbouzaien/virgo/issues/18).
- Full Minimal Core implementation remains blocked until separate explicit owner authorization.

## Current bounded feasibility work

1. Build and run a Go CLI prototype on Windows 11 x64 as a standard user.
2. Verify DPAPI CurrentUser behind a platform credential-protection interface.
3. Validate the six domain objects, lifecycle transitions, report schema, and Markdown/JSON parity using shared fixtures.
4. Verify strict required-field/schema validation; Go's permissive JSON decoding must not silently accept invalid domain input.
5. Test pagination, large response handling, bounded memory/concurrency, cancellation, retries, rate-limit backoff, and partial-result preservation.
6. Use disposable GitHub credentials/test installation only if authentication behavior must be exercised.
7. Run Windows unit/contract/integration tests, static analysis, dependency review, and CI.
8. Record packaging, signing, update, recovery, and filesystem/ACL implications.

## Implementation sequence (after authorization)

1. Go repository skeleton, build tooling, formatting, static analysis, and CI.
2. Six domain-object implementations and serialization fixtures.
3. Operation lifecycle and request validation.
4. Capability contract and execution-policy boundary.
5. Evidence normalization/provenance contract.
6. AuditResult finalization and Markdown/JSON report contracts.
7. Unit/contract tests, CI gates, and Windows packaging proof.

## Delivery loop

Specify → Implement → Test → CI → Review → Document → Next slice.

## Exit criteria

- Minimal Go CLI runs on Windows as a standard user.
- Domain and lifecycle tests pass.
- Core boundaries are enforced by tests.
- Report schema and serialization fixtures are stable.
- CI validates build, tests, lint/static analysis, and dependency checks.
- No GitHub Auditor collection is claimed complete until Stage 3.
- Linux/macOS support is not claimed until platform-specific build/test evidence exists.
