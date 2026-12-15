# CLASS: COMPUTATION
"""
The owner, 2026-12-15: "run the skills through EGOR" (sent with FARM 128-D, audited in pasted_farm128d_cross_batch_brier_audit_2026_12_15.py).
The skills are this repository's .claude/skills/<name>/SKILL.md -- 30 on 2026-12-15, the same SKILL.md format Codex reads
(pasted_egor_openai_bookmarks_audit_2026_12_15.py).

1. THROUGH EGOR. The engine walk 1 .. 9^4 is frozen by the backup API, pinned by SHA-256 and migrated into a V6.8 release with five tables
   (inheriting the walk's 18 objects and 45,921 typed rows), then manifest, package, publish once (a second publish is refused):
     skills(name, description, lines, sha256, helpers)     every SKILL.md: its front-matter name and description, length, hash, helper files
     skill_refs(src, dst)                                  skill src names skill dst in its body
     skill_paths(src, path, present, template)             every repository path a skill names in backticks, and whether it is there
     skill_runs(skill, command, rc, out_lines, out_sha256) every runnable command a skill documents, RUN: read-only examples, no placeholders
     skill_farm128d(step, skill, result, evidence)         the skills as they ran on FARM 128-D, this message's arrival
2. READ BACK BY SQL from the published release:
   every skill's name is its folder and its description is non-empty; every reference lands on a skill that exists; audit-chain names all
   eight skills CLAUDE.md says it dispatches to (prior-art, audit-supplied, forced-check, tier-test, finite-dynamics, miss-test,
   theorem-build, claim-grade);
   every path a skill names is present, apart from placeholders (<...>) and owner_work/messages/, which the owner-record skill itself says
   is gitignored and removed (2026-10-26);
   every documented command runs: 30 commands across 14 skills, exit 0 -- except dangling-cite, which exits 1 by design whenever a
   citation dangles, and does (49 of 275 cited T-numbers on 2026-12-15, up from 46 of 248 on 2026-09-22; the skill is updated);
   on FARM 128-D: every step's skill exists and every evidence file is in the repository.
FOUND AND FIXED IN THE SAME TURN: audit-chain, the skill that orders all the others, named neither null-control nor outside-prior-art,
   though both run on every arrival, and FARM 128-D's prior art (Ferro 2014) was found only outside the repository. Both are now in its
   steps 2 and 3, asserted below. Skills named by no other skill after the fix: audit-chain (the root), ingest (the arrival entry, named in
   CLAUDE.md), and nine topic tools (census-saturation, dangling-cite, digit-chain, digit-protocols, k8s-scrape, memory-audit,
   modular-forcing, shader-de, sibling-sweep).
FALSIFICATION: any assertion failing.
"""
import hashlib
import json
import os
import pathlib
import re
import shlex
import sqlite3
import subprocess
import sys
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

N4 = 9 ** 4
SKD = ROOT / ".claude" / "skills"
DISPATCH = ["prior-art", "audit-supplied", "forced-check", "tier-test", "finite-dynamics", "miss-test", "theorem-build", "claim-grade"]
ALLOWED_ABSENT = {"owner_work/messages/"}                       # gitignored; the owner-record skill says the record was removed


def qry(path, sql, args=()):
    c = sqlite3.connect("file:%s?mode=ro" % path, uri=True)
    try:
        return c.execute(sql, args).fetchall()
    finally:
        c.close()


def release(parent_live, work, new_tables, final_name):
    snap = work / ("snap_" + final_name + ".sqlite")
    pin = freeze(parent_live, snap)
    payload, anchor, checked = migrate(snap, pin, work / ("w_" + final_name), new_tables=new_tables)
    m = verify_manifest(payload, anchor)
    assert m["parent_snapshot_sha256"] == pin
    zt = work / ("tmp_" + final_name + ".zip")
    package(payload, zt)
    final = work / (final_name + ".zip")
    publish(zt, final)
    h = sha256(final)
    other = work / ("other_" + final_name + ".zip")
    with zipfile.ZipFile(other, "w") as z:
        z.writestr("x.txt", "a different release")
    try:
        publish(other, final)
        refused = False
    except ReleaseBlocked:
        refused = True
    assert refused and sha256(final) == h
    out = work / ("pub_" + final_name)
    with zipfile.ZipFile(final) as z:
        assert z.testzip() is None
        z.extractall(out)
    return out / "egor.sqlite", checked, sorted(m["files"])


# ---- the skills, read --------------------------------------------------------------------------------------------------------------
FOLDERS = sorted(p.parent.name for p in SKD.glob("*/SKILL.md"))
SK, REFS, PATHS, CMDS = [], [], [], []
for name in FOLDERS:
    raw = (SKD / name / "SKILL.md").read_text(encoding="utf-8")
    lines = raw.split("\n")
    assert lines[0] == "---", name
    end = lines.index("---", 1)
    fm = {}
    for ln in lines[1:end]:
        if ":" in ln and not ln.startswith(" "):
            k, v = ln.split(":", 1)
            fm[k.strip()] = v.strip()
    body = "\n".join(lines[end + 1:])
    helpers = sum(1 for p in (SKD / name).rglob("*") if p.is_file() and p.name != "SKILL.md" and "__pycache__" not in p.parts)
    SK.append((fm.get("name"), fm.get("description", ""), len(lines), hashlib.sha256(raw.encode()).hexdigest(), helpers))
    for o in FOLDERS:
        if o != name and re.search(r"(?<![\w/.-])`?%s`?(?![\w-])" % re.escape(o), body):
            REFS.append((name, o))
    for pth in sorted(set(re.findall(r"`((?:\.claude|tools|math|records|owner_work|cylicamp|tests|docs)/[^`\s]+)`", body))):
        tmpl = int(any(t in pth for t in ("<", "NNN", "...")))
        base = pth.split("::")[0].rstrip("/")
        PATHS.append((name, pth, int(bool(list(ROOT.glob(base)))), tmpl))
    for ln in body.split("\n"):
        c = ln.strip()
        if not c.startswith("python3 .claude/skills/"):
            continue
        c = re.sub(r"\s+#.*$", "", c)
        if any(t in c for t in ("<", "--new", "> ", " scan ", " verify ", "prom.yaml", "config.yaml", "theorem_500")):
            continue                                            # placeholders, writes, or inputs that are examples only
        CMDS.append((name, c))

# The commands run in parallel. The null-control passes the clean run's outputs back in (EGOR_SKILLS_RUNS_IN) so each mutant re-tests the
# assertions without re-running 30 commands; a normal run (and CI) always runs them.
CACHE = json.loads(pathlib.Path(os.environ["EGOR_SKILLS_RUNS_IN"]).read_text()) if os.environ.get("EGOR_SKILLS_RUNS_IN") else {}


def run_cmd(c):
    if c in CACHE:
        return tuple(CACHE[c])
    r = subprocess.run([sys.executable] + shlex.split(c)[1:], cwd=str(ROOT), capture_output=True, text=True, timeout=600)
    return r.returncode, r.stdout + r.stderr


with ThreadPoolExecutor(max_workers=6) as ex:
    OUTS = list(ex.map(run_cmd, [c for _, c in CMDS]))
if os.environ.get("EGOR_SKILLS_RUNS_OUT"):
    pathlib.Path(os.environ["EGOR_SKILLS_RUNS_OUT"]).write_text(json.dumps({c: o for (_, c), o in zip(CMDS, OUTS)}))
RUNS = []
for (name, c), (rc, out) in zip(CMDS, OUTS):
    RUNS.append((name, c, rc, len(out.splitlines()), hashlib.sha256(out.encode()).hexdigest()))
    if name == "dangling-cite" and "--file" not in c:
        DANGLING = out

F128 = [(1, "ingest", "kept word for word", "records/pasted_farm128d_cross_batch_brier_as_given_2026_12_15.md"),
        (2, "audit-supplied", "every re-runnable claim right (sections 1-5)", "math/theorems/pasted_farm128d_cross_batch_brier_audit_2026_12_15.py"),
        (3, "outside-prior-art", "U_B = Ferro's adjusted Brier score, eq. (3), with batches as members; eq. (6) = known correlation",
         "math/theorems/pasted_farm128d_cross_batch_brier_audit_2026_12_15.py"),
        (4, "try-to-disprove", "the mean is correlation-free, the spread is not: SD 0.0313 -> 0.2700 as rho 0 -> 1",
         "math/theorems/pasted_farm128d_cross_batch_brier_audit_2026_12_15.py"),
        (5, "null-control", "14 of 14 mutants fail", "math/theorems/pasted_farm128d_cross_batch_brier_nullcontrol_2026_12_15.py"),
        (6, "gf37-audit", "framework run on 128, 64, 4, 216, 36", "records/gf37_audit_farm128d_2026_12_15.txt")]

with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    e.close()
    TB = [("skills", [("name", "TEXT"), ("description", "TEXT"), ("lines", "INTEGER"), ("sha256", "TEXT"), ("helpers", "INTEGER")], SK),
          ("skill_refs", [("src", "TEXT"), ("dst", "TEXT")], REFS),
          ("skill_paths", [("src", "TEXT"), ("path", "TEXT"), ("present", "INTEGER"), ("template", "INTEGER")], PATHS),
          ("skill_runs", [("skill", "TEXT"), ("command", "TEXT"), ("rc", "INTEGER"), ("out_lines", "INTEGER"), ("out_sha256", "TEXT")], RUNS),
          ("skill_farm128d", [("step", "INTEGER"), ("skill", "TEXT"), ("result", "TEXT"), ("evidence", "TEXT")], F128)]
    db, checked, files = release(live, td, TB, "EGOR_SKILLS")
    CHECKED = checked
    assert checked == (18, 4, 45921), checked                                                 # the walk's 18 objects and 45,921 typed rows inherited
    assert files == ["egor.sqlite", "skill_farm128d.csv", "skill_paths.csv", "skill_refs.csv", "skill_runs.csv", "skills.csv"], files
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                             # EGOR's triggers came through the release

    # ---- the skills ---------------------------------------------------------------------------------------------------------------
    NS = qry(db, "SELECT count(*) FROM skills")[0][0]
    assert NS == len(FOLDERS) >= 30, NS                                                        # 30 on 2026-12-15
    assert sorted(n for (n,) in qry(db, "SELECT name FROM skills")) == FOLDERS                 # name = folder, every skill
    assert qry(db, "SELECT count(*) FROM skills WHERE description IS NULL OR length(description) < 40")[0][0] == 0
    NREF = qry(db, "SELECT count(*) FROM skill_refs")[0][0]
    assert qry(db, "SELECT count(*) FROM skill_refs r JOIN skills s ON s.name = r.dst")[0][0] == NREF > 0
    chain = {d for (d,) in qry(db, "SELECT dst FROM skill_refs WHERE src = 'audit-chain'")}
    assert set(DISPATCH) <= chain, set(DISPATCH) - chain
    assert {"null-control", "outside-prior-art"} <= chain                                      # added to audit-chain 2026-12-15
    UNREF = [n for (n,) in qry(db, "SELECT name FROM skills WHERE name NOT IN (SELECT dst FROM skill_refs) ORDER BY name")]
    absent = {p for (p,) in qry(db, "SELECT path FROM skill_paths WHERE present = 0 AND template = 0")}
    assert absent <= ALLOWED_ABSENT, absent - ALLOWED_ABSENT
    NPATH = qry(db, "SELECT count(*) FROM skill_paths WHERE template = 0")[0][0]

    # ---- the runs -----------------------------------------------------------------------------------------------------------------
    NRUN, NSKR = qry(db, "SELECT count(*), count(DISTINCT skill) FROM skill_runs")[0]
    assert NRUN >= 30 and NSKR >= 14, (NRUN, NSKR)                                              # 30 commands, 14 skills on 2026-12-15
    bad = qry(db, "SELECT skill, command, rc FROM skill_runs WHERE rc != 0 AND skill != 'dangling-cite'")
    assert bad == [], bad
    (drc,) = qry(db, "SELECT rc FROM skill_runs WHERE skill = 'dangling-cite' AND command NOT LIKE '%--file%'")[0]
    nd = int(re.search(r"cited with no file\s*:\s*(\d+)", DANGLING).group(1))
    assert drc == (1 if nd > 0 else 0)                                                         # exit 1 exactly when a citation dangles
    assert qry(db, "SELECT count(*) FROM skill_runs WHERE out_lines = 0")[0][0] == 0           # every run prints

    # ---- the skills on FARM 128-D ------------------------------------------------------------------------------------------------
    steps = qry(db, "SELECT f.step, f.skill, f.evidence FROM skill_farm128d f JOIN skills s ON s.name = f.skill ORDER BY f.step")
    assert [s for s, _, _ in steps] == [1, 2, 3, 4, 5, 6]
    assert all((ROOT / ev).is_file() for _, _, ev in steps)

print("EGOR: walk 1 .. 9^4 -> release EGOR_SKILLS (skills, skill_refs, skill_paths, skill_runs, skill_farm128d); checked", CHECKED)
print("%d skills, name = folder; %d references, all to existing skills; audit-chain names all 8 dispatch skills" % (NS, NREF))
print("%d named paths present (owner_work/messages/ gitignored by design); %d documented commands across %d skills run, exit 0" % (NPATH, NRUN, NSKR),
      "except dangling-cite = 1:", nd, "cited T-numbers without a file")
print("named by no other skill:", UNREF)
print("all assertions passed")
