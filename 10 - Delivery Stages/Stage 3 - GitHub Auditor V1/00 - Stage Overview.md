# Stage 3 — GitHub Auditor V1

**Status:** Planned; requires Stage 2 Minimal Core exit approval.  
**Objective:** Implement the first operational capability on the tested Core.

## Work sequence

1. Finalize the owner-approved default and opt-in rule catalogue.
2. Implement GitHub App authentication and constrained token scoping.
3. Implement the bundled read-only GitHub adapter.
4. Add repository validation and selected-repository scope enforcement.
5. Implement rule collection, pagination, rate-limit handling and bounded concurrency.
6. Implement deterministic findings and evidence provenance.
7. Implement partial-safe AuditResult aggregation.
8. Generate Markdown and JSON reports.
9. Enforce local retention, deletion, access-control and export behavior.
10. Run public/private repository integration tests and security tests.

## Exit criteria

- No target write endpoints or workflow dispatch.
- Insufficient access/incomplete collection never becomes false Missing.
- Partial results preserve successful observations.
- Reports preserve provenance, limitations, versions and uncertainty.
- 30-day log and 90-day report/evidence metadata policies pass executable tests.
- Credential leakage, safe rendering, pagination, rate-limit and cancellation tests pass.
- Release candidate passes Windows CI and acceptance review.

Tracking: https://github.com/Rayenbouzaien/virgo/issues/19
