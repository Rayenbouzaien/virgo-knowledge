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
