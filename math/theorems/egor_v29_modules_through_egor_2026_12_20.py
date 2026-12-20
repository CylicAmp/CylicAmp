# CLASS: COMPUTATION
"""
The owner, 2026-12-20: "run the V29 modules through EGOR". V29 (records/supplied/egor_v29_physarum_recovery_2026_12_19/
igor_physarum_direction_v29.py) imports five modules of the owner's egor_v29_project:

    igor_checkpoint_v25 as checkpoint    igor_commuting_orbits_v21 as orbit    igor_dual_reflection_v24 as reflect
    igor_wheel_zeom_v28 as wheel         igor_langton_mask_v18 as ant

Their files are not in this repository and were not in the 2026-12-19 upload (only the V29 scheduler, its audit JSON and the theorem
note). What the repository does hold of them -- their SHA-256 entries in OPTIMA's manifest of egor_v29_project, every call V29 makes to
them, and every value they produced in the 32 recorded rounds -- goes into EGOR here, together with every one of those values that
could be re-derived without the files.

1. THROUGH EGOR. The engine walk 1 .. 9^4 is frozen, pinned by SHA-256 and migrated into release EGOR_V29_MODULES (18 objects and
   45,921 rows inherited), then manifest, package, publish once (a second publish is refused), with nine tables:
     v29m_modules(alias, module, sha256, test_file, test_sha256, in_repo)  the five, from OPTIMA's manifest; none in the repository
     v29m_calls(line, alias, function, context)        the 16 calls V29 makes to them, parsed from its source
     v29m_record(round, family, task_index, alias, witness)   the 24 recorded rounds whose witness came from a module
     v29m_rederived(item, recorded, rederived, method)  each recorded value re-derived here (13 rows)
     v29m_langton(steps, cycles, rest, black, b_formula, black_sha256, source)   steps 10288 (recorded) and 11120 .. 100000
     v29m_langton_mask(cycle, odd_cells, translates)    the 34-cell odd-flip mask of each of the 865 cycles to 100,000 steps
     v29m_wheel(n, center_ratio, outer_ratio, source)   N = 3, 4, 6, 12 (recorded) and 24, 48, 100, 256
     v29m_open(family, task_index, parameter, alias, function, kind, round)   what still needs a module file (23 rows)
     v29m_witness(round, family, task_index, witness, source)   the 28 rounds 33 .. 60 of the run, with every witness known now

2. RE-DERIVED WITHOUT THE MODULE FILES, every one right (read back by SQL from the published release):
   CHECKPOINT. V29's own code (initial, one_step, digest), with the five imports stubbed and evaluate() returning the recorded results,
     rebuilds the 32 event hashes, the chain b2fa69e7... and the round-32 state; the SHA-256 of V29's canonical JSON of that state is the
     record's checkpoint_hash f3c3ec9181f5240a... exactly. So igor_checkpoint_v25.hash_data is V29's digest (sort_keys, compact).
     (The Kirchhoff residual is taken from the record: its last bits depend on the numpy build -- egor_v29_through_egor, RESIDUAL.)
   LANGTON. Langton's ant, all-white grid, right on white, start heading north, cells written with y counted downward (screen rows);
     black_sha256 = SHA-256 of the sorted black cells, one "x,y" line each. At 10,288 moves: 750 black cells, hash eb9fe46c... = the
     record. The owner's v18 table (langton_ant_highway_2026_10_14.py) holds as well: onset 9,976, period 104, shift (-2, +2) (the same
     y-down convention), odd-flip mask 34 cells, translated by (-2, +2) in every one of the 865 cycles to 100,000 moves; at every
     completed cycle n the black count is B(n) = 714 + 12 n; cycles = (steps - 9976) // 104 gives the recorded 3 at 10,288.
   WHEEL. center_ratio = N sin(pi/N) (inscribed N-gon perimeter over diameter) and outer_ratio = N sin(pi/N) / (1 + sin(pi/N))
     (perimeter over the outer diameter of N tangent disks centred on the vertices) reproduce all 8 recorded floats bit for bit
     (N = 3, 4, 6, 12) and falsification 2's 2.598076211353316. These are formulas fitted to the record, exact on all 9 values; the
     module file is still the source to confirm them.
3. NEW, rounds 33 .. 60 (order and grades from egor_v29_through_egor_2026_12_19.py):
     wheel N = 24, 48, 100, 256 (rounds 38, 40, 41, 42): center 3.1326286132812378, 3.1393502030468667, 3.141075907812829,
       3.141513801144301; outer 2.7709474002805647, 2.946631295625489, 3.0454170466675303, 3.1034299417964957; all below pi,
       outer below center (V29's two asserts);
     langton 11,120 / 20,000 / 50,000 / 100,000 moves (rounds 44, 51, 55, 60): cycles 11, 96, 384, 865 (+0, 40, 88, 64 moves);
       black 846 = B(11), 1872, 5334, 11108 (B(96) = 1866, B(384) = 5322, B(865) = 11094 at the last completed cycle);
       hashes 98cb7803..., d8baf9c6..., 0ad998a1..., 0337225d... ; the masks translate in every cycle.
   So the rounds 33 .. 60 whose witness needs a module drop from 13 to 5.
4. STILL NEEDS THE MODULE FILES (v29m_open): orbits 1 5 29 185 1313 (L = 1 .. 5; not in OEIS, searched 2026-12-20), hierarchy 2 4 6 9
   (L = 3 .. 6) and L = 7 .. 10 (rounds 33, 45, 46, 47), the six spectral rank gates, falsifications 0 (231), 1 (('111', '2')) and
   3 (False), and falsification 6 (wheel.exact_stratum_rank(0.0), round 39).

FALSIFICATION: any assertion failing.
"""
import ast
import hashlib
import json
import math
import pathlib
import sqlite3
import subprocess
import sys
import tempfile
import zipfile
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

N4 = 9 ** 4
SUP = ROOT / "records" / "supplied" / "egor_v29_physarum_recovery_2026_12_19"
OPT_RECEIPT = ROOT / "records" / "supplied" / "egor_rsl_optima_v0_1_2026_12_19" / "run_002" / "receipt.json"
V29_EGOR = ROOT / "math" / "theorems" / "egor_v29_through_egor_2026_12_19.py"
LANGTON_1014 = ROOT / "math" / "theorems" / "langton_ant_highway_2026_10_14.py"


def q(path, sql, args=()):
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


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), allow_nan=False)


# ---- V29's source: the five imports and every call to them --------------------------------------------------------------
src = (SUP / "igor_physarum_direction_v29.py").read_text(encoding="utf-8")
tree = ast.parse(src)
ALIAS = {a.asname: a.name for n in tree.body if isinstance(n, ast.Import) for a in n.names if a.name.startswith("igor_")}
assert ALIAS == {"checkpoint": "igor_checkpoint_v25", "orbit": "igor_commuting_orbits_v21", "reflect": "igor_dual_reflection_v24",
                 "wheel": "igor_wheel_zeom_v28", "ant": "igor_langton_mask_v18"}


def contexts():
    """line ranges -> 'family' or 'falsification/k' or the enclosing function name"""
    out = []
    for fn in (n for n in tree.body if isinstance(n, ast.FunctionDef)):
        out.append((fn.lineno, fn.end_lineno, fn.name))
        for node in ast.walk(fn):
            if isinstance(node, ast.If) and isinstance(node.test, ast.Compare) and isinstance(node.test.left, ast.Name):
                name, val = node.test.left.id, node.test.comparators[0]
                if name in ("family", "cursor") and isinstance(val, ast.Constant):
                    out.append((node.lineno, node.body[-1].end_lineno, "%s=%s" % (name, val.value)))
    return out


CTX = contexts()


def context_of(line):
    tags = [(b - a, t) for a, b, t in CTX if a <= line <= b]
    fam = [t for _, t in sorted(tags) if t.startswith("family=")]
    cur = [t for _, t in sorted(tags) if t.startswith("cursor=")]
    if fam:
        return fam[0][7:] + ("/" + cur[0][7:] if cur else "")
    return sorted(tags)[0][1]


CALLS = sorted({(n.lineno, n.func.value.id, n.func.attr, context_of(n.lineno)) for n in ast.walk(tree)
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name)
                and n.func.value.id in ALIAS})
assert len(CALLS) == 16
assert Counter(a for _, a, _, _ in CALLS) == {"wheel": 5, "orbit": 4, "checkpoint": 3, "reflect": 3, "ant": 1}
assert [(f, c) for _, a, f, c in CALLS if a != "checkpoint"] == [
    ("orbit_count_burnside", "orbits"), ("enumerate_orbits", "orbits"), ("predicted_counts", "hierarchy"),
    ("group_orbits", "hierarchy"), ("wheel_geometry", "wheel"), ("penrose_checks", "spectral"), ("simulate", "langton"),
    ("position_rotate", "falsification/0"), ("word_integer", "falsification/0"), ("reflect", "falsification/1"),
    ("wheel_geometry", "falsification/2"), ("gate", "falsification/3"), ("exact_stratum_rank", "falsification/6")]
assert [(f, c) for _, a, f, c in CALLS if a == "checkpoint"] == [("exclusive_lock", "run_rounds"), ("hash_data", "run_rounds"),
                                                                 ("_atomic_snapshot", "run_rounds")]

# ---- the manifest: the five files and their tests ------------------------------------------------------------------------
MAN = json.loads(OPT_RECEIPT.read_text())["core_sha256_manifest"]
assert len(MAN) == 123
MODS = []
for alias, mod in sorted(ALIAS.items()):
    test = "test_" + mod + ".py"
    in_repo = int(any(p.name == mod + ".py" for p in ROOT.rglob(mod + ".py")))
    MODS.append((alias, mod, MAN["egor_v29_project/" + mod + ".py"], test if "egor_v29_project/" + test in MAN else None,
                 MAN.get("egor_v29_project/" + test), in_repo))
assert [m[5] for m in MODS] == [0, 0, 0, 0, 0]
assert [m[0] for m in MODS if m[3] is None] == ["checkpoint"]                   # the checkpoint module has no test file listed
assert dict((m[1], m[2][:16]) for m in MODS) == {"igor_checkpoint_v25": "bcd095ee868d1efc", "igor_commuting_orbits_v21": "ca0f4ca066630b6c",
                                                 "igor_dual_reflection_v24": "24aecc3002d70b7e", "igor_wheel_zeom_v28": "4c2dd842ee4552a9",
                                                 "igor_langton_mask_v18": "61946cc3963cee9c"}

# ---- the record ----------------------------------------------------------------------------------------------------------
rec = json.loads((SUP / "igor_physarum_audit_v29.json").read_text())
EV = rec["events"]
assert len(EV) == 32
MODULE_OF = {"orbits": "orbit", "hierarchy": "reflect", "wheel": "wheel", "spectral": "wheel", "langton": "ant"}
FALS_MODULE = {0: "orbit", 1: "reflect", 2: "wheel", 3: "wheel", 6: "wheel"}
RECORD = [(e["round"], e["family"], e["task_index"], MODULE_OF.get(e["family"]) or FALS_MODULE[e["task_index"]], canon(e["witness"]))
          for e in EV if e["family"] in MODULE_OF or (e["family"] == "falsification" and e["task_index"] in FALS_MODULE)]
assert len(RECORD) == 24 and Counter(f for _, f, _, _, _ in RECORD) == {"spectral": 6, "orbits": 5, "hierarchy": 4, "wheel": 4,
                                                                         "falsification": 4, "langton": 1}
W_REC = {e["family"] + "/" + str(e["task_index"]): e["witness"] for e in EV}

# ---- CHECKPOINT: V29's own code, the five imports stubbed, evaluate() = the recorded results ---------------------------
LAUNCH = r"""
import json, sys
sup, stubs = sys.argv[1], sys.argv[2]
sys.path[:0] = [stubs, sup]
import igor_physarum_direction_v29 as V
rec = json.load(open(sup + "/igor_physarum_audit_v29.json", encoding="utf-8"))
EV = rec["events"]
NOW = [0]
def evaluate(family, cursor):
    e = [x for x in EV if x["family"] == family and x["task_index"] == cursor]
    assert len(e) == 1
    return {k: e[0][k] for k in ("grade", "claim", "witness", "scope")}
flow = V.pressures_and_flow
def recorded_residual(conductances, precision="float64"):
    out = flow(conductances, precision)
    out["max_conservation_residual"] = EV[NOW[0]]["flux_residual"]
    return out
V.evaluate = evaluate
V.pressures_and_flow = recorded_residual
st = V.initial(V.SEED)
hs = []
for i in range(32):
    NOW[0] = i
    hs.append(V.one_step(st)["event_sha256"])
print(json.dumps({"events": hs, "chain": st["event_chain"], "state_sha256": V.digest(st), "round": st["round"], "keys": sorted(st)}))
"""
with tempfile.TemporaryDirectory() as STUB:
    for mod in ALIAS.values():
        pathlib.Path(STUB, mod + ".py").write_text("# stub: the module file is not in this repository\n")
    r = subprocess.run([sys.executable, "-I", "-B", "-c", LAUNCH, str(SUP), STUB], capture_output=True, text=True, timeout=300)
assert r.returncode == 0, r.stderr[-800:]
CK = json.loads(r.stdout)
assert CK["events"] == [e["event_sha256"] for e in EV] and CK["chain"] == rec["event_chain"] and CK["round"] == 32
assert CK["state_sha256"] == rec["checkpoint_hash"] == "f3c3ec9181f5240a6240ec29a960fe9e909b28d55cb6bf36a7666dc5e77062e0"
assert CK["keys"] == ["conductances", "cursors", "event_chain", "events", "families", "parameters", "round", "schema", "seed"]


# ---- LANGTON -------------------------------------------------------------------------------------------------------------
def langton(n, keep):
    """right on white, left on black, flip, step; start (0,0) heading north (math axes); report with y counted downward"""
    x = y = 0
    dx, dy = 0, 1
    black, pos, flips, snaps = set(), [(0, 0)], [], {}
    for t in range(1, n + 1):
        c = (x, y)
        if c in black:
            dx, dy = -dy, dx
            black.remove(c)
        else:
            dx, dy = dy, -dx
            black.add(c)
        flips.append((x, -y))
        x, y = x + dx, y + dy
        pos.append((x, -y))
        if t in keep:
            snaps[t] = {(a, -b) for a, b in black}
    return snaps, pos, flips


def black_sha256(B):
    return hashlib.sha256("".join("%d,%d\n" % c for c in sorted(B)).encode()).hexdigest()


STEPS = (10288, 11120, 20000, 50000, 100000)
SNAP, POS, FLIPS = langton(100000, set(STEPS))
T0, PER = 9976, 104
SHIFT = (POS[T0 + PER][0] - POS[T0][0], POS[T0 + PER][1] - POS[T0][1])
assert SHIFT == (-2, 2)
assert (POS[T0 - 1 + PER][0] - POS[T0 - 1][0], POS[T0 - 1 + PER][1] - POS[T0 - 1][1]) != SHIFT   # 9,976 is the onset
assert all((POS[t + PER][0] - POS[t][0], POS[t + PER][1] - POS[t][1]) == SHIFT for t in range(T0, 100000 - PER + 1))


def odd_mask(k):
    c = Counter(FLIPS[T0 + PER * k: T0 + PER * (k + 1)])
    return {p for p, v in c.items() if v % 2}


NCYC = (100000 - T0) // PER
MASKS = [odd_mask(k) for k in range(NCYC)]
MASK_ROWS = [(k + 1, len(MASKS[k]), int(k == 0 or MASKS[k] == {(a + SHIFT[0], b + SHIFT[1]) for a, b in MASKS[k - 1]}))
             for k in range(NCYC)]
assert NCYC == 865 and all(o == 34 and t == 1 for _, o, t in MASK_ROWS)
BOUND, _, _ = langton(T0 + PER * 11, {T0 + PER * n for n in range(2, 12)})
assert all(len(BOUND[T0 + PER * n]) == 714 + 12 * n for n in range(2, 12))
LANG = []
for s in STEPS:
    n, rest = divmod(s - T0, PER)
    LANG.append((s, n, rest, len(SNAP[s]), 714 + 12 * n, black_sha256(SNAP[s]), "record" if s == 10288 else "computed"))
assert [(s, n, rest, b, bf) for s, n, rest, b, bf, _, _ in LANG] == [(10288, 3, 0, 750, 750), (11120, 11, 0, 846, 846),
                                                                    (20000, 96, 40, 1872, 1866), (50000, 384, 88, 5334, 5322),
                                                                    (100000, 865, 64, 11108, 11094)]
LW = W_REC["langton/0"]
assert (LANG[0][1], LANG[0][5]) == (LW["cycles"], LW["black_sha256"]) == (3, "eb9fe46c038041930be26b8af8a4ca9d2766457d63c226f53ef6e684ad95a214")
assert [h[:8] for *_, h, _ in LANG[1:]] == ["98cb7803", "d8baf9c6", "0ad998a1", "0337225d"]
OCT = LANGTON_1014.read_text(encoding="utf-8")
for line in ("Highway onset                  Step 9,976", "Highway movement period        104 steps",
             "Displacement per period        (-2, +2)", "Odd-flip mask                  34 cells", "B(n) = 714 + 12n,   n >= 2."):
    assert line in OCT, line


# ---- WHEEL ---------------------------------------------------------------------------------------------------------------
def wheel(N):
    s = math.sin(math.pi / N)
    return N * s, N * s / (1 + s)


WHEEL = []
for k, N in enumerate((3, 4, 6, 12, 24, 48, 100, 256)):
    c, o = wheel(N)
    assert o < c < math.pi
    WHEEL.append((N, c, o, "record" if k < 4 else "computed"))
for k in range(4):
    w = W_REC["wheel/%d" % k]
    assert (w["center_ratio"], w["outer_diameter_ratio"]) == WHEEL[k][1:3]
assert W_REC["falsification/2"]["observed_counterexample"] == wheel(3)[0] == 2.598076211353316
assert [w[1:3] for w in WHEEL[4:]] == [(3.1326286132812378, 2.7709474002805647), (3.1393502030468667, 2.946631295625489),
                                       (3.141075907812829, 3.0454170466675303), (3.141513801144301, 3.1034299417964957)]

REDER = [("checkpoint_hash", rec["checkpoint_hash"], CK["state_sha256"], "V29 digest of the rebuilt round-32 state"),
         ("event_chain", rec["event_chain"], CK["chain"], "V29 one_step x 32 with the recorded results"),
         ("langton/0 black_sha256", LW["black_sha256"], LANG[0][5], "sorted black cells, 'x,y' lines, y down"),
         ("langton/0 cycles", str(LW["cycles"]), str(LANG[0][1]), "(steps - 9976) // 104"),
         ("falsification/2 observed", repr(W_REC["falsification/2"]["observed_counterexample"]), repr(wheel(3)[0]), "3 sin(pi/3)")]
for k in range(4):
    w = W_REC["wheel/%d" % k]
    REDER.append(("wheel/%d center_ratio" % k, repr(w["center_ratio"]), repr(WHEEL[k][1]), "N sin(pi/N)"))
    REDER.append(("wheel/%d outer_diameter_ratio" % k, repr(w["outer_diameter_ratio"]), repr(WHEEL[k][2]), "N sin(pi/N)/(1 + sin(pi/N))"))
assert len(REDER) == 13 and all(a == b for _, a, b, _ in REDER)

# ---- rounds 33 .. 60 (order from egor_v29_through_egor) and what is still open -------------------------------------------
V29T = V29_EGOR.read_text(encoding="utf-8")
ORDER = ("33 hierarchy, 34 evidence, 35 fibonacci, 36 evidence, 37 falsification, 38 wheel, 39 falsification, 40 - 42 wheel,\n"
         "     43 falsification, 44 langton, 45 - 47 hierarchy, 48 fibonacci, 49 - 50 evidence, 51 langton, 52 - 54 fibonacci, 55 langton,\n"
         "     56 - 59 fibonacci, 60 langton")
assert ORDER in V29T and '("computed", 15)' in V29T
REST = []
for part in ORDER.replace("\n", " ").split(","):
    a, fam = part.split()[0], part.split()[-1]
    b = part.split()[2] if " - " in part else a
    REST += [(r, fam) for r in range(int(a), int(b) + 1)]
assert [r for r, _ in REST] == list(range(33, 61))
cur = {f: sum(1 for e in EV if e["family"] == f) for f in ("hierarchy", "fibonacci", "wheel", "langton", "evidence", "falsification")}
A_ = (.74, .60, .45, .30, .55, .20, .85, .40)
B_ = (.98, .70, .90, .50, .80, .65, .30, .60)
WIT = []
for r, fam in REST:
    c = cur[fam]
    cur[fam] += 1
    if fam == "fibonacci":
        a, b = 1, 1
        for _ in range(c + 3):
            a, b = b, a + b
        w, src_ = {"lhs": (a + b) ** 3 - a ** 3 - b ** 3, "rhs": 3 * a * b * (a + b)}, "computed"
    elif fam == "evidence":
        a, b = A_[c], B_[c]
        lo, hi = max(0, a + b - 1), min(a, b)
        w, src_ = {"marginals": [a, b], "joint_bounds": [lo, hi], "covariance_bounds": [lo - a * b, hi - a * b]}, "computed"
    elif fam == "falsification" and c in (5, 7):
        w = {"observed_counterexample": 8, "asserted_value": 5} if c == 5 else \
            {"observed_counterexample": max(0, .74 + .98 - 1) - .74 * .98, "asserted_value": 0.0}
        src_ = "computed"
    elif fam == "wheel":
        N = (3, 4, 6, 12, 24, 48, 100, 256)[c]
        w, src_ = {"center_ratio": wheel(N)[0], "outer_diameter_ratio": wheel(N)[1]}, "formula fitted to the record"
    elif fam == "langton":
        s, n, rest, bl, bf, h, _ = LANG[c]
        w, src_ = {"steps": s, "cycles": n, "independent_oracle": c in (0, 4), "black_sha256": h}, "computed"
    else:
        w, src_ = None, "module"
    WIT.append((r, fam, c, canon(w) if w is not None else None, src_))
assert cur == {"hierarchy": 8, "fibonacci": 12, "wheel": 8, "langton": 5, "evidence": 8, "falsification": 8}
assert Counter(s for *_, s in WIT) == {"computed": 19, "formula fitted to the record": 4, "module": 5}
assert [(r, f, c) for r, f, c, _, s in WIT if s == "module"] == [(33, "hierarchy", 4), (39, "falsification", 6), (45, "hierarchy", 5),
                                                               (46, "hierarchy", 6), (47, "hierarchy", 7)]
assert [(r, c) for r, f, c, _, _ in WIT if f == "wheel"] == [(38, 4), (40, 5), (41, 6), (42, 7)]
assert [(r, c) for r, f, c, _, _ in WIT if f == "langton"] == [(44, 1), (51, 2), (55, 3), (60, 4)]
OPEN = [("orbits", k, "L = %d" % (k + 1), "orbit", "orbit_count_burnside, enumerate_orbits", "recheck", e["round"])
        for k, e in enumerate(e for e in EV if e["family"] == "orbits")]
OPEN += [("hierarchy", k, "L = %d" % (k + 3), "reflect", "predicted_counts, group_orbits", "recheck" if k < 4 else "forward",
          ([e["round"] for e in EV if e["family"] == "hierarchy"] + [33, 45, 46, 47])[k]) for k in range(8)]
OPEN += [("spectral", k, "t = %r" % t, "wheel", "penrose_checks", "recheck", [e["round"] for e in EV if e["family"] == "spectral"][k])
         for k, t in enumerate((0., 1e-10, 1e-6, .125, .5, 1.))]
OPEN += [("falsification", k, p, FALS_MODULE[k], f, "recheck" if k < 4 else "forward", r) for k, p, f, r in (
    (0, "(1, 2, 3)", "position_rotate, word_integer", 17), (1, "('2', '111')", "reflect", 18),
    (3, "all_admissible / finite_iid_episodes", "gate", 23), (6, "t = 0.0", "exact_stratum_rank", 39))]
assert len(OPEN) == 23 and Counter(k for *_, k, _ in OPEN) == {"recheck": 18, "forward": 5}
assert [W_REC["orbits/%d" % k]["formula"] for k in range(5)] == [1, 5, 29, 185, 1313]
assert [W_REC["hierarchy/%d" % k]["formula"] for k in range(4)] == [2, 4, 6, 9]
assert [W_REC["spectral/%d" % k]["symbolic_rank"] for k in range(6)] == [33, 34, 34, 34, 34, 34]

# ---- EGOR: walk 1 .. 9^4, release EGOR_V29_MODULES, read back by SQL -----------------------------------------------------
with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    e.close()
    TB = [("v29m_modules", [("alias", "TEXT PRIMARY KEY"), ("module", "TEXT"), ("sha256", "TEXT"), ("test_file", "TEXT"),
                            ("test_sha256", "TEXT"), ("in_repo", "INTEGER")], MODS),
          ("v29m_calls", [("line", "INTEGER"), ("alias", "TEXT"), ("function", "TEXT"), ("context", "TEXT")], CALLS),
          ("v29m_record", [("round", "INTEGER PRIMARY KEY"), ("family", "TEXT"), ("task_index", "INTEGER"), ("alias", "TEXT"),
                           ("witness", "TEXT")], RECORD),
          ("v29m_rederived", [("item", "TEXT PRIMARY KEY"), ("recorded", "TEXT"), ("rederived", "TEXT"), ("method", "TEXT")], REDER),
          ("v29m_langton", [("steps", "INTEGER PRIMARY KEY"), ("cycles", "INTEGER"), ("rest", "INTEGER"), ("black", "INTEGER"),
                            ("b_formula", "INTEGER"), ("black_sha256", "TEXT"), ("source", "TEXT")], LANG),
          ("v29m_langton_mask", [("cycle", "INTEGER PRIMARY KEY"), ("odd_cells", "INTEGER"), ("translates", "INTEGER")], MASK_ROWS),
          ("v29m_wheel", [("n", "INTEGER PRIMARY KEY"), ("center_ratio", "REAL"), ("outer_ratio", "REAL"), ("source", "TEXT")], WHEEL),
          ("v29m_open", [("family", "TEXT"), ("task_index", "INTEGER"), ("parameter", "TEXT"), ("alias", "TEXT"), ("function", "TEXT"),
                         ("kind", "TEXT"), ("round", "INTEGER")], OPEN),
          ("v29m_witness", [("round", "INTEGER PRIMARY KEY"), ("family", "TEXT"), ("task_index", "INTEGER"), ("witness", "TEXT"),
                            ("source", "TEXT")], WIT)]
    db, checked, files = release(live, td, TB, "EGOR_V29_MODULES")
    assert checked == (18, 4, 45921), checked
    assert files == ["egor.sqlite"] + sorted(t + ".csv" for t, _, _ in TB), files
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                  # EGOR's triggers came through the release

    assert q(db, "SELECT count(*), sum(in_repo), count(test_file) FROM v29m_modules") == [(5, 0, 4)]
    assert q(db, "SELECT sha256 FROM v29m_modules WHERE alias = 'ant'") == [(MAN["egor_v29_project/igor_langton_mask_v18.py"],)]
    assert q(db, "SELECT alias, count(*) FROM v29m_calls GROUP BY alias ORDER BY alias") == [
        ("ant", 1), ("checkpoint", 3), ("orbit", 4), ("reflect", 3), ("wheel", 5)]
    assert q(db, "SELECT line, context FROM v29m_calls WHERE function = 'exact_stratum_rank'") == [(257, "falsification/6")]
    assert q(db, "SELECT alias, count(*) FROM v29m_record GROUP BY alias ORDER BY alias") == [
        ("ant", 1), ("orbit", 6), ("reflect", 5), ("wheel", 12)]
    assert q(db, "SELECT count(*), sum(recorded = rederived) FROM v29m_rederived") == [(13, 13)]
    assert q(db, "SELECT rederived FROM v29m_rederived WHERE item = 'checkpoint_hash'") == [(rec["checkpoint_hash"],)]
    assert q(db, "SELECT steps, black, black_sha256 FROM v29m_langton WHERE source = 'record'") == [
        (10288, 750, "eb9fe46c038041930be26b8af8a4ca9d2766457d63c226f53ef6e684ad95a214")]
    assert q(db, "SELECT count(*) FROM v29m_langton WHERE rest = 0 AND black != b_formula") == [(0,)]
    assert q(db, "SELECT count(*), min(odd_cells), max(odd_cells), sum(translates) FROM v29m_langton_mask") == [(865, 34, 34, 865)]
    assert q(db, "SELECT count(*) FROM v29m_wheel WHERE center_ratio >= ? OR outer_ratio >= center_ratio", (math.pi,)) == [(0,)]
    assert q(db, "SELECT kind, count(*) FROM v29m_open GROUP BY kind ORDER BY kind") == [("forward", 5), ("recheck", 18)]
    assert q(db, "SELECT round FROM v29m_open WHERE kind = 'forward' ORDER BY round") == [(33,), (39,), (45,), (46,), (47,)]
    assert q(db, "SELECT round FROM v29m_witness WHERE source = 'module' ORDER BY round") == [(33,), (39,), (45,), (46,), (47,)]
    assert q(db, "SELECT count(*) FROM v29m_witness a JOIN v29m_open b ON a.round = b.round WHERE a.source = 'module'") == [(5,)]
    assert json.loads(q(db, "SELECT witness FROM v29m_witness WHERE round = 60")[0][0]) == {
        "black_sha256": LANG[4][5], "cycles": 865, "independent_oracle": True, "steps": 100000}

print("EGOR_V29_MODULES released (checked %s): 5 modules (manifest hashes, none in the repo), 16 calls, 24 recorded module rounds; "
      "re-derived 13 of 13: checkpoint f3c3ec91..., chain b2fa69e7..., langton 10288 eb9fe46c... (750 = 714 + 12*3), wheel 8 floats; "
      "new: wheel N 24 48 100 256, langton 11120 20000 50000 100000 (masks translate in 865 cycles); still open: %d (5 forward)"
      % (checked, len(OPEN)))
