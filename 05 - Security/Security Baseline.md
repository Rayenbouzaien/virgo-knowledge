# VIRGO — Security and Supply-Chain Baseline

## VIRGO platform security
- [ ] Threat model covers GitHub integration, control plane, runners, target repositories, package registries, and deployment environments.
- [ ] Use least-privilege, scoped credentials; avoid collecting secret values.
- [ ] Isolate execution per target project and treat repository content and pull-request code as untrusted input.
- [ ] Record policy decisions and automation actions in an auditable event trail.
- [ ] Define credential storage, rotation, retention, and revocation.
- [ ] Define safe failure behavior when GitHub, runners, registries, or deployment targets are unavailable.

## Account security
- [ ] Enable two-factor authentication.
- [ ] Use a unique password and a password manager.
- [ ] Review active sessions, authorized OAuth apps, and SSH keys.
- [ ] Prefer passkeys or strong security keys where supported.

## Repository controls
- [ ] Protect the default branch with rulesets or branch protection.
- [ ] Require pull requests for changes where appropriate.
- [ ] Require relevant status checks before merge.
- [ ] Restrict force pushes and branch deletion.
- [ ] Enable secret scanning and push protection when available.
- [ ] Enable Dependabot alerts and review security updates.
- [ ] Consider CodeQL for supported languages.
- [ ] Consider dependency review for pull requests.

## GitHub Actions
- [ ] Set minimum required `GITHUB_TOKEN` permissions.
- [ ] Pin third-party Actions to full commit SHAs.
- [ ] Store credentials in GitHub Secrets or use OIDC for supported cloud federation.
- [ ] Never print secrets in logs.
- [ ] Treat pull-request content as untrusted input.
- [ ] Avoid privileged workflows that check out and execute untrusted code.

## Engineering process

Apply [[../00 - Home/PStack Engineering Protocol|PStack Engineering Protocol]] to every security change: establish the current state and evidence, map permissions and blast radius, prefer least privilege, test the behavior, adversarially review the diff, and re-fetch the setting or workflow to verify the outcome. Report inaccessible controls as unknown or blocked, never as disabled.

## Cross-project safety
- [ ] Every target has a verified project profile and explicit automation authorization.
- [ ] Cross-project dependencies and shared infrastructure are included in blast-radius analysis.
- [ ] Updates are compatibility-assessed and tested in isolation before promotion.
- [ ] High-impact operations require human authorization and a tested recovery plan.
- [ ] A passing scan or workflow is not represented as proof that a project is fully secure or defect-free.

## Operational rule
Feature availability can depend on repository visibility, organization policy, and GitHub plan. Verify current availability in GitHub settings and official documentation rather than assuming every control is enabled.

## Evidence
Record the setting, date checked, scope, and any limitation. Do not paste secret values or recovery codes into this vault.

## Connected notes
- [[../02 - GitHub Domains/Domain Map|Domain map]] — security capability overview.
- [[../03 - Repository Operations/Repository Audit|Repository audit]] — security review checklist.
- [[../04 - Automation and CI-CD/Workflow Catalogue|Workflow catalogue]] — secure workflow implementation.
- [[../08 - Work Items/GitHub Repository Auditor|GitHub Repository Auditor]] — reports only what permissions can verify.
- [[../06 - Learning/Official Resources|Official resources]]
- [[../00 - Home/Virgo Project Map|Project map]]
