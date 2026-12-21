# VIRGO Platform — Product Requirements and Architecture

**Status:** IN PROGRESS — product requirements, architecture baseline, and repository-governance workflow are being defined. Application implementation is not authorized until architecture decisions are approved.

## Objective

Build VIRGO as the engineering operations, repository governance, and CI/CD platform for the 13-project collection. It must audit, verify, maintain, update, and safely remediate target projects while preserving their independence and preventing unverified changes from breaking existing functionality.

The authoritative product mission and safety invariants are in `Rayenbouzaien/virgo/README.md`.

## Required product capabilities

1. Repository discovery and project-specific technical profiles.
2. Evidence-backed code, architecture, dependency, configuration, and security audits.
3. Per-project CI/CD orchestration using verified commands and project-specific policies.
4. Dependency/runtime/action/tool update intelligence and compatibility assessment.
5. Defect detection, risk classification, and remediation planning.
6. Isolated, reviewable fixes with regression and compatibility verification.
7. Controlled merge/deployment gates and explicit approval boundaries.
8. Post-change health verification, monitoring, and recovery support.
9. Consolidated reporting with traceable evidence and honest unknown states.
10. Failure-to-Check Automation: assess whether detected failures are deterministically checkable, propose and validate reusable linters/validators/tests/CI checks, and require owner approval before activation.

## Architecture questions to resolve

- GitHub App, OAuth, fine-grained PAT, or another integration model; permissions and installation boundaries.
- Control-plane architecture and target-project execution isolation.
- Project profile schema and evidence/finding data model.
- Plugin/adapter interface for heterogeneous languages and build systems.
- Policy engine, risk tiers, approval model, and audit trail.
- Workflow triggering/observation and runner strategy.
- Secret storage, credential rotation, and least privilege.
- Scheduling, event processing, retries, idempotency, and rate-limit handling.
- Reporting, notifications, and operational observability.
- Recovery model, retention, and data deletion.
- Implementation language, framework, database, hosting, and cost constraints.

Do not choose technologies before comparing them against requirements and operating constraints.

## Stage 1 repository-governance deliverable: GitHub issue workflow

This is a development-governance requirement for the **VIRGO product repository**. It is not a VIRGO runtime capability and does not imply that VIRGO will install templates into target repositories.

Pull request: https://github.com/Rayenbouzaien/virgo/pull/8  
Branch: `docs/github-issue-templates`  
State: **MERGED to `main` on 2026-12-20** (merge commit `53d012047246bd45cb534103bec3627b24fd1fd763f8423dfa9d9c0ec545b3cd`).

Now present on the default branch (`main`):
- Bug report issue form.
- Feature request issue form.
- Architecture/design proposal issue form.
- Bounded engineering task issue form.
- Issue-form configuration disabling blank issues. The initially configured private-vulnerability-reporting contact link was removed after confirming that GitHub limits this feature to public repositories.
- Contributor-facing issue triage and security disclosure guidance.

Security handling deliberately does not provide a public vulnerability form. GitHub's current documentation states that repository-level private vulnerability reporting is available to public repositories; it is not available for this private VIRGO repository. The misleading contact link was removed. Vulnerability reports must be sent through a trusted private channel, never through public issues. All six files were fetched back from `main` after merge. Static review against GitHub's published issue-form schema found an important repository constraint: required-field enforcement is documented as available only for public repositories. Because VIRGO is private, the forms provide structured prompts but cannot enforce mandatory responses; triage must check completeness manually. GitHub stores active issue templates on the default branch; the owner has since confirmed that the merged forms render and work.

Acceptance criteria:
- [x] Four structured issue forms committed to the review branch.
- [x] Blank issue creation disabled in the form configuration.
- [x] Public issue guidance warns against disclosing secrets or sensitive vulnerability details.
- [x] Contributor-facing triage guidance added.
- [x] All six files fetched back successfully from the PR branch after revisions.
- [x] Static review against GitHub's published schema completed; private-repository required-field limitation documented.
- [x] PR #8 merged to `main`; all six files fetched back from the default branch.
- [x] Owner confirmed that all four issue forms render and work in GitHub's New Issue UI.
- [x] Removed the unavailable private-vulnerability-reporting contact link and documented trusted-private-channel disclosure handling for this private repository.

## Stage 1 architecture arena outcome — 2026-12-20

Recorded in [[../07 - Architecture/Stage 1 Architecture Arena Decision Baseline|Stage 1 Architecture Arena Decision Baseline]]. Recommended product category: modular, policy-driven, evidence-first Multi-Repository Engineering Operations and Governance Platform. Recommended logical architecture: central control plane, isolated execution capabilities, project-specific adapters, explicit authorization, and evidence pipeline. Auditor V1 is read-only GitHub repository-state inspection; source-code execution/analysis is deferred to a separately threat-modeled capability. Deterministic policy and automation form the correctness foundation; AI remains optional and constrained. No implementation language, framework, database, queue, hosting, runner model, or policy-engine implementation has been selected. The baseline is a recommendation awaiting owner review.

## First bounded product-definition deliverable

Produce and reconcile the product-facing PRD and logical architecture in `Rayenbouzaien/virgo`, covering actors/use cases, functional and non-functional requirements, system context, trust boundaries and threat model, project/repository domain model, audit/evidence lifecycle, CI/CD and remediation lifecycle, risk tiers and approvals, failure isolation/recovery, integration contracts, unresolved architecture decisions, and stage acceptance gates. Reconcile the existing auditor requirements PR #6 against the arena baseline. The PRD v0.3.0 and System Context and Logical Architecture v0.1.0 are now drafted on PR #9; remaining architecture work includes the detailed domain/lifecycle model, threat model, integration contracts, ADRs, and final consistency review.

## Acceptance criteria

- Every requirement is testable or explicitly marked as a decision.
- Every capability has a clear boundary and evidence model.
- Target projects remain independent and are never assigned an assumed stack.
- Default integration behavior is read-only.
- Write automation is opt-in, risk-tiered, isolated, and reviewable.
- High-impact actions require explicit human authorization.
- No technology stack or implementation architecture is silently invented.
- Architecture decisions identify trade-offs, failure modes, and recovery behavior.
- Repository-governance deliverables for the VIRGO product repository are tracked separately from runtime product capabilities.

## PStack controls

Use PStack requirements/interrogation and architecture playbooks, followed by blast-radius and verification reviews. Inspect the current VIRGO repository, open PRs/issues, and relevant decisions before drafting. Do not duplicate or silently supersede an existing proposal; reconcile it with the new product mission and record the disposition.

The PStack protocol is available, but the actual PStack playbook skill files were not available in this runtime. Do not claim those playbooks were executed.

## Next action

The issue forms are owner-confirmed working. Keep the security disclosure limitation documented: GitHub private vulnerability reporting is unavailable for this private repository; vulnerability details must be shared through a trusted private channel. The platform PRD v0.3.0 is drafted in VIRGO PR #9 (draft, open, unmerged). It now specifies Failure-to-Check Automation: propose and validate deterministic reusable checks from suitable failures; activation or enforcement requires explicit owner/maintainer approval. The Integration and Adapter Contracts proposal is now drafted in VIRGO PR #9. It defines Integration/Adapter/Capability/Operation boundaries; integration lifecycle; capability permission, data, side-effect and limit declarations; request/result envelopes; normalized outcome and evidence semantics; error mapping; pagination, rate limits, retries, idempotency; authentication and authorization boundaries; isolation; and the initial read-only GitHub adapter. It contains 22 acceptance criteria and 16 open integration decisions. Next: perform comparative research and prepare ADRs for GitHub authentication, adapter isolation/packaging, contract/versioning, and evidence/credential lifecycle; reconcile Auditor PR #6 with the platform PRD and architecture; then complete Stage 1 consistency/acceptance review and request owner approval. The Security Architecture and Threat Model is now drafted in PR #9, including 9 trust boundaries, 28 STRIDE-oriented threats, asset classification, identity/authorization/credential controls, project and execution isolation, supply-chain and optional AI boundaries, 22 security requirements, 14 security acceptance criteria, and 15 open security ADRs. The Domain Model and Lifecycle Architecture is now drafted in VIRGO PR #9, including entity relationships, aggregate boundaries, operation/approval/checker state machines, cross-project isolation invariants, 21 acceptance criteria, and 12 open domain decisions. Do not merge PR #6 or PR #9 without explicit approval, and do not begin application implementation before Stage 1 approval.
