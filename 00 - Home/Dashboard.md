# Virgo — Dashboard

> A practical operating system for improving the user's real GitHub presence, repositories, engineering practices, and mastery of GitHub through implementation and verifiable evidence.

## Current phase

**Phase 1 — GitHub profile and account presentation (in progress)**

The repository inventory and approved cleanup are complete: 30 repositories inventoried, 19 deleted, 3 archived, and 8 retained (5 Keep, 3 Improve). The CV and GitHub profile screenshot have now been supplied and reviewed.

The public special profile repository `Rayenbouzaien/Rayenbouzaien` contains a CV-based profile README. Content is restricted to information supported by the CV or the user's actual GitHub presence, plus a short section describing the planned 13-project collection. Do not add individual projects or claims that the user has not explicitly confirmed. The README uses a simple two-column language table and a repository-generated contribution graph. The first two graph workflow runs failed at checkout: the logs show Git attempting to fetch the event's commit SHA, which was not available as a remote ref. The workflow has been updated to explicitly check out `main`; run #3 is queued and must be verified, including the generated SVG files and rendered README, before calling the graph fixed.

Do not start the Repository Auditor or Taurus. Both are deferred.

## Relevant profile context

- Current status: third-year Computer Science / Software Engineering student at ESST, expected to graduate in **June 2027**.
- The CV reports TryHackMe global Top 3%, Vecn'a Algorithm 2.0 Hackathon first prize, cybersecurity/GRC experience, software testing, networking, and software engineering projects. Treat CV claims as user-provided evidence until independently verified where necessary.
- The user is developing a collection of 13 projects inspired by the zodiac: Virgo is the first; Taurus is planned next but deferred; Didymoi is used instead of Gemini; Ophiuchus is the 13th sign.
- The collection will have a shared umbrella identity, while each project retains its own identity. The umbrella name and visual system are not yet decided.
- Keep the collection as a secondary portfolio identity. The GitHub profile must communicate the user's real technical work and current student status clearly.

## Execution strategy

- [[Execution Strategy and Operating Rules|Read the execution strategy and mandatory operating rules]]
- [[Virgo Project Map|Open the project map]]
- [[../01 - Roadmap/12-Week Roadmap|12-week roadmap]]

## Main workstreams

### 1. Improve the real GitHub account and repositories — primary
1. Review and improve the GitHub profile.
2. Inventory repositories and record the user's classifications.
3. Execute approved cleanup and verify repository states.
4. Select and improve a flagship repository.
5. Apply repository standards, security, collaboration, CI/CD, releases, and advanced GitHub capabilities.

### 2. Build useful software and automation — supporting
- Build the GitHub Repository Auditor later, after manual audit criteria have been applied and validated.
- Build automation when it solves a demonstrated recurring need.

## Knowledge navigation

- [[02 - GitHub Domains/Domain Map|GitHub domain map]]
- [[03 - Repository Operations/Repository Audit|Repository audit checklist]]
- [[04 - Automation and CI-CD/Workflow Catalogue|CI/CD catalogue]]
- [[05 - Security/Security Baseline|Security baseline]]
- [[06 - Learning/Official Resources|Official resources]]
- [[07 - Templates/Repository README Template|README template]]
- [[08 - Work Items/GitHub Repository Auditor|Repository Auditor work item]]

## Weekly review

- What real GitHub profile or repository improvement was completed?
- What evidence verifies it?
- What remains insecure, undocumented, or poorly maintained?
- What is the next action in the current phase?
- Were decisions and progress recorded in this knowledge base?

## Status

The Obsidian knowledge base and Virgo software repository are separate. The initial inventory covered 30 repositories (21 public, 9 private). Cleanup is complete: 19 deleted, 3 archived, and 8 retained (5 Keep, 3 Improve). CV and profile screenshot received; initial profile assessment completed. The profile README is published and verified. The contribution graph workflow is being debugged; do not mark it complete until the workflow succeeds, both SVG files exist, and the rendered profile displays the graph. The Repository Auditor and Taurus remain deferred.

## Graph navigation

- [[Virgo Project Map]]
- [[Execution Strategy and Operating Rules]]
