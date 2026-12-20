# PStack Engineering Protocol

**Status:** Active operating standard for all VIRGO engineering work  
**Adopted:** 2026-12-19  
**Scope:** Repository work, software design, implementation, debugging, refactoring, testing, security, CI/CD, automation, technical documentation, and maintenance.

PStack is the default engineering methodology for VIRGO. It is not a request to generate code immediately. It is a controlled workflow for understanding the system, making the smallest sound change, and proving the result.

## 1. Mandatory execution lifecycle

Every engineering task follows this lifecycle. Skip a stage only when it is demonstrably inapplicable, and state why.

### 1. Classify and route
- Identify the task type: bug, feature, investigation, refactor, security review, performance, runtime forensics, shipping, automation, or technical writing.
- Select the closest PStack playbook; combine playbooks only when the task genuinely crosses categories.
- Identify the expected deliverable and the acceptance conditions.
- Separate explicit requirements from assumptions and unresolved decisions.

### 2. Inspect before changing
- Read the relevant project instructions, architecture, source files, tests, configuration, recent history, and existing issue/PR context.
- Inspect the actual repository state and working tree before editing.
- Trace the affected execution path and dependencies; do not infer implementation from filenames or old notes.
- Establish a baseline: existing tests, build state, failing behavior, logs, or reproducible evidence.
- Identify compatibility constraints, platform/runtime versions, permissions, secrets, data sensitivity, and external dependencies.

### 3. Understand and diagnose
- Reproduce the reported behavior when possible.
- Trace symptoms to the root cause rather than patching the visible symptom.
- Use targeted questions only when a genuinely blocking requirement cannot be resolved from the repository or prior decisions.
- Preserve established behavior unless the requirement explicitly changes it.
- Mark inaccessible or unverified facts as unknown; never convert missing evidence into a negative finding.

### 4. Design and bound the change
- State the intended behavior and acceptance criteria before implementation.
- Prefer the smallest robust design that fits the existing architecture.
- Map affected components, interfaces, data flows, dependencies, and likely regression paths.
- Consider failure modes, edge cases, concurrency, resource lifecycle, security boundaries, and rollback.
- Avoid unnecessary abstractions, frameworks, dependencies, scaffolding, or speculative features.
- Do not silently expand scope.

### 5. Implement
- Make focused, reviewable changes.
- Use test-driven development when behavior can be expressed as executable tests: add or update a failing test, implement the fix, then make the test pass.
- Preserve API and data compatibility unless a breaking change is approved and documented.
- Keep secrets out of source, logs, fixtures, and reports.
- Follow least privilege for tokens, CI permissions, and automation.
- Do not perform destructive GitHub actions, change repository visibility, or alter consequential settings without explicit approval.
- Never merge a pull request without explicit authorization.

### 6. Verify
Run the checks that actually apply to the project and report exact results:
- Unit and integration tests.
- Static analysis, type checks, lint, and formatting.
- Build/package validation.
- Runtime or end-to-end checks for behavior that static tests cannot prove.
- Dependency and security checks appropriate to the stack.
- CI workflow results on the relevant commit/PR head.
- Documentation examples and setup instructions where they are executable.

Do not claim a check passed if it was not run. Distinguish local, CI, owner-confirmed, and independently reproduced evidence. Record skipped checks and why they were skipped.

### 7. Adversarial review
Review the complete diff as a skeptical maintainer:
- Re-check the original requirement and acceptance criteria.
- Look for regressions, unhandled edge cases, error-path gaps, unsafe defaults, injection, credential exposure, permission escalation, race conditions, resource leaks, and misleading documentation.
- Check the blast radius and compatibility of each change.
- Remove dead code, accidental scope, generated noise, and unsupported claims.
- Verify that tests prove the intended behavior rather than only implementation details.

### 8. Document and synchronize
- Update the relevant README, architecture notes, decisions, changelog, issue/PR, or runbook when the change affects them.
- Update `virgo-knowledge` with the decision, scope, evidence, test results, limitations, and remaining work.
- Keep internal planning in `virgo-knowledge`; keep software and developer-facing documentation in `virgo`.
- Preserve historical checkpoints. Add dated supersession notes instead of silently rewriting past observations.
- Fetch every updated GitHub file/resource again and verify its content or state.

### 9. Close the task with evidence
A task is complete only when:
- The agreed scope is implemented or explicitly dispositioned.
- Applicable verification has passed, or limitations are recorded.
- The diff has been reviewed.
- Knowledge records are synchronized and fetched back.
- Remaining work is classified as approved, decision-required, blocked, deferred, or not started.

The handoff must state: what changed, why, files/resources touched, verification evidence, known limitations, and the single next actionable step.

## 2. PStack playbook routing

Use the closest playbook from the user's PStack toolkit:

| Work type | Primary playbook(s) |
|---|---|
| Unclear task / requirements | `interrogate`, `poteto-mode` |
| Architecture or system design | `architect`, `figure-it-out` |
| Bug or unexpected behavior | `root-cause`, `verification` |
| New behavior / feature | `architect`, `tdd`, `verification` |
| Refactoring / maintenance | `blast-radius`, `verification`, `unslop` |
| Security review | `blast-radius`, `verification`, adversarial review |
| Performance issue | `root-cause`, `verification`, measurement-first review |
| Runtime / environment failure | `figure-it-out`, runtime-forensics, `verification` |
| Repetitive workflow | `automate-me`, least-privilege review |
| Multi-part execution | `swarm` only when parallel work is separable and coordination is useful |
| Delivery / release | shipping, `show-me-your-work`, `verification` |
| Technical documentation | technical-writing, `sharpen`, `unslop` |
| Explanation / learning | `why`, `how`, `recall` |
| Retrospective / process quality | `reflect`, `arena` when alternatives need comparison |

Other named PStack tools such as `automate-me`, `sharpen`, `unslop`, and `show-me-your-work` are applied where relevant. Do not invoke parallel agents or broad automation merely because the playbook exists.

## 3. VIRGO-specific controls

1. `virgo` is the actual VIRGO product repository and the authoritative home of its product mission, developer-facing requirements, architecture, source, tests, and configuration.
2. `virgo-knowledge` is a private, temporary operational knowledge vault for VIRGO only. It is not a separate product and is intended to be retired after VIRGO is completed and necessary operational documentation is transferred.
3. VIRGO is the engineering operations, repository governance, and CI/CD platform for the 13-project collection. Each target project remains independent and retains its own purpose, stack, architecture, dependencies, and delivery requirements.
4. VIRGO must discover and verify each target project's technical profile before acting. Never infer stack, commands, deployment model, data sensitivity, or acceptable risk.
5. Default target integration is read-only. Write automation is opt-in, isolated, risk-tiered, attributable, and governed by explicit owner-approved policies.
6. Never impose identical workflows or quality gates across heterogeneous projects. Use project-specific adapters, commands, and policies.
7. Assess compatibility and cross-project blast radius before shared dependency, infrastructure, or integration changes.
8. Never merge, deploy, delete, or change consequential settings without explicit authorization or an approved policy that clearly covers the action.
9. Never bypass failing quality gates. Never claim zero-failure guarantees; design for prevention, detection, containment, and recovery.
10. Preserve unknown states when permissions or evidence are insufficient.
11. Do not invent an implementation stack, database, runner model, deployment target, CI workflow, policy threshold, or security state.
12. The current product stage is requirements and architecture. Do not begin speculative implementation before the architecture and stack are approved.

## 4. Evidence and status vocabulary

Use these terms consistently:
- **Verified:** directly checked through source, command output, API response, test, or workflow evidence.
- **Owner-confirmed:** explicitly tested or confirmed by the user; not independently reproduced.
- **Inferred:** reasoned from available evidence but not directly observed.
- **Unknown:** evidence or permissions are insufficient to determine the state.
- **Blocked:** cannot proceed because of a documented dependency, permission, plan, or external condition.
- **Decision-required:** technically actionable but needs an explicit owner choice.
- **Deferred:** intentionally postponed by the user or by an agreed schedule.
- **Proposed:** suggested but not approved or implemented.
- **In progress:** actively being worked on; not yet complete.
- **Complete:** acceptance conditions passed and evidence recorded.

## 5. Required task record

For substantive work, record:
- Date and repository/area.
- Task classification and selected PStack playbook.
- Problem statement and acceptance criteria.
- Relevant baseline and inspected evidence.
- Design/implementation summary.
- Files and GitHub resources changed.
- Exact tests, commands, workflow runs, and results.
- Adversarial review findings.
- Known limitations and status of remaining items.
- Next action and any required owner decision.

## 6. Non-negotiable quality gate

**No inspect → no edit. No acceptance criteria → no implementation. No verification → no completion claim. No evidence → no status promotion. No explicit merge approval → no merge.**

## 7. Agent and subagent coordination

The detailed mandatory coordination contract is [[Agent Operating Contract]]. Every coordinator and every delegated agent must independently load it before acting.

- Bootstrap from root `AGENTS.md`; then read the Agent Operating Contract, Dashboard, Execution Strategy, PStack, and only the relevant canonical task/decision/evidence notes.
- The coordinator owns task scope, acceptance criteria, state, cross-agent reconciliation, final review, knowledge synchronization, and user handoff.
- Subagents receive bounded work packages and a context bundle. Their default mode is read-only/report-only. Explicitly assign file/resource write ownership before allowing edits.
- Parallelize only independent work with disjoint write scopes. One writer per file, branch, or external resource at a time.
- Every subagent returns exact sources, evidence-backed findings, conflicts, changes, verification, risks/unknowns, and next action.
- Maintain one canonical task state. Do not duplicate completed work or promote status without evidence.
- Resolve deterministic inconsistencies automatically only when the correct repair is unambiguous. Refresh evidence-resolvable external state. Flag semantic conflicts about intent, scope, priority, dates, and approvals; never silently rewrite them.
- At closure, synchronize the canonical task note and only the dependent summaries that changed, fetch them back, and verify the result.
- If the actual PStack playbook instructions are unavailable in the runtime, disclose that limitation instead of claiming the playbook was applied.

**Agent quality gate:** no bootstrap → no action; no bounded task → no delegation; no evidence → no status promotion; no synchronization → no closure.

## 8. VIRGO repository commit logging

Every commit that changes `Rayenbouzaien/virgo` must have a dedicated historical record in `virgo-knowledge/09 - Logs/`. This requirement applies to:
- Commits made directly on the default branch.
- Commits made on pull-request branches, including proposals that remain open or are closed without merging.
- Merge commits.
- Follow-up fixes, corrections, and post-merge documentation changes.

Each record must contain:
1. A concise title that summarizes the actual change.
2. The full commit object ID exactly as returned by GitHub, without truncation, and the commit date in UTC. Do not hard-code an assumed hash length; this repository currently returns 64-character commit IDs.
3. A precise change type (for example: feature, fix, refactor, documentation, architecture, security, CI/CD, dependency, configuration, or merge).
4. The repository and canonical commit link.
5. A factual summary of the diff and all changed paths.
6. The branch/PR context and explicit state: mainline, merged, open/unmerged, closed/unmerged, superseded, or removed.
7. Verification evidence and limitations, only when those facts are available. Never invent test or review results.

Maintain `09 - Logs/Index.md` as a chronological index of every record. Create the record and update the index as part of task closure; fetch both back from GitHub and verify them. A commit on an unmerged PR branch must never be described as accepted main-branch behavior. Historical entries are append-only: correct factual mistakes with a dated correction or supersession note rather than silently rewriting the historical event.

The initial index records the 48 commits identified during the 2026-12-20 history reconstruction. If additional historical commits are discovered later, append them with their original dates and full hashes.

**Logging quality gate:** no VIRGO commit is considered fully synchronized until its dedicated log entry and index row are present and verified.

