# Portfolio Work Item — GitHub Repository Auditor

> **Priority: Deferred.** This is a supporting automation project, not the first Virgo activity.

## Current status — rechecked 2026-12-20

**Deferred; not authorized for implementation.** Phase 2 manual audits are closed with controlled exceptions. The Virgo software repository now has an open requirements PR [#6](https://github.com/Rayenbouzaien/virgo/pull/6) containing a draft read-only auditor specification. It remains unmerged and requires owner review. No implementation language, runtime, dependencies, or CI architecture has been selected. Do not start coding or merge PR #6 unless the user explicitly resumes this work item.

The manual audit outcomes and validated limitations are documented in [[../03 - Repository Operations/Phase 2 Closeout and Exception Register|Phase 2 Closeout and Exception Register]]. The requirements PR is planning work, not evidence that the auditor exists.

## Objective

Build a small tool that audits selected repositories against a configurable set of repository hygiene and security indicators, then produces a readable report.

The tool should automate selected checks only after the manual repository audit has been performed and the rules have been validated against the user's actual repositories.

## Prerequisites

- [ ] Review and improve the GitHub profile.
- [ ] Complete a repository inventory.
- [ ] Manually audit repositories using [[../03 - Repository Operations/Repository Audit|Repository Audit]].
- [ ] Record recurring checks that are suitable for automation.
- [ ] Validate rule definitions, evidence sources, API visibility, and permission limitations.
- [ ] Agree that this is the right point to begin implementation.

## Initial scope (proposed; subject to validation)

- Accept repository owner/name or a list of repositories.
- Retrieve public metadata through the GitHub API or authenticated metadata through a locally configured GitHub CLI session.
- Check README, license, default branch, topics, recent activity, and selected security/automation indicators when accessible.
- Distinguish `missing`, `present`, and `unknown/not accessible`.
- Export Markdown and JSON reports.

## Non-goals for the first version

- Do not attempt to change repository settings.
- Do not collect or store tokens in source files.
- Do not claim a security feature is disabled when the API simply does not expose it.
- Do not treat a heuristic score as a security certification.

## Milestones (not started)

- [ ] Validate the need and audit rules using manual audit results.
- [ ] Define data model and evidence model.
- [ ] Validate GitHub API endpoints and permissions.
- [ ] Implement read-only repository metadata collection.
- [ ] Add rule engine and evidence records.
- [ ] Add Markdown and JSON output.
- [ ] Add unit tests and fixtures.
- [ ] Add CI workflow.
- [ ] Document permissions and limitations.

## Acceptance criteria

Every finding includes a rule identifier, status, explanation, and evidence source. API errors and insufficient permissions are reported as unknown rather than silently treated as failures.

## Current status

Not started. Requirements work in the Virgo software repository is intentionally paused/deferred until the profile and manual repository-management phases have been completed. The open requirements PR is not the current next task.

## Connected notes

- [[../00 - Home/Execution Strategy and Operating Rules|Execution strategy]]
- [[../03 - Repository Operations/Repository Audit|Repository audit]] — manual baseline and source of candidate rules.
- [[../02 - GitHub Domains/Domain Map|Domain map]] — capability coverage.
- [[../05 - Security/Security Baseline|Security baseline]] — security indicators and permissions.
- [[../04 - Automation and CI-CD/Workflow Catalogue|Workflow catalogue]] — CI for the tool.
- [[../07 - Templates/Repository README Template|README template]] — documentation standard.
- [[../06 - Learning/Official Resources|Official resources]] — API and security references.
- [[../00 - Home/Virgo Project Map|Project map]]
