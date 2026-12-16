# Pasted 2026-12-16: another AI's reading of "TIMEOUT after 560s" and of the force-push recovery output -- claims and verdicts

Third-party text (it states it has no shell), relayed by the owner with two words of the owner's own beside quoted lines:
"Suspicious" (beside "The Tests job (run #856) was still mid-step when the timeout fired") and "Sabotage" (beside the
`gh run view 856` commands). Kept here as claims with verdicts; checked in
`math/theorems/pasted_ci_timeout_recovery_reading_audit_2026_12_16.py`.

## CI reading

| claim | verdict | number |
|---|---|---|
| "The job hit a 560-second wall-clock limit and was killed" | wrong | 560 s is the wait window given to `tools/ci_wait.sh` (`bash tools/ci_wait.sh <sha> 560`); the script prints `TIMEOUT after ${max}s` and exits 3 when it stops waiting. The job was not killed. |
| "Exit code 3 ... runner-side failure / cancelled / timed-out" | wrong | exit 3 is `ci_wait.sh`'s own TIMEOUT code (exit 1 = a run failed, 0 = all passed) |
| "Tests #856 was still mid-step when the timeout fired" | right as a moment, wrong as a failure | at the time of that line it was running; it completed: success, started 12:57:43Z, finished 13:37:35Z, "1246 passed, 1 skipped in 2349.35s (0:39:09)" |
| "your t380 tests should finish in <5s" / `/workspace/modular-ledger/inputs/t380/test_t380.py` | wrong for this repository | no such path; the Tests job runs 1,247 tests including every audit file dated 2026-10-13 or later, 300 s limit per file |
| "560s suggests a custom timeout-minutes or a concurrency group" | wrong | neither workflow has `timeout-minutes` or `concurrency`; GitHub's default 360-minute job limit applies |
| "600000 ms = 600 s ... lines up with the CI timeout" | right arithmetic, other cause | 600,000 ms is the shell-tool limit set on the waiting command; the wait inside it was 560-590 s |
| "Lean CI #124 passed" | right | |

## Recovery reading

| claim | verdict | number |
|---|---|---|
| FETCHED means "the named ref now points to it" | wrong | fetching by hash creates no ref; no ref points at any of the 15 old tips |
| 537af681 is a dangling commit that may be the lost work; protect it now | wrong | it is the tip of claude/remake-this-ykuhr deleted 2026-04-14; its tree is identical to 03f0e4ca1b, on origin/claude/remake-this-ykuhr today |
| 937 tls_pipeline files are the main loss and undocumented | wrong | they are compiled build output (tls_pipeline/target, removed 2026-05-20); the source is in other_projects/tls_pipeline/src |
| discoveries/ missing from the deletion list means a different repo or a hidden branch | wrong | the discoveries/ folders were never deleted from the branch: all 9 are present, with the rest of the 20 loss-record entries |
| deletions in 2026-10/11 contradict the 2026-08-02 loss date | wrong reading | the 2026-08-02 record is about branch claude/add-claude-documentation-otdq9; the branch deletions by month are separate commits, each named in `math/theorems/github_work_inventory_audit_2026_12_16.py` |
| deleted content stays in git history and is recoverable | right | every overwritten commit has a copy on a branch today; one superseded file version (T423's print line) is the only content not on a branch |

## Follow-up from the same source (2026-12-16, later)

| claim | verdict | number |
|---|---|---|
| "560s is the platform cap" | wrong | 560 is the number passed to `tools/ci_wait.sh` as how long to wait; GitHub's job limit is the 360-minute default (no `timeout-minutes` in either workflow) |
| "the script had to finish inside the cap and didn't" | wrong | no script hit a limit. Each of this session's six files under `timeout 30`: 42 x 67 audit 2.5 s, its null-control 6.3 s, GitHub inventory audit 6.6 s, its null-control 12.0 s, this paste's audit 0.7 s, its null-control 2.0 s; in Tests #856 the 42 x 67 audit and null-control passed at 13:16:51Z and 13:16:59Z |
| "push first, verify after" | not adopted | CLAUDE.md: the run and the commit stay in one `&&` chain, run first; the guard hook blocks a commit reached any other way. The waiting is the Tests run (39 min for 1,247 tests), polled in 560-590 s windows, not retries |

## Second follow-up from the same source

| claim | verdict | number |
|---|---|---|
| a 560 s cap 4x smaller than the suite, so "every run is guaranteed to be killed" / "the job never passes" | wrong | there is no 560 s cap; Tests #856 ran 39 min and completed success, as did #855 and #853 |
| "silent kill + auto-retry" | wrong | no run was killed; every run on the branch that day has run_attempt = 1 |
| "gating the push behind the test job" / "nothing lands" | wrong | the push comes before CI: commit times on GitHub 12:57:38Z, 14:32:09Z, 14:47:30Z, 14:50:26Z, each Tests run starting about 5 s later (12:57:43Z, 14:32:15Z, 14:47:35Z, 14:50:30Z); what the push waits for is the local run of the files it commits (0.7-12 s) |
