# Virgo — Execution Strategy and Operating Rules

## Primary objective

Virgo is a long-term, practical program for improving the user's real GitHub presence, repositories, engineering practices, and mastery of GitHub. The purpose is not merely to build an auditing tool or collect documentation about GitHub features.

The work must improve the user's actual GitHub account and repositories, with changes verified through repository state, settings, workflow runs, tests, releases, or other concrete evidence.

## Two connected workstreams

### A. GitHub account and repository improvement — primary workstream

This is the first priority.

1. Review the current GitHub profile and account presentation.
2. Create or improve the personalized GitHub profile README.
3. Review the user's repositories and build a complete inventory.
4. Manually assess repositories using the repository audit checklist.
5. Classify repositories and agree on actions:
   - **Keep:** healthy or strategically useful; maintain it.
   - **Improve:** worth keeping but needs specific remediation.
   - **Archive:** preserve completed, obsolete, or inactive work that should no longer be maintained.
   - **Delete:** only when clearly unnecessary and only after explicit user approval.
6. Improve selected repositories: documentation, project structure, setup instructions, license decisions, tests, and maintenance practices.
7. Establish consistent repository standards and workflows.
8. Configure and verify account and repository security controls.
9. Apply GitHub collaboration, automation, delivery, and publishing capabilities to real repositories.
10. Review progress and repeat the audit.

No repository may be deleted, archived, made public/private, or substantially rewritten without first examining it and obtaining the user's approval for that action.

### B. Virgo software and automation — supporting workstream

Software tools are built when they solve a demonstrated problem in the primary workstream.

The GitHub Repository Auditor is a later supporting deliverable. It may automate selected checks after the manual audit process and rule definitions have been validated against the user's actual repositories.

It is not the first task and must not displace profile improvement, repository inventory, manual review, and cleanup.

## Execution phases

| Phase | Focus | Expected outcome |
|---|---|---|
| 1 | GitHub profile | Accurate professional presentation and personalized profile README |
| 2 | Repository inventory and manual audit | Complete inventory and evidence-based assessment |
| 3 | Repository cleanup and prioritization | Approved cleanup actions; select a flagship repository |
| 4 | Repository standards | Consistent documentation, license decisions, templates, labels, and contribution guidance where appropriate |
| 5 | Security baseline | Account and repository security controls reviewed, configured where available, and verified |
| 6 | Git and collaboration workflow | Branching, commits, pull requests, reviews, Issues, and Projects practiced on real work |
| 7 | CI/CD and engineering quality | Tests, linting, quality gates, and GitHub Actions applied to suitable repositories |
| 8 | Delivery and publishing | Releases, versioning, packages, Pages, and documentation publishing where useful |
| 9 | GitHub automation | CLI, REST/GraphQL API, and repeatable automation tasks |
| 10 | Repository Auditor | Build and test an evidence-based auditor using the manual audit experience |
| 11 | Advanced GitHub and open source | Apps, webhooks, contribution workflows, and advanced repository management |
| 12 | Continuous review | Re-audit repositories, verify improvements, and update the learning plan |

The phases are outcome-driven, not fixed calendar deadlines. Their order may be adjusted only when a real dependency justifies it.

## Operating rules for the assistant

These rules are mandatory for all Virgo work:

1. **Obsidian is the project memory and source of truth.** Consult the relevant notes in `virgo-knowledge` before proposing or executing project work. Do not rely only on recent chat context.
2. **Record decisions in Obsidian.** When the user establishes or changes the objective, scope, priority, workflow, or a meaningful decision, update the relevant knowledge note in `virgo-knowledge`.
3. **Keep both repositories aligned.** `virgo-knowledge` stores internal plans, decisions, learning notes, and progress. `virgo` stores the actual software, tests, and developer-facing documentation. Do not confuse their roles.
4. **Check before acting.** Inspect the actual repository, files, settings, and evidence before declaring something missing, broken, complete, or unnecessary.
5. **Do not skip phases.** Follow the current priority and dependencies. Do not jump into building tools or automation while foundational account/profile and repository-management work remains undone.
6. **One concrete step at a time.** Explain in plain language what the next action is, why it matters, and what completion looks like. Avoid presenting a large technical plan as if the user must execute it all at once.
7. **No destructive assumptions.** Never delete repositories or files, archive projects, alter visibility, or make consequential settings changes without explicit approval.
8. **Verify outcomes.** A task is complete only when its result is checked. Record evidence, limitations, and remaining work.
9. **Do not invent project state.** Distinguish completed, in progress, proposed, blocked, and not yet started.
10. **Explain technical decisions.** The user is learning GitHub; explain the purpose of important settings, workflows, and tools rather than silently performing configuration.
11. **Keep the scope focused.** Answer the current phase and immediate next action. Do not expand into distant roadmap details unless requested.
12. **Profile content must be evidence-based.** Use only facts present in the user's CV or their actual GitHub repositories, plus the explicitly requested description of the 13-project collection. Do not invent, infer, or showcase individual projects, achievements, technologies, experience, or claims without evidence and user approval.
13. **Respect the portfolio scope.** The profile README should mention the 13-project collection as a collection. Do not create a project showcase or describe individual collection projects unless the user asks.

## Current position — updated 2026-12-18

- The private Obsidian knowledge base has been separated from the Virgo software repository.
- The initial GitHub inventory covered 30 repositories (21 public, 9 private). The user supplied classifications for all repositories.
- Repository cleanup is complete and independently verified: 19 repositories deleted, 3 archived, and 8 retained (5 Keep, 3 Improve). See [[../03 - Repository Operations/GitHub Account Repository Inventory|GitHub Account Repository Inventory]] for exact names and verification details.
- The user supplied a CV and GitHub account screenshot. The initial profile assessment has been completed.
- The CV identifies the user as a third-year Computer Science / Software Engineering student at ESST, with expected graduation in June 2027. Do not describe the user as already graduated.
- The user is developing a collection of 13 zodiac-inspired projects. Virgo is first; Taurus is planned next; Didymoi replaces Gemini; Ophiuchus is the 13th. Each project will have its own concept, technical purpose, and visual identity while contributing to a shared creative universe. The public profile README now introduces this as a long-term collection and clearly states that the concepts are planned, not all completed. Keep this as secondary portfolio context, not the main professional positioning.
- The public special profile repository `Rayenbouzaien/Rayenbouzaien` contains the completed CV-based profile README. It includes the user's technical profile, internships, achievements, education, social links, and a planned 13-project zodiac-inspired collection. Individual project showcases are intentionally omitted until the user selects which projects to feature. The collection is explicitly described as long-term planned scope, not as 13 completed projects. The README update was committed and read back from GitHub. A subsequent refinement removed the unapproved Selected Work section, removed the unavailable third-party activity graph embed pending a dependable replacement, and changed the language list to a centered two-by-two card table.
- The published README includes PostgreSQL, Redis, and Cassandra under databases, and Hadoop/HDFS under Big Data & Distributed Storage. Keep HDFS categorized as distributed file-system storage rather than as a database. Do not present technologies as professional experience unless supported by practical evidence.
- The user wants the profile to be visually engaging while remaining professional and avoiding ASCII art. Current proposed direction: dark navy base, restrained cyan/violet accents, a custom header banner, technology icons, project thumbnails, and a limited set of dynamic GitHub statistics/activity visuals. Prefer maintainable SVG assets generated in the profile repository (for example through GitHub Actions) over excessive third-party embeds; distinguish periodically refreshed statistics from real-time data.
- **Current next task:** conduct sequential, evidence-based audits of the eight retained repositories, one repository at a time. The active audit is `PRO-PFE-YOPY`; see [[../03 - Repository Operations/PRO-PFE-YOPY Audit|YOPY audit]]. The `Netvis3d` audit is paused after initial remote inspection. The `cryptanalysis-toolkit` audit is paused until the user's current development work there is finished next week. The profile review and contribution graph work are complete.
- The Repository Auditor remains deferred to the automation phase. Taurus is also deferred. Do not start either now.

## Related notes

- [[Dashboard]]
- [[Virgo Project Map]]
- [[../01 - Roadmap/12-Week Roadmap|12-Week Roadmap]]
- [[../03 - Repository Operations/Repository Audit|Repository Audit]]
- [[../08 - Work Items/GitHub Repository Auditor|GitHub Repository Auditor]]
