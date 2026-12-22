# Stage 2 — Minimal Core Implementation

**Status:** Planned; blocked until explicit Stage 1 approval.  
**Objective:** Build a small, tested, runnable local CLI/Core foundation before implementing the full GitHub Auditor.

## Entry gates

- Stage 1 approved by owner.
- Language selected through ADR-006 comparative feasibility spike (Go/Rust/C++/C#/.NET/Python or justified alternative).
- Windows credential-protection boundary and portability plan accepted.
- Minimal Core contracts and acceptance tests baselined.

## Work sequence

1. Comparative language/runtime feasibility spike (Issue #18).
2. Repository skeleton, build tooling, formatting, static analysis and CI.
3. Six domain-object implementations and serialization fixtures.
4. Operation lifecycle and request validation.
5. Capability contract and execution-policy boundary.
6. Evidence normalization/provenance contract.
7. AuditResult finalization and Markdown/JSON report contracts.
8. Unit/contract tests, CI gates, packaging proof.

## Delivery loop

Specify → Implement → Test → CI → Review → Document → Next slice.

## Exit criteria

- Minimal CLI runs on Windows as a standard user.
- Domain and lifecycle tests pass.
- Core boundaries are enforced by tests.
- Report schema and serialization fixtures are stable.
- CI validates build, tests, lint/static analysis and dependency checks.
- No GitHub Auditor collection is claimed complete until Stage 3.
