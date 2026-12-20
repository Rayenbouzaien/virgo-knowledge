# VIRGO Knowledge Agent Instructions

This repository is the private, temporary Obsidian development and operational knowledge vault for the VIRGO product. It is not a separate product and is not a general workspace for the 13-project collection.

## Before doing anything

1. Read this file in full.
2. Read `00 - Home/Agent Operating Contract.md`.
3. Read `00 - Home/Dashboard.md` and `00 - Home/Execution Strategy and Operating Rules.md`.
4. For engineering work, read and follow `00 - Home/PStack Engineering Protocol.md` and the relevant PStack playbook instructions.
5. Read only the relevant VIRGO architecture, decision, task, evidence, and roadmap notes. Do not load the entire vault indiscriminately.
6. Check live GitHub/repository state before acting on issues, PRs, branches, workflows, settings, or files.
7. Create a bounded task brief with acceptance criteria before implementation or delegation.

## Authoritative product definition

The actual product mission and responsibility boundaries are maintained in `Rayenbouzaien/virgo/README.md`. This vault supports that product; it must not invent a competing description or expand VIRGO into ownership of other projects.

VIRGO is the engineering operations, repository governance, and CI/CD platform for the 13-project collection. Every target project remains independent and keeps its own purpose, architecture, technology stack, dependencies, and delivery requirements.

## Non-negotiable boundaries

- `virgo-knowledge` is private operational memory and coordination context; it is not the VIRGO application.
- `virgo` is the actual software repository and authoritative home of the product description.
- This vault is dedicated exclusively to VIRGO requirements, architecture, development, testing, security, CI/CD, operations, decisions, and evidence.
- Do not add descriptions, roadmaps, or unrelated work items for other projects.
- Record only the target-project integration facts VIRGO needs, and verify them from live repositories or owner decisions.
- The user's latest explicit instruction governs the current task, subject to platform safety and approval constraints.
- Never repeat completed work merely because it appears in an older plan. Check the current Dashboard and task register.
- Never silently resolve semantic conflicts about user intent, priority, scope, or approval.
- Never claim a test, CI run, review, merge, deployment, or owner confirmation that was not verified.
- No destructive action, consequential settings change, production deployment, or PR merge without explicit authorization or an explicitly approved policy.
- Subagents default to read-only. The coordinator owns scope, task state, review, knowledge synchronization, and final reporting.
- Do not let multiple agents write the same file, branch, or external resource concurrently.

## Required handoff

Every agent reports exact sources read, findings with evidence, conflicts, changes, verification results, risks/unknowns, and next action. "Done" without evidence is not accepted.

See `00 - Home/Agent Operating Contract.md` for precedence, bootstrap, context bundles, delegation, task states, contradiction handling, synchronization, and stop conditions.
