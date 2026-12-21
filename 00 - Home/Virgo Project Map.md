# VIRGO — Product and Capability Map

## Product identity

VIRGO is the engineering operations and repository-governance product being developed in `Rayenbouzaien/virgo`. It manages independent target repositories through explicit profiles, permissions, policies, and operational boundaries.

`Rayenbouzaien/virgo-knowledge` is a temporary internal development/operations vault, not a separate product. Keep global collection-wide project descriptions and roadmaps outside this vault.

## V1 operating envelope — owner-ratified direction

- Local-first Windows application for one operator.
- Local CLI first; no hosted service or inbound listener in V1.
- GitHub is the initial provider.
- Explicitly selected private repositories may be inspected read-only.
- GitHub App installation is preferred; constrained fine-grained PAT fallback.
- Operational logs: 30-day retention. Generated reports/evidence metadata: 90-day retention.
- Minimal local reports; raw payloads not retained by default.
- Operator-initiated export; external copies/backups are outside VIRGO deletion control.

## Auditor V1 safety boundary

Auditor V1 is proposed as a read-only GitHub API repository-state collector. It does not write to target repositories, dispatch workflows, trigger events, clone and execute target code, run target tests, scan a local workspace, or perform source-code analysis. AI and privileged actions are excluded.

Evidence must preserve source/provenance, timestamps, limitations, and partial results. Permission failures and unavailable data must not be misreported as missing controls. `Unknown`, `Missing`, and `Not applicable` remain distinct.

## Capability sequence

| Sequence | Capability | Responsibility | Status |
|---|---|---|---|
| 0 | Architecture baseline | Requirements, threat model, domain model, integration contracts, ADRs, approval | In progress; owner approval pending |
| 1 | Core foundation | Configuration, registry, operation lifecycle, authorization/policy boundary, evidence/report contracts | Proposed; detailed boundaries not yet approved |
| 2 | Repository discovery | Discover selected repositories and collect basic repository metadata | First planned capability after core |
| 3 | Read-only Auditor | Collect GitHub repository-state evidence and produce partial-result-safe audit output | V1 scope defined; contracts and implementation pending |
| 4 | Deterministic rules/findings | Evaluate evidence against explicit rules and explain findings | Future slice; separate design/acceptance criteria required |
| 5 | Evidence and reporting | Local report generation, retention, deletion, and operator-initiated export | Policy ratified; technical design/tests pending |
| 6 | Further capabilities | Additional quality/maintenance capabilities under separate contracts and approvals | Deferred |
| 7 | Hosting/augmentation | Hosted, multi-user, augmented, or expanded deployment models | Future review only |

This sequence is a delivery proposal, not an authorization to implement.

## Proposed logical architecture

The current recommendation is a **local modular monolith**, not microservices or a distributed platform for V1.

Candidate module groups:

- **Core:** configuration, project/repository registry, operation lifecycle, authorization and policy, evidence management, reporting contracts.
- **Capabilities:** repository discovery; read-only Auditor; later capabilities as separately bounded slices.
- **Integrations:** reviewed first-party GitHub adapter bundled in-process.
- **Interfaces:** local CLI first.
- **Quality:** unit, contract, integration, regression tests, and CI validating VIRGO itself.

The module dependency rules, domain entities/value objects, state transitions, persistence, error model, and capability/adapter contracts remain under architecture discussion. Do not treat this candidate map as an approved component design.

## Incremental implementation and verification

After explicit Stage 1 approval:

`Core → capability slice → automated tests → CI validation → review/integration → next capability`

- Introduce a minimal CI pipeline with the first core commits.
- Define acceptance criteria and failure semantics before implementing each capability.
- Add unit, contract, integration, and regression tests appropriate to each slice.
- Require CI validation before integration and resolve failures rather than bypassing gates.
- Update documentation and operational evidence after each accepted slice.

The CI pipeline validates VIRGO's own codebase. It is not a target-repository workflow dispatcher and does not authorize CD or deployment.

## Conceptual product flow

`Discover → Profile → Audit → Evaluate → Report → (future approved capabilities) → Verify`

The broader remediation, promotion, deployment, and recovery lifecycle is a future product direction, not part of the read-only Auditor V1 permission boundary.

## Trust boundaries

- Local operator and Windows host.
- VIRGO process and local application-data directory.
- GitHub identity, app installation/token, and API permission boundary.
- Selected target repositories and their untrusted metadata/content.
- Local reports and operator-initiated export destinations.
- Human approval boundary for consequential future capabilities.

## Design constraints

1. Keep target repositories independent; do not impose a universal stack or test command.
2. Use least-privilege GitHub access and read-only scopes for Auditor V1.
3. Preserve evidence provenance, timestamp, source identity, and limitations.
4. Keep permission errors, unavailable data, missing data, and not-applicable states distinct.
5. Preserve valid partial results when independent collection operations fail.
6. Do not execute target code or dispatch target workflows in Auditor V1.
7. Minimize retained data and enforce the ratified retention/deletion policy.
8. Do not let a finding authorize a target mutation.
9. Keep future write-capable capabilities separately designed, approved, and gated.

## Architecture status and open gates

- The local-first Windows/single-operator direction and five V1 policy choices are owner-ratified.
- The modular-monolith and candidate module map are recommendations, not a fully approved architecture.
- Stage 1 approval remains pending; implementation is not authorized.
- Windows host/runtime/credential feasibility and operational benchmarks remain outstanding.
- Privacy implementation, access control, retention/deletion/export tests, and backup-boundary validation remain outstanding.
- Exact GitHub endpoint permissions, domain conformance, and failure/partial-result contracts remain to be validated.

## Connected notes

- [[Dashboard]]
- [[Execution Strategy and Operating Rules]]
- [[PStack Engineering Protocol]]
- [[../01 - Roadmap/12-Week Roadmap|Product development roadmap]]
- [[../02 - GitHub Domains/Domain Map|Capability domain map]]
- [[../04 - Automation and CI-CD/Workflow Catalogue|CI/CD catalogue]]
- [[../05 - Security/Security Baseline|Security baseline]]
