# Repository Audit

Use one copy of this checklist per repository. Record evidence and date; do not mark items complete from memory. Execute every audit or remediation task under [[../00 - Home/PStack Engineering Protocol|PStack Engineering Protocol]]: inspect the live state, capture evidence, classify unknowns correctly, review the blast radius, and verify every change.

## Identity and purpose
- [ ] Repository name communicates purpose.
- [ ] Description is specific and accurate.
- [ ] Visibility is intentional.
- [ ] Topics are relevant and limited.
- [ ] Default branch is appropriate.

## Documentation
- [ ] README explains problem, features, setup, usage, tests, and limitations.
- [ ] License decision is explicit.
- [ ] Contribution guidance exists when contributions are expected.
- [ ] Code of conduct exists when community participation is expected.
- [ ] Changelog or release notes are maintained where useful.

## Engineering quality
- [ ] Project structure is understandable.
- [ ] Setup is reproducible.
- [ ] Tests exist for critical behavior.
- [ ] Formatting and linting are automated.
- [ ] CI runs on pull requests.
- [ ] No generated artifacts or secrets are committed unnecessarily.

## Collaboration and delivery
- [ ] Issue templates are useful.
- [ ] Labels are consistent.
- [ ] Pull request template exists where useful.
- [ ] Releases use meaningful versions.
- [ ] Branch protection or rulesets protect important branches.

## Security
- [ ] Account 2FA is enabled.
- [ ] Secret scanning and push protection availability reviewed.
- [ ] Dependabot alerts and updates reviewed.
- [ ] Code scanning considered for supported languages.
- [ ] Actions use least-privilege permissions.
- [ ] Third-party Actions are pinned to full commit SHAs where practical.

## Audit record
- Repository:
- Audit date:
- Reviewer:
- Highest-risk finding:
- Highest-value improvement:
- Evidence links:
- Follow-up issues:

## Connected notes
- [[../02 - GitHub Domains/Domain Map|Domain map]] — audit categories.
- [[../04 - Automation and CI-CD/Workflow Catalogue|Workflow catalogue]] — CI and automation checks.
- [[../05 - Security/Security Baseline|Security baseline]] — detailed security criteria.
- [[../07 - Templates/Repository README Template|README template]] — documentation standard.
- [[../08 - Work Items/GitHub Repository Auditor|GitHub Repository Auditor]] — automates selected checks.
- [[../06 - Learning/Official Resources|Official resources]]
- [[../00 - Home/Virgo Project Map|Project map]]
