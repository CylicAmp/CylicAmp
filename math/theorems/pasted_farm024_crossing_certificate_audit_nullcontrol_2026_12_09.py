# CLASS: AUDIT
"""
Null-control for pasted_farm024_crossing_certificate_audit_2026_12_09.py (same date): each mutant changes ONE constant of that audit to a wrong value (a crossing count, a last-event prime, the
largest-peak prime, the bracket limits, the ledger row count, a level of the width ratio, ...) in a scratch layout (tools/ linked, records/ empty); the copy must exit with an AssertionError.
The unchanged file must pass in the same layout.
"""
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_farm024_crossing_certificate_audit_2026_12_09.py").read_text()
MUTANTS = [
    ("tau = 11 counts 52/51 -> 32/31", "assert (len(u11), len(d11)) == (52, 51) and (len(u23), len(d23)) == (279, 278)", "assert (len(u11), len(d11)) == (32, 31) and (len(u23), len(d23)) == (279, 278)"),
    ("tau = 23 counts 279/278 -> 114/113", "assert (len(u11), len(d11)) == (52, 51) and (len(u23), len(d23)) == (279, 278)", "assert (len(u11), len(d11)) == (52, 51) and (len(u23), len(d23)) == (114, 113)"),
    ("sustained/immediate split", "== (19, 33, 79, 200)", "== (19, 33, 79, 201)"),
    ("last tau = 11 down-crossing 4297 -> 4327", "assert P[d11[-1]] == 4297 and P[d23[-1]] == 60167", "assert P[d11[-1]] == 4327 and P[d23[-1]] == 60167"),
    ("last tau = 23 up-crossing gap", "(P[k_last_up23 - 1], P[k_last_up23]) == (60169, 60209)", "(P[k_last_up23 - 1], P[k_last_up23]) == (60169, 60211)"),
    ("first tau = 11 gap (1259, 1277) -> (1259, 1279)", "assert (P[u11[0][0] - 1], P[u11[0][0]]) == (1259, 1277)", "assert (P[u11[0][0] - 1], P[u11[0][0]]) == (1259, 1279)"),
    ("quoted bracket lower end 11.353641074 -> 11.353641150", 'assert Q("11.353641074") <= lo and hi <= Q("11.353641152")', 'assert Q("11.353641150") <= lo and hi <= Q("11.353641152")'),
    ("five largest rows: 20477 -> 14281", "top5 == [59333, 17291, 58309, 22613, 20477]", "top5 == [59333, 17291, 58309, 22613, 14281]"),
    ("largest D(p^-) to 60209 at 55603 -> 59333", "assert all_before[1] == 55603", "assert all_before[1] == 59333"),
    ("claimed width ratio", "w1 / Q(14, 10 ** 11) > 500", "w1 / Q(14, 10 ** 11) > 6000"),
    ("closest bracket end to tau = 11", "assert float(close11) > 0.004", "assert float(close11) > 0.005"),
    ("ledger rows 661 -> 641", "assert len(rows) == 1 + 52 + 51 + 279 + 278", "assert len(rows) == 1 + 32 + 51 + 279 + 278"),
    ("D(1433) below 11 -> below 10", "C.D_after(IDX[1433])[1] < 11 and IDX[1433] in d11", "C.D_after(IDX[1433])[1] < 10 and IDX[1433] in d11"),
    ("gap 52 at 59333 -> 50", '59333: ("26.55680", 52)', '59333: ("26.55680", 50)'),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)

    def layout(name, text):
        d = tmp / name
        (d / "math" / "theorems").mkdir(parents=True)
        (d / "records").mkdir()
        os.symlink(ROOT / "tools", d / "tools")
        (d / "math" / "theorems" / "a.py").write_text(text)
        return subprocess.Popen([sys.executable, str(d / "math" / "theorems" / "a.py")], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        procs.append((label, layout("m%d" % i, AUDIT.replace(old, new))))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=280)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    p0 = layout("unchanged", AUDIT)
    out, err = p0.communicate(timeout=280)
    assert p0.returncode == 0 and "all assertions passed" in out, err[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
