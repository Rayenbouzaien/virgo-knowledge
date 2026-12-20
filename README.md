# VIRGO Knowledge Vault

Private Obsidian workspace for designing, building, operating, and maintaining **VIRGO**.

VIRGO is the engineering operations, repository governance, and CI/CD platform for the 13-project collection. This vault exists only to support the VIRGO product. It is not a separate product and must not become a general workspace for the other projects.

## Open in Obsidian

Clone `Rayenbouzaien/virgo-knowledge` and open the cloned directory as an Obsidian vault.

## Mandatory agent entrypoint

Every AI agent, coding agent, coordinator, and subagent must read root `AGENTS.md` before acting. It routes to the canonical Agent Operating Contract, PStack protocol, Dashboard, and current VIRGO task state.

## Vault map

- `AGENTS.md` — mandatory agent bootstrap and scope boundaries.
- `00 - Home/Agent Operating Contract.md` — authority, context loading, delegation, evidence, and handoff.
- `00 - Home/Dashboard.md` — current VIRGO mission, status, risks, and next action.
- `00 - Home/Execution Strategy and Operating Rules.md` — product strategy and operating constraints.
- `00 - Home/PStack Engineering Protocol.md` — mandatory engineering lifecycle and playbook routing.
- `00 - Home/Virgo Project Map.md` — product capability and architecture map.
- `01 - Roadmap/12-Week Roadmap.md` — outcome-based product development roadmap.
- `02 - GitHub Domains/Domain Map.md` — GitHub and repository engineering capabilities VIRGO must manage.
- `03 - Repository Operations/Repository Audit.md` — project onboarding and repository assessment checklist.
- `04 - Automation and CI-CD/Workflow Catalogue.md` — safe CI/CD design patterns.
- `05 - Security/Security Baseline.md` — security and supply-chain controls.
- `06 - Learning/Official Resources.md` — primary technical documentation.
- `07 - Templates/Repository README Template.md` — reusable documentation template.
- `07 - Architecture/Stage 1 Architecture Arena Decision Baseline.md` — recommended Stage 1 architecture direction and decision register (awaiting owner review).
- `08 - Work Items/` — VIRGO implementation work items.
- `09 - Logs/Index.md` — chronological index of VIRGO software-repository commits; each commit has its own detailed log note.

## Scope rules

1. This vault is dedicated to VIRGO: its requirements, architecture, implementation, engineering procedures, decisions, testing, security, CI/CD, operational evidence, and roadmap.
2. Do not store the other projects' product descriptions, feature roadmaps, source-level notes, or independent work items here.
3. Other projects are VIRGO's target systems, not subprojects owned by VIRGO. Record only the minimum integration profile, constraints, and operational evidence needed for VIRGO to manage a target safely.
4. Never infer a target project's purpose, stack, commands, deployment model, or acceptable risk. Discover and verify them from that project's repository and owner decisions.
5. Keep the full product description and public-facing technical documentation in `Rayenbouzaien/virgo`. This vault stores internal operating knowledge.
6. Preserve historical decisions and evidence; clearly label superseded material rather than treating it as current policy.
7. Apply PStack to engineering work: inspect first, define acceptance criteria, implement minimally, verify, review the diff, and synchronize evidence.
8. Keep `09 - Logs/` synchronized with every commit that changes `Rayenbouzaien/virgo`, including PR-branch commits, merge commits, and post-merge corrections. Each record must contain the full hash, title, change type, summary, changed paths, and merge/branch status.

## Repository boundary

- `virgo` is the actual VIRGO product repository.
- `virgo-knowledge` is its private, temporary development and operational knowledge vault. It is intended to be retired after VIRGO is completed and its necessary operational documentation has been transferred to the product repository.

No other collection project is documented or managed as a separate product in this vault.
