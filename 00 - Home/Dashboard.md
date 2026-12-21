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
- PR #9 (Stage 1 platform PRD and architecture) is open, draft, and unmerged; it contains the PRD v0.3.0, System Context and Logical Architecture, Domain Model and Lifecycle Architecture, and Security Architecture and Threat Model proposals. The branch is twenty-three commits ahead of `main`, zero behind; GitHub currently reports mergeable=true; the PR remains draft and requires owner review and explicit merge approval. No implementation is authorized.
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

Five comparative Stage 1 ADRs and an index have now been drafted in [VIRGO PR #9](https://github.com/Rayenbouzaien/virgo/pull/9): GitHub authentication/permissions; adapter packaging/isolation/execution; adapter contract/versioning; credential management/evidence storage; and scheduling/orchestration/rate limits. The ADRs compare alternatives, record primary documentation, Reddit and Medium implementation discussions, a software architecture book, and a WebAssembly sandboxing research paper; they define proposed directions and acceptance tests while preserving unresolved operating constraints. All remain proposals requiring owner review. No implementation language, framework, database, queue, secret manager, container runtime, schema/transport, hosting model, or deployment topology has been selected.

The current proposed directions are: GitHub App installation identity for managed unattended access with read-only scoped Auditor V1 permissions; trust-tiered adapter isolation with no general plugin marketplace in the initial foundation; a transport-neutral semantic contract with separate version axes and schema plus behavioral conformance; a credential-broker abstraction separated from minimal evidence metadata and optional approved payload storage; and bounded on-demand audits first, with separate provider rate budgets and project fairness. These are architectural recommendations, not implementation authorization.

PR #9 is open, draft, and unmerged; the branch is 20 commits ahead of `main`, zero behind. The five ADRs, index, README navigation, and all earlier Stage 1 documents were fetched back from the feature branch. The ten new VIRGO commits (seven ADR/index/navigation commits and three research-provenance refinements) are recorded in `09 - Logs/Index.md`. Next: reconcile the legacy Auditor PR #6 with the platform PRD and architecture, complete Stage 1 cross-document consistency and acceptance review, then request owner approval. Do not merge PR #6, PR #9, or knowledge PR #6 without explicit approval; do not begin application implementation before Stage 1 approval.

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
