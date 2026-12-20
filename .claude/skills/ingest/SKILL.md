---
name: ingest
description: Take anything the owner brings -- a paste, an EGOR or FARM output, a script, a JSON summary, an image, a video, an article -- into the repository in one pass, so a later session finds it without being told. Keeps the source as given, re-runs every number into an assertion file with a null-control, searches the repo for what it connects to BEFORE calling anything missing, logs it, re-indexes, commits through the guard and waits for CI. Use on every arrival.
---

# ingest

The repository is the memory: a cloud session starts from a fresh clone, and only what is committed carries over. The layers follow
Karpathy's LLM Wiki (gist, 2026-04-04): raw sources never edited, pages written from them, a schema (CLAUDE.md), an index, an append-only
log. Worked examples: everything of 2026-12-13 (run summary JSON, video, EGOR V4.5, nested 9-cycle, tertiary level).

## Steps, in order

1. **Raw.** Keep the source as given: `records/pasted_<topic>_as_given_<date>.<md|py|json|jpg>`. Code byte for byte. A third-party
   article: its claims and the source, not the full text. A video or large file: SHA-256, size, what each part shows and says
   (frames every 3 s; audio by faster-whisper), not the file. Separate the owner's words from pasted material (owner-record).
2. **Re-run.** `math/theorems/pasted_<topic>_audit_<date>.py`: every number recomputed independently, every verdict right or wrong with
   the number, the source quoted first. Code the owner brought is also run as given (on a stand-in input when its input is not here:
   EGOR V4.5 ran on a stand-in V4.4). A `..._nullcontrol_<date>.py` beside it: each mutant must fail with an AssertionError.
   A script that imports a library not installed here: install it (`pip install <name>`; `requirements-optional.txt` lists the known
   ones) and run it before reporting. "Needs X, which is not installed here" without trying the install leaves out that nothing was
   tried (2026-12-18: experiments/sofia_search.py was reported that way; on 12-19 one pip command installed gmpy2 2.3.2 and it ran
   clean -- `math/theorems/sofia_search_run_audit_2026_12_19.py`). The same for every other blocker that can be cleared here: a
   package path (`python3 -m`), an argument or input (the script's own usage line, a stand-in), a data file (download it), a port
   taken by another run (run it alone) -- the 54 scripts the 12-09 sweep left unrun all ran this way on 12-19
   (`records/script_rerun_2026_12_19.md`).
   An uploaded package (a zip with code, receipts and a SHA256SUMS list): keep the unzipped files byte for byte in
   `records/supplied/<name>_<date>/`; in the audit file check every SHA256SUMS line, rebuild every hash-chained record with your own
   code, and run the package as given in a temporary directory with `python3 -I -B` (-B: no bytecode written into records/supplied/,
   whose file list the audit checks -- the first run of 2026-12-19 left __pycache__ there). When the code imports modules that were not
   uploaded, read its constants with `ast.literal_eval` instead of importing it, replay what the record carries, and name the modules
   once. 2026-12-19: the Skill Evolution ledger (11 rows) rebuilt byte for byte; V29's 32 rounds replayed from the recorded grades,
   which showed its 7 bridges never carry current -- a fact neither the record nor the message states.
3. **Search before "missing".** `git grep` the numbers, the names, the keys, the owner's terms; read `owner_work/PROCESS.md`,
   `TERMS.md`, `records/`. 2026-12-13: the V4.5 "source text" asked for was already the owner's 11-22 consecutive sums; the run
   summary's "shared carrier 333" was already p36/run.py (M = 333, coprime units, mp.dps = 35, inherited parent), FARM 124's
   333-state carrier and FARM 094's 333 | t. Both questions should never have been asked. Write "missing" only for what no search
   finds AND what blocks a named check, in one line, once.
   Search the IDEAS, not only the names. 2026-12-14: a grep for "Mattson|Belady|stack distance|demand paging" found nothing and the
   first reply said nothing in the repo covered the paging lemmas -- wrong: tools/ultimate_algorithms.py has an LRU cache (UltimateCache, with
   hit and miss counters), egor_engine.py keeps the same in = kept + out books (repeat / new / boundary), V4.5 checks every inherited row.
   Grep the policy (LRU, cache, evict), the bookkeeping (hits, misses, repeat, new), the counts, and the owner's own words for them.
   Never open a reply with "nothing in the repo".
   Search each name on its own and count the files (`git grep -l -i -F "<name>" | wc -l`); never conclude "absent" from one combined
   grep cut by `head`. 2026-12-16: a combined grep cut at 40 lines showed nothing for "7-4-9", and the first draft called the PDF
   "Mersenne Exponents: DR Patterns vs the 7-4-9 Triad" absent; it was in records/supplied/ (2026-10-20), found by the audit file's own
   walk of all tracked files before anything was committed.
4. **Connect.** Each real connection found in step 3 goes into the file as an assertion (the cited file exists and holds the cited
   line or number). No fixed number of links; no link routed through a constant the problem does not involve.
5. **Frameworks.** `python3 .claude/skills/gf37-audit/audit.py <numbers> > records/gf37_audit_<topic>_<date>.txt 2>&1` -- as its own
   command, never joined to the commit by `;` (the guard blocks it).
6. **Log.** A PROCESS.md entry for the owner's math (as given, process, checks), a bullet in `records/HANDOFF_UNIFIED_2026_12_02.md`,
   a line in `records/MISSING_AND_OPEN_2026_12_09.md` only for step 3's true leftovers.
7. **Index.** `python3 tools/build_index.py` when files were added; update `records/session_status/NEXT_SESSION.md` at the end of a
   day's work.
8. **Commit.** `python3 audit.py > out 2>&1 && python3 nullcontrol.py > out2 2>&1 && git add ... && git commit ... && git push -u origin
   <Active Branch>`; then `bash tools/ci_wait.sh <full sha> 560` until PASSED (repeat on TIMEOUT). Pass the second argument: the script's
   default limit is 1200 s, longer than one tool call's 600 s, so `timeout 595 bash tools/ci_wait.sh <sha>` is killed before it prints and
   says nothing (2026-12-15: four silent rc=124 waits on 6a1771f2 while Tests #846 had already passed).
   CI runs each dated audit file with a 300 s limit (`tests/test_session_audit_files.py`) and installs only `requirements-dev.txt`.
   Tests #849 failed on both: a null-control whose ten mutants each re-ran 30 skill commands took 6 minutes (fixed: mutants reuse the
   clean run's outputs and run four at a time, 56 s), and the k8s-scrape helper imports yaml, which CI did not have (pyyaml added to
   requirements-dev.txt). Time the null-control locally and keep it well under 300 s; any script an audit file runs needs its imports there.
   Tests #854 (2026-12-16) failed three more ways: (a) five EGOR null-controls of 12-15 ran their 9-17 mutants one at a time (~10 s each
   locally); three hit 300 s in CI although they had passed before -- CI speed varies, so any null-control over ~60 s locally runs its
   mutants four at a time (ThreadPoolExecutor; the EGOR files use private TemporaryDirectory, so parallel runs do not collide);
   (b) an audit file that reads this machine's transcript under /root got PermissionError in CI from Path.exists() -- read local-only
   paths inside try/except OSError and skip; (c) an appended see-also line in ai-safety/research/capability-denial-obstruction.md broke
   tests/test_cleanup_candidates_status.py, which pins the blob of each of the 40 files of the 2026-07-08 deletion -- put
   cross-references in the new file, never in a pinned one.
   Tests #880/#881 (2026-12-19) failed on egor_v29_through_egor: it compared the Kirchhoff residual max|A p - b| of a numpy.linalg.solve
   replay EXACTLY to the recorded one. That is round-off whose last bits depend on the numpy / BLAS build: round 27 is 2.22e-16 here
   (Python 3.13, numpy 2.5.3) and 3.33e-16 on CI (Python 3.11, numpy 2.4.6 -- .github/workflows/tests.yml pins 3.11). Store a recorded
   round-off value in its own column and check it exactly as stored; check the replay's within a tolerance. Before pushing a new audit
   file that uses numpy floats, run it under CI's interpreter too: `uv venv -p /usr/bin/python3.11 $S/venv311` and
   `uv pip install -p $S/venv311/bin/python numpy==<CI's version, from the job log>`, then `$S/venv311/bin/python -B <file>`.
   Timed decisions are the same trap. egor_rsl_packages_through_egor_2026_12_19.py re-ran the supplied OPTIMA, which selects the
   fastest method and promotes only at >= 5% faster in all nine pairs; on 2026-12-20, run beside four other jobs on four cores, one
   run flipped a timed item and the file failed (alone it passed). A fresh run of supplied code that decides by measured time gets up to
   three tries: its untimed outputs (hashes, ledgers, results) must be equal in every try, its timed ones equal to the record in one.
9. **Reply.** What is right, what it connects to, one line per fault that changes a number, the owner's chain notation.

## Not done here

The post of 2026-12-14 has the agent "update CLAUDE.md with any new pattern it noticed about how you think". In this repository no file
makes statements about the owner (CLAUDE.md). Patterns of method go into skills, with the example that exposed them.

**An absence scan over the whole repository** (2026-12-16, `owner_42x67_long_multiplication_audit_2026_12_16.py`): skip every file
named with a date on or after the day of the search and every file that names the audit file itself, not a list of
file names (this note was itself caught by the scan until the citation rule was added). With a name list, a record written later that
quoted "42 x 67" made the scan fail (Tests #859-#861). Before each commit, run every audit file of the last three days, not only
the ones the commit touches: a new file can break an older audit (a 31st skill broke the bookmarks null-control, Tests #857).
Three days is not enough on its own: also run every audit file of any date that reads the repository (`rglob(`, `os.walk(ROOT`,
`ls-files`, `git grep`). Tests #867 (2026-12-18) failed when the letter audit of 12-18 named the abc conjecture: the 2026-12-15 Lean audit
scans math/ and cylicamp/ for the statements' subjects, had no date rule, and was outside the three-day run. It now skips files dated
after 2026-12-15; every new absence scan gets the date rule when it is written, not after a failure. Run those scanners one at a
time, after the parallel batch: a null-control writes `_nc_*.py` copies into math/theorems while it runs, and a scanner reading the folder
in parallel met one that vanished mid-read (the 11-28 handoff audit, FileNotFoundError on `_nc_farm135d_m2.py`, local run of 2026-12-18).

