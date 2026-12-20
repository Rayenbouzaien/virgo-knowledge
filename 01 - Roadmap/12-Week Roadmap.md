# VIRGO — Product Development Roadmap

> Outcome-based roadmap. The 12-week label is retained for vault compatibility only; no calendar commitment is implied. Do not begin a stage until its entry conditions and acceptance criteria are satisfied.

## Stage 1 — Product requirements and architecture

**Goal:** turn the VIRGO mission into an implementable, testable system design.

- [ ] Define actors, use cases, and trust boundaries.
- [ ] Define GitHub integration and permission model.
- [ ] Define repository/project profile schema.
- [ ] Define finding, evidence, severity, confidence, and status models.
- [ ] Define policy evaluation and automation risk tiers.
- [ ] Define execution isolation and runner model.
- [ ] Define audit, update, remediation, CI/CD, deployment, and recovery workflows.
- [ ] Define threat model, secret handling, audit logging, and data retention.
- [ ] Compare implementation architectures and select stack only after requirements.
- [ ] Record architecture decisions and acceptance criteria.

**Exit gate:** approved architecture and threat model; no unresolved decision that would make implementation speculative.

## Stage 2 — Read-only discovery and audit foundation

**Goal:** understand repositories and produce trustworthy findings without changing target projects.

- [ ] Authenticate with least-privilege GitHub permissions.
- [ ] Discover authorized repositories and metadata.
- [ ] Build project-specific profiles from verifiable evidence.
- [ ] Collect repository, workflow, dependency, and security metadata.
- [ ] Normalize findings while preserving source-specific evidence and uncertainty.
- [ ] Produce explainable reports with unknown/permission-limited states.
- [ ] Add fixtures and tests for API errors, missing permissions, pagination, and stale data.

**Exit gate:** repeatable read-only audit with traceable evidence and no target mutations.

## Stage 3 — CI and quality orchestration

**Goal:** run the correct checks for each project's actual stack.

- [ ] Define per-project workflow adapters and command discovery.
- [ ] Trigger or observe project CI without assuming uniform commands.
- [ ] Associate results with exact commit/ref and workflow run.
- [ ] Normalize pass/fail/skipped/unknown/cancelled states.
- [ ] Add quality gates and regression reporting.
- [ ] Validate permissions and untrusted pull-request handling.

**Exit gate:** checks are reproducible, attributable, project-specific, and safely permissioned.

## Stage 4 — Safe updates and remediation

**Goal:** detect and prepare maintenance changes without destabilizing projects.

- [ ] Detect outdated dependencies, runtimes, GitHub Actions, and tools.
- [ ] Evaluate advisories, compatibility, changelogs, and breaking changes.
- [ ] Rank updates by risk and impact.
- [ ] Create isolated branches/workspaces for bounded changes.
- [ ] Run relevant tests, builds, static analysis, and security checks.
- [ ] Produce reviewable pull requests and evidence summaries.
- [ ] Define rollback and recovery steps.

**Exit gate:** each proposed change has traceable rationale, compatibility assessment, verification, and recovery guidance.

## Stage 5 — Controlled delivery and operations

**Goal:** protect merges and deployments and verify outcomes.

- [ ] Define policy-controlled merge and deployment gates.
- [ ] Require human approval for high-impact actions.
- [ ] Verify deployment health and critical user journeys.
- [ ] Detect post-deployment regressions.
- [ ] Exercise rollback/recovery in a safe environment.
- [ ] Provide consolidated operational status and alerts.

**Exit gate:** controlled delivery and tested recovery path for supported deployment targets.

## Stage 6 — Continuous maintenance

**Goal:** keep the platform and target project profiles current.

- [ ] Schedule repository and dependency checks.
- [ ] Detect configuration drift and failing workflows.
- [ ] Track recurring failures and reliability indicators.
- [ ] Refresh project profiles after meaningful repository changes.
- [ ] Review policy effectiveness and false positives.
- [ ] Document supported integrations and operational limitations.

**Exit gate:** sustainable operation with measured reliability, bounded automation, and maintainable integrations.

## Cross-stage quality gates

- Apply PStack to every engineering task.
- Inspect before editing; define acceptance criteria before implementation.
- Do not infer a project's stack, test command, deployment model, or risk tolerance.
- Keep target repositories read-only until an owner-approved integration profile and policy exist.
- Use least-privilege credentials and isolated execution.
- Never promote changes without project-specific checks and required approvals.
- Verify every result against the exact commit, run, or deployment.
- Keep evidence and limitations current in this vault.

## Current stage

**Stage 1 — Product requirements and architecture.**

The product mission is recorded in `Rayenbouzaien/virgo/README.md`. The implementation stack and detailed architecture are not yet approved. Start by turning the mission into bounded requirements and architecture decisions; do not begin speculative implementation.
