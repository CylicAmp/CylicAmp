# CLASS: AUDIT
"""
Audit of the owner's EGOR V4.5 script "farm_fibonacci.py" (pasted 2026-12-13; kept byte for byte in
records/pasted_egor_v4_5_farm_fibonacci_as_given_2026_12_13.py). Its README names the source: the owner's "Fibonacci-Consecutive Path Bifurcation &
Population Invariants", and labels two operators "User alternating accumulation" and "User lemma". It copies the V4.4 database
(EGOR_path_audit_v4_4/egor_v4_4.sqlite), adds five tables and four operators, and checks every inherited row against the parent.

RIGHT, every line (recomputed below without the script, then the script itself run as given on a stand-in parent database):
  * progression: n || n+1 = 11n + 1 -> 12, 23, 34, ..., 89 (steps of 11); its digit sum is the population n + (n + 1) = 2n + 1 (steps of 2); same root.
  * accumulation, the owner's pairs: 12 + 34 + 56 + 78 -> 12, 46, 102, 180 = A(m) = 11m^2 + m; mirror 21 + 43 + 65 + 87 -> 21, 64, 129, 216 = B(m) = 11m^2 + 10m;
    population S(m) = 1 + 2 + ... + 2m = m(2m + 1) -> 3, 10, 21, 36 (the triangular numbers T(2m)).
    A - S = 9m^2, B - A = 9m, A + B = 11 S, and A, B, S share one digital root -- for every m (checked to 10,000), not only m = 1..4.
  * bifurcation (the owner's lemma): F(k+1) - (F(k) + 1) = F(k-1) - 1, first nonzero at k = 4 (F(3) - 1 = 1); 10a + b - (11a + 1) = the same delta;
    with one-digit entries the decimal concatenations differ by it too (k = 2..5; from F = 8, 13 the widths differ, kept apart as the script says).
  * modular census: 1 + 44 A = (22m + 1)^2 and 1 + 44 B = (22m + 10)^2 - 99, so with gcd(22, q) = 1 both images are the squares mod q moved by a bijection.
    period, A image, B image, joint (A, B) image:
      9: 9, 4, 4, 4      37: 37, 19, 19, 37      73: 73, 37, 37, 73      333: 333, 76, 76, 148
      657: 657, 148, 148, 292      2701: 2701, 703, 703, 2701      24309: 24309, 2812, 2812, 10804   (the script's assertion -- right)
    Why: B - A = 9m, so where 9 does not divide q the pair fixes m (joint image = q); mod 9 B = A, so the joint image is A's 4 values (fibers 2, 2, 2, 3),
    and by CRT the joint image is 4q/9 when 9 | q: 148, 292, 10804. Fiber counts: 9 -> 3 x 2 + 1 x 3; 333 -> 111 x 2 + 37 x 3; 657 -> 219 x 2 + 73 x 3;
    24309 -> 8103 x 2 + 2701 x 3; the others all 1.
  * counts: new tables 5; new rows 8 + 4 + 20 + 7 + 11 fiber rows + 4 operators = 54; checks 8 + 4 + 20 + (9 + 37 + 73 + 333 + 657 + 2701 + 24309) = 28,151.
  * run as given on a stand-in V4.4 (two tables, 177 rows): finishes, parent rows verified, integrity ok, zip tested.
CONNECTED: the run summary JSON of 2026-12-13 (pasted_run_summary_json_audit_2026_12_13.py) gives 105 tables, 807,849 records and 77 operators. If that JSON is
  V4.4 -- the paste does not say which version it is -- this script produces 110 tables, 807,903 rows and 81 operators.
THE OWNER'S SOURCE IN THE REPO: the consecutive sums of 2026-11-22 (owner_work/PROCESS.md; pasted_consecutive_sums_99_rows_audit_2026_11_22.py):
  1 + 2 = 3 -> 2 + 3 = 5 -> ... -> 99 + 100 = 199, each row 2n + 1, roots 3 5 7 9 2 4 6 8 1. V4.5's "population" of the pair n || n + 1 is that row:
  12 -> 3, 23 -> 5, ..., 89 -> 17. V4.5's S(m) = 1 + 2 + ... + 2m is the sum of those rows at odd n: 3 -> 3 + 7 = 10 -> 10 + 11 = 21 -> 21 + 15 = 36.
  The pair is 11n + 1 because the second digit is the first plus 1 (10n + n + 1); the digit sum is the row because it adds the same two numbers.
  The V4.4 database is not in the repository; the script was run on a stand-in parent.

FALSIFICATION: any assertion failing.
"""
import pathlib
import sqlite3
import subprocess
import sys
import tempfile
from collections import Counter
from math import gcd

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "records" / "pasted_egor_v4_5_farm_fibonacci_as_given_2026_12_13.py"


def dr(x):
    return 0 if x == 0 else 1 + (x - 1) % 9


def cat(a, b):
    return int(f"{a}{b}")


# progression
prog = [cat(n, n + 1) for n in range(1, 9)]
assert prog == [12, 23, 34, 45, 56, 67, 78, 89] and all(p == 11 * n + 1 for n, p in enumerate(prog, 1))
assert all(sum(map(int, str(p))) == 2 * n + 1 and dr(p) == dr(2 * n + 1) for n, p in enumerate(prog, 1))

# the owner's 11-22 rows n + (n + 1) = 2n + 1 are V4.5's populations; S(m) adds the rows at odd n
src = (ROOT / "math" / "theorems" / "pasted_consecutive_sums_99_rows_audit_2026_11_22.py").read_text()
assert "S(n) = n + (n+1) = 2n + 1" in src
ROWS = {n: n + (n + 1) for n in range(1, 100)}
assert [sum(map(int, str(p))) for p in prog] == [ROWS[n] for n in range(1, 9)] == [3, 5, 7, 9, 11, 13, 15, 17]
assert [sum(ROWS[2 * j - 1] for j in range(1, m + 1)) for m in range(1, 5)] == [3, 10, 21, 36]
assert [dr(ROWS[n]) for n in range(1, 10)] == [3, 5, 7, 9, 2, 4, 6, 8, 1]

# accumulation (the owner's pairs) and the polynomial extension
A = lambda m: 11 * m * m + m
B = lambda m: 11 * m * m + 10 * m
S = lambda m: m * (2 * m + 1)
assert [sum(cat(2 * j - 1, 2 * j) for j in range(1, m + 1)) for m in range(1, 5)] == [12, 46, 102, 180] == [A(m) for m in range(1, 5)]
assert [sum(cat(2 * j, 2 * j - 1) for j in range(1, m + 1)) for m in range(1, 5)] == [21, 64, 129, 216] == [B(m) for m in range(1, 5)]
assert [S(m) for m in range(1, 5)] == [3, 10, 21, 36] == [sum(range(1, 2 * m + 1)) for m in range(1, 5)]
for m in range(1, 10001):
    assert A(m) - S(m) == 9 * m * m and B(m) - A(m) == 9 * m and A(m) + B(m) == 11 * S(m) and dr(A(m)) == dr(B(m)) == dr(S(m))
    assert 1 + 44 * A(m) == (22 * m + 1) ** 2 and 1 + 44 * B(m) == (22 * m + 10) ** 2 - 99 and 8 * S(m) + 1 == (4 * m + 1) ** 2

# bifurcation
F = [0, 1]
for _ in range(22):
    F.append(F[-1] + F[-2])
deltas = [F[k + 1] - F[k] - 1 for k in range(2, 22)]
assert deltas == [F[k - 1] - 1 for k in range(2, 22)] and deltas[:3] == [0, 0, 1]
assert all(10 * F[k] + F[k + 1] - (11 * F[k] + 1) == F[k + 1] - F[k] - 1 for k in range(2, 22))
assert [k for k in range(2, 22) if F[k + 1] < 10 and F[k] + 1 < 10] == [2, 3, 4, 5]
assert all(cat(F[k], F[k + 1]) - cat(F[k], F[k] + 1) == F[k - 1] - 1 for k in range(2, 6))

# modular census and fibers
CENSUS = {9: (4, 4, 4), 37: (19, 19, 37), 73: (37, 37, 73), 333: (76, 76, 148), 657: (148, 148, 292), 2701: (703, 703, 2701), 24309: (2812, 2812, 10804)}
FIBERS = {9: {2: 3, 3: 1}, 37: {1: 37}, 73: {1: 73}, 333: {2: 111, 3: 37}, 657: {2: 219, 3: 73}, 2701: {1: 2701}, 24309: {2: 8103, 3: 2701}}
for q, (ia, ib, joint) in CENSUS.items():
    assert gcd(22, q) == 1 and gcd(44, q) == 1
    aa = [A(m) % q for m in range(q)]
    bb = [B(m) % q for m in range(q)]
    squares = len({m * m % q for m in range(q)})
    cc = Counter(zip(aa, bb))
    assert (len(set(aa)), len(set(bb)), len(cc)) == (ia, ib, joint) and ia == squares
    assert dict(Counter(cc.values())) == FIBERS[q]
    assert joint == (q if q % 9 else 4 * q // 9)
    # least period q: A(m + t) - A(m) = 22mt + 11t^2 + t vanishes for all m only when q | 22t, i.e. q | t
    assert all(any((A(m + t) - A(m)) % q for m in range(q)) for t in range(1, min(q, 60)))
NEW_ROWS = 8 + 4 + 20 + len(CENSUS) + sum(len(v) for v in FIBERS.values()) + 4
assert NEW_ROWS == 54
CHECKS = 8 + 4 + 20 + sum(CENSUS)
assert CHECKS == 28151
# if the 2026-12-13 JSON (105 tables, 807,849 records, 77 operators) is V4.4:
assert (105 + 5, 807849 + NEW_ROWS, 77 + 4) == (110, 807903, 81)

# the script as given, on a stand-in parent
with tempfile.TemporaryDirectory() as tmp:
    t = pathlib.Path(tmp)
    (t / "EGOR_path_audit_v4_4").mkdir()
    (t / "EGOR_path_audit_v4_5").mkdir()
    c = sqlite3.connect(t / "EGOR_path_audit_v4_4" / "egor_v4_4.sqlite")
    c.execute("create table recursive_operators (name TEXT, domain TEXT, formula TEXT, invariant TEXT, source TEXT)")
    c.executemany("insert into recursive_operators values (?,?,?,?,?)", [("op%d" % i, "d", "f", "i", "s") for i in range(77)])
    c.execute("create table stub_data (x INTEGER)")
    c.executemany("insert into stub_data values (?)", [(i,) for i in range(100)])
    c.commit()
    c.close()
    run = t / "EGOR_path_audit_v4_5" / "farm_fibonacci.py"
    run.write_bytes(SCRIPT.read_bytes())
    r = subprocess.run([sys.executable, "-I", str(run)], capture_output=True, text=True, timeout=300, cwd=tmp)
    assert r.returncode == 0, r.stderr[-500:]
    import json
    res = json.loads((t / "EGOR_path_audit_v4_5" / "results.json").read_text())
    assert (res["parent_tables"], res["tables"], res["parent_rows"], res["rows"], res["new_rows"]) == (2, 7, 177, 231, NEW_ROWS)
    assert res["checks"] == CHECKS and res["new_operators"] == 4 and res["integrity"] == "ok"
    assert [tuple(x) for x in res["crt_census"]] == [(q, q) + v for q, v in CENSUS.items()]
    assert (t / "EGOR_path_audit_v4_5.zip").exists()

print("progression 12 .. 89 = 11n + 1; A = 11m^2 + m, B = 11m^2 + 10m, S = m(2m + 1); A - S = 9m^2, B - A = 9m, A + B = 11S (to m = 10,000)")
print("census right: 24309 -> 2812, 2812, 10804 (= 4 x 24309 / 9); new rows 54, checks 28,151; script runs as given")
print("all assertions passed")
