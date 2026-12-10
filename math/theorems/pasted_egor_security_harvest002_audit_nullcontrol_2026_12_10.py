# CLASS: AUDIT
"""
Null-control for pasted_egor_security_harvest002_audit_2026_12_10.py (same date): each mutant changes ONE constant or guard of that audit (the counts, the guards, the engine's counts, the third implementation's
guards and delegation, the overwrite case, the permission sets, the line of the family revocation) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_egor_security_harvest002_audit_2026_12_10.py").read_text()
MUTANTS = [
    ("states 114 -> 115", "assert 16 + 49 + 49 == 114 and 114 * 74 == 8436", "assert 16 + 49 + 49 == 115 and 114 * 74 == 8436"),
    ("accepted share 8.0014 -> 8.0015", "== 8.0014 and", "== 8.0015 and"),
    ("mutant sum 1211 -> 1212", "+ 88 + 88 == 1211", "+ 88 + 88 == 1212"),
    ("mutation comparisons x6 -> x7", "assert 8436 * 6 == 50616", "assert 8436 * 7 == 50616"),
    ("guard: e == e_current -> e <= e_current", "and e == e_current", "and e <= e_current"),
    ("guard: subset -> any request", "and rM <= M and", "and True and"),
    ("guard: holder check removed", "return u == ru and r == rr", "return True and r == rr"),
    ("engine: omit_epoch 140 -> 141", '"omit_trust": 675, "omit_epoch": 140,', '"omit_trust": 675, "omit_epoch": 141,'),
    ("engine: 74 actions -> 72", 'and REP["actions_per_state"] == 74', 'and REP["actions_per_state"] == 72'),
    ("third implementation: epoch guard dropped", 'if not ok("epoch", ie == e):', 'if not ok("epoch", True):'),
    ("third implementation: delegation keeps the old slot", '    hold[a["tgt"]] = (e, a["M"])\n    return (e, frozenset(hold.items())), True\n\n\nstart', '    hold.setdefault(a["tgt"], (e, a["M"]))\n    return (e, frozenset(hold.items())), True\n\n\nstart'),
    ("overwrite: B keeps read+write", "== ((0, (0, 1), (0, 1)), True)", "== ((0, (0, 1), (0, 3)), True)"),
    ("permission sets 4 -> 3", "assert len(SETS) == 4", "assert len(SETS) == 3"),
    ("family revocation line 252 -> 253", "in src[251]", "in src[252]"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        d = tmp / ("m%d" % i)
        (d / "math" / "theorems").mkdir(parents=True)
        (d / "security" / "api").mkdir(parents=True)
        shutil.copy(ROOT / "security" / "api" / "auth_postgres.py", d / "security" / "api")
        (d / "security" / "farm").mkdir(parents=True)
        shutil.copy(ROOT / "security" / "farm" / "harvest002_engine.py", d / "security" / "farm")
        (d / "math" / "theorems" / "a.py").write_text(AUDIT.replace(old, new))
        procs.append((label, subprocess.Popen([sys.executable, str(d / "math" / "theorems" / "a.py")], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=120)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    d = tmp / "unchanged"
    (d / "math" / "theorems").mkdir(parents=True)
    (d / "security" / "api").mkdir(parents=True)
    shutil.copy(ROOT / "security" / "api" / "auth_postgres.py", d / "security" / "api")
    (d / "security" / "farm").mkdir(parents=True)
    shutil.copy(ROOT / "security" / "farm" / "harvest002_engine.py", d / "security" / "farm")
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
