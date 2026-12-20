# Knowledge Consistency Lint

**Purpose:** continuously detect structural drift, broken navigation, and disagreement in machine-readable current-state declarations across this Obsidian vault.

## Automated checks

| Rule | Severity | What it checks |
|---|---|---|
| K001 | Error | A state-registry entry points to a missing note. |
| K002 | Error | A required current-state marker is missing, duplicated, or differs from the canonical registry. |
| K010 | Error | An Obsidian wiki-link target is broken or ambiguous. |
| K011 | Error | A relative Markdown link is broken or escapes the vault. |
| K020 | Warning | A note repeats a heading at the same text level; review whether this is intentional. |
| K030 | Error | A current-state marker contradicts the canonical registry. |
| K040 | Error | Conflicting PR or phase claims appear inside a current-status section. |

The canonical machine-readable current state is **.knowledge-lint.json**. The seven registered notes carry a marker such as:

```text
<!-- knowledge-state: project_phase=3; phase_status=in_progress -->
```

The registry is authoritative for the marker values, not a replacement for dated evidence or the human-readable audit chronology.

## Automatic repair boundary

The workflow runs on pull requests and on changes to the default branch.

It automatically repairs only deterministic state-marker drift:
- inserts a missing marker;
- replaces a stale marker with the registry value;
- removes duplicate markers.

For same-repository pull requests, the workflow commits those repairs back to the pull-request branch and then reruns the checks.

K040 checks explicit PR and phase status conflicts in sections headed Current status/state/disposition. It is intentionally conservative and does not claim to understand every natural-language contradiction. It does **not** automatically rewrite prose, change repository decisions, close issues, merge pull requests, or reinterpret historical evidence. Those operations require source evidence and human judgment. Broken or ambiguous links and other unresolved errors are flagged in the Actions log and workflow summary; they are not guessed at.

## Run locally

From the vault root:

```bash
python3 scripts/knowledge_lint.py
python3 scripts/knowledge_lint.py --fix
```

- Default mode is read-only and exits non-zero on errors.
- **--fix** applies only the safe state-marker repairs, then reports remaining errors.
- Warnings do not fail the workflow; errors do.

## Operating requirements

1. Update **.knowledge-lint.json** only after verifying the underlying GitHub or project evidence.
2. Keep dated historical checkpoints intact. Add supersession notes instead of rewriting history.
3. When the linter flags a contradiction in prose, inspect the source evidence and update the current summary while preserving the historical record.
4. A passing lint run proves structural consistency under these rules; it does not prove factual correctness or semantic coherence of every sentence.
5. Expand the rule set only with testable rules and documented false-positive boundaries. Do not claim that regex can fully understand natural-language meaning.

## Related standards

- [[PStack Engineering Protocol]]
- [[Execution Strategy and Operating Rules]]
- [[Dashboard]]
