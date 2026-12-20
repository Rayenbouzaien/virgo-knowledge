# VIRGO — GitHub and Engineering Capability Map

| Domain | VIRGO capability | Evidence |
|---|---|---|
| Repository discovery | Repositories, branches, permissions, metadata, topics, ownership | GitHub API snapshots |
| Source intelligence | Languages, project structure, manifests, build tools, dependency graphs | Repository scan tied to commit |
| Collaboration | Issues, labels, pull requests, reviews, approvals | GitHub resource state |
| Git workflow | Branch strategy, protected refs, commits, tags | Branch/ref and ruleset evidence |
| CI/CD | Actions, reusable workflows, external CI integrations, deployment workflows | Workflow definitions and runs |
| Quality | Tests, lint, type checks, coverage, builds, compatibility checks | Results tied to exact commit |
| Security | Secrets handling, dependency advisories, code scanning, token permissions, supply chain | Security evidence and permission scope |
| Maintenance | Dependency, runtime, action, and tool updates | Version and advisory evidence |
| Delivery | Releases, artifacts, deployment environments, rollback | Release/deployment records |
| Observability | Workflow failures, deployment health, drift, operational alerts | Timestamped health and event data |
| Governance | Project profiles, policies, risk tiers, approval records | Versioned policy and audit trail |

## Selection rule

A GitHub feature or external integration belongs in VIRGO only when it supports a defined product requirement. Do not enable or automate features merely to make the platform appear sophisticated.

## Engineering execution

Use [[../00 - Home/PStack Engineering Protocol|PStack Engineering Protocol]] for implementation and maintenance. This map defines capability areas; PStack defines the engineering process and quality gates.

## Connected notes

- [[../01 - Roadmap/12-Week Roadmap|Product development roadmap]]
- [[../03 - Repository Operations/Repository Audit|Target-project onboarding checklist]]
- [[../04 - Automation and CI-CD/Workflow Catalogue|CI/CD catalogue]]
- [[../05 - Security/Security Baseline|Security baseline]]
- [[../06 - Learning/Official Resources|Official resources]]
- [[../08 - Work Items/VIRGO Platform Build|VIRGO platform work item]]
- [[../00 - Home/Virgo Project Map|Product and capability map]]
