# GitHub Account Repository Inventory


## Current reconciliation — verified 2026-12-20

> This section is the current snapshot. The inventory tables and dated checkpoints below preserve the original 2026-12-18 inventory and its historical sequence; they are not a live repository list or current task queue.

- Original snapshot: 30 repositories (21 public, 9 private).
- Cleanup verified: 19 deleted and 3 archived; 8 initially retained.
- Later retirement: `ieee-rREA` deleted and independently returned HTTP 404, leaving 7 retained records.
- Retained records: `PRO-PFE-YOPY`, `Netvis3d`, `audio`, `cryptanalysis-toolkit`, `call_safra`, `virgo`, and `virgo-knowledge`.
- `virgo-knowledge` is the internal knowledge base, not a portfolio audit deliverable.
- The live connected-account listing returned 11 repositories on 2026-12-20: the 7 retained records, the 3 archived repositories (`MLM`, `classquiz-survey-platform`, `cookit-full`), and the separate public special profile repository `Rayenbouzaien/Rayenbouzaien`.
- The special profile repository was created outside the original 30-repository snapshot; do not count it as an eighth retained project.
- Phase 1 (profile and repository inventory/cleanup) is complete. Phase 2 is closed with controlled exceptions; see [[Phase 2 Closeout and Exception Register]].
- The dated notes below about the then-current audit target, PR #1 being open, or the next sequential repository are historical checkpoints superseded by the current status blocks in the Dashboard and each audit record.
**Account:** [@Rayenbouzaien](https://github.com/Rayenbouzaien)  
**Inventory date:** 2026-12-18  
**Source:** Connected GitHub account repository listing  
**Repositories returned:** 30 unique repositories  
**Classification update:** User-provided initial classification, 2026-12-18

## Purpose

This inventory records the user's initial disposition and the verified cleanup outcome. On 2026-12-18, the user executed the cleanup script after explicitly authorizing all 19 deletions and three archives. The three archive operations completed and were independently verified through the GitHub API with `archived: true`. All 19 repositories marked Delete were independently checked through the GitHub API and returned HTTP 404 / Not Found, confirming they are no longer accessible at their former repository paths. The script's subsequent `FAILED` lines were false negatives: its deletion command printed GitHub's success message, then its verification treated the expected 404 for a successfully deleted repository as a failure. Do not interpret those verification messages as failed deletions.

## Public repositories (21)

| # | Repository | Default branch | User classification |
|---:|---|---|---|
| PU-1 | [Flask-Web-App-Noteblock](https://github.com/Rayenbouzaien/Flask-Web-App-Noteblock) | main | Delete |
| PU-2 | [PRO-PFE-YOPY](https://github.com/Rayenbouzaien/PRO-PFE-YOPY) | main | Keep — improve later |
| PU-3 | [Tp6](https://github.com/Rayenbouzaien/Tp6) | main | Delete |
| PU-4 | [ai-night-challenge](https://github.com/Rayenbouzaien/ai-night-challenge) | main | Delete |
| PU-5 | [call_safra](https://github.com/Rayenbouzaien/call_safra) | master | Keep |
| PU-6 | [dijkistra](https://github.com/Rayenbouzaien/dijkistra) | main | Delete |
| PU-7 | [ex1_tp_java](https://github.com/Rayenbouzaien/ex1_tp_java) | main | Delete |
| PU-8 | [ha5aton](https://github.com/Rayenbouzaien/ha5aton) | main | Delete |
| PU-9 | [ha5atonn](https://github.com/Rayenbouzaien/ha5atonn) | main | Delete |
| PU-10 | [ieee-rREA](https://github.com/Rayenbouzaien/ieee-rREA) | main | Improve |
| PU-11 | [iot](https://github.com/Rayenbouzaien/iot) | main | Delete |
| PU-12 | [MLM](https://github.com/Rayenbouzaien/MLM) | main | Archive |
| PU-13 | [Netvis3d](https://github.com/Rayenbouzaien/Netvis3d) | main | Improve |
| PU-14 | [proto_medic](https://github.com/Rayenbouzaien/proto_medic) | main | Delete |
| PU-15 | [projet-web-design](https://github.com/Rayenbouzaien/projet-web-design) | main | Delete |
| PU-16 | [prototype](https://github.com/Rayenbouzaien/prototype) | main | Delete |
| PU-17 | [tp-web-design](https://github.com/Rayenbouzaien/tp-web-design) | main | Delete |
| PU-18 | [tp3](https://github.com/Rayenbouzaien/tp3) | main | Delete |
| PU-19 | [tp-stat](https://github.com/Rayenbouzaien/tp-stat) | main | Delete |
| PU-20 | [vecna](https://github.com/Rayenbouzaien/vecna) | main | Delete |
| PU-21 | [mern_project](https://github.com/Rayenbouzaien/mern_project) | main | Delete |

## Private repositories (9)

| # | Repository | Default branch | User classification |
|---:|---|---|---|
| PR-1 | [aethera](https://github.com/Rayenbouzaien/aethera) | master | Delete |
| PR-2 | [audio](https://github.com/Rayenbouzaien/audio) | main | Improve |
| PR-3 | [classquiz-survey-platform](https://github.com/Rayenbouzaien/classquiz-survey-platform) | master | Archive |
| PR-4 | [cookit](https://github.com/Rayenbouzaien/cookit) | master | Delete |
| PR-5 | [cookit-full](https://github.com/Rayenbouzaien/cookit-full) | master | Archive |
| PR-6 | [cryptanalysis-toolkit](https://github.com/Rayenbouzaien/cryptanalysis-toolkit) | master | Keep |
| PR-7 | [prototype_medic](https://github.com/Rayenbouzaien/prototype_medic) | main | Delete |
| PR-8 | [virgo](https://github.com/Rayenbouzaien/virgo) | main | Keep |
| PR-9 | [virgo-knowledge](https://github.com/Rayenbouzaien/virgo-knowledge) | main | Keep — internal agent knowledge repository; not a user-review deliverable |

## Classification policy

- **Keep** — retain and maintain.
- **Improve** — retain and schedule concrete improvements.
- **Archive** — preserve for reference, but stop active maintenance.
- **Delete** — proposed removal; inspect first and obtain explicit confirmation before deleting.
- **Needs information** — temporary state when purpose or relevance is unclear.

## Cleanup execution and verification — 2026-12-18

- **Archived and verified:** `MLM`, `classquiz-survey-platform`, `cookit-full`.
- **Deleted and verified absent (HTTP 404):** `Flask-Web-App-Noteblock`, `Tp6`, `ai-night-challenge`, `dijkistra`, `ex1_tp_java`, `ha5aton`, `ha5atonn`, `iot`, `proto_medic`, `projet-web-design`, `prototype`, `tp-web-design`, `tp3`, `tp-stat`, `vecna`, `mern_project`, `aethera`, `cookit`, `prototype_medic`.
- **Script diagnostic defect:** the script emitted `✓ Deleted repository ...` after the deletion command, but then emitted `FAILED ... gh: Not Found (HTTP 404)` because the post-delete check treated the expected absence response as an error. Independent API checks returned 404 for all 19 targets. The deletion operations succeeded; the failure labels were misleading.
- No Keep or Improve repository was included in the cleanup target list.

## Next steps

1. Repository cleanup is complete and independently verified.
2. Profile README and contribution graph work are complete.
3. Sequential audit of retained repositories is in progress. YOPY's current audit and approved remediation checkpoint are complete for now; see [[PRO-PFE-YOPY Audit]].
4. **Current active audit: `Netvis3d` (Improve).** Remote/static inspection is complete; runtime validation remains pending. See [[Netvis3d Audit]]. No software changes have been made.
5. `cryptanalysis-toolkit` remains paused while the user finishes active development there. Resume its audit afterward.
6. **Next scheduled after Netvis3d: `call_safra` (February 2027).** The user deferred it to February; do not start earlier unless explicitly requested.
7. Treat `virgo-knowledge` as internal assistant operating context, not a user-facing repository audit deliverable. Audit the `virgo` software repository separately when its turn arrives.
8. After each audit, agree on prioritized improvements, implement only approved changes, verify them, and update this knowledge base before moving to the next repository.

YOPY items explicitly deferred by the user: PHPUnit warnings/coverage, historical GitHub cache and PR-ref review, and broader SQL injection coverage beyond the three retested authenticated endpoints. Its main branch protection is active, but CI status checks are not yet mandatory in the ruleset.
## Data limitations

The initial connected listing returned 30 unique repositories: 21 public and 9 private. Following cleanup, 8 repositories remain: 5 Keep and 3 Improve. The three archived repositories are preserved but archived; the 19 Delete targets are absent. The cleanup status was checked using GitHub API reads after execution.

## Related notes

- [[../00 - Home/Execution Strategy and Operating Rules|Execution strategy and operating rules]]
- [[../00 - Home/Dashboard|Dashboard]]
- [[../01 - Roadmap/12-Week Roadmap|Roadmap]]
- [[Repository Audit|Repository audit checklist]]


## Repository #5 checkpoint — audio (2026-12-19)

- Initial inventory and static source review are recorded in [[audio Audit]].
- Confirmed private repository, `main` default branch, one initial commit, root files `.gitattributes`, `atov.html`, and `index.html`; no README, license, `.github` workflows, or branch protection found in the initial inspection.
- Preliminary high-priority findings: recording download controls do not download because `href`/`download` are assigned to buttons with empty click handlers; the audio renderer maps a grid larger than the 1024-element analyser buffer incorrectly.
- Medium findings include video per-frame canvas allocation, incomplete media/object-URL cleanup, render-loop cancellation, and media API error handling.
- No remediation has been applied. Browser runtime, network/privacy, full GitHub issue/PR/release inventory, and Advanced Security settings remain unverified.


## Repository #5 — audio expanded audit checkpoint (2026-12-20)

- Full static remediation has been implemented on `fix/media-lifecycle-recording`; PR [#1](https://github.com/Rayenbouzaien/audio/pull/1) is open and ready for review, not merged.
- Latest head: `06cbf33970b60d25f3f26a4c4006383b6cb90ad8`; GitHub Actions run [#50637521614](https://github.com/Rayenbouzaien/audio/actions/runs/50637521614) passed.
- Added README, dependency-free HTML/JavaScript validator, and a minimal static validation workflow. Fixed download controls, audio analyser mapping, media resource cleanup, rendering loop cancellation, canvas reuse, recorder error handling, and audio track inclusion in audio WebM recordings.
- Configuration review found no description/topics, no releases, no existing open issues or PRs before PR #1, no declared license, and `main` reported `protected: false`.
- GitHub rulesets API denied access with HTTP 403 because this private repository requires GitHub Pro or public visibility for rulesets. Advanced Security settings remain unverified; no settings were changed.
- README now gives explicit local URLs for both pages. Manual browser testing is still required for media playback, webcam permission/release, codec behavior, recordings, downloads, and console errors. Do not mark the audit complete or merge before these gates are handled.
- Detailed evidence: [[audio Audit]].


## Repository #5 — audio owner runtime acceptance (2026-12-20)

- Owner confirmed successful browser testing of both `index.html` and `atov.html`, including playback, visualizer modes, webcam permission/release, recording, downloaded WebM playback, audio-track inclusion in audio recordings, and browser-console review.
- Record this as owner-confirmed runtime acceptance; the audit did not independently reproduce the browser session or inspect raw console/media artifacts.
- PR [#1](https://github.com/Rayenbouzaien/audio/pull/1) remains open and mergeable at head `06cbf33970b60d25f3f26a4c4006383b6cb90ad8`. Latest static CI run [#50637521614](https://github.com/Rayenbouzaien/audio/actions/runs/50637521614) passed.
- Remediation and functional acceptance are complete; PR is ready for owner merge decision. Do not describe the broader repository audit as fully closed: Advanced Security settings and ruleset/branch governance remain unresolved, and no license/metadata decision has been made.


## Repository #5 — audio PR merged (2026-12-20)

- PR [#1](https://github.com/Rayenbouzaien/audio/pull/1) successfully merged into `main` by owner authorization using squash merge.
- Verified merge commit: `eafca5e7f451b72b6c47d794d17ea84c65515f20`; PR is closed and merged.
- Pre-merge CI run #50637521614 passed on PR head `06cbf33970b60d25f3f26a4c4006383b6cb90ad8`. No post-merge workflow run was returned for the squash commit at this checkpoint.
- Owner-confirmed browser acceptance is recorded in the detailed audit. Remediation and functional acceptance are complete; broader repository governance/security and licensing/metadata decisions remain open.


## audio post-merge CI — 2026-12-20

- Verified post-merge push workflow for squash commit `eafca5e7f451b72b6c47d794d17ea84c65515f20`: [Static validation run #50638218287](https://github.com/Rayenbouzaien/audio/actions/runs/50638218287) completed successfully.
- The implementation and post-merge CI gates for audio are complete. Its wider audit remains open for security-setting/governance review and owner metadata/license decisions; see [[audio Audit]].


## Repository #7 — ieee-rREA initial audit checkpoint (2026-12-20)

- User selected `ieee-rREA` as the next sequential audit after the audio post-merge CI checkpoint.
- Confirmed public repository, `main` default branch, MIT license, no description/topics, unprotected `main` and `fontend` branches, no rulesets, no Actions workflow runs, no releases, and one merged PR (#1).
- Static review found an inaccurate 14-byte README, an orphaned React/TypeScript root entry point, broken internal references, missing `auth.js`, fake client-side login/registration, exposed weak unsalted SHA-256 demo credential digests, and editor controls without tracked JavaScript implementations.
- No code or settings were changed. Full evidence, severity notes, limitations, and proposed remediation are recorded in [[ieee-rREA Audit]].


## ieee-rREA — complete pages/ review (2026-12-20)

- Full remote static inspection covered all 38 tracked files under `pages/` (7 HTML, 8 SCSS, 14 CSS, 8 source maps, 1 JSON) and the root README, entry point and license.
- Confirmed there is no standalone JS/TS source, backend, database, authentication, persistence or API implementation. The login/register buttons simply redirect; profile/settings/templates call missing auth code; editor functions are undefined; key navigation targets are missing; settings only show an alert.
- Public `pages/users.json` contains demo usernames and unsalted SHA-256 digests for trivial passwords. It is not used by a working auth system and must not be reused.
- Final scope recommendation: preserve this as an explicitly labeled static frontend prototype; consolidate the conflicting root React scaffold and ReportAssist pages, remove credential material, repair/disable dead flows, document limitations, add reproducible static checks and protect main. Do not silently expand this into a backend project.
- No repository code or settings were changed. See [[ieee-rREA Audit]] for full evidence and limits.


## Repository #7 retirement — ieee-rREA deleted (2026-12-20)

- The owner clarified that the intended project was a LaTeX-based academic report editor. After reviewing the actual repository and its 38-file static frontend prototype, the owner chose to create a different project instead of remediating this repository.
- Owner confirmed the repository was gone. A fresh GitHub REST lookup of `Rayenbouzaien/ieee-rREA` returned HTTP 404 / Not Found, consistent with deletion.
- Remove `ieee-rREA` from the active retained-repository queue. The historical audit remains preserved at [[ieee-rREA Audit]]; it is closed by retirement, not by implementation or production readiness.
- The original inventory snapshot and historical classification are intentionally preserved. This entry records the later disposition and supersedes the earlier “Improve / retained” status.
- Retained-repository count decreases from eight to seven. Do not count this retired repository as an active audit target.
