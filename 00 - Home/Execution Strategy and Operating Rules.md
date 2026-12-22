# VIRGO — Execution Strategy and Operating Rules

## Primary objective

Build VIRGO V1 as a dependable local-first Windows GitHub repository auditor for one operator. It inspects explicitly selected repositories through read-only APIs, evaluates deterministic checks, preserves evidence and uncertainty, and produces local reports.

VIRGO does not own target projects' product direction, feature prioritization, or domain logic. Each target remains an independent system with its own stack, dependencies, tests, deployment model, and risk tolerance.

The full product mission and public-facing technical description live in `Rayenbouzaien/virgo`. This private vault is temporary internal development and operations memory, not a second product or a general workspace for the wider project collection.

## Ratified V1 owner constraints

The following choices were explicitly ratified on 2026-12-21:

- Local-first Windows deployment, initially operated by one person. Hosted and multi-user operation are future extensions.
- 30-day retention for operational logs and 90-day retention for generated reports/evidence metadata.
- Raw payloads are not retained by default.
- Read-only inspection of explicitly selected private repositories; minimal reports remain local on the Windows device.
- GitHub App installation on selected repositories is preferred. A constrained fine-grained PAT is the fallback.
- GitHub CLI authentication is retained for diagnostics/bootstrap, not as the V1 runtime identity.
- Local CLI is the initial interface.
- Report export is operator-initiated. Copies exported or backed up elsewhere are outside VIRGO's deletion control.
- Development proceeds incrementally: core first, then one capability slice at a time, with automated tests and CI validation before integration. Hosting, augmentation, and deployment are later decisions.

These are policy and direction decisions. They do not establish technical feasibility, select an implementation stack, or authorize implementation before explicit Stage 1 approval.

## Proposed V1 product boundary

The ratified V1 product boundary is a local, single-operator Windows application with a CLI-first interface and GitHub as its only provider.

Auditor V1 is strictly read-only and limited to GitHub API repository-state inspection:
- No target repository writes or mutation.
- No branch, settings, secrets, ruleset, issue, PR, or workflow mutation.
- No workflow dispatch or target repository event triggering.
- No clone-and-execute, target-code execution, project test execution, local workspace scan, or source-code analysis.
- No AI-authorized or direct privileged action.
- Unknown, unavailable, missing, and not-applicable states must remain distinct.
- Evidence provenance and timestamps must be retained; independent collection failures must not erase valid partial results.

The proposed first-party GitHub adapter is bundled in-process. Dynamic third-party plugin loading, hosted service, inbound listener, AI, merges, deployments, and target mutation are outside V1.

## V1 product responsibilities

1. Accept explicitly selected GitHub repository identifiers and validate them.
2. Collect only approved GitHub repository-state observations through read-only APIs.
3. Evaluate a versioned deterministic rule catalogue.
4. Preserve evidence provenance, timestamps, limitations, and partial results.
5. Produce local Markdown/JSON reports and enforce the ratified retention/export policy.
6. Protect credentials and keep access limited to selected repositories.

Project profiles, CI/quality orchestration, maintenance, remediation, deployment, AI, hosting, and multi-user operation are not V1 responsibilities.

## Explicit non-goals and boundaries

- Do not impose one programming language, framework, test runner, deployment platform, or workflow template on all target repositories.
- Do not equate a green workflow with total correctness or security.
- Do not silently merge, deploy, or mutate high-impact target state.
- Do not infer missing evidence or treat unknown as missing or passing.
- Do not use heuristic scores or incomplete evidence as authorization to change a target.
- Do not promise zero failures; reduce risk, improve detection, contain blast radius, and support recovery.
- Do not convert future capabilities into V1 commitments without a reviewed decision.

## Proposed local architecture direction

A local modular monolith is the current recommendation, not yet a ratified detailed component architecture. Candidate areas are:

- **Core:** configuration, project/repository registry, operation lifecycle, authorization/policy boundary, evidence management, reporting contracts.
- **Capabilities:** repository discovery first, then read-only Auditor, followed by separately approved capabilities.
- **Integrations:** reviewed first-party GitHub adapter.
- **Interfaces:** local CLI first.
- **Quality:** unit, contract, integration, regression tests, and CI for VIRGO's own codebase.

The module boundaries, allowed dependencies, domain types, state transitions, persistence details, and communication contracts remain architecture discussion topics. Do not implement these candidates merely because they appear here.

## Incremental product delivery method

After explicit Stage 1 approval, use this repeatable loop:

1. **Core foundation:** establish the smallest coherent application core, test conventions, and runnable CLI skeleton.
2. **Capability contract:** define scope, inputs/outputs, permissions, invariants, failure states, and acceptance criteria for one slice.
3. **Small implementation:** implement only that slice behind the agreed boundary.
4. **Automated verification:** add relevant unit, contract, integration, and regression tests.
5. **CI validation:** run the pipeline and resolve failures before integration.
6. **Review and integrate:** inspect the diff, security implications, and regressions; integrate only when gates pass.
7. **Synchronize:** update architecture, operational knowledge, and evidence.
8. Repeat for the next capability.

CI is introduced early and validates VIRGO's own source, tests, and build. It is not target-project CI orchestration and must not dispatch target repository workflows. CI does not automatically authorize CD or deployment.

Hosting, multi-user operation, augmentation, and deployment topology are revisited only after the local-first product has matured and operational evidence supports a separate decision.

## Target-project onboarding

Before VIRGO acts on a repository, establish a project profile from live repository evidence and owner decisions:

- Repository identity and ownership.
- Languages, frameworks, runtimes, package managers, and build tools.
- Existing tests, lint, type checks, and build commands.
- CI workflows, branch strategy, required checks, and release process.
- Deployment targets, environments, infrastructure, and rollback options.
- Direct and transitive dependencies, shared libraries, and integration boundaries.
- Permission boundaries, without collecting secret values.
- Data sensitivity, availability requirements, and acceptable change risk.
- Owner-approved automation scope and human approval points.

Unknown values remain unknown until verified. Do not invent a project profile.

## Mandatory PStack execution

Every engineering task must follow [[PStack Engineering Protocol]] and the closest applicable playbook:

- Classify and route the task.
- Load canonical context.
- Inspect the real system and establish a baseline.
- Diagnose root cause and separate facts from assumptions.
- Define acceptance criteria and blast radius.
- Design the smallest robust change.
- Implement with tests where applicable.
- Verify tests, builds, security checks, and runtime behavior.
- Adversarially review the full diff and failure paths.
- Synchronize documentation and evidence.
- Fetch changed resources back and hand off exact results.

## Operating rules for assistants and agents

1. Root `AGENTS.md` and the Agent Operating Contract are mandatory.
2. The product repository is authoritative for product requirements and public technical documentation; this vault is authoritative for internal decisions, task state, and operational evidence.
3. Inspect live GitHub state before consequential actions.
4. Read only relevant notes; do not audit unrelated projects without a bounded VIRGO integration task.
5. Treat each target repository independently.
6. Never infer missing project requirements, settings, tests, or permissions.
7. Never bypass failing quality gates to force a green result.
8. Never merge, deploy, delete, or change consequential settings without explicit authorization.
9. Keep secrets and sensitive target data out of source, logs, reports, and this vault.
10. Record meaningful decisions, evidence, test results, limitations, and remaining work.
11. Keep this knowledge repository exclusively dedicated to VIRGO.

## Status vocabulary

Use **verified**, **owner-confirmed**, **inferred**, **unknown**, **blocked**, **decision-required**, **deferred**, **proposed**, **in progress**, and **complete** precisely. A task is complete only when its acceptance criteria and evidence are satisfied.


## Technology-selection correction — 2026-12-22

The owner does not prefer C#. Windows is the initial V1 target; future Linux/macOS support is a long-term architecture constraint. Do not select a language by default. ADR-006 v0.3.0 defers the decision to a bounded comparative Stage 2 spike covering Go, Rust, C++, C#/.NET, Python, and justified alternatives.

Evaluate identical fixtures and representative API workloads, including large paginated responses, bounded memory/concurrency, cancellation, rate limits, partial results, Windows credential protection, packaging, CI, and later Linux/macOS builds. DPAPI and other OS-specific credential mechanisms must be behind a platform interface. Do not use CPU-only microbenchmarks as the deciding evidence.

The architecture and domain contracts remain technology-neutral. The language decision is not a Stage 1 approval blocker; the independent review and explicit owner approval remain Stage 1 closure gates.
