# CLASS: AUDIT
"""
Null-control for pasted_egor_relativistic_time_audit_2026_12_12.py (same date): each mutant changes ONE input or formula (Earth radius, r_s, perihelion,
the time L_B multiplies, the exact Schwarzschild integral, P = eps, the diffusion factor, the year, the zenith delay, the printed spread) in a scratch copy;
the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_egor_relativistic_time_audit_2026_12_12.py").read_text()
MUTANTS = [
    ("Earth radius WGS84 6,378.137 km", "R_SUN, R_EARTH = 695700000, 6378100", "R_SUN, R_EARTH = 695700000, 6378137"),
    ("r_s unrounded", 'RS = mpf("2953.25")', 'RS = mpf("2953.2500761")'),
    ("perihelion 1 km less", "PERI, APH = 147099894000, 152087774000", "PERI, APH = 147099893000, 152087774000"),
    ("L_B on the centre time", "clock = LB * mpf(surface.numerator) / surface.denominator", "clock = LB * mpf(center.numerator) / center.denominator"),
    ("exact integral with + r_s", "exact = RS / C * log((AU - RS) / (R_SUN - RS))", "exact = RS / C * log((AU + RS) / (R_SUN + RS))"),
    ("P = 1 - eps", "abs(P - eps) < mpf", "abs(P - (1 - eps)) < mpf"),
    ("diffusion factor 2", "t3 = 3 * mpf(R_SUN) ** 2", "t3 = 2 * mpf(R_SUN) ** 2"),
    ("365-day year", "JULIAN_YEAR = 31557600", "JULIAN_YEAR = 31536000"),
    ("zenith delay 2.437 m", 'ZENITH = mpf("2.436")', 'ZENITH = mpf("2.437")'),
    ("spread printed ...569", '"spread": (spread, 12, "16.63777679157"),', '"spread": (spread, 12, "16.637776791569"),'),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        f = tmp / ("m%d.py" % i)
        f.write_text(AUDIT.replace(old, new))
        procs.append((label, subprocess.Popen([sys.executable, str(f)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=600)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    f = tmp / "unchanged.py"
    f.write_text(AUDIT)
    r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=600)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
