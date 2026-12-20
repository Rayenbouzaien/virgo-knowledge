# Virgo — GitHub Mastery Workspace

Virgo is an Obsidian-based learning and engineering workspace for building a credible, secure, automated, and well-maintained GitHub presence.

## Open in Obsidian
Clone `Rayenbouzaien/virgo-knowledge`, then open the cloned `virgo-knowledge` directory as an Obsidian vault.

## Workspace map
- [[00 - Home/PStack Engineering Protocol]] — mandatory engineering lifecycle and quality gates.
- [[00 - Home/Dashboard]] — starting point
- [[01 - Roadmap/12-Week Roadmap]] — structured learning path
- [[02 - GitHub Domains/Domain Map]] — GitHub capability map
- [[03 - Repository Operations/Repository Audit]] — repository quality baseline
- [[04 - Automation and CI-CD/Workflow Catalogue]] — automation patterns
- [[05 - Security/Security Baseline]] — repository security controls
- [[06 - Learning/Official Resources]] — primary documentation
- [[07 - Templates/Repository README Template]] — reusable standards
- [[08 - Work Items/GitHub Repository Auditor]] — practical portfolio project

## Automated knowledge quality

The vault is configured with a GitHub Actions consistency linter for Obsidian links, relative Markdown links, duplicate headings, and canonical current-state markers. See [[00 - Home/Knowledge Consistency Lint]] for the rule catalogue and safe auto-fix boundaries.

## Working principles
1. Verify current GitHub capabilities against official documentation.
2. Prefer practical implementation and evidence over checklists alone.
3. Never commit credentials, tokens, private keys, or personal data.
4. Record decisions, trade-offs, test results, and follow-up work.
5. Keep this vault portable: avoid machine-specific paths and secrets.
6. Apply PStack to engineering work: inspect first, define acceptance criteria, implement minimally, verify, review the diff, and synchronize evidence.

## Repository boundary
- `virgo-knowledge` (this repository) is the private Obsidian vault: internal plans, decisions, audit evidence, learning notes, and progress.
- `virgo` is the separate software repository: application source, tests, and developer-facing documentation.
- Keep private planning notes in this vault; never copy them into the software repository.

## Scope
This repository contains the Virgo project only. Other projects belong in the separate `me-work` Obsidian vault and should not be invented or added here without an agreed scope.
