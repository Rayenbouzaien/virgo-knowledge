# VIRGO — Execution Strategy and Operating Rules

## Primary objective

Build VIRGO as the engineering operations, repository governance, and CI/CD platform for the 13-project collection.

VIRGO is the first project in the collection and its engineering foundation. It is responsible for helping keep every target repository healthy, secure, maintainable, testable, and safely deliverable. Each target project retains its own purpose, architecture, stack, dependencies, and release requirements.

The objective is not to build a generic repository scorecard. The objective is a dependable engineering platform that understands each project, continuously verifies it, safely maintains it, and prevents changes from silently breaking existing behavior or other projects.

## Product responsibilities

1. Discover repositories and build a verified technical profile for each target.
2. Audit source, structure, architecture, dependencies, configuration, documentation, and security posture.
3. Design and maintain CI/CD workflows that match each project's actual technology and delivery model.
4. Detect outdated dependencies, runtimes, actions, and tooling; assess compatibility before recommending updates.
5. Identify defects and regressions, classify impact and blast radius, and produce actionable remediation plans.
6. Apply bounded fixes in isolated branches/workspaces, run relevant checks, and present reviewable changes.
7. Gate merges and deployments on project-specific evidence and explicit risk policies.
8. Verify post-merge and post-deployment health; maintain recovery and rollback guidance.
9. Provide a consolidated operational view without erasing project-specific details or uncertainty.

## Explicit non-goals and boundaries

- VIRGO does not own the other projects' product direction, feature prioritization, or domain logic.
- VIRGO does not impose one programming language, framework, test runner, deployment platform, or workflow template on all projects.
- VIRGO does not equate a green workflow with total correctness or security.
- VIRGO does not silently merge or deploy high-impact changes.
- VIRGO does not modify repositories based solely on heuristic scores or incomplete evidence.
- VIRGO does not promise zero failures; it reduces failure probability, improves detection, contains blast radius, and supports recovery.
- The knowledge vault is not a second product. It is temporary internal development memory for VIRGO.

## Operating model

### Target-project onboarding

Before VIRGO acts on a repository, establish a project profile from live repository evidence and owner decisions:

- Repository identity and ownership.
- Languages, frameworks, runtimes, package managers, and build tools.
- Existing tests, lint, type checks, and build commands.
- CI workflows, branch strategy, required checks, and release process.
- Deployment targets, environments, infrastructure, and rollback options.
- Direct and transitive dependencies, shared libraries, and integration boundaries.
- Secrets and permission boundaries, without collecting secret values.
- Data sensitivity, availability requirements, and acceptable change risk.
- Owner-approved automation scope and human approval points.

Unknown values remain unknown until verified. Do not invent a project profile.

### Change lifecycle

1. Discover and baseline.
2. Assess findings and confidence.
3. Classify severity, change risk, and blast radius.
4. Produce a bounded remediation/update plan.
5. Create an isolated branch or workspace.
6. Implement the smallest safe change.
7. Run project-specific tests, security checks, builds, and compatibility validation.
8. Review the complete diff and cross-project impact.
9. Require approval or use only an explicitly approved low-risk automation policy.
10. Promote through controlled CI/CD gates.
11. Verify post-change and post-deployment behavior.
12. Record evidence and recovery instructions.

### Automation risk tiers

- **Tier 0 — Observe:** read-only discovery, audit, and reporting.
- **Tier 1 — Recommend:** generate update/fix proposals and impact assessments; no target mutation.
- **Tier 2 — Prepare:** create isolated branches and pull requests, run checks, and request review.
- **Tier 3 — Controlled automation:** apply narrowly scoped, reversible low-risk maintenance only where the owner has explicitly approved the policy and all required gates pass.
- **Tier 4 — High-impact operations:** production deployment, schema/data migration, major upgrades, security policy changes, destructive actions, or cross-project changes. Require explicit human authorization and a tested recovery plan.

No target project begins at Tier 3 by default. The default is observe-only until its profile and policy are approved.

## Product development sequence

| Stage | Outcome |
|---|---|
| 1. Product requirements and architecture | Approved boundaries, threat model, data model, GitHub integration, execution and policy model |
| 2. Read-only discovery and audit | Reliable repository discovery, profiles, evidence model, and explainable findings |
| 3. CI/quality orchestration | Project-specific test/build/security workflow orchestration and normalized reporting |
| 4. Safe maintenance/remediation | Compatibility-aware updates, isolated fixes, tests, PR preparation, and review gates |
| 5. Delivery/recovery | Controlled promotion, deployment verification, rollback/recovery, operational visibility |
| 6. Continuous operations | Scheduling, drift detection, alerts, dependency maintenance, and measured policy refinement |

Stages are outcome-driven. Do not invent calendar deadlines or implementation details before architecture decisions are approved.

## Mandatory PStack execution

Every engineering task must follow [[PStack Engineering Protocol]] and the closest actual PStack playbook:

- Classify and route the task.
- Load the canonical context.
- Inspect the real system and establish a baseline.
- Diagnose root cause and separate facts from assumptions.
- Define acceptance criteria and blast radius.
- Design the smallest robust change.
- Implement with tests where applicable.
- Verify applicable tests, builds, security checks, and runtime behavior.
- Adversarially review the full diff and failure paths.
- Synchronize documentation and evidence.
- Fetch changed resources back and hand off with exact results.

## Operating rules for the assistant and agents

1. Root `AGENTS.md` and the Agent Operating Contract are mandatory for every coordinator and subagent.
2. The VIRGO README is the authoritative product mission; this vault is authoritative for internal decisions, task state, and evidence.
3. Read only relevant notes and inspect live GitHub state; do not load or audit unrelated projects without a bounded VIRGO integration task.
4. Treat every target repository as an independent system and verify its real stack and commands.
5. Never make a cross-project change without explicit dependency and blast-radius analysis.
6. Never infer missing settings, project requirements, test coverage, or permissions.
7. Never bypass failing quality gates to force a green result.
8. Never merge, deploy, delete, or change consequential settings without explicit authorization or a clearly approved policy.
9. Keep secrets and sensitive repository data out of source, logs, reports, and the knowledge vault.
10. Explain important technical decisions and their operational consequences.
11. Record meaningful decisions, evidence, test results, limitations, and remaining work.
12. Keep this knowledge repository exclusively dedicated to VIRGO.

## Status vocabulary

Use **verified**, **owner-confirmed**, **inferred**, **unknown**, **blocked**, **decision-required**, **deferred**, **proposed**, **in progress**, and **complete** precisely. A task is complete only when acceptance criteria and evidence are satisfied.
