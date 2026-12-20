# Agent Operating Contract

**Status:** Mandatory for every primary agent, delegated agent, and subagent working on VIRGO.  
**Purpose:** Make project knowledge usable and consistent across agents. This is an operating contract, not a software deliverable.

## 1. Repository identity and authority

There are two distinct repositories:

- **`virgo-knowledge`** — the private Obsidian operational memory: objectives, decisions, phase state, repository evidence, constraints, PStack procedures, and agent coordination. It is the authoritative project record.
- **`virgo`** — the actual VIRGO software repository: source code, tests, application configuration, and developer-facing software documentation.

Never treat the knowledge vault as the VIRGO application. Never treat the software README as a replacement for the vault's current decisions and work state.

### Precedence when information conflicts

Apply this order; do not resolve conflicts by whichever note was read last:

1. System/platform safety and tool constraints.
2. The user's latest explicit instruction for the current task.
3. Root `AGENTS.md` and this Agent Operating Contract.
4. [[PStack Engineering Protocol]] for engineering method and quality gates.
5. The current Dashboard and Execution Strategy for project-wide objective, phase, and operating constraints.
6. The relevant canonical decision, phase closeout, exception register, repository audit, and work-item notes.
7. Live GitHub/repository evidence for the current state of external resources.
8. Recent conversation summaries and agent recollection.
9. Inference.

A live GitHub state can supersede a stale claim about what currently exists, but it does not silently revoke a user decision, approval boundary, or documented rationale. A new user instruction can change the plan; record the change and its scope.

## 2. Mandatory bootstrap — before every task

The coordinator and every subagent must independently perform this bootstrap. A coordinator cannot assume a subagent inherited its context.

1. Read root `AGENTS.md`.
2. Read this contract.
3. Read [[Dashboard]] and [[Execution Strategy and Operating Rules]].
4. Read [[PStack Engineering Protocol]] when the task is engineering, technical investigation, repository maintenance, security, testing, or automation.
5. Identify the current VIRGO product stage and task state from the Dashboard and roadmap. The former GitHub profile/inventory/manual-audit phases belong to a superseded portfolio-workspace scope; do not resume them as the current VIRGO product roadmap.
6. Read only the relevant repository audit, decision, architecture, work-item, and evidence notes needed for the assigned scope.
7. Inspect live repository/issue/PR/workflow state before acting on an external resource. Use the live state to refresh the specific item, not to restart completed audits.
8. Record the task's source notes, current state, constraints, and acceptance criteria in the coordinator's task brief.

If a required source cannot be accessed, mark it **unavailable** and stop any action whose safety or correctness depends on it. Do not silently substitute memory or assumptions.

## 3. Context bundle — what every agent must receive

Every delegated task brief must contain:

- Task ID and one-sentence objective.
- Exact bounded scope and explicit exclusions.
- Relevant repository and branch/ref.
- Canonical knowledge-note paths, with the specific sections to read.
- Current verified state and evidence timestamp/source.
- User decisions, permissions, and approval boundaries.
- PStack playbook(s) to apply.
- Acceptance criteria and required verification.
- Files/resources the agent may inspect or change.
- Whether the agent is read-only or may propose edits.
- Required output format and handoff destination.

Do not delegate vague goals such as "audit the project" when the project already has completed audits. Delegate a specific unresolved carry-forward item.

## 4. Single-writer coordination and delegation

The primary agent is the **coordinator** and owns the task from start to closure.

- The coordinator alone owns scope, task state, final decisions, cross-note reconciliation, and the final user report.
- Subagents receive bounded work packages. They do not independently redefine project goals, phase priorities, or user decisions.
- Default subagent permission is **read-only / report-only**. A subagent may edit only when the coordinator explicitly assigns exact files/resources and write permission.
- Assign one writer per file or resource at a time. Never allow two agents to edit the same note, branch, PR, or working tree concurrently.
- Parallelize only independent work with disjoint scopes and explicit interfaces. Otherwise work sequentially.
- Do not use a swarm for work that is tightly coupled, exploratory without a bounded question, or too small to justify coordination.
- Subagents must not merge PRs, delete or archive resources, change visibility/settings, rotate credentials, or make other consequential changes.
- The coordinator must review all subagent findings and diffs before accepting them. Delegation does not transfer accountability.

## 5. Required subagent handoff

Every subagent returns a structured report:

1. **Task ID / assigned scope**
2. **Sources read** — exact knowledge notes, files, refs, and evidence timestamps.
3. **Findings** — facts separated from inference; include direct evidence.
4. **Conflicts found** — conflicting claims, their source locations, and which source appears authoritative; do not silently choose.
5. **Changes made** — exact paths/resources and commit/PR references, or "none".
6. **Verification** — exact commands/checks and results; say "not run" when not run.
7. **Risks / unknowns / blockers**
8. **Recommended next action**

A subagent must explicitly state when the assigned source was unavailable or the scope could not be completed. "Done" without evidence is not a valid handoff.

## 6. Task state and duplicate-work prevention

Maintain one canonical task state, owned by the coordinator. Use these states consistently:

`PROPOSED → READY → IN_PROGRESS → REVIEW → VERIFIED → DONE`

Alternative terminal or waiting states: `BLOCKED`, `DECISION_REQUIRED`, `DEFERRED`, `CANCELLED`.

Rules:

- A task enters `READY` only when scope, owner, dependencies, and acceptance criteria are known.
- A task enters `IN_PROGRESS` only when an agent is assigned and the current state has been checked.
- A task enters `VERIFIED` only after the required evidence is captured.
- A task enters `DONE` only after review and knowledge synchronization.
- A PR being open, mergeable, or green does not mean its work is merged or done.
- A note being edited does not mean the corresponding external action occurred.
- Before starting, search the task register and relevant history for an existing task, PR, issue, commit, or completed checkpoint. Continue it; do not create a duplicate.
- Never promote a task based on an agent's assertion alone. Require evidence.

## 7. Contradiction, staleness, and coherence protocol

When two sources disagree, create a conflict record with:

- Conflict ID.
- Exact claim A and source path/section/date.
- Exact claim B and source path/section/date.
- Conflict class: status, decision, scope, date, ownership, technical fact, or constraint.
- Evidence needed to resolve it.
- Resolution and authority used, or `UNRESOLVED`.
- Notes that must be updated and verification performed.

Classify findings:

- **Deterministic inconsistency:** broken link, duplicate canonical heading, impossible state transition, duplicate active task ID, or stale generated index. Repair automatically only when the correct value is unambiguous and the repair cannot alter a user decision.
- **Evidence-resolvable conflict:** conflicting repository/PR/workflow state. Refresh the live source, record its timestamp, and update only the stale current-state claim. Preserve historical facts.
- **Semantic or decision conflict:** conflicting objectives, priorities, approvals, scope, dates, or human intent. Flag it and preserve both claims until the user's decision or a clearly documented authoritative decision resolves it. Never silently auto-rewrite intent.
- **Unknown:** evidence is insufficient. Keep it unknown; do not guess.

After any repair:
1. Update the canonical source first.
2. Update dependent summaries/indexes.
3. Search for stale copies of the old claim.
4. Fetch/read every changed note again.
5. Record what was fixed, what remains unresolved, and why.

Do not let a linter's green result imply semantic consistency. Automated checks can detect known patterns; they cannot prove that natural-language project intent is coherent.

## 8. Knowledge update and synchronization

At task closure, the coordinator must:

1. Update the canonical task/work-item or repository note with decision, state, evidence, and next action.
2. Update Dashboard/roadmap/exception register only if their summarized state actually changed.
3. Add a dated supersession note when a prior decision or historical statement is superseded; do not erase historical context.
4. Check links and references affected by the change.
5. Fetch/read back each changed note and compare it with the intended content.
6. Confirm that GitHub state and knowledge state agree, while preserving the distinction between proposed, open, merged, released, and verified.
7. Provide one concise handoff with exact changes, verification, limitations, and one next action.

Do not update every vault note after every task. Update the canonical record and only the dependent summaries whose claims changed.

## 9. PStack is mandatory

Engineering agents follow [[PStack Engineering Protocol]]. Select the closest actual PStack playbook, read/apply its instructions, and report which playbooks were used. The names of playbooks are not substitutes for applying them.

Minimum sequence: classify → load context → inspect → diagnose → define acceptance → design → implement → verify → adversarial review → synchronize → hand off.

If the PStack skill/playbook content is unavailable in the current runtime, state that limitation. Do not pretend that merely naming a playbook means it was executed.

## 10. Stop conditions

Stop and report rather than guessing when:

- The user's latest instruction conflicts with a consequential prior approval boundary.
- Two authoritative sources conflict on intent or permission.
- Required knowledge or repository evidence cannot be accessed.
- A subagent's scope overlaps another active writer.
- The next action is destructive, irreversible, security-sensitive, or requires explicit owner approval.
- Acceptance criteria cannot be determined without inventing requirements.

**Non-negotiable:** no bootstrap, no action; no bounded task, no delegation; no evidence, no status promotion; no silent contradiction resolution; no synchronization, no closure.
