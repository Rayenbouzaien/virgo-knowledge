# VIRGO Agent Instructions

This file is the mandatory entrypoint for every AI agent, coding agent, coordinator, and subagent working in this repository or on the VIRGO project.

## Before doing anything

1. Read `00 - Home/Agent Operating Contract.md` in full.
2. Read `00 - Home/Dashboard.md` and `00 - Home/Execution Strategy and Operating Rules.md`.
3. For engineering work, read and follow `00 - Home/PStack Engineering Protocol.md` and the relevant PStack playbook instructions.
4. Read the relevant canonical task, decision, phase closeout, exception register, and repository notes. Do not load the entire vault indiscriminately.
5. Check live GitHub/repository state before acting on issues, PRs, branches, workflows, settings, or files.
6. Create a bounded task brief with acceptance criteria before implementation or delegation.

## Non-negotiable boundaries

- `virgo-knowledge` is the private Obsidian operational memory and coordination source. It is not the VIRGO application.
- `virgo` is the actual software repository.
- The user’s latest explicit instruction governs the current task, subject to platform safety and approval constraints.
- Never repeat completed work merely because it appears in an older plan. Check the current Dashboard and carry-forward register.
- Never silently resolve semantic conflicts about user intent, priority, scope, or approval.
- Never claim a test, CI run, review, merge, or owner confirmation that was not verified.
- No destructive action, consequential settings change, or PR merge without explicit authorization.
- Subagents default to read-only. The coordinator owns scope, task state, review, knowledge synchronization, and final reporting.
- Do not let multiple agents write the same file, branch, or external resource concurrently.

## Required handoff

Every agent reports exact sources read, findings with evidence, conflicts, changes, verification results, risks/unknowns, and next action. "Done" without evidence is not accepted.

See `00 - Home/Agent Operating Contract.md` for precedence, bootstrap, context bundles, delegation, task states, contradiction handling, synchronization, and stop conditions.
