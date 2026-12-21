# VIRGO — Dashboard

> Single operational dashboard for designing, building, verifying, and maintaining the VIRGO engineering operations platform.

## Product mission

VIRGO is the engineering operations, repository governance, and CI/CD platform for the 13-project collection. It is the first project in the collection and its engineering foundation.

VIRGO protects the health and evolution of the other projects. It does not define their product goals, merge their roadmaps, or force them into a common technology stack. Each remains an independent system.

The full authoritative product description and safety invariants live in [`Rayenbouzaien/virgo/README.md`](https://github.com/Rayenbouzaien/virgo/blob/main/README.md).

## What VIRGO owns

- Repository discovery and project-specific technical profiles.
- Evidence-based repository, code, dependency, configuration, and security audits.
- Per-project CI/CD design, implementation, maintenance, and workflow health.
- Safe dependency, runtime, action, and tooling updates.
- Risk-classified remediation and controlled fixes.
- Regression, compatibility, build, security, and deployment-readiness verification.
- Operational reporting, failure detection, and recovery support.
- Cross-project blast-radius assessment for shared components and infrastructure.

## What VIRGO does not own

- The product purpose, feature roadmap, or business logic of any target project.
- A universal stack, universal test command, or identical workflow imposed on all repositories.
- Unreviewed production changes or silent quality-gate bypasses.
- A guarantee that failures can never happen. It reduces risk, detects failures, limits blast radius, and supports recovery.

## Current product state — 2026-12-21

**Stage 1 — Product requirements and architecture is in progress.** Implementation is not authorized until architecture decisions are reviewed and approved.

Verified live baseline:
- `Rayenbouzaien/virgo` is private; default branch is `main`.
- Its current `main` baseline remains documentation-only; no application source, automated test suite, or CI workflow has been established.
- No implementation stack or runtime has been approved.
- The private knowledge vault is dedicated to VIRGO operational development knowledge.
- PR #6 (legacy read-only auditor requirements) remains open and unmerged.
- PR #9 (Stage 1 platform PRD and architecture) is open, draft, and unmerged; it contains the PRD v0.3.0, System Context and Logical Architecture, Domain Model and Lifecycle Architecture, and Security Architecture and Threat Model proposals. The branch is thirteen commits ahead of `main`, zero behind, and currently mergeable. No implementation is authorized.
- PR #8 (GitHub issue forms and triage guidance) was merged to `main` on 2026-12-20 (merge commit `53d012047246bd45cb534103bec3627b24fd1fd763f8423dfa9d9c0ec545b3cd`). All six files were fetched back from `main`. Because VIRGO is private, GitHub's documented required-field enforcement is unavailable; the forms provide prompts and triage must enforce completeness. The owner confirmed that the issue forms render and work. GitHub's current documentation limits repository-level private vulnerability reporting to public repositories, so VIRGO cannot enable that feature while private.

## Product development stages

1. **Product requirements and architecture:** define system boundaries, threat model, GitHub integration, target-project profiles, execution model, policy model, and data model.
2. **Read-only discovery and audit foundation:** discover repositories and produce evidence-backed assessments without modifying target projects.
3. **CI and quality orchestration:** run project-specific checks and normalize results without erasing project-specific semantics.
4. **Safe maintenance and remediation:** propose, isolate, test, and review updates and fixes with explicit risk controls.
5. **Controlled delivery and recovery:** gated promotion, deployment verification, rollback/recovery procedures, and operational reporting.
6. **Continuous operations:** scheduled audits, drift detection, dependency maintenance, alerting, and policy refinement.

These are product stages, not an authorization to skip architecture decisions or start implementation prematurely.

## Stage 1 work in progress

- Product requirements and architecture baseline.
- Reconciliation of the legacy auditor proposal in PR #6 with the broader platform mission.
- GitHub issue workflow for the VIRGO product repository: PR #8 merged the bug, feature, architecture/design, and engineering-task forms plus triage/security guidance into `main`. The six files are present on the default branch. Static schema review is complete, and the owner confirmed that all issue forms render and work. GitHub's current documentation limits repository-level private vulnerability reporting to public repositories; the unusable contact link was removed and security reports must use a trusted private channel.
- Issue-form rendering and operation are owner-confirmed. Keep vulnerability disclosures out of GitHub issues; use a trusted private channel because GitHub's repository-level private reporting is not available for this private repository.

The issue templates are repository-governance tooling for `Rayenbouzaien/virgo`, not a runtime capability and not a requirement to impose templates on all target repositories.

## VIRGO repository change history

The proposed [[../09 - Logs/Index|change-log index]] in [knowledge PR #6](https://github.com/Rayenbouzaien/virgo-knowledge/pull/6) currently contains 62 indexed VIRGO commit records. The initial history reconstruction documented 48 records; additional commits discovered during subsequent Stage 1 work have been appended with their full hashes, original dates, change types, summaries, changed paths, and PR/merge states. The baseline includes historical commits later removed or superseded and clearly labels the open, unmerged VIRGO PR #6 proposal. The knowledge-vault PR remains open pending owner review; the proposed folder is not yet on `main`. Additional commits must be appended as they occur; the index documents the initial discovery coverage and its limitations.

## Operating rules

1. Follow root `AGENTS.md`, this Dashboard, the Agent Operating Contract, and PStack before acting.
2. Inspect live source, repository, issue, PR, workflow, and permission state before consequential actions.
3. Maintain one canonical task state and avoid repeating completed work.
4. Distinguish verified, owner-confirmed, inferred, unknown, blocked, deferred, and decision-required facts.
5. Treat each target project independently; discover its real stack, commands, deployment, dependencies, and constraints.
6. Require an explicit project profile and risk policy before VIRGO can automate changes against that target.
7. Use isolated workspaces/branches, least privilege, project-specific gates, reviewable diffs, and recovery paths.
8. Never promote an unverified change or silently bypass a failing required check.
9. Never merge, deploy, delete, or alter consequential settings without the required authorization.
10. Fetch every changed GitHub resource again and record evidence.
11. Keep this vault exclusively about VIRGO. Other projects appear only as target systems where integration evidence is necessary.
12. For every commit that changes `Rayenbouzaien/virgo`, create a dedicated record in `09 - Logs/` and update its index. Include PR-branch commits, merge commits, and post-merge corrections; never present an unmerged commit as a main-branch change.

## Stage 1 architecture arena verdict — 2026-12-20

A structured, role-separated adversarial review produced a recommended architecture baseline. The full record is [[../07 - Architecture/Stage 1 Architecture Arena Decision Baseline|Stage 1 Architecture Arena Decision Baseline]]. It recommends VIRGO as a modular, policy-driven, evidence-first Multi-Repository Engineering Operations and Governance Platform with a logical control-plane/execution-plane separation, project-specific adapters, versioned deterministic policies, least-privilege integrations, isolated execution, and human-governed automation. The first operational capability is a deterministic read-only GitHub repository-state auditor. Source-code execution/analysis is excluded from auditor V1 but may be proposed later under a separate threat model. This baseline is a recommendation awaiting owner review; it does not authorize implementation or merge.

## Current next action

The platform PRD v0.3.0, System Context and Logical Architecture, and Domain Model and Lifecycle Architecture are drafted in [VIRGO PR #9](https://github.com/Rayenbouzaien/virgo/pull/9) (draft, open, unmerged) on branch `docs/stage-1-product-requirements`. The domain model defines project/repository identity, profile facts, integrations, capabilities, policies/rules, operations/attempts, audit runs, findings/evidence, approvals, workflows, events, reports, and checker proposals; it also defines lifecycle state machines, cross-project isolation invariants, 21 domain acceptance criteria, and 12 open domain decisions. The PRD includes the owner-confirmed Failure-to-Check Automation capability with approval-gated activation. The PRD, architecture, security, and README commits are recorded in `09 - Logs/Index.md`. The Security Architecture and Threat Model is now drafted in PR #9: 28 STRIDE-oriented threats, 9 trust boundaries, security controls, 22 security requirements, 14 security acceptance criteria, and 15 open security ADRs. The Integration and Adapter Contracts proposal is now drafted in PR #9, defining integration/adapter/capability boundaries, permission declarations, request/result envelopes, evidence and error semantics, pagination/rate-limit/retry/idempotency rules, security/isolation controls, the initial read-only GitHub adapter, 22 acceptance criteria, and 16 open decisions. Next: conduct comparative research and prepare ADRs for GitHub authentication, adapter isolation/packaging, contract/versioning, and evidence/credential lifecycle; reconcile Auditor PR #6 with the platform PRD and architecture; then perform Stage 1 consistency review and request owner approval. Do not merge PR #6, PR #9, or knowledge PR #6 without explicit approval, and do not begin application implementation before Stage 1 approval.

## Knowledge navigation

- [[Agent Operating Contract]]
- [[Execution Strategy and Operating Rules]]
- [[PStack Engineering Protocol]]
- [[Virgo Project Map]]
- [[../01 - Roadmap/12-Week Roadmap|Product development roadmap]]
- [[../02 - GitHub Domains/Domain Map|Capability domain map]]
- [[../03 - Repository Operations/Repository Audit|Target-project onboarding checklist]]
- [[../04 - Automation and CI-CD/Workflow Catalogue|CI/CD workflow catalogue]]
- [[../05 - Security/Security Baseline|Security baseline]]
- [[../06 - Learning/Official Resources|Official resources]]
- [[../09 - Logs/Index|VIRGO repository change-log index]]
