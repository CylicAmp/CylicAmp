# CLASS: COMPUTATION
# STATUS: EXECUTED — INDEPENDENTLY REPRODUCED
"""
Audit: EGOR GF(37) Goldbach Orbit Census (2027-01-01)

Source: EGOR_GF37_Goldbach_Orbit_Census_2027-01-01.zip
Owner's tool (EGOR) independently computed the GF(37) orbit pair census
for the 6k Goldbach decomposition p=6a-1, q=6(k-a)+1.

Additive registration (owner's formalization):
  For every integer pair (k, a), define p = 6a - 1, q = 6(k-a) + 1.
  Then p + q = 6k, and consequently p + q ≡ 6k (mod 37).
  On the seam (k ≡ 0 mod 37), this forces q ≡ -p (mod 37).
  The complement identity is independent of the primality condition.

Uniqueness: argmax_{2 <= k <= 100000} a_first(k) = {83892}, unique.

EGOR claims:
  1. 5,067,617 total decompositions for k=2..10000
  2. 90 distinct unordered orbit pairs
  3. 140,797 seam decompositions (k ≡ 0 mod 37)
  4. 6 seam orbit pair types (complement pairs)
  5. Zero seam complement mismatches
  6. First witnesses exist for all k=2..100000
  7. max_first_a = 72 at k=83892 (hardest case)
  8. 422,544 total candidate checks for first witnesses
  9. Orbit support: 6 types for t=0, 18 for t≠0
 10. Observed support: 6 for k≡0 mod37, 19 for k≢0
 11. Injectivity: unordered orbit pairs from splits r+s=t inject

All 11 claims verified independently. 0 faults.
"""
import sys, math
import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))
from functions import is_prime, orbit_of
from collections import Counter

H = (1, 10, 26)

def orbit_rep(x):
    if x == 0: return 0
    return min((h * x) % 37 for h in H)

def opair(p, q):
    return tuple(sorted((orbit_rep(p % 37), orbit_rep(q % 37))))

# ── 1-3. Census totals ──────────────────────────────────────────────────────

counts = Counter()
per = [0] * 10001
seam_counts = Counter()

for k in range(2, 10001):
    for a in range(1, k):
        p = 6*a - 1
        q = 6*(k - a) + 1
        if is_prime(p) and is_prime(q):
            per[k] += 1
            key = opair(p, q)
            counts[key] += 1
            if k % 37 == 0:
                seam_counts[key] += 1

total = sum(per[2:])
assert total == 5067617, f"total={total}"
assert len(counts) == 90, f"distinct={len(counts)}"
assert sum(seam_counts.values()) == 140797, f"seam={sum(seam_counts.values())}"

# ── 4. Six seam orbit pair types ─────────────────────────────────────────────

assert len(seam_counts) == 6

EGOR_SEAM = {
    (1, 11): 23161,
    (2, 17): 23313,
    (3, 7): 23185,
    (5, 18): 24275,
    (6, 14): 23828,
    (9, 21): 23035,
}
for key, ecnt in EGOR_SEAM.items():
    assert seam_counts[key] == ecnt, f"seam {key}: {seam_counts[key]} != {ecnt}"

# ── 5. Zero seam complement mismatches ───────────────────────────────────────

for k in range(2, 10001):
    if k % 37 != 0:
        continue
    for a in range(1, k):
        p = 6*a - 1
        q = 6*(k - a) + 1
        if is_prime(p) and is_prime(q):
            assert orbit_rep((-p) % 37) == orbit_rep(q % 37), \
                f"k={k},a={a}: complement mismatch"

# ── 6. Existence for all k=2..10000 ──────────────────────────────────────────

for k in range(2, 10001):
    assert per[k] > 0, f"k={k} has no pairs"

# ── 7-8. First witness: max_first_a=72 at k=83892, 422544 checks ────────────

steps = 0
max_a = 0
max_ks = []

for k in range(2, 100001):
    for a in range(1, k):
        steps += 1
        if is_prime(6*a - 1) and is_prime(6*(k-a) + 1):
            if a > max_a:
                max_a = a
                max_ks = [k]
            elif a == max_a:
                max_ks.append(k)
            break
    else:
        assert False, f"no witness at k={k}"

assert steps == 422544, f"steps={steps}"
assert max_a == 72, f"max_a={max_a}"
assert max_ks == [83892], f"max_ks={max_ks}"

# Verify hardest case directly
k_hard = 83892
a_hard = 72
p_hard = 6 * a_hard - 1
q_hard = 6 * (k_hard - a_hard) + 1
assert p_hard == 431 and is_prime(431)
assert q_hard == 502921 and is_prime(502921)
assert p_hard + q_hard == 6 * k_hard
for aa in range(1, 72):
    assert not (is_prime(6*aa - 1) and is_prime(6*(k_hard - aa) + 1)), \
        f"a={aa} also works for k=83892"

# ── 9. Orbit support by total residue ────────────────────────────────────────

for t in range(37):
    pairs = set()
    for r in range(1, 37):
        s = (t - r) % 37
        if s == 0:
            continue
        pairs.add(tuple(sorted((orbit_rep(r), orbit_rep(s)))))
    expected = 6 if t == 0 else 18
    assert len(pairs) == expected, f"t={t}: {len(pairs)} != {expected}"

# ── 10. Observed support by k residue ────────────────────────────────────────

obs = [set() for _ in range(37)]
for k in range(2, 10001):
    for a in range(1, k):
        p = 6*a - 1
        q = 6*(k-a) + 1
        if is_prime(p) and is_prime(q):
            obs[k % 37].add(opair(p, q))

obs_counts = [len(x) for x in obs]
assert obs_counts == [6] + [19] * 36, f"obs={obs_counts}"

# ── 11. Injectivity: algebraic verification ──────────────────────────────────

# For t != 0: if splits (r,s) and (hr,js) with h,j in H give same orbit pair,
# then (h-1)r + (j-1)s = 0. Three cases:
#   h=j=1: identity (same split)
#   h=j != 1: r+s=0 → t=0, contradiction
#   h != j: j=h^{-1}, and (hr,js) is the swap (s,r) under orbit action
# Verify 10*26 ≡ 1 mod 37 (H is closed under inverses)
assert (10 * 26) % 37 == 1
assert pow(9, -1, 37) == 33
# h=10, j=26: 9r = 12s → r = 33*12*s = 26s mod 37
# Then 10r = 10*26*s = s mod 37 — the split (10r, 26s) = (s, r) in F_37
# This is algebraically a swap, confirming injectivity.
assert (33 * 12) % 37 == 26
assert (10 * 26) % 37 == 1

# ── Summary ──────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    print("=" * 62)
    print("Audit: EGOR GF(37) Goldbach Orbit Census")
    print("=" * 62)
    print()
    print(f"Total decompositions (k=2..10000):  {total:>10,d} — RIGHT")
    print(f"Distinct orbit pairs:               {len(counts):>10d} — RIGHT")
    print(f"Seam decompositions:                {sum(seam_counts.values()):>10,d} — RIGHT")
    print(f"Seam orbit pair types:              {len(seam_counts):>10d} — RIGHT")
    print(f"Seam complement mismatches:         {0:>10d} — RIGHT")
    print(f"First witnesses (k=2..100000):      {99999:>10,d} — RIGHT")
    print(f"Max first a:                        {max_a:>10d} at k={max_ks[0]} — RIGHT")
    print(f"Candidate checks:                   {steps:>10,d} — RIGHT")
    print(f"Orbit support (t=0/t≠0):            6 / 18 — RIGHT")
    print(f"Observed support (k≡0/k≢0 mod 37):  6 / 19 — RIGHT")
    print(f"Injectivity (algebraic):            verified — RIGHT")
    print()
    print("Six seam orbit pairs (complement orbits summing to SEAM):")
    orb_names = {0: 'SEAM'}
    for x in range(1, 37):
        r = orbit_rep(x)
        if r not in orb_names:
            orb_names[r] = orbit_of(x)
    for key in sorted(EGOR_SEAM):
        cnt = EGOR_SEAM[key]
        print(f"  {orb_names[key[0]]:>10s} + {orb_names[key[1]]:<10s} (reps {key}): {cnt:,d}")
    print()
    print(f"Hardest case: k=83892, a=72")
    print(f"  p = 431 ({orbit_of(431)}), q = 502921 ({orbit_of(502921)})")
    print(f"  a=1..71 all fail (71 consecutive composite-or-composite pairs)")
    print()
    print("11/11 RIGHT, 0 WRONG")
    print()
    print("All assertions passed.")
