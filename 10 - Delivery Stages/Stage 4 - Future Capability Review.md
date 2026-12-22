# Stage 4 — Future Capability Review

**Status:** Not committed; no V1 implementation scope  
**Purpose:** Prevent speculative capabilities from leaking into the Minimal Core or Auditor.

## Candidate areas

- Additional source-control providers.
- Project profiles and local workspace scanning.
- CI/build/test observation or orchestration.
- Dependency intelligence and update proposals.
- Source-code analysis and static analysis.
- Remediation branches or pull requests.
- Merge/deployment governance and post-deployment monitoring.
- AI-assisted explanation or planning.
- Hosted or multi-user operation.
- Recurring schedules, external queues, or worker execution.
- Generated checker proposals or execution.

## Admission gate for every candidate

A candidate must provide:
1. A concrete user problem and measurable outcome.
2. Evidence that the existing V1 system cannot meet the requirement without it.
3. A bounded product scope and non-goals.
4. New domain concepts only when existing six objects cannot model the requirement cleanly.
5. A capability contract with inputs, outputs, permissions, side effects, data classes, limits, and failure states.
6. A separate threat model and privacy assessment.
7. An architecture decision record with alternatives and consequences.
8. A migration/compatibility plan for existing reports and contracts.
9. Testable acceptance criteria and rollback/disable behavior.
10. Explicit owner approval before implementation.

## Prohibited shortcuts

- Do not turn VIRGO Core into a universal orchestration framework.
- Do not add project profile, workflow, approval, event, or policy-engine abstractions pre-emptively.
- Do not add a database, message broker, service bus, microservices, or dynamic plugin loader without a measured requirement.
- Do not grant write permissions because a future feature might need them.
- Do not let AI authorize or directly execute privileged actions.
- Do not treat an audit finding as authorization to modify a target repository.

A future capability is a new decision, not an automatic continuation of Stage 3.
