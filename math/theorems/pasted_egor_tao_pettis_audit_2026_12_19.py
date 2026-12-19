# CLASS: AUDIT
"""
EGOR script pasted 2026-12-19 with no words (computed in the owner's EGOR; it writes EGOR_Tao_Pettis_Audit_Results.json). Kept byte for
byte in records/pasted_egor_tao_pettis_audit_as_given_2026_12_19.py. It runs as given (0.55 s) once its output path /mnt/data/... is
pointed at a folder that exists here; nothing else changed.

THE MAP: T(n) = (3n + s)/2 for odd n, n/2 for even n -- s = 1 is the shortcut Collatz map, s = -1 the 3n - 1 map.

EVERY NUMBER, RE-COMPUTED HERE BY SEPARATE CODE AND COMPARED WITH THE SCRIPT AS GIVEN -- all right:
  1. Cycle search, every parity word of length 1..18 (2 + 4 + ... + 2^18 = 524,286 words; 524,287 with the empty word). A word fixes one
     rational point n = s B / (2^L - 3^a), a = number of odd steps, B by B <- 3^b B + b 2^j (T428's recurrence). Positive whole n:
       s = 1:   18 words -> the one cycle 1 -> 2 (words (OE)^j and (EO)^j, L = 2, 4, .., 18: 9 + 9).
       s = -1:  47 words -> three cycles: (1) [1^L, L = 1..18: 18], (5, 7, 10) [L = 3, 6, .., 18, 3 rotations: 18],
                (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34) [L = 11, 11 rotations: 11]; 18 + 18 + 11 = 47.
     So these are the only positive cycles of length <= 18 for either map (a complete search for that length, not a sample).
  2. Basins, n = 1..100,000: s = 1 all 100,000 reach 1 -> 2; s = -1: 33,030 reach (1), 32,104 reach (5, 7, 10), 34,866 reach the
     11-cycle; 33,030 + 32,104 + 34,866 = 100,000, none unresolved within 2,000 steps.
  3. First descent (first T^j(n) < n), n = 2..100,000 (99,999 starts): s = 1 every start drops, longest 135 steps, at n = 35,655 --
     the OEIS record pair (A060412 starts 2, 3, 7, 27, 703, 10087, 35655; A060413 dropping times 1, 4, 7, 59, 81, 105, 135; the
     (3x+1)/2 map, read 2026-12-19); s = -1 every start drops except 5 and 17, the least elements of their cycles; longest 130, at 54,081.
  4. Prefix survivors, n = 2..5,000 with T^j(n) >= n for all j <= L, L = 1..12:
       s = 1:  2499 1250 1250 937 625 625 507 370 370 313 313 278
       s = -1: 2499 1249 1249 937 625 625 508 371 371 311 311 276
     and parity words of length L whose every prefix has 3^a > 2^j (infinitely many survivors): 1 1 2 3 4 8 13 19 38 64 128 226 for
     both signs = OEIS A076227 a(1)..a(12) ("number of surviving Collatz residues mod 2^n"; a(0) = 1 is the empty word). The same for
     s = 1 and s = -1 is forced: the condition is on 3^a against 2^j only, s does not enter. The script's name for this count,
     "asymptotic_surviving_words", is a count of words, not a density.
  5. The 3-adic model: x -> (3x + s) 2^(-a) mod 3^k, a ~ Geom(2) (P(a = j) = 2^(-j)), the exponent reduced mod p = 2 x 3^(k-1) (the order
     of 2 mod 3^k) with P(a = r mod p) = 2^(p - r)/(2^p - 1). After k steps the start is gone (it is multiplied by 3^k), so the result is
     the same from 0 and from 1 and is fixed by one more step -- forced, as the script asserts. For s = 1 it is Tao's Syracuse random
     variable Syrac(Z/3^k Z) = 2^(-a_1) + 3 2^(-a_[1,2]) + ... + 3^(k-1) 2^(-a_[1,k]) mod 3^k (T. Tao, Almost all orbits of the Collatz
     map attain almost bounded values, Forum Math. Pi 10 (2022) e12, eq. (1.29); arXiv 1909.03562): computed here from that sum,
     equal at every residue for k = 1..4. Tao's worked example mod 9 -- 0, 8/63, 16/63, 0, 11/63, 4/63, 0, 2/63, 22/63 -- right.
     Mod 3: 0, 1/3, 2/3 (never 0 mod 3; 2 mod 3 twice as often as 1 -- a odd has probability 2/3 and 2^(-a) = (-1)^a mod 3).
     s = -1 is the mirror image x -> -x (forced: (3(-x) - 1) 2^(-a) = -((3x + 1) 2^(-a))).
     Distance from uniform on the units mod 3^k (total variation): k = 1: 1/6, k = 2: 5/18, k = 3: 181409/524286 = 0.3460,
     k = 4: 2225000537790266/6004799503160661 = 0.3705 -- growing for k = 1..4. Tao: Syrac "fail[s] to be uniformly distributed",
     approaching uniform only at fine scales (Proposition 1.14), so a coarse total-variation distance that does not shrink agrees with him.

PRIOR ART IN THE REPOSITORY: the affine parity-word map is T428 (theorem_428_parity_word_determinant_sieve.py, 2026-09-19); the A076227
count of surviving words is in the FARM 109 audit (pasted_farm109_ghost_sieve_audit_2026_12_15.py) for s = 1, L = 1..16. New here: the
3n - 1 side (cycles, basins, descent, survivors) and Tao's 3-adic Syracuse model.
Framework run: records/gf37_audit_egor_tao_pettis_2026_12_19.txt.

FALSIFICATION: any assertion failing.
"""
import importlib.util
import pathlib
from collections import Counter
from fractions import Fraction as F

ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("egor_tao_as_given", ROOT / "records" / "pasted_egor_tao_pettis_audit_as_given_2026_12_19.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)          # function definitions only; its main block does not run on import


def T(n, s):
    return (3 * n + s) >> 1 if n & 1 else n >> 1


def least_rotation(c):
    i = c.index(min(c))
    return tuple(c[i:] + c[:i])


# 1. cycle search by bit masks (the script recurses): every word of length 1..18
CYC = {1: [(1, 2)], -1: [(1,), (5, 7, 10), (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)]}
for s, want_words in ((1, 18), (-1, 47)):
    words = hits = 0
    found = set()
    for L in range(1, 19):
        for w in range(1 << L):
            words += 1
            a = B = 0
            for j in range(L):
                b = (w >> j) & 1
                B = 3 ** b * B + b * 2 ** j
                a += b
            den = 2 ** L - 3 ** a
            if (s * B) % den == 0 and s * B // den > 0:
                hits += 1
                n = s * B // den
                x, orb = n, []
                for j in range(L):                                    # n's own parity word is w, and T^L(n) = n
                    assert x & 1 == (w >> j) & 1
                    orb.append(x)
                    x = T(x, s)
                assert x == n
                c = orb[:next(p for p in range(1, L + 1) if L % p == 0 and orb[p:] + orb[:p] == orb)]
                found.add(least_rotation(c))
    assert words == 524286 == 2 ** 19 - 2 and hits == want_words and sorted(found) == CYC[s], (s, hits, found)
    asg = G.cycles(s, 18)
    assert asg == dict(words=524286, positive_integral_words=want_words, cycles=CYC[s])
assert 18 + 18 + 11 == 47 and 37 in CYC[-1][2]

# 2. basins, by walking each start until it meets a cycle element
for s, want in ((1, {(1, 2): 100000}), (-1, {(1,): 33030, (5, 7, 10): 32104, CYC[-1][2]: 34866})):
    elem = {x: c for c in CYC[s] for x in c}
    seen = dict(elem)
    cnt = Counter()
    for n in range(1, 100001):
        x, path = n, []
        while x not in seen:
            path.append(x)
            x = T(x, s)
            assert len(path) < 2000
        for z in path:
            seen[z] = seen[x]
        cnt[seen[x]] += 1
    assert dict(cnt) == want and sum(cnt.values()) == 100000
    assert G.basin(s, 100000, 2000) == dict(counts=[dict(cycle=k, starts=v) for k, v in sorted(want.items())], unresolved=[])

# 3. first descent and its records
A060412 = [2, 3, 7, 27, 703, 10087, 35655]          # oeis.org/A060412, read 2026-12-19
A060413 = [1, 4, 7, 59, 81, 105, 135]               # oeis.org/A060413, read 2026-12-19
for s, mx_want, arg_want, rem_want in ((1, 135, 35655, []), (-1, 130, 54081, [5, 17])):
    mx, arg, rem, records, counts = 0, None, [], [], Counter()
    for n in range(2, 100001):
        x = n
        for j in range(1, 2001):
            x = T(x, s)
            if x < n:
                counts[j] += 1
                if j > mx:
                    mx, arg = j, n
                    records.append((n, j))
                break
        else:
            rem.append(n)
    assert (mx, arg, rem) == (mx_want, arg_want, rem_want)
    if s == 1:
        assert records == list(zip(A060412, A060413))
    asg = G.first_descent(s, 100000, 2000)
    assert (asg["starts"], asg["max_first_descent"], asg["remaining"], asg["counts"]) == (99999, mx, rem, dict(sorted(counts.items())))

# 4. prefix survivors by brute force, and the surviving words
SURV = {1: [2499, 1250, 1250, 937, 625, 625, 507, 370, 370, 313, 313, 278], -1: [2499, 1249, 1249, 937, 625, 625, 508, 371, 371, 311, 311, 276]}
A076227 = [1, 1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226]   # oeis.org/A076227, offset 0, read 2026-12-19
words_alive = [sum(all(3 ** bin(w & ((1 << m) - 1)).count("1") > 2 ** m for m in range(1, L + 1)) for w in range(1 << L)) for L in range(1, 13)]
assert words_alive == A076227[1:]
for s in (1, -1):
    direct = []
    for L in range(1, 13):
        c = 0
        for n in range(2, 5001):
            x, ok = n, True
            for _ in range(L):
                x = T(x, s)
                if x < n:
                    ok = False
                    break
            c += ok
        direct.append(c)
    assert direct == SURV[s]
    asg = G.parity_prefix(s, 12, 5000)
    assert asg["finite_survivors"] == dict(enumerate(SURV[s], 1)) and asg["asymptotic_surviving_words"] == dict(enumerate(words_alive, 1))
    assert asg["affine_words"] == 8190 == 2 ** 13 - 2


# 5. the 3-adic model against Tao's sum (1.29)
def syrac(k):
    m, p = 3 ** k, 2 * 3 ** (k - 1)
    w = {r: F(2 ** (p - r), 2 ** p - 1) for r in range(1, p + 1)}
    inv2 = pow(2, -1, m)
    st = {(0, 0): F(1)}
    for mm in range(1, k + 1):                    # add 3^(mm-1) 2^(-(a_1 + .. + a_mm)), tracking the exponent sum mod p
        nx = Counter()
        for (v, e), pr in st.items():
            for r, pw in w.items():
                ee = (e + r) % p
                nx[((v + 3 ** (mm - 1) * pow(inv2, ee, m)) % m, ee)] += pr * pw
        st = nx
    out = Counter()
    for (v, e), pr in st.items():
        out[v] += pr
    return dict(out)


TV = {1: F(1, 6), 2: F(5, 18), 3: F(181409, 524286), 4: F(2225000537790266, 6004799503160661)}
for k in range(1, 5):
    m = 3 ** k
    tao = syrac(k)
    x, a = G.model(k, 1)
    y, b = G.model(k, -1)
    assert {i: p for i, p in x.items() if p} == {i: p for i, p in tao.items() if p}
    assert y == {(-i) % m: p for i, p in x.items()}
    assert sum(p for i, p in tao.items() if i % 3 == 0) == 0 and len([i for i in tao if tao[i]]) == 2 * 3 ** (k - 1)
    assert [sum(p for i, p in tao.items() if i % 3 == r) for r in range(3)] == [0, F(1, 3), F(2, 3)]
    tv = sum(abs(tao.get(i, 0) - (F(1, 2 * 3 ** (k - 1)) if i % 3 else 0)) for i in range(m)) / 2
    assert tv == TV[k] and a["tv_uniform_units"] == float(tv) == b["tv_uniform_units"] and a["support"] == 2 * 3 ** (k - 1)
assert [syrac(2).get(i, 0) for i in range(9)] == [0, F(8, 63), F(16, 63), 0, F(11, 63), F(4, 63), 0, F(2, 63), F(22, 63)]   # Tao, after Lemma 1.12
assert TV[1] < TV[2] < TV[3] < TV[4]

print("all assertions passed")
