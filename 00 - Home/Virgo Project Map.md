# VIRGO — Product and Capability Map

## Product identity

VIRGO is the engineering operations, repository governance, and CI/CD platform for the 13-project collection. It is the first project and engineering foundation of that collection.

VIRGO is not a shared application framework for the other projects. It is an independent platform that integrates with them through explicit repository profiles, permissions, policies, and automation boundaries.

## Capability areas

| Capability | Responsibility | Required evidence |
|---|---|---|
| Repository discovery | Identify repositories, branches, languages, tooling, workflows, and project boundaries | GitHub API/repository evidence |
| Project profiles | Store verified per-project stack, commands, environments, dependencies, and owner constraints | Profile with source and timestamp |
| Auditing | Evaluate code, architecture, dependencies, configuration, documentation, and security | Finding IDs, evidence, confidence, limitations |
| Policy engine | Apply project-specific quality and risk policies | Versioned policy and decision trace |
| CI/CD orchestration | Trigger and observe project-specific build, test, security, and delivery pipelines | Workflow run and commit identity |
| Update intelligence | Detect outdated components and assess compatibility | Version evidence, advisory/changelog, impact report |
| Remediation | Prepare bounded fixes in isolated workspaces/branches | Diff, issue/PR, test evidence |
| Regression protection | Validate changed behavior and relevant integration boundaries | Test/build results tied to commit |
| Delivery control | Gate promotion and deployment by risk and policy | Approval record, gate results, deployment record |
| Operations and recovery | Detect failures, report degradation, and support rollback/recovery | Alerts, health checks, recovery evidence |

## Conceptual flow

`Discover → Profile → Audit → Prioritize → Plan → Isolate → Change → Verify → Review → Promote → Observe → Recover`

## Trust boundaries

- GitHub identity and permissions.
- VIRGO control plane and stored project metadata.
- Per-project repository and workflow execution environments.
- Secrets and credentials required by individual integrations.
- External package registries, build services, deployment platforms, and notification channels.
- Human approval boundary for consequential operations.

These boundaries must be explicit in the architecture and threat model.

## Design constraints

1. Multi-project orchestration must not imply shared runtime or shared dependencies.
2. Each repository gets a project-specific adapter/profile.
3. Evidence must be traceable to repository, commit/ref, workflow run, timestamp, and tool version where applicable.
4. Permission failures and missing data must remain unknown, not be misreported as failed controls.
5. Changes must be isolated and attributable.
6. Policy decisions must be explainable and auditable.
7. Credentials must be least-privilege, scoped, and never stored in plaintext.
8. High-impact operations require explicit authorization and a recovery plan.
9. The platform must degrade safely when GitHub, package registries, runners, or deployment targets are unavailable.

## Implementation boundary

This map describes intended capability areas, not an approved component architecture. Select services, modules, databases, queues, runners, and frameworks only through an architecture decision backed by requirements and trade-off analysis.

## Connected notes

- [[Dashboard]]
- [[Execution Strategy and Operating Rules]]
- [[PStack Engineering Protocol]]
- [[../01 - Roadmap/12-Week Roadmap|Product development roadmap]]
- [[../02 - GitHub Domains/Domain Map|Capability domain map]]
- [[../04 - Automation and CI-CD/Workflow Catalogue|CI/CD catalogue]]
- [[../05 - Security/Security Baseline|Security baseline]]
