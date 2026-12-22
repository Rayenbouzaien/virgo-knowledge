# 2026-12-22 — Shift-left scope reconciliation

## Objective

Reconcile the live VIRGO product and architecture documents with the owner-ratified V1 product boundary before Stage 1 approval or implementation.

## Verified baseline

VIRGO V1 is a local-first, Windows-based, single-operator GitHub repository auditor. It uses a local CLI, explicitly selected repositories, read-only GitHub API access, a bundled first-party GitHub adapter, deterministic checks, evidence-backed partial-safe results, and local Markdown/JSON reports.

The following are not V1 requirements: hosted/multi-user operation, additional providers, dynamic plugins, distributed workers, external queues, durable workflow engines, target CI/CD orchestration, dependency maintenance, remediation, merge, deployment, AI, target-code execution, and Failure-to-Check Automation.

Ratified policies remain unchanged:
- Operational logs: 30 days.
- Generated reports/evidence metadata: 90 days.
- No raw GitHub payload retention by default.
- Read-only inspection of explicitly selected private repositories.
- GitHub App preferred; constrained fine-grained PAT fallback; GitHub CLI diagnostic/bootstrap only.
- Local CLI first; operator-initiated report export.

## Parallel documentation work completed

Product repository `Rayenbouzaien/virgo`, branch `docs/stage-1-product-requirements`:
- Revised PRD product identity, problem statement, V1 goals, scope authority, future-capability classification, and traceability.
- Revised README mission and V1 capability list.
- Replaced system context and component views with the local CLI / single-process / GitHub API / local-report topology.
- Added proposed minimal Core responsibilities and V1 capability/execution boundaries.
- Added six candidate V1 domain objects and marked broad domain concepts as future-only.
- Narrowed integration contracts to one bundled GitHub adapter.
- Narrowed security scope to the local operator, credentials, selected GitHub access, untrusted API content, and local evidence/reports.
- Corrected ADR-004 retention language to match ratified policy.
- Updated Auditor traceability, cross-document consistency report, and Stage 1 readiness language.

Knowledge repository `Rayenbouzaien/virgo-knowledge`, branch `main`:
- Updated Dashboard, Execution Strategy, and Virgo Project Map to the Auditor V1 product boundary.
- This vault remains temporary VIRGO-only development/operations memory, not a second product.

## Important commits

Product branch:
- PRD scope alignment: `b8eee3a07d1f36118e2fa145c7840d5f33f80257be6c7c5a443b528eb3fc5ca9`
- System context: `ab5a53fadd04e12f1a80ca52fa1ac29a29348a690152948efe78445cc89e8204`
- Domain model: `52ddf7d7c04fd0e7b6179df47f3e9299c8a871663a38a0dca6c7357c77f508a2`
- Integration contracts: `2f06201399dc37e52639a09f786ba8e84409f58d62ad3f54d2c836d37cbc5e2e`
- Security scope: `f52deff230c12be28551e1029795b6666c9d57e41ad4ba9ab03e4cd05aa1530c`
- README: `ee90fd82f3ba900cff26a9cedb1b8f992ac8fef152fc8bc253c100961a345c10`
- ADR-004: `843c4eeaf0252e33ae9baae76c697779cf78964bd824144c1f2eb1bbccbc61a4`
- Cross-document consistency report: `ef7e7e8367e68901026b0ec052333a739591375b676b0f389ac322b5b8935680`

Knowledge main:
- Dashboard: `f4146956b95bc4104c3e5d48642b7bbf34e8dfec3bc43320a722be6a41633e80`
- Execution strategy: `ef2a073b93e12cac3e81affcdbcf8f5037ae0c9aa800b04d8f83791b9163c095`
- Project map: `71fdf1b859ea9b321fa9b526029e715ddcdd770ba74e67d2dc62b34bc920db94`

## Not done / not authorized

- No application source code or runtime implementation.
- No PR merge, PR closure, or Stage 1 approval.
- No GitHub permission or credential changes.
- No claim that Windows feasibility, credential protection, API permissions, privacy enforcement, or runtime security have been proven.

## Remaining review work

1. Fetch every changed document back and perform a full cross-document consistency pass.
2. Reconcile all PRD requirements and acceptance criteria with the V1 scope; ensure future-only FR-110–FR-118 do not leak into V1 gates.
3. Review all five ADRs against the ratified decision register, including the exact status of proposed versus owner-ratified decisions.
4. Reconcile PR #6 Auditor requirements line-by-line with the revised PRD and integration contract.
5. Validate the six candidate domain objects, their fields/invariants, operation lifecycle, finding semantics, and evidence retention boundary.
6. Complete GitHub endpoint-to-permission mapping and API conformance plan.
7. Close remaining static-document contradictions, then reassess Stage 1 readiness. Keep implementation gated until separate explicit owner approval.


## Second reconciliation pass — 2026-12-22

Additional product-branch corrections:
- PRD v0.4.0 now scopes actors, security, authorization, operation lifecycle, integrations, evidence/retention, failure handling, roadmap, and architecture decisions to Auditor V1.
- PRD architecture decision table now records the V1 disposition for OD-01–OD-14 rather than presenting already-ratified decisions as unresolved alternatives.
- Stage 1 acceptance criteria were narrowed to the local process, six candidate domain objects, read-only scope, and V1 threat model.
- System context now states the V1 Operation Manager → Execution Policy → Auditor → GitHub adapter → Evidence Manager → Report Manager flow and dependency rules.
- Domain model now defines minimum candidate fields/invariants for Operation, Capability, Evidence, Finding, AuditResult, and Report, plus V1 lifecycle/result semantics.
- Integration contract now reflects the owner-ratified GitHub App preference and constrained fine-grained PAT fallback.
- Security architecture's primary component table, trust-boundary diagram, and trust-boundary list now describe the local Windows Auditor V1 rather than future workers/AI/approval systems.
- Stage 1 readiness report was refreshed: full post-revision review and PR #6 traceability remain pending.

Additional product-branch commits:
- PRD V1 security/lifecycle/roadmap/acceptance: `fe6ac846e61bac28efa02c5fbd889dda0f1cf022a07e45abcd24dfeb32f5885b`
- PRD actors/metrics/decision dispositions: `35e6fd03c7dcd8fc39e17323021475ce1cc054eb72cdb4874847d02f67c87052`
- System dependency rules and flow: `eb47c4a82fb87a18945101e5f72d45c3b8ec3f5e3f282bbd200345ab4f670169`
- Six V1 domain object contracts: `08221212bb61d4e0bdf82283e3f37cd00b5153cadd734f9da7199706a1fa7212`
- Integration authentication alignment: `5a627af210f6260d1ddccdb4dc487a67a0673698ca7a8534bd552ed6b0cb1ac4`
- Security trust-boundary diagram: `208973532b17d5402b4176f2a44dc8cec50178468b6476bdd0dd4634417d12fb`
- Stage 1 readiness refresh: `2372d1bddfcf3f0105794339f8c6feebf9e3109d640bdf8faef7f631d4d56c0c`

Additional knowledge-vault commits:
- Root AGENTS scope update: `2fb11335f6ecb0642184e0fe476e0d61e8f117a36cbd90625730a66ba0b03161`
- VIRGO build work item: `18664896066ba64587286f0908b62b7b270caac115850517bef605c6db48fab2`
- V1 roadmap rewrite: `2cd5339d3fb345c8bbd64d28245fd176ac5f7d3885967a2e678a717629809cf3`

## Verification status

- Product branch remains based on main with no behind commits at last compare.
- PR #9 remains open and draft; PR #6 remains open and unmerged.
- Principal edited product documents were fetched back after updates.
- Full post-revision cross-document review, line-by-line Auditor PR #6 mapping, and owner review are still outstanding.


## Owner technology clarification — 2026-12-22

The owner clarified that C# is not preferred. Go, Rust, C++, or other languages are acceptable. Windows is the initial target, but long-term Linux/macOS support should remain feasible. The previous ADR-006 recommendation of C#/.NET 10 LTS is superseded.

Actions completed in `Rayenbouzaien/virgo` on branch `docs/stage-1-product-requirements`:
- ADR-006 revised to v0.3.0: no language selected; comparative Stage 2 feasibility spike required.
- ADR index updated to reflect deliberate deferral.
- Stage 1 approval-readiness report updated so language selection is not a Stage 1 blocker.
- Cross-document consistency report updated to record and resolve the prior technology-direction mismatch.
- Issue #16 changed to technology-neutral architecture/traceability verification.
- Issue #18 changed from a .NET-only POC to a comparative Go/Rust/C++/C#/.NET/Python feasibility spike.
- PR #9 description updated to reflect the owner decision.

The comparative workload must reflect GitHub API-bound inspection of potentially large repositories: pagination, response streaming/parsing, bounded memory/concurrency, rate limits, cancellation, partial-result preservation, local report generation, Windows credential protection, packaging, and future platform CI. No synthetic microbenchmark alone can determine the winner.

This clarification does not close Stage 1. Independent adversarial review and explicit owner approval remain open. No implementation or language selection has been authorized.
