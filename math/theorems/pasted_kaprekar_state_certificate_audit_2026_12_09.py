# CLASS: AUDIT
"""
Audit of the owner's pasted file "Exhaustive decimal Kaprekar certificate, retaining leading zeroes" (2026-12-09; kept as given in
records/pasted_kaprekar_state_certificate_as_given_2026_12_09.py). Prior art in the repository: records/HANDOFF_UNIFIED_2026_12_02.md section 10.4 ("for four-digit Kaprekar with leading-zero
padding every non-repdigit reaches 6174 in at most seven steps; all 10000 padded states were checked") and math/theorems/kaprekar_and_physics_mapping_supplied_audit_2026_10_04.py (6174 is a fixed
point). Published: every four-digit number with two distinct digits reaches 6174 within seven iterations (Wikipedia "Kaprekar's routine", fetched 2026-12-09). What the file adds: the iteration
histogram, a 54-state compression of the map with a rank table (at most 6 transitions to the fixed state), and the identity K(n) = 16 v mod 37.

THE FILE'S MATHEMATICS: for a four-digit string (leading zeros kept) with digits a >= b >= c >= d let u = a - d, v = b - c. Then K(n) = desc - asc = 999 u + 90 v, so the next state depends on (u, v)
only: the map lives on the 54 states 1 <= u <= 9, 0 <= v <= u, with the fixed state (6, 2) (6174 = 999 x 6 + 90 x 2). rank(s) is the number of transitions from s to (6, 2) (BFS, levels 1..6).
K(n) = 999 u + 90 v and 999 = 27 x 37, so K(n) = 90 v = 16 v (mod 37).

RIGHT (re-run with an independent implementation, digit sorting only, no gaps / transition):
  * the file runs and its assertions pass; the output is the rank table and the histogram below. 
  * every non-repdigit n in 0..9999 (9,990 numbers) reaches 6174; the number needing t iterations (0 = 6174 itself) is 1, 383, 576, 2400, 1272, 1518, 1656, 2184 for t = 0..7, total 9,990, maximum 7;
    the ten repdigits map to 0; 6174 is the only fixed point other than 0 and the only cycle of the map on 0..9999 apart from 0.
  * the 54 states are exactly the pairs (gaps) that occur; the next state is a function of the current state (checked on all 9,990 numbers); the rank table of the file (rows u = 1..9) is the BFS from (6, 2);
    iterations(n) = rank(state(n)) + 1 for every n other than 6174; the numbers per state sum to the histogram (e.g. 384 numbers have state (6, 2), 383 of them other than 6174).
  * K(n) = 16 v (mod 37) for all n; 6174 = 32 (mod 37) = 16 x 2; since 16 is invertible mod 37 and v <= 9, K(n) mod 37 determines v (and K(n) mod 999 = 90 v determines v as well).
  * the file's checks are sharp: seven mutants of its constants (a histogram entry, the state count, the 37 coefficient, the number of BFS levels, the iteration cap, the digit padding) each fail it;
    without leading zeros the histogram changes, so the padding is what the certificate certifies.
FAULT THAT CHANGES A RESULT (typo): the last line of the paste is a stray `p`. After "All checks passed." it raises NameError: name 'p' is not defined and the script exits 1. Without that line it exits 0.
Ledger written: records/kaprekar_state_ledger_2026_12_09.csv (u, v, rank, numbers with that state, 54 rows).
"""
import csv
import pathlib
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[2]
GIVEN = (ROOT / "records" / "pasted_kaprekar_state_certificate_as_given_2026_12_09.py").read_text()


def kap(n, pad=True):
    s = f"{n:04d}" if pad else str(n)
    return int("".join(sorted(s, reverse=True))) - int("".join(sorted(s)))


def state(n):
    a, b, c, d = sorted(f"{n:04d}", reverse=True)
    return int(a) - int(d), int(b) - int(c)


def steps(n, limit=12):
    t = 0
    while n != 6174:
        n = kap(n)
        t += 1
        if t > limit or n == 0:
            return None
    return t


# ----------------------------------------------------------------------------- the whole map, independently
repdigits = [n for n in range(10000) if len(set(f"{n:04d}")) == 1]
assert len(repdigits) == 10 and all(kap(n) == 0 for n in repdigits)
hist, t_of = Counter(), {}
for n in range(10000):
    if n in repdigits:
        continue
    t_of[n] = steps(n)
    assert t_of[n] is not None, n
    hist[t_of[n]] += 1
assert [hist[t] for t in range(8)] == [1, 383, 576, 2400, 1272, 1518, 1656, 2184] and sum(hist.values()) == 9990 and max(hist) == 7 and 8 not in hist
# fixed points and cycles of the map on 0..9999
fixed = [n for n in range(10000) if kap(n) == n]
assert fixed == [0, 6174]
for n in range(10000):                                                  # every orbit ends in 0 or 6174: no other cycle
    seen = set()
    m = n
    while m not in seen:
        seen.add(m)
        m = kap(m)
    assert m in (0, 6174)
assert {m for m in range(10000) if kap(m) in (0,) and m not in repdigits} == set()                 # only repdigits map to 0

# ----------------------------------------------------------------------------- the 54 states
non_rep = [n for n in range(10000) if n not in repdigits]
st = Counter(state(n) for n in non_rep)
assert sorted(st) == sorted((u, v) for u in range(1, 10) for v in range(u + 1)) and len(st) == 54
for n in non_rep:                                                         # the next state depends on the state only: K = 999 u + 90 v
    u, v = state(n)
    assert kap(n) == 999 * u + 90 * v and state(kap(n)) == state(999 * u + 90 * v)
nxt = {s: state(999 * s[0] + 90 * s[1]) for s in st}
rank = {(6, 2): 0}
for level in range(1, 7):
    for s in st:
        if s not in rank and nxt[s] in rank and rank[nxt[s]] == level - 1:
            rank[s] = level
    # states ranked at this level are decided from the previous level only
assert len(rank) == 54 and max(rank.values()) == 6
TABLE = {1: [4, 3], 2: [3, 2, 5], 3: [5, 2, 4, 5], 4: [3, 6, 1, 2, 3], 5: [5, 6, 6, 4, 4, 4], 6: [5, 6, 0, 2, 3, 4, 3], 7: [3, 2, 4, 5, 2, 4, 2, 5],
         8: [5, 2, 5, 4, 1, 6, 1, 4, 5], 9: [3, 3, 2, 2, 6, 6, 6, 2, 2, 3]}
assert all([rank[u, v] for v in range(u + 1)] == TABLE[u] for u in TABLE)                                  # the file's printed table
per_rank = Counter(rank.values())
assert sorted(per_rank.items()) == [(0, 1), (1, 3), (2, 12), (3, 10), (4, 10), (5, 10), (6, 8)] and sum(per_rank.values()) == 54        # states per rank
for n in non_rep:
    if n != 6174:
        assert t_of[n] == rank[state(n)] + 1
assert t_of[7641] == 1 and kap(7641) == 6174 and kap(6174) == 6174 and 6174 == 999 * 6 + 90 * 2 and 6174 == 2 * 3 ** 2 * 7 ** 3
assert st[(6, 2)] == 384 and sum(1 for n in non_rep if state(n) == (6, 2) and n != 6174) == 383 == hist[1]
by_rank = Counter()
for s, c in st.items():
    by_rank[rank[s]] += c
assert by_rank[0] - 1 == hist[1] and all(by_rank[r - 1] == hist[r] for r in range(2, 8)) and sum(st.values()) == 9990
assert sorted(by_rank.items()) == [(0, 384), (1, 576), (2, 2400), (3, 1272), (4, 1518), (5, 1656), (6, 2184)]                      # numbers per rank

# ----------------------------------------------------------------------------- mod 37
assert 999 == 27 * 37 and 90 % 37 == 16 and 6174 % 37 == 32 == (16 * 2) % 37
for n in non_rep:
    u, v = state(n)
    assert kap(n) % 37 == (16 * v) % 37 and kap(n) % 999 == 90 * v
assert len({(16 * v) % 37 for v in range(10)}) == 10 and {(16 * v) % 37 for v in range(10)} == {0, 16, 32, 11, 27, 6, 22, 1, 17, 33}

# ----------------------------------------------------------------------------- leading zeroes matter (control)
def steps_unpadded(n, limit=12):
    t = 0
    while n != 6174:
        n = kap(n, pad=False)
        t += 1
        if t > limit or n == 0:
            return None
    return t


hist_unpadded = Counter(steps_unpadded(n) for n in non_rep)
assert hist_unpadded != Counter({t: hist[t] for t in range(8)}) and None in hist_unpadded                  # without padding some numbers never reach 6174

# ----------------------------------------------------------------------------- the paste as a script: the stray p, and mutants of its constants
def run(text):
    with tempfile.TemporaryDirectory() as tmp:
        f = pathlib.Path(tmp) / "k.py"
        f.write_text(text)
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout, (r.stderr.strip().splitlines() or [""])[-1]


code, out, err = run(GIVEN)
assert code == 1 and err == "NameError: name 'p' is not defined" and out.rstrip().endswith("All checks passed.")
clean = GIVEN.rstrip("\n")
assert clean.endswith("\np")
clean = clean[:-1].rstrip("\n") + "\n"
code, out, err = run(clean)
assert code == 0 and out.rstrip().endswith("All checks passed.") and "(7, 2184)" in out
MUT = [("histogram entry 383 -> 384", "[1,383,576,2400,1272,1518,1656,2184]", "[1,384,576,2400,1272,1518,1656,2184]"),
       ("state count 54 -> 55", "assert len(rank)==54", "assert len(rank)==55"),
       ("the 37 coefficient 16 -> 15", "(16*gaps(m)[1])%37", "(15*gaps(m)[1])%37"),
       ("BFS levels 6 -> 5", "for level in range(1,7):", "for level in range(1,6):"),
       ("iteration cap 8 -> 7", "for t in range(8):", "for t in range(7):"),
       ("fixed state (6,2) -> (6,3)", "rank = {(6,2):0}", "rank = {(6,3):0}"),
       ("digit padding removed", "f'{n:04d}'), reverse=True)", "str(n)), reverse=True)")]
for label, old, new in MUT:
    assert clean.count(old) == 1, label
    code, out, err = run(clean.replace(old, new))
    assert code != 0, label

# ----------------------------------------------------------------------------- the ledger
path = ROOT / "records" / "kaprekar_state_ledger_2026_12_09.csv"
rows = [("u", "v", "rank", "numbers_with_this_state")] + [(u, v, rank[u, v], st[u, v]) for u in range(1, 10) for v in range(u + 1)]
with path.open("w", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows(rows)
back = list(csv.reader(path.open()))
assert len(back) == 55 and sum(int(r[3]) for r in back[1:]) == 9990
print("histogram", [hist[t] for t in range(8)], "| states per rank", sorted(per_rank.items()), "| numbers per rank", sorted(by_rank.items()), "| as pasted: exit", 1, "(stray p)")
print("all assertions passed")
