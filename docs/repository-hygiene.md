# Repository hygiene and safe branch maintenance

[Home](../README.md) · [Contributing](../CONTRIBUTING.md) · [Git/GitHub from zero to push](../03_learning/git-github-from-zero-to-push.md) · [Scientific milestone gates](roadmap-gates.md)

## Current branch inventory — refreshed 2026-12-17

The latest read-only GitHub branch/PR inventory and ancestry audit was observed at `2026-12-17T07:11:04Z` against public `main` `f6f11ffa2fed6c70f553d182d76c098ef50e10d1`, after PRs #45 and #46 were squash-merged. The exact default-branch tree scan skipped zero tracked text files. The repository has eleven named branch heads. Current heads and dispositions are:

| Branch | Head at audit | Audit disposition | Consolidation action |
| --- | --- | --- | --- |
| `main` | `f6f11ffa2fed6c70f553d182d76c098ef50e10d1` | `default_hold` | Preserve integration target; PRs #45 and #46 are merged here. |
| `codex/modernization-math-security-review` | `949b5887c11005ccf0bc560fe4b29c309cd7baa3` | `protected_hold` (merged #45; squash-divergent) | Preserve pending the documented exact-SHA retirement review; the read-only audit does not authorize deletion. |
| `codex/post-merge-security-review` | `3d69386a20b3dd6166a4462be638b9bdcda1b35f` | `protected_hold` (merged #46; squash-divergent) | Preserve pending the documented exact-SHA retirement review; local branch was removed after merge. |
| `design/oncology-cover-samples` | `9c501517fbbb3f594ed8c2d64cf0312c8142bcd7` | `protected_hold` (no PR; 2 ahead/1 behind) | Preserve owner-created cover work: four SVGs under `oncology/design/covers/`; no cleanup or merge without review. |
| `docs/data-science-narrative-intro` | `f178a09e7cc6e75b76f1169f7a197dc5a57a3512` | `protected_hold` (open draft #42) | Retain: the PR is dirty against updated `main` and has distinct content not yet reconciled. |
| `docs/g4-frozen-synthetic-survival-protocol-20261017` | `94874cb9bbc1a7d427fa229870d7a4ca57e006e1` | `protected_hold` (merged #18; frozen protocol) | Preserve frozen protocol and downstream references. |
| `docs/r-public-omics-practices-20261212` | `d7518770d71a677773764daec6b6d6b83e363439` | `protected_hold` (closed unmerged #44) | Retain divergent historical work pending exact-SHA owner review. |
| `feat/config-driven-ml-research-toolkit` | `6bd32527624eabff9772771077120fa668bd332f` | `protected_hold` (closed unmerged #7) | Preserve unresolved D0 work and its security/privacy gates. |
| `feat/g4-survival-execution-20261017` | `57f0bcf6bd890647c08f207ca1ba814c81be2b80` | `protected_hold` (closed unmerged #19) | Preserve historical G4 implementation for reconciliation. |
| `work/biomedical-learning` | `f0f884df6d337ea74c886ea4022a946bee43be46` | `protected_hold` (contained) | Retain pending reference/owner review. |
| `work/learning-check-coverage` | `f6ca7be8362882ae61d1f4a667b7ba4cdc4f5686` | `protected_hold` (divergent) | Five branch-only commits remain; reconcile before any retirement decision. |

The refreshed comparison confirms `default_hold: 1` and `protected_hold: 10`; it emits no retirement candidates. PRs #45 and #46 are merged; PR #42 remains an open draft; #44 is closed unmerged. The new `design/oncology-cover-samples` ref has no PR and contains owner-created cover artwork, so it is preserved. The source scan and current PR-body scan found zero branch-qualified links matching any non-default branch head. Effective ruleset `29759393` is active on `main`, requiring PRs plus up-to-date `check-docs`, Gitleaks and `data-boundary` checks and blocking deletion/force-push; the ruleset requires zero approving reviews because the repository has one collaborator. The branch heads for closed unresolved PRs #7, #19 and #44 remain available and are retained. Ancestry comparison confirms `work/biomedical-learning` is contained in current `main`, while `work/learning-check-coverage` has five branch-only commits. No remote branch was deleted. The audit does not inspect issues/comments, external bookmarks, forks, or other repositories; branch-only commit counts do not establish that changes are safe to discard. See exact-main audit artifact from [run 49998373296](https://github.com/pskeffington/pauls_notes/actions/runs/49998373296).

**Follow-on head update (2026-12-16):** The branch advanced to `35e7c793cdaff8e03959215098cdb93d82b58da5` under draft PR #45. A fresh read-only audit on `2026-12-16T23:43:13Z` scanned the exact `main` checkout `15234a4e63d30c33b6bc2f44e673c37bad3125a0`, all nine advertised branch heads and all PR bodies; it skipped zero tracked text files. Current dispositions remain three active PR holds, one default hold, one frozen-protocol hold, two legacy holds and two unresolved holds. The consolidation branch remains an active PR hold. No branch was merged, deleted or rewritten. A machine-readable copy was emitted to a temporary path for this audit; the tracked summary above records the observed dispositions. The audit is read-only and does not authorize retirement.

**Follow-on head update (2026-12-17):** The consolidation head advanced to `37921d862b5d97c2ce6f8710bbe2335c6054089f`. A fresh read-only audit at `2026-12-17T00:13:20Z` again scanned exact `main` `15234a4e63d30c33b6bc2f44e673c37bad3125a0`, all nine advertised heads and all PR bodies, with zero skipped tracked text files. The audit reports three active PR holds (#42/#44/#45), one default hold, one frozen protocol hold, two legacy holds and two unresolved holds; it emits no retirement candidates. Local checkout has only `codex/modernization-math-security-review` and `main`, with a clean worktree. No remote branch was merged, deleted or rewritten. The unmerged PRs, frozen protocol, D0/G4 work and legacy heads remain preserved; this read-only audit does not authorize retirement.

**Latest follow-on audit (2026-12-17T02:53:02Z):** The consolidation branch was at `d8d76a3e3a7db606008b675ce554c6b581e0c445`. The read-only audit scanned exact `main` `15234a4e63d30c33b6bc2f44e673c37bad3125a0`, nine advertised heads, all PR bodies, and the complete tracked text tree (zero skipped files). It classified two active PR holds (#42/#45), one default hold, one frozen protocol hold, two legacy holds and three closed-unmerged unresolved-work holds (#7/#19/#44). The `#45` branch ancestry was unverified in the exact-main audit checkout; no other branch met retirement criteria. No branch was merged, deleted or rewritten. Effective ruleset `29759393` is active; its review-count and D0 limitations are described above. This audit does not inspect issue/PR comments, external bookmarks, forks, or other repositories.

**Main-branch enforcement follow-up (2026-12-17):** After that branch-retention snapshot, active repository ruleset `29759393` was updated and read back through GitHub's effective branch-rules endpoint. It applies only to `refs/heads/main`, has no bypass actors, and requires pull requests plus up-to-date `check-docs`, `Scan files and Git history for secrets`, and `data-boundary` GitHub Actions checks (`integration_id: 15368`). It dismisses stale approvals, requires review-thread resolution, and blocks deletion and force-push; merge, squash, and rebase remain allowed. The repository currently has one collaborator, so the policy requires zero approving reviews and does not enforce independent human review. The new `data-boundary` context passed on exact PR #45 head `0c1cb8e7f6a347683f9be0af2e7cd0815b184990`; all triggered jobs passed, while conditional `full` was skipped. Issue #8 remains open for independent review and remaining security gates. This ruleset update does not change the earlier branch-retention audit timestamp or its branch inventory.

**Historical instruction superseded 2026-12-17:** PR #45 was subsequently reviewed against its triggered checks and squash-merged to `main` at `5cd82627718f1cea5e4c6fc03aafa72b6bbc075c`. PR #42 remains open and draft; it conflicts with current `main` and retains distinct content, so it is not treated as a duplicate or merged during routine cleanup.

## 2026-12-17 post-merge maintenance refresh

Fetched `main` after PR #46's squash merge and verified local `main` at `f6f11ffa2fed6c70f553d182d76c098ef50e10d1`, matching `origin/main`. Exact-main Gitleaks full-history scan [49998308874](https://github.com/pskeffington/pauls_notes/actions/runs/49998308874), `data-boundary` [49998308919](https://github.com/pskeffington/pauls_notes/actions/runs/49998308919), documentation navigation [49998308969](https://github.com/pskeffington/pauls_notes/actions/runs/49998308969), biomedical learning [49998308871](https://github.com/pskeffington/pauls_notes/actions/runs/49998308871), Unix/Bash validation [49998308963](https://github.com/pskeffington/pauls_notes/actions/runs/49998308963), and machine documentation index [49998308858](https://github.com/pskeffington/pauls_notes/actions/runs/49998308858) passed. The refreshed branch-retention artifact reports ten non-main refs as `protected_hold`, with no retirement candidates; no remote branch was deleted. A local update test for PR #42 found 27 conflicting paths; comparing its 46 changed paths with current `main` found 14 byte-identical files and 32 changed or absent files. The PR remains a draft because this is unreconciled distinct content, not a safe duplicate to close. The two local branches for merged PRs #45 and #46 were removed; their remote refs remain protected holds.

## Initial branch audit — 2026-11-09 15:55 UTC

The read-only classifier ran against `main` at `92091b1adfac9527878b32709798d35fe3d79054`, using a full-history clone, the live GitHub branch/PR inventory, and a complete default-tree scan (**zero skipped text files**). At that snapshot it found 18 branches: **11 `active_pr_hold`**, **2 `legacy_work_hold`**, **1 `frozen_protocol_hold`**, **2 `diverged_history_hold`**, **1 `unresolved_hold`**, and `main` (`default_hold`). This snapshot predates creation of this guide's branch and PR #40. The classifier never deletes refs and its output is not approval.

| Branch(es) | Snapshot disposition at 15:55 UTC | Next action at that snapshot |
| --- | --- | --- |
| `main` | Default hold | Retain as integration target |
| `feat/config-driven-ml-research-toolkit`, `feat/g4-survival-execution-20261017`, `docs/heatmap-zscore-tails-20261018`, `learning/binomial-latex-practice-20261020`, `feat/biostats-paper-linked-tree`, `docs/study-design-paper-examples`, `docs/agent-roadmap-index-20261030`, `docs/biomedical-figure-regression-guidance`, `feat/synthetic-biostat-narrative`, `docs/triple-block-analysis-reporting`, `feat/generic-welch-comparison-20261108` | Open-PR holds (#7, #19, #30, #31, #33–#39) | Preserve until each PR is merged/closed and its branch/tree references are separately reconciled |
| `docs/g4-frozen-synthetic-survival-protocol-20261017` | Frozen protocol hold (#18) | Preserve the immutable protocol and downstream references |
| `work/biomedical-learning`, `work/learning-check-coverage` | Legacy holds | Retain pending owner review of provenance and references |
| `chore/squash-tree-parity-retirement-20261018` | Diverged-history hold in the generic classifier; PR #29 head matches the live SHA | PR head and immutable merge commit have identical tree `d6b4e2a…`; merge commit is an ancestor of current `main`, and `refs/pull/29/head` still points to the branch SHA. Content is represented in `main`; external-reference review and exact-SHA owner approval remain before retirement |
| `docs/biomedical-statistics-decision-guide-20261022` | Diverged-history hold in the generic classifier; PR #32 head matches the live SHA | PR head and immutable merge commit have identical tree `d4d4884…`; merge commit is an ancestor of current `main`, and `refs/pull/32/head` still points to the branch SHA. Content is represented in `main`; external-reference review and exact-SHA owner approval remain before retirement |
| `docs/codex-dev-production-index-20261029` | Unresolved hold; points to current `main` with no associated PR | Keep; review whether the redundant branch ref can be retired after reference checks |

This snapshot supersedes the **branch counts only** in earlier sections; those dated records remain historical evidence. Current `main` is not protected according to the live branch endpoint, so avoid claiming that GitHub enforces PR-only changes or required checks. The two merged divergent histories had no branch-qualified URLs in the scanned default tree or PR bodies; their tree and merge-ancestry proofs were verified before retirement. The initial audit itself deleted no branches.

## Verified branch retirements — 2026-11-09

Three redundant refs were removed through GitHub's **Delete branch** control after comparing their contents and reviewing repository references:

| Deleted branch | Evidence retained |
| --- | --- |
| `chore/squash-tree-parity-retirement-20261018` (PR #29; head `8cf2f91d48dfff0201e8242e4c7557c081fe000d`) | Head tree and immutable merge tree both `d6b4e2a73d51ed87033eb31ba3a870595ec31f3d`; merge commit `c695cb604f34fcad430a249fac0785460e45ca58` is an ancestor of `main`; source/PR-body and related issue/PR comment review found no branch-qualified links. `refs/pull/29/head` still points to the original head. |
| `docs/biomedical-statistics-decision-guide-20261022` (PR #32; head `a6929c92c2d7b41e40bc85a45336c6db36277edf`) | Head tree and immutable merge tree both `d4d4884ffa9751e6a420b5ec169e6471c87b876b`; merge commit `a6ccbff413c0927466811e55c56892c0e22435ba` is an ancestor of `main`; source, PR body, and related issue/PR comment review found no branch-qualified links. `refs/pull/32/head` still points to the original head. |
| `docs/codex-dev-production-index-20261029` (head `f32ebc8cbe8615792dd2e24526e07453a2eb05d7`) | Exact commit is reachable from `main`; no associated PR or matching source, issue, or PR reference was found. Its commit and files remain in `main`. |

After each deletion, GitHub's branch view showed the deleted state; the final structured branch inventory omits all three refs. The two PR refs remain preserved. A refreshed full-history audit against unchanged `main` at `92091b1adfac9527878b32709798d35fe3d79054` found **16 branches**: **12 `active_pr_hold`**, **2 `legacy_work_hold`**, **1 `frozen_protocol_hold`**, and `main` (`default_hold`), with **zero skipped text files**. PR #40's branch is included in the 12 active holds. Open PR branches, both legacy `work/` refs, and the frozen protocol ref remain intact. `main` is not protected, and the read-only scanner approves no deletion by itself.

## Mainline consolidation and final branch inventory — 2026-11-09 16:59 UTC

The student-guide and repository-professionalization work was consolidated into `main` at `e42f3f78afce6901d3f053af13da9d34a2784715`. The merged PRs were #30, #33–#40. PR #31 was closed with zero changed files; its head tree equaled its base tree. PRs #7 (D0) and #19 (G4) were closed **without merging** because their stated privacy/governance and numerical-execution gates remain unmet. Their branch heads remain available for a later review; closing these PRs does not accept the code or change D0/D1/G4 status.

After verifying each merged PR head, merge ancestry, and references, the following merged heads were removed from `refs/heads/`. GitHub's immutable PR head refs remain available:

| PR | Removed branch | Preserved PR head | Merge commit on `main` |
| ---: | --- | --- | --- |
| #30 | `docs/heatmap-zscore-tails-20261018` | `1c341fdf7556537a0a61aaa99ba6cb85d7061841` | `c81804e9da42ab576fd00d4c26bfa741e40af5e3` |
| #33 | `feat/biostats-paper-linked-tree` | `3989246b3053010240eab8b60a4613490d81b014` | `c745d97a440e43dfde90a72b7bb8a01dd90d8861` |
| #34 | `docs/study-design-paper-examples` | `491a6a4f7528b5d6911805e695b3ad10f2f525cf` | `428079a931df2316c85c742202f705323bed74b4` |
| #35 | `docs/agent-roadmap-index-20261030` | `b946421f90073ee7fb85b9a78ed0682658302d6d` | `e42f3f78afce6901d3f053af13da9d34a2784715` |
| #36 | `docs/biomedical-figure-regression-guidance` | `1537e1bade8e620c60a2d3f5b980a1bda92e7c35` | `1aeae2b22fbd8eee6e114e797b44f3ab5fed35b7` |
| #37 | `feat/synthetic-biostat-narrative` | `7de5feb79c954dd4986edb5f2556ab64fdaf0ab7` | `42c21555ea506d8e838254621503f67f3b8987b4` |
| #38 | `docs/triple-block-analysis-reporting` | `1748a3ff7dbfb39c232cdbc99ababec50457ba92` | `b416646ec4183ff7dc33d8be2e75ea2cf2a523ff` |
| #39 | `feat/generic-welch-comparison-20261108` | `536afd7861cf1bb454c3024bebe14ec26f9cc293` | `175b43af8d8e3c059615cded5e9f8fd689d4afd4` |
| #40 | `docs/student-guide-and-branch-audit-20261109` | `bb4a13c28c6d283b7e7e90f10d8d9ee199b42d01` | `b50e30b546eaf19a4420e22f428fe3302fee11f2` |
| #31 | `learning/binomial-latex-practice-20261020` | `debdf44edb0b98dd89effcf27e73ef449b255675` | Not merged; branch tree equaled PR base tree |

Before deletion, a read-only full-history audit against the exact `main` SHA above found no branch-qualified source or PR-body links for the nine merged heads. Targeted PR discussion and Issue #22 reference checks also found no links to them. After deletion, a final read-only audit scanned the default tree with **zero skipped text files** and found **six branch refs** and **zero open PRs**:

| Remaining branch | Retention reason |
| --- | --- |
| `main` | Sole integration/default branch; GitHub reports it is not protected |
| `docs/g4-frozen-synthetic-survival-protocol-20261017` | Frozen protocol reference retained |
| `feat/config-driven-ml-research-toolkit` | Closed PR #7; retain unmerged D0 work for its outstanding security/privacy gates |
| `feat/g4-survival-execution-20261017` | Closed PR #19; retain unmerged G4 work for numerical execution and independent review |
| `work/biomedical-learning` | Legacy branch retained pending provenance/reference review |
| `work/learning-check-coverage` | Legacy branch retained pending reconciliation of its five non-ancestor commits |

The classifier reported `default_hold: 1`, `frozen_protocol_hold: 1`, `unresolved_hold: 2`, and `legacy_work_hold: 2`. There are no active pull requests, and only `main` is the integration branch. The other five refs are retained protocol, closed-work, or legacy snapshots; they are not active development PRs. Branch deletion removes a ref, not its historical commits or preserved PR records. Do not describe the repository's privacy, clinical, or G4 gates as completed by this consolidation.

**Audit date:** 2026-10-17. **Scope:** `pskeffington/pauls_notes` GitHub branch/PR snapshot and contributor tooling after [beginner Git guide PR #20](https://github.com/pskeffington/pauls_notes/pull/20) merged into `main` (squash merge `c40d8f3f1472d2f0266069aa5e0030930faf93dc`). This is a dated audit, not continuous monitoring.

## Historical branch / PR inventory at 2026-10-17

On audit, GitHub exposed **22 remote branches**:

| Category | Count | Verified disposition |
| --- | ---: | --- |
| Main | 1 | Default integration target; protection status was not reverified in this historical snapshot |
| Open PR heads | 2 | [#7 D0](https://github.com/pskeffington/pauls_notes/pull/7) (`feat/config-driven-ml-research-toolkit`) and [#19 G4](https://github.com/pskeffington/pauls_notes/pull/19) (`feat/g4-survival-execution-20261017`) stay intact for review |
| Historical heads of merged PRs | 17 | #1–#6, #9–#18 and #20 are **merged**; remote branch deletion remains a separate, reference-aware task |
| Legacy working branches | 2 | `work/biomedical-learning` has no commits ahead of `main` and is 62 behind at audit; `work/learning-check-coverage` is **5 ahead / 62 behind** and must be reviewed for unmerged work |

The historical-head set is:

`feat/phase4-assay-robustness-gates`, `docs/roadmap-gates-and-replication-contract`, `feat/phase4b-repeated-cohort-replication`, `feat/phase4c-person-uncertainty`, `feat/native-rust-training`, `feat/rust-native-frozen-deployment`, `docs/readme-reader-paths-20261016`, `docs/rust-coding-evidence-20261017`, `docs/rust-book-aligned-engineering-handbook-20261017`, `feat/rust-from-foundations-to-research-engineering`, `docs/roadmap-gate-evidence-20261017`, `docs/roadmap-r3-native-parity-accepted`, `docs/oncology-wide-research-scope-20261017`, `feat/standalone-synthetic-oncology-ml`, `docs/accept-r4-synthetic-oncology-ml-20261017`, `docs/g4-frozen-synthetic-survival-protocol-20261017`, and `docs/git-from-zero-to-push-20261017`.

**No remote branch has been deleted or force-updated by this audit.** A squash-merged PR can have a branch still showing commits “ahead” in ancestry comparisons. Use **PR merged status plus exact content/evidence review**, not simply `git branch --merged`, to identify safe deletion candidates. Preserve the G4 frozen-protocol branch until implementation links and its immutable merge/freeze reference have been reconciled. Even for merged branches, check documentation and external links before deletion. Git branch cleanup is *not* sensitive-data history erasure.

## Default maintenance policy

1. **One focused branch per change.** Start from current `main`, avoid duplicate open PRs and divergent long-lived branches, and use a descriptive `docs/`, `fix/`, `chore/` or `feat/` prefix.
2. **PR before main.** Check changed files, docs links, scripts, review requirements and exact-head CI. Squash ordinary docs changes where appropriate; preserve scientific protocol freeze/evidence refs regardless of merge strategy.
3. **Never promote research gates from housekeeping.** Keep G4 numerical acceptance separate from a green documentation build, and D0 privacy safeguards and D1 real-data admission separate from convenience workflows.
4. **Publish only reviewed sources.** Do not stage credentials, generated research runs, participant-linked inputs, model artifacts, restricted images/omics, or third-party data without explicit rights and study admission. `.gitignore` is convenience, **not** a content/access control; force-adding or already-tracked files can bypass it.
5. **Cleanup only after evidence check.** Confirm PR merge, frozen commit/hash permanence, source links, and any unmerged changes. Do not delete open PR heads or unreviewed `work/` branches. Use GitHub's branch-delete control after review, not a history rewrite.
6. **Preserve evidence.** CI run IDs, commit SHAs, failure records and frozen model/protocol bundles must retain auditable references even if a merged branch is later removed. Never equate branch deletion with deleting historic public Git objects.

## Commands for maintainers

```bash
git fetch --prune origin
git status
git branch -vv
git log --oneline --decorate -10
git diff --stat origin/main...HEAD
git ls-files
```

`git fetch --prune` updates **local remote-tracking references**; it does not delete GitHub branches. To investigate a branch, compare against `origin/main`, review its PR on GitHub and ensure the relevant files already exist in `main` or have a documented reason to remain separate. Do not delete a remote branch until its merge/freeze references and dependent links are checked.

For a new review, use the [PR template](../.github/pull_request_template.md), format according to [editor defaults](../.editorconfig), and execute the relevant [contribution checks](../CONTRIBUTING.md). An editor configuration does not replace repository tests.

## Open policy boundaries

The current `main` has only basic ignored runtime outputs. A more comprehensive cancer-wide ignore/scanning and source admission system was proposed in **closed, unmerged D0 PR #7**. A replacement data-boundary scanner and workflow are in draft PR #45; its local scans and hosted check pass, and the context is now required by the main ruleset. Independent privacy review remains pending. The heuristic scans registered structured assets and text layers in SVG/PPTX but does not inspect embedded images, perform OCR, scan all prose for identifiers or cover Git history. **D1 real TCGA-BRCA study admission remains blocked.** G4's synthetic survival execution proposal from [closed, unmerged PR #19](https://github.com/pskeffington/pauls_notes/pull/19) likewise cannot count as a passed independent numerical replay yet.


## Legacy-work reconciliation and CI cleanup — 2026-10-17 follow-up

This is an additional audit against `main` at `dd479979730ab34bc9f1acc87919657a369882cd`, not a replacement for the dated 22-branch snapshot above. See [housekeeping Issue #22](https://github.com/pskeffington/pauls_notes/issues/22) for branch disposal review.

- **`work/biomedical-learning`:** GitHub comparison reported **zero commits ahead / 63 behind** with no changed files. The branch adds no changes to current `main`, but remote deletion remains a separate decision after reference checks.
- **`work/learning-check-coverage`:** GitHub reported **five commits ahead / 63 behind**, reflecting an old parallel history. Every one of its **22** differing paths was checked against `main`. **Ten** existing paths have byte-identical Git blobs, **eleven** contain later main-side edits (navigation, modernized function names, test adjustments or improved documentation-validation logic), and **one** old-named test does not exist at its former path. The obsolete historical `test_hse_stats_plots.R` (in the resource tests folder) corresponds to the retained [current `test_stats_plots.R`](../06_RESOURCES/tests/test_stats_plots.R): the latter preserves the statistical/plot checks using current non-`hse_` function names and includes extra negative cases. No missing current learning capability was identified in the file comparison. This is **content reconciliation, not a claim that the old commits were rebased or that the branch was deleted**.
- **CI triggers:** historical feature-branch **push** triggers were present in `native-rust-training.yml`, `assay-uncertainty-validation.yml` and `assay-replication-validation.yml`. The cleanup retains **main-only push**, path-filtered **pull requests**, and **manual dispatch**, without changing fitting code, scientific baselines or artifact handling. Previously archived CI evidence remains referenced by its immutable run/commit identities.
- **Tracked-build hygiene:** `scripts/check_repository_artifacts.py` and its positive/negative controls reject accidentally tracked editor files and build/runtime directories. Curated figures, book materials, pinned lockfiles, example reports and evidence artifacts are intentionally preserved. This **does not** detect participant-linked data, credentials, privacy breaches or licensing issues: D0 must still pass separately.

**Deletion disposition at this 2026-10-17 snapshot:** `work/biomedical-learning` is content-obsolete; `work/learning-check-coverage` is content-reconciled but has five non-ancestor commits and needs final historical/link review before remote deletion. The frozen G4 protocol remains anchored at merged PR #18 commit `d53de90837342d661e5528e8d7c15995e5bccd01`; its branch is **not** a deletion candidate until PR #18 branch-qualified links and ongoing G4 implementation references are reconciled. **No remote refs were deleted during that pass.**


## Branch retention review instrument — 2026-10-17 pass

At the latest pre-change GitHub inventory, there were **24 remote heads**: `main` (1), **19** historical heads of already merged PRs (#1–#6, #9–#18, #20–#21, #23), active drafts [D0 #7](https://github.com/pskeffington/pauls_notes/pull/7) and [G4 #19](https://github.com/pskeffington/pauls_notes/pull/19) (2), and two `work/` legacy branches. This is a dated snapshot; the new `chore/` branch used for this change adds another temporary head during review.

The descriptions of the merged PRs were inspected for branch-dependent file links. Previously identified links in PRs #6, #15 and #18 now refer to immutable merged commits; the reviewed merged-PR bodies no longer have known GitHub `blob/` or `tree/` links tied to those original heads. **This does not establish that external sites, comments, issue text, forks, other refs, or old workflow logs contain no branch links.** G4's initial protocol still retains an explicit hold even though its first merged freeze commit is recorded.

### Run the read-only branch classifier

From a **full-history checkout** exactly at the current `main` HEAD (non-shallow, with all branch objects available), with GitHub read access via a local token:

```bash
python3 -m unittest discover -s scripts/tests -p 'test_branch_retention.py' -v
GITHUB_TOKEN="$(gh auth token)" python3 scripts/audit_branch_retention.py --repository pskeffington/pauls_notes --scan-root . --output /tmp/branch-retention-review.json
```

Alternatively, open **GitHub Actions → Read-only branch retention audit → Run workflow**. The same read-only report runs automatically on a `main` push that changes the auditor, its tests or workflow file. Its report artifact is `branch-retention-review` with 14-day retention. The workflow has read-only GitHub permissions and **no delete/update-ref operation**. The resulting JSON includes branch head SHAs, associated PR numbers, immutable merged SHAs, known branch-qualified link counts and an explicit disposition; it does **not** include PR-body text or any research dataset.

| Report decision | Interpretation |
| --- | --- |
| `default_hold` / `protected_hold` | Keep integration/protected branch |
| `active_pr_hold` | Keep the currently open PR head associated with the branch |
| `frozen_protocol_hold` | Keep G4 protocol branch until explicit freeze/reference review |
| `legacy_work_hold` | Keep reviewed-but-not-deletion-approved `work/` branch |
| `referenced_hold` | Known direct GitHub branch URL still present in scanned text/PR bodies |
| `merged_head_mismatch_hold` | Historical merged PR head SHA is missing or no longer matches the live branch SHA; keep branch |
| `unscanned_source_hold` | No exact-main source scan supplied; do not make a cleanup candidate |
| `incomplete_text_scan_hold` | One or more supported text files were skipped; review and rescan |
| `diverged_history_hold` / `history_unverified_hold` | Merged PR branch is not contained in `main`, or the local Git object/reachability check could not prove it; preserve pending reconciliation |
| `merged_manual_review` | One merged same-repository PR **with an identical current head SHA**, complete exact-main source scan, no known branch-qualified links, **and Git-proven ancestry into `main`**; **human review only** |
| `unresolved_hold` | Missing/ambiguous/unmerged PR association; no deletion without investigation |

Classification fails if a supplied checkout does not equal the exact current default-branch SHA, or if inventory branch names duplicate. Its reference scan checks supported tracked text up to 2 MB per file and PR **bodies**; it cannot prove that no references remain outside those boundaries. The audit does not delete anything, does not approve deletion, and never rewrites history. As additional fail-closed rules, a historical merged-PR head is **not** a manual-review candidate unless its PR-recorded SHA exactly equals the live branch SHA, the complete default-branch text scan has no skipped files, and `git merge-base --is-ancestor` proves that branch head is reachable from `main`. The GitHub Actions checkout fetches full history (`fetch-depth: 0`); missing Git objects or unverified ancestry yield an explicit hold, not a candidate. Existing external references and PR comments still require separate human review. When a candidate is explicitly cleared, verify that its remote branch head still matches the recorded SHA, confirm no essential links/evidence are lost, then use GitHub's branch-management control and record the change in [Issue #22](https://github.com/pskeffington/pauls_notes/issues/22).

### Verified run and ancestry shortlist — 2026-10-17

The first automatic read-only audit was executed on `main` at `e74257220f180d80b2b2df474c2e370320b7b9f0`: [workflow run 39073658807](https://github.com/pskeffington/pauls_notes/actions/runs/39073658807), artifact `branch-retention-review` (ID `12115858172`, SHA-256 `beb7079c517e81ab901b08455a2954fc709b3a0351ebb4f9506c41a3cdb378b2`). The report shows **26 branches**, **zero skipped text files**, 20 former `merged_manual_review` entries, and six holds: default (1), active PRs (2), frozen G4 protocol (1), and legacy `work/` (2).

**Why the new ancestry requirement matters:** the first report did not check whether a squash-merged branch's own commits remain reachable from `main`. A separate GitHub comparison established that only the five historical PR heads below are already ancestors of `main`. The revised classifier must confirm this itself in a new live run before emitting any `merged_manual_review` result. The other 15 formerly eligible merged heads remain under `diverged_history_hold` or `history_unverified_hold` until their histories are reconciled.

| PR | Former merged branch | Verified branch head SHA |
| --- | --- | --- |
| [#1](https://github.com/pskeffington/pauls_notes/pull/1) | `feat/phase4-assay-robustness-gates` | `51a10cb49a3f85bb79230a791028d0fc046d1273` |
| [#2](https://github.com/pskeffington/pauls_notes/pull/2) | `docs/roadmap-gates-and-replication-contract` | `51da68aec9738179102c615bd117e6471e4eaf71` |
| [#3](https://github.com/pskeffington/pauls_notes/pull/3) | `feat/phase4b-repeated-cohort-replication` | `cc5a208147fd59143b44c1711f07bacbbecd4517` |
| [#4](https://github.com/pskeffington/pauls_notes/pull/4) | `feat/phase4c-person-uncertainty` | `daa6650537d259d87e4c3b6f396b1fe08bfa173c` |
| [#5](https://github.com/pskeffington/pauls_notes/pull/5) | `feat/native-rust-training` | `9b468ebec1043df81d91465f0816e40c27bc48f8` |

The legacy `work/biomedical-learning` branch is also contained in `main` but remains on `legacy_work_hold`; its lack of an associated merged PR and external-reference review prevents automatic clearance. At the time of this historical audit, **no branch had been deleted**. GitHub issue/PR comments, archived workflows, other repositories, bookmarks, and external sites were outside that audit's URL-scan boundary; an operator must review those and recheck exact remote SHA before deleting any branch.

**Scientific and privacy boundary:** This classifier is not a D0 access/secret scan, not a D1 admission check, and does not accept G4 survival or release any participant-level information. Data and scientific gate counts are unchanged by branch housekeeping.


## Single-branch retirement after explicit approval

A separate [Guarded historical branch retirement](../.github/workflows/guarded-branch-retirement.yml) GitHub Actions workflow can delete **one historical branch per manual dispatch**. It cannot run on pull requests or ordinary pushes. It is restricted to the `pskeffington` actor on `main`, and it has a fixed reviewed allowlist of only the five branch/SHA pairs in the preceding table. Do not add the frozen G4 protocol, closed-unmerged D0/G4 heads or divergent/legacy branches to this allowlist without a separately reviewed evidence record.

A maintainer must complete all of the following before dispatch:

1. Review external websites, bookmarks, related issue comments, archived run dependencies and other repositories for links that still depend on the exact historical branch. The read-only auditor checks only its documented repository and PR-body scope.
2. Record **one exact owner-authored comment** on [Issue #22](https://github.com/pskeffington/pauls_notes/issues/22) in this format (replace both placeholders with the approved branch and its full 40-character SHA):

   ```text
   APPROVE BRANCH RETIREMENT <branch> <40-character-sha>
   ```

   This is a separate authorization, not a comment the workflow creates automatically. The preflight reads Issue #22, verifies the author's GitHub username and exact branch/SHA approval text, and rejects missing or altered approvals.
3. Open **Actions → Guarded historical branch retirement → Run workflow**, select `main`, select the approved branch, and paste its full reviewed SHA. For the confirmation field, type exactly `DELETE ` followed by the chosen branch name. Check **external_refs_reviewed** only once that review is complete.
4. The workflow reruns all branch-retention tests and the complete GitHub read-only audit against the current `main`; it refuses stale inventories, missing/skipped source checks, changed branch heads, links, divergent ancestry, unexpected PR associations, and unapproved branch/SHA combinations.
5. Only after all checks pass does a single `git push --force-with-lease` request remove the selected remote ref. The lease makes deletion fail if its SHA changed. GitHub's own branch protection and repository permissions also apply. The workflow checks that the remote branch is absent afterwards and retains a success/failure receipt for 90 days. Never treat a preflight receipt alone as deletion evidence.
6. Update Issue #22 with the workflow run URL, the removed ref, prior branch SHA, retained merged-PR SHA and post-deletion verification. Re-run the **Read-only branch retention audit** on `main` and confirm the remaining branch set. Repeat for another approved branch only after independently reviewing its evidence.

The workflow uses `contents: write` **only in the manual retirement job**, with `pull-requests: read` and `issues: read` for verification. It never force-pushes `main`, rewrites history, alters models, removes tagged/merged commits, or runs unattended. The audit may not find every off-repository link, so manual approval is substantive, not a formality. Failure to establish sufficient evidence means **keep the branch**.

**No branch is deleted merely by merging this workflow.** Scientific/privacy milestones G4, D0 and D1 are not affected by branch-retention operations.


## Merge consolidation — 2026-10-17

The request to consolidate historical work should **not merge old PR branches again**: PRs #1–#5 were already merged, their original commit tips are ancestors of current `main`, and their GitHub PR-head SHAs exactly match the live branch refs. Re-merging would introduce no new source and risks stale content. The other 16 historical branch heads remain distinct Git histories after squash merges; their matching PR merges are preserved, but the separate histories are **not** silently merged or deleted.

A one-time [SHA-leased ancestor consolidation](../.github/workflows/consolidate-merged-ancestors.yml) is owner-only and requires a manual `workflow_dispatch` on `main` plus the exact phrase `DELETE FIVE MERGED ANCESTOR BRANCHES`; merging its workflow file does not run cleanup. It is limited to the five reviewed source branch tips in `scripts/confirm_branch_retirement.py`. All five exact owner-authored approvals were recorded individually in [Issue #22](https://github.com/pskeffington/pauls_notes/issues/22). Checks include the exact current default-branch snapshot, no skipped source scans, merged PR/head parity, PR-body/source file references, Git ancestry, Issue #22 approvals, preserved research and legacy branch heads, and per-branch `--force-with-lease` Git deletion. A preflight must succeed for **all five before any ref can be removed**; a failure can leave a partial retirement and is retained in the workflow's receipt. No branch cleanup alters models, data admissions, or historical merged commits.

The one-time workflow retains a 90-day JSON audit and receipt under GitHub Actions. After it runs, the operator must verify the resulting branch list and the retained branches, link the workflow run in Issue #22, and optionally dispatch the independent read-only branch audit. Deleting a merged source branch never erases its already-reachable commits. Unindexed external bookmarks or stale links cannot be exhaustively discovered.

The earlier [manual-only retirement workflow](../.github/workflows/guarded-branch-retirement.yml) remains available for individually approved reviewed heads; its YAML syntax was corrected in this pass. It must never be used on D0 #7, G4 #19, the G4 frozen protocol, or the legacy `work/` branches. For all other historical heads, complete independent PR/tree reconciliation and a new code-reviewed allowlist are required before deletion.


## Squash-history reconciliation and redundant branch retirement — 2026-10-18

**Problem:** Many of the remaining historical branch heads diverge in *commit ancestry* because their pull requests were squash-merged. Merging those old branches again would risk reintroducing obsolete file versions. A divergent Git history does **not** imply that the PR's changes were omitted from `main`.

**Independent evidence recorded before this change:** For each of merged PRs **#6, #9–#17, #20–#21, and #23–#28** (18 historical branches), the original head and immutable squash-merge commit had identical complete Git file trees: the same paths, blob object IDs and file modes, with no truncated source-tree response. GitHub's preserved `refs/pull/N/head` also matched each of the 18 original branch tips. Thus the original file snapshot is already represented by an ancestor merge commit on `main`, and the original PR tip remains accessible separately from the ordinary `refs/heads/` branch.

**Never delete/remerge without that evidence.** At the time of this 2026-10-18 snapshot, the [frozen G4 protocol PR #18](https://github.com/pskeffington/pauls_notes/pull/18) is deliberately **excluded**, despite its matching file-tree snapshot: active downstream G4 implementation references and protocol freeze review take priority. The then-open D0 #7 and G4 #19 heads and both legacy `work/` heads also remain excluded. PRs #7 and #19 later closed unmerged; their branches remain retained under the current audit.

The one-time [squash-equivalent consolidation workflow](../.github/workflows/consolidate-squash-equivalent.yml) is owner-only and requires a manual `workflow_dispatch` on `main` plus the exact phrase `DELETE 18 SNAPSHOT-EQUIVALENT BRANCHES`; merging its workflow file does not run cleanup. It performs the following **before any** of the 18 SHA-leased ref removals:

- Verify the current complete `main` source scan has no skipped text files and no branch-dependent GitHub URLs in scanned tracked text or PR descriptions.
- Verify the fixed list of 18 original branch SHAs, recorded merged-PR identities, and that the original head SHA exactly equals `refs/pull/N/head`.
- Verify both commits exist, the original head's **entire Git tree ID** equals the immutable squash merge's **entire Git tree ID**, and the merge commit is reachable from current `main`.
- Verify all six mandatory hold branches are still present: `main`, D0, G4, the frozen G4 protocol, and both legacy work branches. Capture the complete set of preexisting branch names and SHAs for comparison.
- After all preflights pass, remove one pinned historical ref at a time with `git push --force-with-lease`, verifying that no other branch SHA or ref changes and that the original `refs/pull/N/head` remains reachable. If a later step fails, stop immediately and preserve the partial receipt for review.
- Preserve the input audit, per-PR tree/merge proofs, removed-ref receipts and any error for 90 days under GitHub Actions. This is **not** Git history erasure or a patient/privacy remediation.

**Scope of external-reference verification:** Main-tree files and PR descriptions are checked automatically; a previous targeted scan also found no direct branch-qualified GitHub URLs. Unindexed outside webpages, bookmarks or external private repositories cannot be guaranteed free of old branch links. The immutable PR merge and original commit SHA remain the preferred references for historical work.

**Important distinction:** This one-time, evidence-gated batch is a separate cleanup from the five ancestry-contained branches removed in [consolidation PR #28](https://github.com/pskeffington/pauls_notes/pull/28). The [independent read-only branch-retention audit](../.github/workflows/branch-retention-audit.yml) intentionally continues classifying squash-divergent histories as `diverged_history_hold` for its default general-purpose policy. The special one-time workflow requires stronger *full-snapshot equivalence* and PR-ref retention; it does not broadly weaken that policy or authorize unknown branches.

After the one-time workflow completes, review its success/partial-failure receipt, verify actual remote branch inventory and preserved PR refs, and record the result in [Issue #22](https://github.com/pskeffington/pauls_notes/issues/22). Until execution evidence confirms it, do **not** claim all 18 were removed. The G4, D0 and D1 scientific and privacy gates are unchanged.


**2026-12-16 live-head refresh:** `git ls-remote --heads origin` reconfirmed nine remote branch heads; only the consolidation ref advanced from the earlier inventory. PR #45 reports 22 triggered checks successful at `6b2806ef`, with the conditional full Codex Security job skipped. PR #42 remains a separate open draft because its CO-07 content differs materially and has not been reconciled. The current inventory yields no safe retirement candidate: open PR heads, closed-unmerged security/research work, frozen protocol and divergent legacy commits remain held. No branch was deleted.

### Repository branch rulesets — 2026-12-17

Read back the live repository rulesets on 2026-12-17. The existing active ruleset [`29759393`](https://github.com/pskeffington/pauls_notes/rules/29759393) applies to `main`: pull requests, up-to-date `check-docs`, secret scanning and `data-boundary` checks are required; deletion and non-fast-forward updates are blocked. It requires zero approving reviews because the repository has one collaborator.

Added active ruleset [`29777482`](https://github.com/pskeffington/pauls_notes/rules/29777482), **Prevent force pushes across all branches**, scoped to `~ALL`, with no bypass actors. It blocks non-fast-forward updates across branch refs while allowing normal fast-forward pushes and intentional branch deletion. A `git push --dry-run origin HEAD` on the active consolidation branch reported `Everything up-to-date`, confirming the rule does not obstruct its ordinary push path. The all-branch rule complements the main-specific PR/check requirements; it does not require reviews or status checks on working branches. Re-read both live rulesets after any repository settings change because GitHub ruleset state is hosted configuration, not enforced by this documentation file.
