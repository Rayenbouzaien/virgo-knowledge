# Stage 3 — GitHub Auditor V1

**Status:** Planned; entry blocked until Stage 2 exit  
**Purpose:** Implement the first real capability on top of the tested Minimal Core.

## Objective

Collect selected GitHub repository state using read-only API requests, evaluate the approved rule catalogue deterministically, and generate evidence-backed local Markdown/JSON reports.

## Entry conditions

- Stage 2 Minimal Core exit criteria pass.
- GitHub App is installed only on explicitly selected repositories.
- App permissions match enabled rules; fine-grained PAT fallback is constrained.
- The owner has accepted the default rule catalogue and any opt-in rules.
- Windows credential protection and private-key custody pass Stage 2 checks.

## Scope

1. Validate selected repositories and normalize canonical repository IDs.
2. Obtain GitHub App installation tokens restricted to selected repository IDs and minimum read permissions.
3. Use constrained fine-grained PAT only when explicitly configured.
4. Implement the bundled GitHub REST adapter with a pinned API version.
5. Collect only fields required by enabled rules.
6. Implement pagination, request/page/deadline budgets, bounded retry, rate-limit handling, cancellation, and partial outcomes.
7. Evaluate REPO-001..REPO-006, DOC-001, LIC-001 and explicitly enabled optional rules.
8. Preserve Unknown for inaccessible, hidden, unsupported, or incomplete data.
9. Generate Markdown and JSON with equivalent substantive results and version metadata.
10. Enforce local report/evidence retention and log retention.
11. Verify no raw payloads or credentials are persisted by default.

## Work slices

### Slice 3.1 — Authentication and repository scope
- [ ] App JWT signing and installation-token minting.
- [ ] Token narrowed to selected repository IDs and read permissions.
- [ ] One-hour token lifecycle handled safely.
- [ ] Explicit no-fallback behavior.
- [ ] Public unauthenticated mode and private selected-repository mode.

### Slice 3.2 — API collection
- [ ] Repository metadata and topics.
- [ ] README descriptor.
- [ ] GitHub license metadata.
- [ ] Optional branch, Actions, branch-protection, and security-configuration endpoints.
- [ ] Pagination and rate-limit fixtures.

### Slice 3.3 — Deterministic rule evaluation
- [ ] Versioned rule definitions and config validation.
- [ ] Present/Missing/Unknown/NotApplicable states.
- [ ] Threshold-based maintenance rule remains disabled until configured.
- [ ] Severity/confidence kept separate from state.
- [ ] No aggregate score unless separately approved.

### Slice 3.4 — Reports and retention
- [ ] Markdown report.
- [ ] JSON Schema validation and schema version.
- [ ] Report parity tests.
- [ ] 30-day operational logs.
- [ ] 90-day reports and evidence metadata.
- [ ] No raw GitHub payload retention by default.
- [ ] Explicit operator export and external-copy boundary disclosure.

### Slice 3.5 — Security and release verification
- [ ] Zero write endpoint and workflow-dispatch calls.
- [ ] Credential leakage tests.
- [ ] Safe Markdown/terminal escaping.
- [ ] Private repository access/permission matrix.
- [ ] 403/404 ambiguity and Unknown semantics.
- [ ] Pagination, rate limits, timeout, cancellation, partial results.
- [ ] Windows ACL/DPAPI and deletion tests.
- [ ] Full CI and adversarial review.

## Exit criteria

- All enabled rules have stable IDs, versions, evidence, and tests.
- Public and explicitly selected private repository scenarios pass.
- Permission failures never become false Missing findings.
- Markdown/JSON report parity passes.
- Retention, deletion, export, and local access controls pass.
- No target mutation, workflow dispatch, clone, or target-code execution path exists.
- Full regression, security, and Windows runtime verification pass.

## Release boundary

This completes Auditor V1 only. It does not authorize CI/CD orchestration, dependency maintenance, source-code scanning, remediation, merge, deployment, AI, multi-user operation, or a second provider.
