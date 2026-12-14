# EGOR release design -- another tool's re-run (as given, 2026-12-14)

Pasted by the owner on 2026-12-14, with no text of the owner's own: another tool's re-run of the release design of an EGOR
migration (V6.7 -> V6.8). Claims as given:

- "I reran the four claims the audit's release design rests on, in a fresh SQLite environment. All four reproduce." The table that
  follows has five rows:
  1. A WAL commit doesn't change the main database file's hash -- hash unchanged after commit, row visible to readers.
  2. A plain file copy of the database misses committed data -- copying only the main file gives 0 rows where the live database has 1.
  3. A frozen snapshot through the backup API includes the WAL and excludes later commits -- snapshot 1 row, live 2.
  4. Hard-link publication gives exactly one winner -- 2 competing publishers, 1 winner.
  5. `assert` disappears under `python -O` -- a failing assert gate printed "published anyway".
- Verified (per the paste): the architecture authenticates the exact snapshot it migrates, uses no-overwrite publication, anchors
  the manifest to a digest outside the payload, and uses `require()` instead of `assert`.
- Reported, not verified (per the paste): the full "12/12 passed" under both modes; its harness was not included; the other eight
  tests cover the deleted check, the modified rule, the replaced CSV, the parent identity, duplicate rows, rowid and composite keys.
- The release gate marks V6.7 and V6.8 as MISSING and production as BLOCKED.
- "What unblocks it: the V6.7 database and the V6.8 migration script."

Re-run: `math/theorems/pasted_egor_release_design_audit_2026_12_14.py`.
