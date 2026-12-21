# 2026-12-21 — Architecture and owner-decision synchronization

## Summary

Synchronized the internal VIRGO knowledge vault with the current Stage 1 architecture discussion and the owner's ratified V1 constraints. Updated the Dashboard, execution strategy, capability map, root agent instructions, and vault index.

## Change type

- Architecture
- Requirements and product scope
- Operating policy
- Documentation / knowledge synchronization

## Owner decisions represented

- Local-first Windows deployment for one operator; hosted and multi-user operation deferred.
- Local CLI first.
- 30-day operational-log retention and 90-day generated-report/evidence-metadata retention.
- Raw payload retention is not the default.
- Read-only inspection of explicitly selected private repositories; minimal local reports.
- GitHub App preferred; constrained fine-grained PAT fallback; GitHub CLI for diagnostics/bootstrap rather than V1 runtime identity.
- Operator-initiated report export; exported/backed-up copies are outside VIRGO deletion control.
- Incremental engineering cadence: core → capability slice → automated tests → CI validation → review/integration → next capability.
- CI validates VIRGO itself and does not dispatch workflows in target repositories.

## Architecture status

- Local modular monolith remains a recommendation, not an approved detailed component design.
- Core module boundaries, dependency rules, domain types, lifecycle states, persistence boundaries, and adapter/capability contracts remain under discussion.
- Stage 1 approval remains pending and implementation is not authorized.
- Auditor V1 remains read-only GitHub API repository-state inspection; target mutation, workflow dispatch, target-code execution, local source scanning, project test execution, source-code analysis, and AI-authorized privileged actions remain excluded.
- Windows feasibility, runtime/credential assessment, API permission sufficiency, privacy enforcement, retention/deletion/export tests, and conformance evidence remain open.

## Affected repositories and references

### VIRGO product repository

- Repository: `Rayenbouzaien/virgo`
- PR #9: `docs/stage-1-product-requirements`; live PR search at synchronization time confirmed it remains open and draft.
- PR #6: legacy read-only Auditor requirements; live PR search at synchronization time confirmed it remains open and unmerged.
- Latest product-main commit independently observed during this synchronization: `4392434cdc75f239e4b5e93bc82cd7f79d78c0452b11f6e834e3a12c363ba5d1` — `docs: clarify security disclosure for private repository`.
- Architecture PR branch head previously observed in project state: `24e30df9f9eda3619d5a365a4e001f386faeceb81cef2853c7143c73535ddcfd`. This is a prior observation, not revalidated in this log; recheck before use.

### Knowledge repository

- Repository: `Rayenbouzaien/virgo-knowledge`
- Branch: `main`
- Commits created by this synchronization:
  - Dashboard: `44bf0a2c64ec1bd0634efd15da88e464adae47ccfbdfa98dcc7cb3b95244de1b`
  - Execution strategy: `9ce623c424965565b59269f1f458c00e3096de44a70b5d0bb2162e996548b148`
  - Project/capability map: `527907795e97dbe1ec5f15bccf4474baa7ee8f2ccdc2668c458ba08528582961`
  - Vault README/index: `13b9d0b3398ddef36e4864ea4f6ec1e396227f542b99fda88d6be81650134cdb`
  - Root agent instructions: `3c4c89e6467fd0a1e20754cb9b3a973585b04535126c0f861417bc2585118a6e`
  - This log's initial creation: `cd4e9bf303cdb12643cdcb1c16a8cc3679579dd70c9550334048d733867008e5`
  - This log's commit-reference correction: recorded by the commit that updates this file.

## Verification

- Fetched the updated Dashboard, execution strategy, project map, README, and root AGENTS file back from GitHub.
- Fetched this log back after creation and verified its content.
- Inspected the product PRD and Stage 1 readiness report as source context.
- Live PR search confirmed PR #9 remains open/draft and PR #6 remains open.
- No product code was implemented.
- No PR was merged and no Stage 1 approval was inferred.

## Remaining work

- Continue the Core architecture discussion: module responsibilities, dependency direction, domain entities, operation lifecycle, capability/adapter contracts, partial-failure semantics, persistence, and testability.
- Record architecture choices as proposed until explicitly ratified.
- Keep Stage 1 implementation gate closed until separate owner approval.
- Revalidate PR #9 and its branch head before further product-repository changes.
