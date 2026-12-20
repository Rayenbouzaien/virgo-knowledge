# VIRGO Stage 1 — Architecture Arena Decision Baseline

**Record type:** Architecture decision baseline  
**Status:** RECOMMENDED — awaiting owner review; not implementation authorization  
**Decision date:** 2026-12-20  
**Scope:** Stage 1 product definition and logical architecture  
**Research basis:** Initial comparative landscape covering Backstage, OpenSSF Scorecard, MITRE Repo Minder, Allstar, Legitify, GitHub Agentic Workflows, Tekton, Renovate, Open Policy Agent, engineering-intelligence platforms, MultiRepoOps, NIST SSDF, SLSA, DORA, SWE-bench, and practitioner discussions. The research is directional, not an exhaustive competitive or licensing review.

## 1. Executive verdict

The strongest direction is:

> **VIRGO is a modular, policy-driven, evidence-first Multi-Repository Engineering Operations and Governance Platform, organized around a central control plane and isolated execution capabilities, with project-specific adapters and human-governed automation.**

VIRGO should integrate mature specialist tools where appropriate rather than reimplement every scanner, updater, CI engine, or analytics system.

The first operational capability should be a deterministic, read-only GitHub repository-state auditor. The first architectural priority is to define the boundaries between the control plane, execution plane, project integrations, policy evaluation, authorization, and evidence.

This is a recommended Stage 1 baseline. It is not yet owner-approved and does not authorize application implementation, target write access, merge, or deployment.

## 2. Arena method and limitations

The alternatives were reviewed through role-separated adversarial perspectives: product architecture, repository/GitHub integration, security, reliability, QA, and skeptical maintenance.

This runtime did not provide independent agent spawning or external Claude/Gemini/Grok conversations. No such consultation is claimed. The review is a structured synthesis by the coordinator using the research sources and the canonical VIRGO mission and constraints.

## 3. Product identity decision

### Alternatives

| Candidate | Disposition | Reason |
|---|---|---|
| Advanced repository auditor | Rejected as total product identity | Too narrow; auditing is one capability among broader operations. |
| Internal developer portal | Rejected as total product identity | A portal/catalog can be a useful interface, but does not itself provide the governance and operations engine. |
| CI/CD platform | Rejected as total product identity | Omits repository intelligence, project profiling, maintenance, governance, and recovery. |
| AI coding agent | Rejected as total product identity | Contextual code changes are only one possible, high-risk capability. |
| Multi-Repository Engineering Operations and Governance Platform | Recommended | Covers the full mission while allowing specialized capabilities and tools to remain modular. |

### Decision A-01 — Product category

Adopt **Multi-Repository Engineering Operations and Governance Platform** as the working product category and description.

The platform coordinates engineering capabilities across independent projects. It does not own their product goals, impose a common stack, or collapse them into one application.

## 4. Logical architecture decisions

### Decision A-02 — Control plane and execution plane

Recommend a logical separation between:

**Control plane**
- Project and repository registry.
- Verified project profiles.
- Policy catalogue and policy evaluation coordination.
- Identity, permissions, and approval requirements.
- Job/workflow orchestration and dispatch.
- Operation state, evidence references, reporting, and history.

**Execution plane**
- Bounded audit and analysis jobs.
- CI and quality jobs.
- Dependency and maintenance jobs.
- Future remediation and delivery jobs.
- Project-specific adapters and execution environments.

Execution must not gain unrestricted access merely because it is coordinated by the control plane. Trust boundaries, credentials, network access, resource limits, and allowed operations must be specified per capability.

This is a logical separation. It does not mandate separate processes, containers, hosts, or services at this stage.

### Decision A-03 — Modular capabilities and adapters

Use capability boundaries and explicit interfaces. Each capability must declare its inputs, outputs, permissions, side effects, evidence, failure states, and version.

Use project-specific adapters/profiles rather than universal assumptions about languages, build tools, tests, deployment, or risk tolerance.

A plugin or extension model is a candidate design pattern, not a commitment to reproduce Backstage's plugin framework.

### Decision A-04 — Project and repository are distinct entities

A Project is an independently governed product/system. A Repository is a source-control resource associated with a project. A project may have multiple repositories; repository ownership and relationships must be verified rather than inferred.

The domain model must preserve this distinction and allow unknown or unverified mappings.

## 5. Auditor V1 decision

### Decision A-05 — Bounded read-only GitHub repository-state auditor

Recommend auditor V1 as a read-only collector and deterministic rule evaluator using authorized GitHub interfaces.

Initial rule families:
- Repository identity and state.
- Documentation indicators.
- License metadata indicators.
- Repository configuration indicators.
- Maintenance/activity indicators with explicit versioned thresholds.
- Automation/workflow metadata indicators.
- Selected security configuration indicators only where observable with granted permissions.

Required semantics:
- `present`: evidence supports the condition.
- `missing`: retrieved evidence confirms absence.
- `unknown`: evidence is insufficient or unavailable.
- Not applicable: represented explicitly as applicability metadata, not as missing.

State, severity, and confidence are separate dimensions. No aggregate score is required for V1.

Reports must provide Markdown and JSON parity, schema/auditor/rule versions, timestamps, provenance, limitations, and partial-completion details.

### Decision A-06 — Source-code execution and analysis are outside auditor V1

Do not include cloning/executing untrusted target code, running project tests, local workspace scanning, or general source-code/static analysis in the initial repository-state auditor.

This is a scope boundary for auditor V1, not a permanent prohibition for VIRGO. A later analysis capability may be proposed with its own threat model, isolation design, permissions, resource limits, supported scanners, data handling, and acceptance criteria.

## 6. Policy and governance decisions

### Decision A-07 — Versioned declarative policies

Policies and rules must be explicit, versioned, deterministic where possible, testable, traceable, and evaluated separately from enforcement mechanisms.

Open Policy Agent is a reference implementation and candidate, not a selected dependency. Evaluate whether a lightweight internal rule model is sufficient before selecting a policy engine.

AI must not silently override deterministic policy or approval decisions.

### Decision A-08 — Human-governed automation

Default target-repository access is read-only. Write automation is opt-in, attributable, isolated, risk-tiered, and governed by owner-approved project policies.

Merge, deployment, deletion, permissions changes, secrets changes, and other high-impact operations require explicit human authorization unless a narrowly scoped owner-approved policy explicitly authorizes a defined low-risk action. No such policy is currently assumed.

## 7. AI and automation decisions

### Decision A-09 — Deterministic correctness foundation

Use deterministic, testable automation for repository state, policy evaluation, gates, and operational state transitions wherever requirements can be expressed precisely.

Prefer integration with mature specialist tools (for example, Scorecard, Renovate, existing CI systems, or appropriate supply-chain tooling) over duplicating their complete functionality.

### Decision A-10 — AI is optional and constrained

AI may later assist with contextual investigation, explanation, triage, or remediation proposals. It is not the source of truth for repository state, policy enforcement, test results, or authorization.

Any agentic capability must have scoped permissions, bounded tasks, isolated execution, auditable inputs/outputs, and approval gates appropriate to its risk. Unrestricted autonomous execution is rejected.

## 8. Security and identity decisions

### Decision A-11 — Least-privilege integration

Prefer an appropriately scoped GitHub App integration for GitHub operations, subject to a permission and operational comparison during detailed architecture. Do not assume a broad, long-lived personal access token as the permanent platform credential model.

Authentication implementation, token lifecycle, installation model, secret storage, and permission manifest remain unresolved.

### Decision A-12 — Explicit trust boundaries

The architecture and threat model must distinguish:
- Human operators and approvers.
- VIRGO control plane and stored state.
- Execution workers/runners.
- GitHub and other source-control providers.
- Target repositories and their untrusted content.
- Package registries, build services, deployment targets, and notification services.
- Credentials, artifacts, logs, and evidence stores.

The control plane must not execute arbitrary target code. Execution isolation and data egress controls require explicit design before any code-execution capability.

## 9. Reliability and observability decisions

### Decision A-13 — Operational correctness before analytics

Define job lifecycle, state transitions, cancellation, timeouts, bounded retries, rate-limit handling, idempotency, partial failures, concurrency limits, evidence preservation, and recovery expectations before implementation.

A failure in one repository or capability must not silently invalidate unrelated results. Partial completion must be explicit.

### Decision A-14 — Structured operational evidence

Design structured events, logs, metrics, and traces around operation identity, project/repository identity, commit/ref, tool/rule version, timestamps, and outcomes where applicable.

OpenTelemetry is a reference for instrumentation, not a selected backend. DORA/SPACE-style analytics may be considered later after reliable operational data exists. Do not optimize people or projects using simplistic activity metrics.

## 10. Decisions explicitly not made

The following remain open and must not be inferred:
- Programming language and runtime.
- Framework and application composition technology.
- Database and persistence/retention model.
- Queue, event bus, or scheduling technology.
- Deployment and hosting model.
- Runner/execution infrastructure.
- GitHub App permission manifest and authentication flow.
- Policy engine implementation.
- Plugin/adapter loading mechanism.
- API/interface protocol.
- Observability backend.
- Source-code analysis capability scope beyond the V1 exclusion.
- Cost, scale, concurrency, and availability targets.

## 11. Rejected architectural traps

- One monolith containing every capability with unrestricted internal access.
- Microservices for every feature before operational need is demonstrated.
- Copying an entire developer portal or orchestration framework without requirements justification.
- Reimplementing mature scanners, dependency updaters, or CI engines without a demonstrated gap.
- Executing untrusted project code inside the control plane.
- Giving AI agents unrestricted repository or deployment permissions.
- Treating an aggregate score as a complete quality/security judgement.
- Imposing identical stacks, commands, policies, or gates on all projects.
- Building a large engineering analytics dashboard before reliable operational evidence exists.

## 12. Stage 1 deliverables

Stage 1 must produce and reconcile:
1. Product Requirements Document (PRD).
2. System context and trust-boundary model.
3. Logical architecture and capability boundaries.
4. Domain model and lifecycle/state definitions.
5. Security architecture and threat model.
6. Auditor V1 specification and acceptance criteria.
7. Integration and adapter strategy.
8. Reliability, failure, recovery, and observability requirements.
9. Architecture Decision Records (ADRs), including unresolved decisions.
10. Stage 1 acceptance and owner-approval record.

## 13. Acceptance gates before implementation

Stage 1 is not complete until:
- Product mission, users, use cases, goals, non-goals, and scope are explicit.
- Functional and non-functional requirements are testable or marked as unresolved decisions.
- Control-plane, execution-plane, and trust boundaries are defined.
- Project/repository identity and profile model is defined.
- Auditor V1 scope and finding/evidence semantics are consistent with its detailed requirements.
- Security threats and mitigations are documented.
- Permissions, approvals, side effects, and failure behavior are explicit.
- Interfaces and capability contracts are defined at logical level.
- Technology options are compared against constraints; no technology is selected without evidence.
- All unresolved decisions have owners, options, consequences, and resolution criteria.
- The owner explicitly approves the baseline before implementation begins.

## 14. Sources and research references

Primary/reference projects and standards examined:
- Backstage — https://backstage.io/docs/overview/what-is-backstage/
- OpenSSF Scorecard — https://github.com/ossf/scorecard
- MITRE Repo Minder — https://github.com/mitre/repo-minder
- OpenSSF Allstar — https://github.com/ossf/allstar
- Legitify — https://github.com/Legit-Labs/legitify
- GitHub Agentic Workflows — https://github.github.com/gh-aw/
- Tekton — https://tekton.dev/
- Renovate — https://github.com/renovatebot/renovate
- Open Policy Agent — https://www.openpolicyagent.org/docs
- NIST SSDF — https://csrc.nist.gov/Projects/ssdf
- SLSA — https://slsa.dev/
- DORA — https://dora.dev/
- SWE-bench — https://www.swebench.com/
- OpenTelemetry — https://opentelemetry.io/docs/what-is-opentelemetry/
- GitHub MultiRepoOps / side-repo pattern — https://github.github.com/gh-aw/patterns/side-repo-ops/

The comparative landscape is a starting point, not a completed market analysis. Product maturity, license, maintenance activity, exact feature support, and suitability must be re-verified before selecting or depending on any tool.

## 15. Next action

Draft the product-facing PRD and logical architecture in `Rayenbouzaien/virgo`, reconcile the existing auditor requirements PR #6 against this baseline, then request owner review. Do not merge or begin implementation without explicit approval.
