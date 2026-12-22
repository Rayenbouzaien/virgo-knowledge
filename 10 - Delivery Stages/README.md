# VIRGO Delivery Stages

This folder is the stage-by-stage execution map for the VIRGO product. It is internal planning and evidence tracking; product contracts and developer-facing documentation remain in the `Rayenbouzaien/virgo` repository.

## Stage sequence

| Stage | Objective | Entry gate | Exit evidence |
|---|---|---|---|
| [Stage 1 — Requirements and Architecture](Stage 1 - Requirements and Architecture.md) | Freeze a coherent, testable V1 product and architecture baseline | Product boundary and owner policies known | Approved PRD, C1–C3, domain model, integration/security contracts, ADRs, traceability, explicit owner approval |
| [Stage 2 — Minimal Core](Stage 2 - Minimal Core.md) | Build the smallest runnable local application foundation | Stage 1 explicitly approved; stack decision accepted/deferred to spike | CLI/Core, six domain objects, operation lifecycle, execution policy, fake adapter, tests and CI |
| [Stage 3 — GitHub Auditor V1](Stage 3 - GitHub Auditor V1.md) | Deliver read-only GitHub collection and evidence-backed reports | Minimal Core passes tests and CI | GitHub App/PAT collection, deterministic rules, partial-safe results, Markdown/JSON, retention tests |
| [Stage 4 — Future Capability Review](Stage 4 - Future Capability Review.md) | Evaluate new capabilities without silently expanding V1 | Concrete user/business requirement | Separate decision, requirements, threat model, permissions, contract, and owner approval |

## Non-negotiable sequencing

1. Complete and approve Stage 1 before implementation.
2. Build only the Minimal Core in Stage 2; do not combine it with the full Auditor.
3. Add the GitHub Auditor in Stage 3 as one bounded capability.
4. Add later capabilities only after a separate product decision.
5. Every implementation slice follows: design → test first where applicable → implement → verify → adversarial review → documentation sync.

## Current state

**Stage 1 — ready for final owner disposition, not yet approved.** The product and logical architecture documents have been reconciled. ADR-006 stack recommendation, independent adversarial review, and explicit owner approval remain open.

## Navigation

- [[00 - Home/Dashboard]]
- [[01 - Roadmap/12-Week Roadmap]]
- [[08 - Work Items/VIRGO Platform Build]]
- [[00 - Home/PStack Engineering Protocol]]
- Product repo: https://github.com/Rayenbouzaien/virgo
- PR #6: https://github.com/Rayenbouzaien/virgo/pull/6
- PR #9: https://github.com/Rayenbouzaien/virgo/pull/9
