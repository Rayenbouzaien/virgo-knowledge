# Virgo — Project Map

> Central knowledge graph for the Virgo GitHub Mastery project. This note is both a navigable map and a seed for Obsidian's Graph View.

## Core graph

```mermaid
flowchart TD
    V["Virgo — GitHub Mastery"] --> H["Dashboard"]
    V --> X["Execution Strategy and Operating Rules"]
    V --> R["12-Week Roadmap"]
    V --> D["GitHub Domain Map"]
    V --> O["Repository Operations"]
    V --> A["Automation & CI/CD"]
    V --> S["Security Baseline"]
    V --> L["Official Resources"]
    V --> T["Reusable Templates"]
    V --> W["GitHub Repository Auditor"]
    V --> PS["PStack Engineering Protocol"]

    H --> X
    H --> R
    H --> D
    H --> O
    H --> A
    H --> S
    H --> W
    H --> P2["Phase 2 Closeout and Exception Register"]
    H --> PS

    X --> R
    X --> O
    R --> D
    R --> O
    R --> A
    R --> S
    D --> O
    D --> A
    D --> S
    D --> L
    O --> T
    O --> W
    A --> W
    S --> A
    L --> R
```

## Navigate the knowledge graph

### Project entry point
- [[00 - Home/PStack Engineering Protocol|PStack Engineering Protocol]] — mandatory engineering execution standard.
- [[00 - Home/Dashboard|Dashboard]]
- [[00 - Home/Execution Strategy and Operating Rules|Execution Strategy and Operating Rules]]

### Learning and planning
- [[01 - Roadmap/12-Week Roadmap|12-Week Roadmap]]
- [[02 - GitHub Domains/Domain Map|GitHub Domain Map]]
- [[06 - Learning/Official Resources|Official Resources]]

### Engineering practice
- [[03 - Repository Operations/Repository Audit|Repository Audit]]
- [[04 - Automation and CI-CD/Workflow Catalogue|Workflow Catalogue]]
- [[05 - Security/Security Baseline|Security Baseline]]

### Reusable assets and implementation
- [[07 - Templates/Repository README Template|Repository README Template]]
- [[08 - Work Items/GitHub Repository Auditor|GitHub Repository Auditor]]

## Current operational status

**Phase 3 — Repository Improvement & Engineering Standards — is active.** Phase 1 is complete; Phase 2 is closed with controlled exceptions. The Dashboard, Execution Strategy, Roadmap, and [[../03 - Repository Operations/Phase 2 Closeout and Exception Register|Phase 2 Closeout and Exception Register]] define the current state. All engineering work follows [[PStack Engineering Protocol]]. Historical dated notes remain evidence, not a live task queue.

## How to read this map

1. Start at the Dashboard and read the Execution Strategy and PStack Engineering Protocol.
2. Follow the current phase in the Roadmap.
3. Use the Domain Map to understand the GitHub capabilities relevant to that phase.
4. Apply the relevant practices to the real GitHub account or a real repository.
5. Record decisions, progress, evidence, and lessons in this knowledge base.
6. Build software automation only when it supports a demonstrated need in the primary workstream.

## Graph View setup

For a useful global graph:
- Open **Graph view** from the left ribbon, or use the command palette and search for **Open graph view**.
- In Graph settings, enable **Arrows** and **Existing files only**.
- Add a group for this project's notes using the folder path or a tag if you later add a common tag such as `#virgo`.
- Use this note as the starting point; its wikilinks connect the project notes into Obsidian's native graph.

> Mermaid shows the intended conceptual relationships. Obsidian's native Graph View is generated from the actual internal links between notes, not from Mermaid edges.
