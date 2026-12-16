---
name: github-loss-check
description: Check whether work is missing from the GitHub repository -- after a force-push, a reported loss, or the statement that the GitHub holds nothing. Lists the overwritten branch tips from GitHub's activity record, fetches them by hash, and compares every file version exactly against today's branches; also states what the default branch (the page GitHub shows first) holds against the working branch. Use whenever loss of committed work is raised.
---

# github-loss-check

Worked example: `math/theorems/github_work_inventory_audit_2026_12_16.py` (2026-12-16).

## Steps

1. **What GitHub shows first.** `gh api repos/CylicAmp/CylicAmp --jq .default_branch` -> main.
   Count commits and files on main and on the working branch, `git rev-list --count main..branch`,
   and say which branch holds what. On 2026-12-16 main stopped at 2026-12-07; 446 commits were on the
   branch only.
2. **Overwritten tips.** `gh api "repos/CylicAmp/CylicAmp/activity?activity_type=force_push&per_page=100" --paginate`
   and `activity_type=branch_deletion`: the `before` hash of each is an overwritten tip.
3. **Fetch them.** `git fetch origin <full sha>` -- GitHub serves unreferenced commits by hash (all 15
   fetched on 2026-12-16, the oldest from 2026-04-14).
4. **Compare exactly, by object.** Enumerate the blobs of `git rev-list --objects <old tips>` and of
   `git rev-list --objects <all origin refs>` separately, then take the set difference. Do NOT use
   `git rev-list --objects <tips> --not <refs>`: it marks only the boundary trees uninteresting and
   reported 2,692 blobs where the exact difference was 1.
5. **Match commits by date and message, against every copy.** A message can occur on several branches
   (cherry-picks); comparing with the first match only gave 2,442 identical trees, every copy gave 2,722
   of 2,723.
6. **Paths with non-ASCII names** come quoted from `git log --name-only` ("qed_alpha_z\316\261...") and
   raw from `rev-list --objects`; comparing the two lists made one present file look gone. Compare blob
   hashes, or set `-c core.quotepath=off`.
7. **Check the loss record** (`docs/LOSS_DOCUMENTATION.md`) entry by entry against the tree, following
   moves (`docs/MOVED_2026_12_07.tsv`).
8. Save as an audit with a null-control. History checks are local only (CI checks out one commit):
   guard them with `--is-shallow-repository` and `git cat-file -e`, and give them mutants only when they run.
