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

## Current product state — 2026-12-20

**Product definition reset and recorded. Architecture and requirements work is the next stage.**

Verified live baseline:
- `Rayenbouzaien/virgo` is private; default branch is `main`.
- Its current tree contains only `README.md` and `AGENTS.md`.
- The README and agent instructions now describe VIRGO as the cross-project engineering operations and CI/CD platform.
- No application source, automated test suite, or CI workflow exists on `main` yet.
- No implementation stack or runtime has been approved in the product README.
- The private knowledge vault has been refocused on VIRGO only.

Open GitHub items require fresh inspection before action. Existing issues or pull requests must not be treated as approved architecture or implementation merely because they exist.

## Product development stages

1. **Product requirements and architecture:** define system boundaries, threat model, GitHub integration, target-project profiles, execution model, policy model, and data model.
2. **Read-only discovery and audit foundation:** discover repositories and produce evidence-backed assessments without modifying target projects.
3. **CI and quality orchestration:** run project-specific checks and normalize results without erasing project-specific semantics.
4. **Safe maintenance and remediation:** propose, isolate, test, and review updates and fixes with explicit risk controls.
5. **Controlled delivery and recovery:** gated promotion, deployment verification, rollback/recovery procedures, and operational reporting.
6. **Continuous operations:** scheduled audits, drift detection, dependency maintenance, alerting, and policy refinement.

These are product stages, not an authorization to skip architecture decisions or start implementation prematurely.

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

## Current next action

Create the VIRGO product requirements and architecture baseline from the README mission. Resolve the open legacy auditor specification against the new platform scope before implementation planning. Do not begin coding or add CI workflows until the architecture and implementation stack are explicitly selected.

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
