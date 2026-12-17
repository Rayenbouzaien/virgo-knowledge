# Portfolio Work Item — GitHub Repository Auditor

## Objective
Build a small tool that audits selected repositories against a configurable set of repository hygiene and security indicators, then produces a readable report.

## Initial scope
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

## Milestones
- [ ] Define data model and audit rules.
- [ ] Implement read-only repository metadata collection.
- [ ] Add rule engine and evidence records.
- [ ] Add Markdown and JSON output.
- [ ] Add unit tests and fixtures.
- [ ] Add CI workflow.
- [ ] Document permissions and limitations.

## Acceptance criteria
Every finding includes a rule identifier, status, explanation, and evidence source. API errors and insufficient permissions are reported as unknown rather than silently treated as failures.

## Connected notes
- [[../03 - Repository Operations/Repository Audit|Repository audit]] — initial audit criteria.
- [[../02 - GitHub Domains/Domain Map|Domain map]] — capability coverage.
- [[../05 - Security/Security Baseline|Security baseline]] — security indicators and permissions.
- [[../04 - Automation and CI-CD/Workflow Catalogue|Workflow catalogue]] — CI for the tool.
- [[../07 - Templates/Repository README Template|README template]] — documentation standard.
- [[../06 - Learning/Official Resources|Official resources]] — API and security references.
- [[../00 - Home/Virgo Project Map|Project map]]
