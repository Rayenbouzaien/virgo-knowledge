# VIRGO Knowledge Agent Instructions

This repository is the private, temporary Obsidian development and operational knowledge vault for the VIRGO product. It is not a separate product and is not a general workspace for the wider project collection.

## Before doing anything

1. Read this file in full.
2. Read `00 - Home/Agent Operating Contract.md`.
3. Read `00 - Home/Dashboard.md` and `00 - Home/Execution Strategy and Operating Rules.md`.
4. For engineering work, read and follow `00 - Home/PStack Engineering Protocol.md` and the relevant PStack playbook instructions.
5. Read only relevant VIRGO architecture, decision, task, evidence, and roadmap notes.
6. Check live GitHub/repository state before acting on issues, PRs, branches, workflows, settings, or files.
7. Create a bounded task brief with acceptance criteria before implementation or delegation.

## Authoritative product definition

The actual product is maintained in `Rayenbouzaien/virgo`. This vault supports that product; it must not invent a competing product definition or expand VIRGO into ownership of other projects.

- `virgo` is the actual VIRGO software/product repository.
- `virgo-knowledge` is temporary internal development and operational memory.
- Keep this vault exclusively about VIRGO. Other repositories appear only as target systems where verified integration profiles and operational evidence are necessary.

## Current architecture and authorization constraints

The Dashboard is the canonical current status. As of 2026-12-22:

- The owner ratified local-first Windows deployment for one operator, local CLI first, 30-day operational-log retention, 90-day report/evidence-metadata retention, minimal local reports, read-only inspection of explicitly selected private repositories, GitHub App preferred with constrained fine-grained PAT fallback, and operator-initiated export.
- The owner confirmed incremental delivery: establish core, add one capability slice, test, validate through CI, integrate, then repeat.
- The current architecture proposal is not fully approved. A local modular monolith is a recommendation; detailed module boundaries and contracts remain under discussion.
- Stage 1 requires separate explicit owner approval. No implementation is authorized before that approval.
- VIRGO V1 is a local-first Windows GitHub repository auditor for one operator. It uses a local CLI, explicitly selected repositories, one bundled first-party GitHub adapter, deterministic checks, and local Markdown/JSON reports. Auditor V1 is read-only GitHub API repository-state inspection. No target mutation, workflow dispatch, target-code execution, local source scan, project test execution, source-code analysis, or AI-authorized privileged action.
- The V1 Core proposal is intentionally minimal: Operation Manager, Capability Contract, Execution Policy, Evidence Manager, and Report Manager; six candidate domain objects are Operation, Capability, Evidence, Finding, AuditResult, and Report. These remain proposed until Stage 1 approval.
- CI initially validates VIRGO's own source/tests/build; it must not dispatch target repository workflows. CI does not itself authorize CD or deployment.
- Hosting, multi-user operation, augmentation, and deployment topology are future decisions.

These constraints do not prove technical feasibility or security. Preserve open evidence gates and do not silently promote proposed architecture to approved design.

## Non-negotiable boundaries

- The user's latest explicit instruction governs the current task, subject to platform safety and approval constraints.
- Never repeat completed work merely because it appears in an older plan. Check the current Dashboard and task register.
- Never silently resolve semantic conflicts about user intent, priority, scope, or approval.
- Never claim a test, CI run, review, merge, deployment, or owner confirmation that was not verified.
- No destructive action, consequential settings change, production deployment, or PR merge without explicit authorization or an explicitly approved policy.
- Subagents default to read-only. The coordinator owns scope, task state, review, knowledge synchronization, and final reporting.
- Do not let multiple agents write the same file, branch, or external resource concurrently.
- Keep secrets and sensitive target data out of source, logs, reports, and this vault.
- Preserve unknown, unavailable, missing, and not-applicable as distinct states.

## Operational logs

Record meaningful VIRGO changes under `09 - Logs/`. Each entry must include:
- Date and concise title.
- Summary of what changed and why.
- Change type (for example: architecture, requirements, security, implementation, test, CI, operations, or documentation).
- Affected repository and branch/PR when known.
- Exact commit hash(es) when verified; do not invent hashes.
- Verification performed and remaining limitations.

Logs are chronological evidence, not a replacement for the canonical Dashboard, architecture decisions, or work-item state.

## Required handoff

Every agent reports exact sources read, findings with evidence, conflicts, changes, verification results, risks/unknowns, and next action. "Done" without evidence is not accepted.

See `00 - Home/Agent Operating Contract.md` for precedence, bootstrap, context bundles, delegation, task states, contradiction handling, synchronization, and stop conditions.
