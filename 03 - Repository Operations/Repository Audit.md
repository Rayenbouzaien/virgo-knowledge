# VIRGO — Target Repository Onboarding and Audit

Use this checklist when VIRGO is authorized to onboard a target repository. It is a VIRGO operating template, not an audit report for any particular project. Apply PStack and record evidence, source, commit/ref, timestamp, and access limitations.

## Identity and ownership
- [ ] Repository identity and owner verified.
- [ ] Purpose and project boundary confirmed by owner or authoritative project documentation.
- [ ] Visibility, default branch, and branch strategy recorded.
- [ ] Required permissions and integration scope approved.

## Technology profile
- [ ] Languages and frameworks detected and verified.
- [ ] Runtime and version constraints recorded.
- [ ] Package managers and dependency manifests identified.
- [ ] Build, test, lint, type-check, and packaging commands verified.
- [ ] Existing CI workflows and required checks inspected.
- [ ] Deployment target, environments, and release process recorded.
- [ ] External services, shared libraries, and integration boundaries identified.

## Quality and maintainability
- [ ] Project structure and critical execution paths mapped.
- [ ] Existing tests and coverage limitations assessed.
- [ ] Reproducible setup/build verified where safe.
- [ ] Dependency health and maintenance status assessed.
- [ ] Documentation and operational runbooks reviewed.
- [ ] Existing failures distinguished from new findings.

## Security and operations
- [ ] Secret exposure checked without collecting secret values.
- [ ] Workflow permissions and third-party actions reviewed.
- [ ] Dependency and code-scanning capabilities assessed.
- [ ] Data sensitivity and trust boundaries recorded.
- [ ] Failure modes, availability requirements, and recovery options recorded.
- [ ] Rollback feasibility and owner escalation path documented.

## Automation authorization
- [ ] Read-only discovery scope confirmed.
- [ ] Proposed write actions explicitly listed.
- [ ] Automation risk tier approved by owner.
- [ ] Required human approval points recorded.
- [ ] Branch/PR strategy and quality gates defined.
- [ ] No production or destructive action is enabled by implication.

## Evidence record
- Repository and default branch:
- Commit/ref inspected:
- Date/time and tool version:
- Owner/source of project purpose and constraints:
- Verified stack and commands:
- Existing CI/test baseline:
- Findings and evidence:
- Unknowns/permission limitations:
- Risk and blast-radius assessment:
- Approved automation tier:
- Follow-up task/PR:

## Connected notes
- [[../02 - GitHub Domains/Domain Map|Capability map]]
- [[../04 - Automation and CI-CD/Workflow Catalogue|Workflow catalogue]]
- [[../05 - Security/Security Baseline|Security baseline]]
- [[../00 - Home/PStack Engineering Protocol|PStack protocol]]
