# CLASS: AUDIT
"""
What of the owner's work is on GitHub (github.com/CylicAmp/CylicAmp), checked 2026-12-16, against the
statement that the GitHub holds nothing of value.

ON GITHUB (counted at commit 1e1c849787914d8d90ac4b9f924878258df44dc7, 2026-12-16):
  * branch claude/add-torus-animation-6Ey5Z: 2,815 commits from 2026-04-07, 2,586 files.
    Commits by month: 2026-04 471, 05 185, 06 195, 07 282, 08 343, 09 493, 10 558, 11 134, 12 154.
  * main -- the branch github.com/CylicAmp/CylicAmp shows first: 2,369 commits, 1,805 files, last commit
    2026-12-07 (1d8d48b3); main is contained in the branch; the 446 commits after it are on the branch only.

FORCE-PUSHES (GitHub's activity record, repos/CylicAmp/CylicAmp/activity): 15 branch tips were overwritten
between 2026-04-14 and 2026-11-05 (claude/add-torus-animation-6Ey5Z five times: 07-23, 09-13 twice, 09-19,
09-21).  GitHub still serves all 15 old tips by hash; they were fetched and compared:
  * 2,723 commits in them are on no branch today; every one has a copy on a branch today with the same
    date and message, and 2,722 of them have a copy with the identical tree of files; the one that differs
    is the 2026-09-19 tip 9303dc05 (below).
  * exact comparison of every file version (blob) reachable from the 15 old tips against every one
    reachable from today's branches: ONE version is missing today -- math/theorems/
    theorem_423_data_pipeline_correspondence_grade_gf37.py as of 2026-09-19, whose last print line read
    "ALL ASSERTIONS PASS -- no claim above Level 1"; today's line reads "claim 2 filtration L2, the other
    four L1" (T424, the same day, graded claim 2 at L2).  Nothing else of the overwritten history is
    missing.
  * the 42 x 67 long multiplication is in none of the 2,723 commits either.

THE 2026-08-02 LOSS RECORD (docs/LOSS_DOCUMENTATION.md, branch claude/add-claude-documentation-otdq9): all
20 entries it lists are on GitHub today -- the 9 discoveries/ folders and 3 algorithms/ folders at their
paths, LICENSE and CONTRIBUTING.md at the top, the 4 legal files in docs/legal/, the 2 dashboards in
visuals/ (moved 2026-12-07).  The otdq9 branch itself is on GitHub (last commit 2026-09-27).

FILES DELETED ON THE BRANCH SINCE APRIL AND NOT BACK (all still in its history on GitHub): 937 compiled
build files (tls_pipeline/target, 2026-05-20; the source is in other_projects/tls_pipeline/src), the
owner's message archive in owner_work/ (2026-10-26 and 2026-11-07, taken off after the owner objected to
private messages on GitHub), the 1987 example-chart run (2026-10-19), three middleware files replaced
2026-04-24, one reverted note (2026-07-01) and one .pyc.

The history checks need the full clone and the fetched old tips; CI checks out one commit, so there they
are skipped and only the working-tree checks run.
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AT = "1e1c849787914d8d90ac4b9f924878258df44dc7"
MAIN_AT = "1d8d48b33bb49178ac90f38b94ce379b31928c9c"
OLD_TIPS = [
    "e2d56a61d445dffb090fccdf16b7eb6f67b4ccd5", "4ec61cacc08275fb651909304a9f4ee51f7a1476",
    "9303dc05c82da68c6c8eff66e60e2d344a544177", "9c3a4ffcab67959e51cf820398f0a2fba9ddd4b9",
    "90866e8b1aa220801307fc14747ddd67b54e80ed", "db98c25c8df8bb805becb819dc6d1e93a5d7ba01",
    "a2938372901bc072f9edc344ff590b1cd073363f", "c01ab0321f93f486cc7ab76b88f311b00d4cb812",
    "cfe29780e9122ada1aac149cc48b5a78d27a36cf", "e46dd7d1911ced3863cb536fc89bb4543b521b50",
    "0e4f1b201b15ab607875dc84f2911ad623fb1452", "e9e8caf870e21043fe62479b8f8d00b95bf4c326",
    "30f7a7e632106824499be94181d0c5a15c69410c", "25edd6f9cb9491132f3deb348fed75ed9757362a",
    "537af68166042cf7bddd961a55b12102a9941bd8",
]
MISSING_BLOB = "bce3a4da1a88afe62d89cc6f707a394ab1c495fb"
T423 = "math/theorems/theorem_423_data_pipeline_correspondence_grade_gf37.py"


def git(*a, ok=False):
    r = subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)
    if ok:
        return r.returncode == 0
    assert r.returncode == 0, (a, r.stderr[:300])
    return r.stdout


# ---- 1. working tree (runs everywhere) -----------------------------------------------------------
LOSS_LIST = [
    "discoveries/360_milestone_overlay_2026_04", "discoveries/9x9_state_matrix_11_99_2026_04",
    "discoveries/ab44_10_alpha_zero_mapping_2026_04", "discoveries/ab44_10_full_tagging_2026_04",
    "discoveries/ab45_11_structures_2026_04", "discoveries/az_progression_rules_2026_04",
    "discoveries/dr_compression_7_4_9_triad_2026_04", "discoveries/mersenne_exponents_role_7_4_9_2026_04",
    "discoveries/mod9_digit_pair_transition_system_2026_04",
    "algorithms/g5_sovereign_kernel", "algorithms/pqc_third_option", "algorithms/sovereign_kernel_v49",
    "LICENSE", "CONTRIBUTING.md",
    "docs/legal/LEGAL_PROTECTION.md", "docs/legal/ALGORITHM_PROTECTION_STRATEGY.md",
    "docs/legal/TRADE_SECRET_LOG.md", "docs/legal/EXPORT_COMPLIANCE.md",
    "visuals/432_dashboard.html", "visuals/phi_dashboard.html",
]
assert len(LOSS_LIST) == 20
present = [p for p in LOSS_LIST if (ROOT / p).exists()]
assert present == LOSS_LIST, sorted(set(LOSS_LIST) - set(present))
loss_doc = (ROOT / "docs/LOSS_DOCUMENTATION.md").read_text()
assert "August 2, 2026" in loss_doc and "claude/add-claude-documentation-otdq9" in loss_doc
for name in ("mersenne_exponents_role_7_4_9_2026_04", "pqc_third_option", "TRADE_SECRET_LOG.md", "phi_dashboard.html"):
    assert name in loss_doc, name
assert (ROOT / "other_projects/tls_pipeline/src/cert_policy.rs").is_file()
t423 = (ROOT / T423).read_text()
assert "ALL ASSERTIONS PASS -- claim 2 filtration L2, the other four L1" in t423
assert "no claim above Level 1\")" not in t423
tracked = git("ls-files").split("\n")
assert len([f for f in tracked if f]) >= 2586, len(tracked)

# ---- 2. history (full clone only) ----------------------------------------------------------------
full = git("rev-parse", "--is-shallow-repository").strip() == "false" and git("cat-file", "-e", AT + "^{commit}", ok=True)
if full:
    assert int(git("rev-list", "--count", AT)) == 2815
    assert git("log", "--reverse", "--format=%ad", "--date=short", AT).split("\n")[0] == "2026-04-07"
    months = {}
    for m in git("log", "--format=%ad", "--date=format:%Y-%m", AT).split():
        months[m] = months.get(m, 0) + 1
    assert months == {"2026-04": 471, "2026-05": 185, "2026-06": 195, "2026-07": 282, "2026-08": 343,
                      "2026-09": 493, "2026-10": 558, "2026-11": 134, "2026-12": 154}, months
    assert len(git("ls-tree", "-r", "--name-only", AT).split()) == 2586
    if git("cat-file", "-e", MAIN_AT + "^{commit}", ok=True):
        assert int(git("rev-list", "--count", MAIN_AT)) == 2369
        assert git("merge-base", "--is-ancestor", MAIN_AT, AT, ok=True)
        assert int(git("rev-list", "--count", MAIN_AT + ".." + AT)) == 446
        assert len(git("ls-tree", "-r", "--name-only", MAIN_AT).split()) == 1805

have_old = full and all(git("cat-file", "-e", t + "^{commit}", ok=True) for t in OLD_TIPS)
if have_old:
    refs = git("for-each-ref", "--format=%(objectname)", "refs/remotes/origin").split()
    assert refs

    def blobs(revs):
        out = subprocess.run(["git", "rev-list", "--objects", *revs], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        ids = [ln.split(" ", 1)[0] for ln in out.splitlines() if ln]
        chk = subprocess.run(["git", "cat-file", "--batch-check=%(objecttype) %(objectname)"], cwd=ROOT,
                             input="\n".join(ids) + "\n", capture_output=True, text=True, check=True).stdout
        return {ln.split()[1] for ln in chk.splitlines() if ln.startswith("blob ")}

    only_old = blobs(OLD_TIPS) - blobs(refs)
    assert only_old == {MISSING_BLOB}, sorted(only_old)[:5]
    old_text = git("cat-file", "-p", MISSING_BLOB)
    assert 'print("ALL ASSERTIONS PASS -- no claim above Level 1")' in old_text
    assert git("rev-parse", "9303dc05c82da68c6c8eff66e60e2d344a544177:" + T423).strip() == MISSING_BLOB
    orphans = git("rev-list", *OLD_TIPS, "--not", *refs).split()
    assert len(orphans) == 2723, len(orphans)
    current = set(git("log", *refs, "--format=%ad%x09%s", "--date=iso-strict").splitlines())
    orphan_keys = git("log", *OLD_TIPS, "--not", *refs, "--format=%ad%x09%s", "--date=iso-strict").splitlines()
    assert len(orphan_keys) == 2723
    unmatched = [k for k in orphan_keys if k not in current]
    assert unmatched == [], unmatched[:3]
    cur_trees = {}
    for ln in git("log", *refs, "--format=%ad%x09%s%x09%T", "--date=iso-strict").splitlines():
        k, t = ln.rsplit("\t", 1)
        cur_trees.setdefault(k, set()).add(t)
    differ = []
    for ln in git("log", *OLD_TIPS, "--not", *refs, "--format=%H%x09%ad%x09%s%x09%T", "--date=iso-strict").splitlines():
        h, rest = ln.split("\t", 1)
        k, t = rest.rsplit("\t", 1)
        if t not in cur_trees[k]:
            differ.append(h)
    assert differ == ["9303dc05c82da68c6c8eff66e60e2d344a544177"], differ
    pat = r"(^|[^0-9])(42 ?[x×*X] ?67|67 ?[x×*X] ?42|294 ?\+ ?2520|2520 ?\+ ?294)([^0-9]|$)"
    assert git("log", "--format=%h", "-G", pat, *OLD_TIPS, "--not", *refs).strip() == ""

print("loss list of 2026-08-02: 20 of 20 on GitHub today")
print("history:", "2,815 commits on the branch, main 2,369, 446 after main" if full else "shallow clone, skipped")
print("force-pushed tips:", "1 file version missing today (T423 print line)" if have_old else "old tips not fetched, skipped")
print("all assertions passed")
