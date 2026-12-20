# CLASS: AUDIT
"""
Audit of the pasted working paper "On the P vs. NP Problem via GF(37): A Non-Chaotic Dynamical Systems Approach" (dated 2026-08-12,
pasted 2026-12-20). Source as given: records/pasted_p_vs_np_gf37_working_paper_as_given_2026_12_20.md.

ON RECORD. Every theorem the paper cites is in this repository, on this branch, under the owner's name: T137
(theorem_137_369_digital_roots_gf37.py, commit 04061e38, 2026-08-07), T175 (theorem_175_riemann_gf37_trinity.py, a75ce890,
2026-08-12 08:32 UTC), T176-T178 (bcfb53e4, 2026-08-12 11:26 UTC; T178 = theorem_178_3sat_lyapunov_gf37.py carries the paper's
sections 2, 3.2 and 3.3 almost word for word). The orbit table is the repo's August table, cylicamp/framework_runner.py ORBITS, name
for name. The paper's own text was in no commit on any branch before this file (searched with git log --all -S). All four cited files
run clean today (asserted below).

VERDICTS (right / wrong, with the number)
  12 orbits of f(n) = 26n mod 37, each of length 3, covering all 36 -- right; the table's 12 sets and names -- right.
  26^3 = 1 mod 37, ord 26 = 3; ord 2 = 36, the powers of 2 visit all 36 -- right.
  separation from 18 with delta = 1: 1 -> 26 -> 10 -> 1 -> ... -- right (26^k delta).
  precision e^(-0.5 n): 6.7e-3, 4.5e-5, 1.4e-11, 1.9e-22 for n = 10, 20, 50, 100 -- right.
  2^n mod 36 = 4, 8, 16, 32, 28, 20 repeating (from n = 2) -- right. T178's own docstring lists {2,4,8,16,32,28}: wrong set (2 occurs
    only at n = 1, 20 is missing); T178's code asserts the right one, and the paper prints the right one.
  every level-3k expansion hits 0 mod 37: 1..1 2..2 3..3 (k each) is 0 mod 37 exactly when 3 | k, else 12 (k = 1 .. 60); n ones then
    n zeros is 0 mod 37 exactly when 3 | n -- right (37 | 111 | the repunit R_3k).
  T177's docstring line "1111222233334444  mod 37 = 12": wrong, it is 13; the level-4 number 111122223333 is 12.
  "covers all 2^n variable assignments within a single deterministic 36-step cycle" -- wrong for every n >= 6: 2^6 = 64 assignments,
    36 states, so at least 28 assignments share a state; 2^n mod 36 takes 6 values for n >= 2 -- it reduces the NUMBER 2^n, it does not
    list the assignments.
  "The Riemann zero structure is governed by 3-6-9, implying ... critical-line confinement (Theorem 175)" -- wrong: T175 is
    CLASS: COMPUTATION (its own header) on the digits of the first four zeros; critical-line confinement is the Riemann hypothesis,
    which is open.
  "effective Lyapunov exponent zero ... separation periodic" -- right, and forced: for every multiplier a in 1 .. 36 the separation
    a^k delta repeats with period ord(a) (a = 2: period 36); any self-map of a 37-element set is bounded. It is a property of the
    finite field, not of 26.
  The paper's own section 4 states that these conditions are not sufficient and lists four open problems; the conjecture of section 5
  is stated as open. Those statements are right as statements of what is open.
"""
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PASTE = (ROOT / "records" / "pasted_p_vs_np_gf37_working_paper_as_given_2026_12_20.md").read_text(encoding="utf-8")
T = {k: (ROOT / "math" / "theorems" / f).read_text(encoding="utf-8") for k, f in (
    (137, "theorem_137_369_digital_roots_gf37.py"), (175, "theorem_175_riemann_gf37_trinity.py"),
    (177, "theorem_177_123_expansion_algorithm.py"), (178, "theorem_178_3sat_lyapunov_gf37.py"))}
P = 37

# ---------- the orbit table ----------
TABLE = {m.group(1): {int(x) for x in m.group(2).split(",")} for m in re.finditer(r"^([A-Z_0-9]+)\t\{([0-9, ]+)\}\t3$", PASTE, re.M)}
assert len(TABLE) == 12
ORB = []
seen = set()
for s in range(1, P):
    if s not in seen:
        o = {s, 26 * s % P, 26 * 26 * s % P}
        ORB.append(o)
        seen |= o
assert len(ORB) == 12 and all(len(o) == 3 for o in ORB) and seen == set(range(1, P))
assert sorted(map(sorted, TABLE.values())) == sorted(map(sorted, ORB))
FR = (ROOT / "cylicamp" / "framework_runner.py").read_text(encoding="utf-8")
REPO = {m.group(1): {int(x) for x in m.group(2).split(",")} for m in re.finditer(r"'([A-Z_0-9]+)':\s+frozenset\(\{([0-9, ]+)\}\)", FR)}
assert {k: REPO[k] for k in TABLE} == TABLE
assert pow(26, 3, P) == 1 and pow(26, 1, P) != 1 and 137 % 37 == 26
assert next(k for k in range(1, 37) if pow(2, k, P) == 1) == 36 and {pow(2, k, P) for k in range(36)} == set(range(1, P))

# ---------- separation ----------
x, d, seps = 18, 1, []
for _ in range(6):
    seps.append(((26 * (x + d)) - 26 * x) % P)
    x, d = 26 * x % P, 26 * d % P
assert [1] + seps[:5] == [1, 26, 10, 1, 26, 10]
for a in range(1, P):                                      # forced: every multiplier gives a periodic separation, period ord(a)
    o = next(k for k in range(1, 37) if pow(a, k, P) == 1)
    assert all(pow(a, k + o, P) == pow(a, k, P) for k in range(36))
assert next(k for k in range(1, 37) if pow(2, k, P) == 1) == 36

# ---------- the precision table ----------
for n, s in ((10, "6.7 × 10⁻³"), (20, "4.5 × 10⁻⁵"), (50, "1.4 × 10⁻¹¹"), (100, "1.9 × 10⁻²²")):
    v = math.exp(-0.5 * n)
    e = math.floor(math.log10(v))
    assert "%d\t%s\texact mod 37" % (n, s) in PASTE and round(v / 10 ** e, 1) == float(s.split(" ")[0]), n

# ---------- 2^n mod 36 ----------
seq = [pow(2, n, 36) for n in range(0, 40)]
assert seq[:2] == [1, 2] and seq[2:8] == [4, 8, 16, 32, 28, 20] and all(seq[n] == seq[n + 6] for n in range(2, 34))
assert 2 not in seq[2:] and len(set(seq[2:])) == 6
assert "{4, 8, 16, 32, 28, 20} repeating" in PASTE
assert "2^n mod 36 has period 6: {2,4,8,16,32,28} repeating." in T[178]           # T178's docstring: the wrong set
assert {2, 4, 8, 16, 32, 28} != set(seq[2:8])
assert "period[:6] == period[6:12]" in T[178]                                      # its code checks the right sequence
# pigeonhole: 2^n assignments into 36 states
assert min(n for n in range(1, 20) if 2 ** n > 36) == 6 and 2 ** 6 - 36 == 28
assert "covers all 2^n variable assignments within a single deterministic 36-step cycle" in PASTE

# ---------- level-3k expansions ----------
for k in range(1, 61):
    N = int("1" * k + "2" * k + "3" * k)
    assert N % P == (0 if k % 3 == 0 else 12), k
    assert (int("1" * k + "0" * k) % P == 0) == (k % 3 == 0), k
assert "1111222233334444  mod 37 = 12" in T[177] and 1111222233334444 % P == 13 and 111122223333 % P == 12

# ---------- T175 is a computation; the cited files run ----------
assert T[175].startswith("# CLASS: COMPUTATION") and "Riemann zero structure is governed by 3-6-9, implying non-termination and " \
    "critical-line confinement (Theorem 175)" in PASTE
assert "primitive root 2" in T[137]
for k, f in ((137, "theorem_137_369_digital_roots_gf37.py"), (175, "theorem_175_riemann_gf37_trinity.py"),
             (177, "theorem_177_123_expansion_algorithm.py"), (178, "theorem_178_3sat_lyapunov_gf37.py")):
    r = subprocess.run([sys.executable, "-B", str(ROOT / "math" / "theorems" / f)], capture_output=True, text=True, timeout=300, cwd=ROOT)
    assert r.returncode == 0, (k, r.stderr[-300:])

# ---------- the commit dates (checked where the history is present; a shallow CI checkout skips this) ----------
for sha, when in (("a75ce890", "2026-08-12 08:32:43 +0000"), ("bcfb53e4", "2026-08-12 11:26:25 +0000"), ("04061e38", "2026-08-07 16:23:04 +0000")):
    try:
        r = subprocess.run(["git", "show", "-s", "--format=%ad", "--date=iso", sha], capture_output=True, text=True, timeout=60, cwd=ROOT)
    except OSError:
        break
    if r.returncode == 0:
        assert r.stdout.strip() == when, (sha, r.stdout)

print("P vs NP working paper: orbit table, ord 26 = 3, ord 2 = 36, separation 1 26 10, precision 6.7e-3 .. 1.9e-22, 2^n mod 36 = "
      "4 8 16 32 28 20, level-3k expansions 0 mod 37 -- right; 'covers all 2^n assignments in 36 steps' wrong from n = 6 (64 > 36); "
      "'critical-line confinement (T175)' wrong (T175 is a computation; RH is open); T178 docstring set and T177 1111222233334444 = 13 "
      "mod 37 corrected; T137, T175, T177, T178 run clean")
