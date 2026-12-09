# CLASS: AUDIT
"""
Null-control for pasted_ultimate_algorithms_grok_audit_2026_12_09.py (same date). That audit asserts that the pasted code has ten faults.
A fault assertion is only evidence if it can fail: here each of the audit's ten one-line repairs (the FIX table inside it) is applied, ONE
AT A TIME, to the as-given text, in a scratch copy of the repository layout, and the audit is run on that copy. The audit must fail every time
(its fault assertion for that repair no longer holds). Result on 2026-12-09: 10 of 10 killed (F1, F2, F3, F4cubic, F4quartic, F4companion, F5,
F6, F7, F8). A repair that left the audit green would mean its assertion did not depend on the fault.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_ultimate_algorithms_grok_audit_2026_12_09.py").read_text()
SRC = (ROOT / "records" / "pasted_ultimate_algorithms_as_given_2026_12_09.py").read_text()

start = AUDIT.index("FIX = {")
end = AUDIT.index("\n}\n", start) + 3
ns = {}
exec(AUDIT[start:end], ns)
FIX = ns["FIX"]
assert len(FIX) == 10, sorted(FIX)

with tempfile.TemporaryDirectory() as tmp:
    procs = {}
    for key, replacements in FIX.items():
        text = SRC
        for old, new, count in replacements:
            assert text.count(old) == count, (key, old)
            text = text.replace(old, new)
        assert text != SRC
        d = pathlib.Path(tmp) / key
        (d / "records").mkdir(parents=True)
        (d / "math" / "theorems").mkdir(parents=True)
        (d / "records" / "pasted_ultimate_algorithms_as_given_2026_12_09.py").write_text(text)
        (d / "math" / "theorems" / "audit_copy.py").write_text(AUDIT)
        procs[key] = subprocess.Popen([sys.executable, str(d / "math" / "theorems" / "audit_copy.py")],
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    survived = []
    for key, p in procs.items():
        _, err = p.communicate(timeout=240)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((key, p.returncode, last))
    assert not survived, survived

    # the unchanged as-given text must still pass in the same layout (the copy itself is not what kills)
    d = pathlib.Path(tmp) / "unchanged"
    (d / "records").mkdir(parents=True)
    (d / "math" / "theorems").mkdir(parents=True)
    (d / "records" / "pasted_ultimate_algorithms_as_given_2026_12_09.py").write_text(SRC)
    (d / "math" / "theorems" / "audit_copy.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "audit_copy.py")], capture_output=True, text=True, timeout=240)
    assert r.returncode == 0, r.stderr[-300:]

print("null-control: 10 of 10 single repairs make the audit fail; the unchanged text passes in the same layout")
