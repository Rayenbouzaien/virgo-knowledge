# VIRGO Architecture Vocabulary

**Purpose:** Keep technical language precise across requirements, architecture, issues, PRs, and implementation.

## Product and architecture terms

| Term | Definition in VIRGO | Do not confuse with |
|---|---|---|
| Product | VIRGO, the local-first GitHub repository auditor | virgo-knowledge, which is an internal development vault |
| Stage | A bounded delivery phase with entry/exit criteria | A calendar sprint or arbitrary folder |
| Core | Local application foundation owning lifecycle, execution policy, and contracts | A generic framework for all future automation |
| Capability | A bounded user-visible operation with declared inputs, outputs, permissions, side effects, and limits | A provider integration or adapter |
| Integration | The configured relationship and credential/access context for a provider | A capability or adapter |
| Adapter | Provider-specific implementation of a Core-owned contract | The operation manager or policy authority |
| Operation | One requested execution of a capability with immutable input/scope and lifecycle | A finding or report |
| Evidence | Minimal, allowlisted observation with provenance and timestamp | An interpretation or conclusion |
| Finding | Deterministic evaluation of a rule against evidence | Raw provider data |
| AuditResult | Structured aggregate of repository outcomes, findings, coverage, and partial completion | A formatted report |
| Report | Markdown/JSON projection of an AuditResult | The source of truth for rule evaluation |
| Contract | Explicit input/output/state/error/permission semantics between modules | An informal function name or README promise |
| Invariant | A property that must remain true across every valid state/transition | A best-effort guideline |
| ADR | A record of one significant architecture decision, its context, options, decision, and consequences | A general task checklist |
| Evidence gate | A condition that must be verified before a named stage/release | A design statement or assumed fact |

## Result and lifecycle terminology

| Term | Meaning |
|---|---|
| Present | Retrieved evidence satisfies the exact rule condition |
| Missing | Retrieved evidence confirms the exact rule condition is absent |
| Unknown | Evidence is insufficient, unavailable, hidden, ambiguous, or incomplete |
| NotApplicable | Rule applicability predicate says the rule does not apply |
| PartiallyCompleted | Some independent checks/repositories completed, others did not |
| Failed | Operation could not produce a valid result under its contract |
| Blocked | Operation did not start or continue because a required precondition/policy was not satisfied |
| Cancelled | Operator/system cancellation was acknowledged |
| TimedOut | Operation exceeded its declared deadline |

## C4 model

- **C1 System Context:** VIRGO and its external actors/systems.
- **C2 Container:** deployable/runtime units and data stores. In V1 this is one Windows application process plus local files and GitHub API.
- **C3 Component:** logical modules inside the application process.
- **C4 Code:** packages, namespaces, classes, and interfaces. Defer until the Stage 2 source tree exists.

## V1 boundary terms

- **Read-only:** no GitHub target mutation, workflow dispatch, repository clone, target-code execution, or project tests.
- **Explicit selection:** operator supplies the repository set; no discovery of all accessible repositories by default.
- **Least privilege:** request only permissions required by enabled rules.
- **No hidden fallback:** authentication failure never silently changes identity or widens permissions.
- **Local retention:** VIRGO-managed logs/reports/evidence metadata expire under the 30/90-day policy; exported copies are outside VIRGO deletion control.

## PStack writing rules

- Name the owner of each state transition.
- Prefer exact nouns over vague labels such as “engine”, “manager”, “platform”, or “automation”.
- Separate state, severity, confidence, completeness, and lifecycle.
- Use “unknown” when evidence does not establish a fact.
- Explain numbers, thresholds, sample windows, and permission unions.
- Mark proposals, owner decisions, implementation facts, and runtime evidence distinctly.

## References

- [PStack Engineering Protocol](../00%20-%20Home/PStack%20Engineering%20Protocol.md)
- [PStack source article](https://blogs.timerring.com/posts/pstack-skills/)
- [Architecture Decision Records](https://adr.github.io/)
- [C4 Model](https://c4model.com/)
