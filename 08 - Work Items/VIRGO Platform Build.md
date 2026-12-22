# VIRGO V1 — Product Requirements and Architecture

**Status:** IN PROGRESS — product requirements, architecture baseline, and repository-governance workflow are being defined. Application implementation is not authorized until architecture decisions are approved.

## Objective

Build VIRGO V1 as a local-first, Windows-based, single-operator GitHub repository auditor. It inspects explicitly selected repositories through read-only GitHub APIs, evaluates deterministic checks, preserves evidence and uncertainty, and produces local Markdown/JSON reports. It is not a general engineering-operations or CI/CD platform in V1.

The authoritative product mission and safety invariants are in `Rayenbouzaien/virgo/README.md`.

## Required V1 capabilities

1. Validate explicitly selected GitHub repository identifiers.
2. Collect approved repository metadata and selected configuration through read-only APIs.
3. Evaluate a versioned deterministic rule catalogue.
4. Preserve Present, Missing, Unknown, and NotApplicable result semantics.
5. Isolate per-repository failures and preserve valid partial results.
6. Generate equivalent Markdown and JSON reports with provenance, timestamps, versions, and limitations.
7. Retain minimal local reports/evidence metadata under the ratified retention policy.

Project profiles, code analysis, CI/CD orchestration, dependency maintenance, remediation, merge, deployment, AI, and multi-user/hosted operation are future candidates only.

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

## First bounded product-definition deliverable

Produce a V1 PRD and architecture decision set covering the single local operator, GitHub-only read-only capability, minimal Core boundaries, six candidate domain objects, GitHub adapter contract, Windows/credential threat model, evidence/report lifecycle, API failure and partial-result semantics, and Stage 1 acceptance gates. Do not design future CI/CD, remediation, deployment, or checker-generation systems into V1.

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

The issue forms are owner-confirmed working. Keep the security disclosure limitation documented: GitHub private vulnerability reporting is unavailable for this private repository; vulnerability details must be shared through a trusted private channel. Continue the PR #9 shift-left reconciliation against the Auditor V1 product boundary and PR #6 capability requirements. Verify all changed documents and traceability before Stage 1 review. Do not merge PR #6 or PR #9 without explicit approval, and do not begin application implementation before separate Stage 1 approval.
