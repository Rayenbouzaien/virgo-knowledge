# VIRGO V1 — Product Requirements and Architecture

**Status:** Stage 1 requirements and logical-architecture closeout completed (2026-12-22). Copilot Agent review findings remediated/dispositioned; five inline threads resolved. PR #9 was squash-merged to product `main` (merge commit `013bab6b755615e06ca1f6be22ed93d4e58915e5eafd0d8a600e3e4ff91aef9f`). Stage 2 implementation is not authorized until separate owner approval.

## Objective

Build VIRGO V1 as a local-first, Windows-based, single-operator GitHub repository auditor. It inspects explicitly selected repositories through read-only GitHub APIs, evaluates deterministic checks, preserves evidence and uncertainty, and produces local Markdown/JSON reports. It is not a general engineering-operations or CI/CD platform in V1.

The authoritative product mission and safety invariants are in `Rayenbouzaien/virgo/README.md`.

## Required V1 capabilities

1. Validate explicitly selected GitHub repository identifiers.
2. Collect approved repository metadata and selected configuration through read-only APIs.
3. Evaluate a versioned deterministic rule catalogue.
4. Preserve Present, Missing, Unknown, and NotApplicable result semantics.
5. Isolate per-repository failures and preserve valid partial results.
6. Generate equivalent Markdown and JSON reports with provenance, timestamps, versions, and limitations.
7. Retain minimal local reports/evidence metadata under the ratified retention policy.

Project profiles, code analysis, CI/CD orchestration, dependency maintenance, remediation, merge, deployment, AI, and multi-user/hosted operation are future candidates only.

## Architecture decisions and remaining Stage 1 items

The following are owner-accepted or documented: local-first Windows/single operator/CLI; GitHub-only read-only V1; six-object logical domain contract; GitHub App preferred with constrained fine-grained PAT fallback; one bundled in-process adapter; manual bounded execution; and 30/90-day retention.

Stage 1 decisions and review closeout:
- ADR-006 v0.3.1 records deliberate language-selection deferral; neither C# nor .NET is preferred. Give Go, Rust, C++, Python and justified alternatives primary consideration in Stage 2; include C#/.NET only as neutral comparators where technically justified.
- Owner confirmation of the default rule catalogue is complete: Metadata: read + Contents: read; optional Actions: read and Administration: read remain disabled unless explicitly enabled.
- Separate Copilot Agent adversarial review is complete; all findings were dispositioned and all five inline threads resolved. This is independent AI-agent review, not human reviewer approval. PR #9 was rechecked open, ready for review, and mergeable; no workflow runs or commit status checks exist for the current head. Owner approval and Stage 1 closeout do not authorize Stage 2.

Windows credential-protection and comparative language feasibility are Stage 2 entry tasks; App installation and endpoint conformance are Stage 3 gates. These are not claimed as completed tests.

Detailed plans: [[../10 - Delivery Stages/Stage 1 - Requirements and Architecture]], [[../10 - Delivery Stages/Stage 2 - Minimal Core]], [[../10 - Delivery Stages/Stage 3 - GitHub Auditor V1]].

## Stage 1 repository-governance deliverable: GitHub issue workflow

This is a development-governance requirement for the **VIRGO product repository**. It is not a VIRGO runtime capability and does not imply that VIRGO will install templates into target repositories.

Pull request: https://github.com/Rayenbouzaien/virgo/pull/8
Branch: `docs/github-issue-templates`
State: **MERGED to `main` on 2026-12-20** (merge commit `53d012047246bd45cb534103bec3627b24fd1fd763f8423dfa9d9c0ec545b3cd`).

Now present on the default branch (`main`):
- Bug report issue form.
- Feature request issue form.
- Architecture/design proposal issue form.
- Bounded engineering task issue form.
- Issue-form configuration disabling blank issues. The initially configured private-vulnerability-reporting contact link was removed after confirming that GitHub limits this feature to public repositories.
- Contributor-facing issue triage and security disclosure guidance.

Security handling deliberately does not provide a public vulnerability form. GitHub's current documentation states that repository-level private vulnerability reporting is available to public repositories; it is not available for this private VIRGO repository. The misleading contact link was removed. Vulnerability reports must be sent through a trusted private channel, never through public issues. All six files were fetched back from `main` after merge. Static review against GitHub's published issue-form schema found an important repository constraint: required-field enforcement is documented as available only for public repositories. Because VIRGO is private, the forms provide structured prompts but cannot enforce mandatory responses; triage must check completeness manually. GitHub stores active issue templates on the default branch; the owner has since confirmed that the merged forms render and work.

Acceptance criteria:
- [x] Four structured issue forms committed to the review branch.
- [x] Blank issue creation disabled in the form configuration.
- [x] Public issue guidance warns against disclosing secrets or sensitive vulnerability details.
- [x] Contributor-facing triage guidance added.
- [x] All six files fetched back successfully from the PR branch after revisions.
- [x] Static review against GitHub's published schema completed; private-repository required-field limitation documented.
- [x] PR #8 merged to `main`; all six files fetched back from the default branch.
- [x] Owner confirmed that all four issue forms render and work in GitHub's New Issue UI.
- [x] Removed the unavailable private-vulnerability-reporting contact link and documented trusted-private-channel disclosure handling for this private repository.

## Stage 1 closeout

Stage 1 is closed for requirements and logical-architecture scope. The formal closeout report is [published in the VIRGO product repository](https://github.com/Rayenbouzaien/virgo/blob/docs/stage-1-product-requirements/docs/architecture/reconciliation/07-stage-1-closeout-report.md). The Stage 1 acceptance issue is closed. PR #9 was squash-merged to product `main` (merge commit `013bab6b755615e06ca1f6be22ed93d4e58915e5eafd0d8a600e3e4ff91aef9f`). Stage 1 closeout and PR merge are complete.

## Acceptance criteria

- Every requirement is testable or explicitly marked as a decision.
- Every capability has a clear boundary and evidence model.
- Target repositories are explicitly selected and remain read-only.
- The local CLI cannot call GitHub directly; the adapter cannot bypass Core policy.
- Unknown is never converted to Missing.
- No target code, workflow, or project test is executed.
- Stage 2 and Stage 3 have separate entry/exit criteria.
- No stack is implemented before ADR-006 is accepted or explicitly deferred to a spike.
- Architecture decisions identify trade-offs, failure modes, and recovery behavior.
- Repository-governance deliverables for the VIRGO product repository are tracked separately from runtime product capabilities.

## PStack controls

Use PStack requirements/interrogation and architecture playbooks, followed by blast-radius and verification reviews. Inspect the current VIRGO repository, open PRs/issues, and relevant decisions before drafting. Do not duplicate or silently supersede an existing proposal; reconcile it with the new product mission and record the disposition.

The PStack protocol is available, but the actual PStack playbook skill files were not available in this runtime. Do not claim those playbooks were executed.

## Next action

The issue forms are owner-confirmed working. Keep the security disclosure limitation documented. Stage 1 documentation closeout is complete. Do not merge PR #9 without required authorization. Stage 2 remains unauthorized; after separate owner authorization, begin with the comparative language/runtime feasibility spike. Do not begin application implementation before that authorization.


## Technology decision correction — owner clarification (2026-12-22)

This section supersedes the earlier C#/.NET 10 LTS recommendation above.

- Neither C# nor .NET is the owner's preferred choice.
- Windows is the initial platform; future Linux/macOS portability must remain feasible.
- Go, Rust, C++, Python, and justified alternatives receive primary consideration; C#/.NET may be included only as neutral comparators where technically justified.
- No language is selected in Stage 1.
- ADR-006 v0.3.1 intentionally defers the choice to a comparative Stage 2 feasibility spike, tracked by [Issue #18](https://github.com/Rayenbouzaien/virgo/issues/18).
- Large-repository performance evaluation must model GitHub API pagination, rate limits, network latency, bounded concurrency, memory, streaming, cancellation and partial results. V1 does not clone or scan repository source trees.
- Windows DPAPI must be isolated behind a platform-specific credential-protection interface.

The language spike is a Stage 2 entry activity after separate explicit Stage 2 authorization. It is not a reason to reopen the approved six-object domain model or other ratified product policies.
