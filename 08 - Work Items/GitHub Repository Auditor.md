# Portfolio Work Item — GitHub Repository Auditor

> **Priority: Deferred.** This is a supporting automation project, not the first Virgo activity.

## Current status — rechecked 2026-12-20

**Deferred; not authorized for implementation.** Phase 2 manual audits are closed with controlled exceptions and Phase 3 is active. The Virgo software repository has open requirements PR [#6](https://github.com/Rayenbouzaien/virgo/pull/6), which is a draft read-only auditor specification. It remains open, unmerged, and owner-decision-required. Its current head is reported mergeable, but this is not merge authorization. No implementation language, runtime, dependencies, test strategy, or CI architecture has been selected. Do not start coding or merge PR #6 unless the user explicitly resumes this work item.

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

**Not started; implementation remains deferred by explicit project scope.** Requirements are drafted in open PR #6 and await owner review. Phase 1 and Phase 2 are complete/closed, but their completion does not automatically resume this supporting software work item. The active Phase 3 primary workstream is repository improvement and engineering standards; the auditor remains deferred until the user explicitly resumes it.

## PStack controls

When this work item is explicitly resumed, follow [[../00 - Home/PStack Engineering Protocol|PStack Engineering Protocol]]: validate requirements and API permissions, define acceptance criteria, design a read-only architecture, use fixture-driven tests for `present`/`missing`/`unknown`, verify credential handling and least privilege, adversarially review, and update the knowledge base. Do not begin implementation based only on the existence of PR #6.

## Connected notes

- [[../00 - Home/Execution Strategy and Operating Rules|Execution strategy]]
- [[../03 - Repository Operations/Repository Audit|Repository audit]] — manual baseline and source of candidate rules.
- [[../02 - GitHub Domains/Domain Map|Domain map]] — capability coverage.
- [[../05 - Security/Security Baseline|Security baseline]] — security indicators and permissions.
- [[../04 - Automation and CI-CD/Workflow Catalogue|Workflow catalogue]] — CI for the tool.
- [[../07 - Templates/Repository README Template|README template]] — documentation standard.
- [[../06 - Learning/Official Resources|Official resources]] — API and security references.
- [[../00 - Home/Virgo Project Map|Project map]]
