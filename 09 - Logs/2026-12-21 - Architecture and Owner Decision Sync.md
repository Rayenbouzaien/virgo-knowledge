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
- Architecture proposal: PR #9, branch `docs/stage-1-product-requirements` (check live status/head before relying on it).
- Latest product-main commit independently observed during this synchronization: `4392434cdc75f239e4b5e93bc82cd7f79d78c0452b11f6e834e3a12c363ba5d1` — `docs: clarify security disclosure for private repository`.
- Architecture PR branch head previously observed in project state: `24e30df9f9eda3619d5a365a4e001f386faeceb81cef2853c7143c73535ddcfd`. This is a prior observation, not revalidated in this log; recheck before use.

### Knowledge repository

- Repository: `Rayenbouzaien/virgo-knowledge`
- Branch: `main`
- This synchronization updated:
  - `README.md`
  - `AGENTS.md`
  - `00 - Home/Dashboard.md`
  - `00 - Home/Execution Strategy and Operating Rules.md`
  - `00 - Home/Virgo Project Map.md`
  - Added this operational log.

## Verification

- Fetched the three updated core notes back from GitHub and checked their contents.
- Fetched the updated README and root AGENTS file after their updates.
- Product PRD and Stage 1 readiness report were inspected as source context.
- No product code was implemented.
- No PR was merged and no Stage 1 approval was inferred.

## Remaining work

- Continue the Core architecture discussion: module responsibilities, dependency direction, domain entities, operation lifecycle, capability/adapter contracts, partial-failure semantics, persistence, and testability.
- Record architecture choices as proposed until explicitly ratified.
- Keep Stage 1 implementation gate closed until separate owner approval.
- Revalidate PR #9 and its branch head before further product-repository changes.
