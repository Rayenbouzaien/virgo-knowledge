# Stage 2 — Minimal Core

**Status:** Planned; entry blocked until Stage 1 approval  
**Purpose:** Build the smallest runnable local foundation, not the full Auditor.

## Objective

Create a local Windows CLI application with the approved six-object domain model, operation lifecycle, execution-policy boundary, and testable adapter contract. No live GitHub collection is required in the first Core slice.

## Entry conditions

- Stage 1 explicitly approved.
- ADR-006 accepted or owner authorizes a bounded stack feasibility spike.
- Target Windows environment and supported runtime documented.
- Core/domain contracts frozen for the first implementation slice.

## Scope

1. Console CLI entry point and strict repository-identifier parsing.
2. Six domain objects: Operation, Capability, Evidence, Finding, AuditResult, Report.
3. Operation lifecycle: Requested, Validating, Blocked, Running, Succeeded, PartiallyCompleted, Failed, Cancelled, TimedOut.
4. Finding states: Present, Missing, Unknown, NotApplicable.
5. Evidence completeness/provenance and report lifecycle contracts.
6. Operation Manager and Execution Policy.
7. Capability contract and static first-party capability registration.
8. GitHub adapter interface with a deterministic fake implementation.
9. Local structured logging and retention metadata contract.
10. Unit tests, contract tests, static checks, build, and CI.

## Explicit exclusions

- No full GitHub REST client or live GitHub App integration.
- No dynamic plugins, database, event bus, queue, scheduler, service host, or microservices.
- No target repository clone, source-code analysis, build, test, or execution.
- No target writes, pull requests, workflow dispatch, remediation, or deployment.
- No AI, telemetry, GUI, or multi-user support.

## Work slices

### Slice 2.1 — Repository skeleton and CI
- [ ] Solution/project layout and build conventions.
- [ ] Formatting, static analysis, dependency policy.
- [ ] CI workflow for restore/build/test.
- [ ] Reproducible local setup instructions.

### Slice 2.2 — Domain primitives
- [ ] Strongly typed IDs/value objects.
- [ ] Six domain objects and validation invariants.
- [ ] Explicit state transition rules.
- [ ] Serialization round-trip tests.

### Slice 2.3 — Core operation pipeline
- [ ] CLI parses request.
- [ ] Operation Manager creates and validates operation.
- [ ] Execution Policy checks capability/scope/side-effect declaration.
- [ ] Fake adapter is invoked through the capability contract.
- [ ] Evidence and AuditResult are assembled.
- [ ] Report Manager produces a deterministic local artifact.

### Slice 2.4 — Failure and safety behavior
- [ ] Unknown/Missing separation.
- [ ] Per-repository/per-check partial completion.
- [ ] Bounded cancellation/deadline behavior.
- [ ] Report failure cannot erase AuditResult.
- [ ] No GitHub mutation path exists in the fake-adapter baseline.

### Slice 2.5 — Adversarial and regression review
- [ ] CLI input fuzz/edge cases.
- [ ] Dependency direction tests.
- [ ] Contract violation tests.
- [ ] Secret-redaction tests.
- [ ] CI green on the exact PR head.

## Exit criteria

- The CLI runs locally on supported Windows.
- All six domain contracts are covered by tests.
- The fake adapter can be substituted without changing Core.
- The CLI cannot call GitHub directly.
- The capability cannot bypass execution policy.
- The report renderer cannot change audit results.
- Build, tests, static checks, and CI pass.
- A full adversarial diff review is completed.

Stage 2 exit does not imply the GitHub Auditor is complete. Stage 3 begins only after this Core baseline is stable.
