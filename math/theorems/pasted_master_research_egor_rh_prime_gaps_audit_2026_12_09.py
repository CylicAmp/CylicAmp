# CLASS: AUDIT
"""
Audit of the pasted "MASTER MATHEMATICAL RESEARCH -- EGOR / RH / PRIME GAPS" (owner's message, 2026-12-09; sections 1 to 7 as given in
records/pasted_master_research_egor_rh_prime_gaps_as_given_2026_12_09.md; section 8, the "Equation Salvage Manifest", is checked line by line
below, each line quoted). The paste is a collection assembled from other files; the owner's own constructions in it (digit aggregation 111, 12, 21 ->
31 -> ...; the 81-state palindrome grid; 787; the signed hexagonal spiral; the EGOR rule P_m = 5 * 2^m + 1) are checked as the paste states them.

RIGHT (every number re-run):
  section 2   xi(s) = xi(1 - s) at three complex s to 20 digits; the functional equation line zeta(s) = 2^s pi^(s-1) sin(pi s / 2) Gamma(1 - s) zeta(1 - s).
  section 3   W37 has 37 offsets, diameter 168; W38 176; W39 182 (equal to the minimal diameters s(37), s(38), s(39) of OEIS A008407, fetched 2026-12-09);
              all three admissible (no prime p <= k has every residue); 666 = 2 x 3^2 x 37 and phi(666) = 216; the surviving residues mod 666 are exactly the
              21 (W37 and W38) and 18 (W39) listed, the three removed are the class 77 mod 222; n = 77 + 222 m puts 37 | n + 182 (cofactor 7 + 6m),
              n = 77 + 5106 m also puts 23 | n + 176, n = 6737 + 6882 m puts 31 | n + 176 and 37 | n + 182: composite for every m.
  section 4   83 basis elements; the stored fraction is in lowest terms, has the pasted digit counts, equals 3.650103998209978 (its digits beyond the 16th cannot
              be checked without the generator) and exceeds 3.650103; k log k / (k - 1) = 3.71122.
  section 5   built from the definition (tools/egor_verified_core.py): 44,992 rules for the primes q < 10^6, each validated (primality, exact order, t, m0,
              divisibility); the three windows 95,645 / 4,155, 95,778 / 4,022, 95,666 / 4,134 exactly; the first-window minimum cover is 1,862 rules and that is
              the exact minimum (forced core 1,647 + 215 from an integer program solved to optimality, dual bound 215); the seed bridge m = 19428 mod 2603822,
              the triple bridge m = 72926444 mod 1023302046, 37^2 | P_m iff m = 787 mod 1332 (and the lifts for 37^3, 37^4, 37^5); q = 3 covers exactly the even
              exponents, so no even-only rule is ever forced; the overlap criterion (residues agree mod gcd, period lcm) against brute force; unclassified is not
              prime: the 40 smallest unclassified exponents are all composite (P_207 = 16819853 x 19891687 x 200898047533 x a 38-digit cofactor, every factor
              above 10^6), while P_1947 and P_3313 are prime and unclassified.
  section 6   adjacent sums 52, 72, ..., 103 and their digital roots 7, 9, 2, 4, 6, 8, 1, 4; 349897 -> 34 | 98 | 97 -> 787 by digital roots (both = 4 mod 9);
              787 = 666 + 121 and 121^3 = 1 mod 666; the grid: 81 palindromes aba, P_j paired with P_{j+8 mod 81}; the 81 listed states equal that rule for
              j = 1..80 and the first is 111 (the rule would give 111191, which the paste states as "original first state 111"); H(-18) = 666,
              H(n) - H(m) = (n - m)(2n + 2m - 1), H permutes Z/2^k, 8H(n) + 1 = (4n - 1)^2; E_2, E_4, E_6 equal the sums of (t_i - t_j)^2, ^4, ^6 over pairs.

WHAT THE PASTE LEAVES OPEN (named): the check that the stored quotient 3.650103998209978 is attained by the 83-term trial space at k = 37, epsilon = 1/40
  needs the matrix generator and coefficient vector of 02_Prime_Gaps (not in the paste, and the paste says its integration was not rerun). From the paste's
  own numbers: the threshold theta M_k > 2 needs theta > 0.5479 for the stored value and theta > 0.5389 even at the classical upper bound; M_37 <= 3.7112 < 4,
  so at the Bombieri-Vinogradov level theta = 1/2 no F gives DHL[37,2].

FAULTS THAT CHANGE A NUMBER (section 8 lines; the manifest is verbatim, these are its arithmetic and its statements):
  1. "phi^alpha = (1.618...)^1.3824 = 2.287" is 1.9449; "1,000,000 / 2.287 = 437,427" is 437,254 even with 2.287; the chain 1,000,000 -> 437,427 -> 2,701
     -> 1,000 candidates becomes 514,157 -> 3,174 -> 1,174 with the true phi^alpha (2.287 would need the exponent 1.719).
  2. "OF = 0.02 x 0.967 x (1/0.0089) x (0.940 x 1.371) = 2.487" is 2.8005.
  3. "TESLA_PRIME_BRIDGE_RATIO = 787/369 -> pi^1.5 (0.855% error)": pi^1.5 = 5.568, 787/369 = 2.1328 (pi^0.6617 = 2.1328; pi^(2/3) = 2.1450 is 0.57% above).
  4. "2 x 0.66046 x 1000 / (ln 1000)^2 = 35.4" is 27.68 (the count pi_2(1000) = 35 is right, so 35 / 35.4 = 0.989 compares with a wrong estimate; 35 / 27.68 = 1.264).
  5. "phi^(1/8) = 1.0772" is 1.0620; "phi^(t / 2 pi) = 1.0845" per unit t is 1.0796; "the 847:42 ratio (20.17) approximates phi^8 = 46.98": it does not (0.43 of it).
  6. "ZERO_SPACING = 2.0022, average Riemann zero spacing": the mean spacing of the first n zeros is 2.0013 at n = 167 and 1.4067 at n = 1000 (and the
     local mean 2 pi / ln(T / 2 pi) keeps falling), so there is no constant average.
  7. "M_1033, M_1327, M_1489, M_2111, M_5233 = 2^p - 1": the five p are prime but 2^p - 1 is composite for all five (Lucas-Lehmer); they are numbers 2^p - 1, not Mersenne primes.
  8. "zeta(s) = (s-1)^-1 e^(gamma s) prod (1 - s/rho) e^(s/rho)" (Book-3 line 399) gives 3.469 at s = 2 over 1000 zero pairs against zeta(2) = 1.6449;
     the product with the Gamma factor, zeta(s) = pi^(s/2) / (2 (s-1) Gamma(1 + s/2)) prod (1 - s/rho), gives 1.64257 over the same pairs (0.14% below, the tail).
  9. "CONSCIOUSNESS_RESONANCE 1.3824 VALIDATED: phi^(2/3) relationship": phi^(2/3) = 1.37824, 0.30% below 1.3824. "phi ~ 1.6618" (Millennium_interface line 457) is 1.6180.
 10. "W=666=23^237" is 2 x 3^2 x 37 with the symbols lost (typo class; phi(666) = 216 is right).
Also forced, not findings: the manifest's "84.6% of special primes in mod 6 = 1,5" is true of every prime above 3 (the five exponents above: 100%); the pairing line
|zeta(sigma + it)| = |zeta(sigma - it)| holds for every sigma (conjugation), so it cannot single out sigma = 1/2; the function S(sigma) = sum |zeta(sigma + i t_j) -
zeta(sigma - i t_j)|^2 over the first ten zero heights is 4.5e-48 at sigma = 1/2 and 0.0541, 0.0413 at 0.45, 0.55, because the t_j are heights of zeros on that line.
The research map's "LDL" is not a routine of tools/ultimate_algorithms.py (method "ldl" runs the LU routine there, as in the link it was built from).
"""
import importlib.util
import itertools
import json
import math
import pathlib
import sys
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy

ROOT = pathlib.Path(__file__).resolve().parents[2]


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


EV = load("egor_verified_core_for_audit", "tools/egor_verified_core.py")
PHI = (1 + 5 ** 0.5) / 2

# ----------------------------------------------------------------------------- section 2
mp.mp.dps = 30
xi = lambda s: s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s) / 2
for s in (mp.mpc(0.3, 5.2), mp.mpc(2.5, -7.1), mp.mpc(0.5, 14.134725)):
    assert abs(xi(s) - xi(1 - s)) < mp.mpf(10) ** -20
for s in (mp.mpc(0.3, 2.0), mp.mpc(1.7, -3.2)):
    assert abs(mp.zeta(s) - 2 ** s * mp.pi ** (s - 1) * mp.sin(mp.pi * s / 2) * mp.gamma(1 - s) * mp.zeta(1 - s)) < mp.mpf(10) ** -20
assert abs(mp.zetazero(1).imag - mp.mpf("14.134725141734693790457")) < mp.mpf(10) ** -18

# ----------------------------------------------------------------------------- section 3
W37 = [0, 2, 6, 8, 12, 18, 20, 26, 30, 32, 36, 42, 48, 50, 56, 62, 68, 72, 78, 86, 90, 96, 98, 102, 110, 116, 120, 128, 132, 138, 140, 146, 152, 156, 158,
       162, 168]
W38, W39 = W37 + [176], W37 + [176, 182]
assert (len(W37), len(W38), len(W39)) == (37, 38, 39) and (max(W37), max(W38), max(W39)) == (168, 176, 182)
A008407 = {37: 168, 38: 176, 39: 182}                    # minimal diameters, OEIS A008407 (terms for n = 37, 38, 39), fetched 2026-12-09
assert (max(W37), max(W38), max(W39)) == (A008407[37], A008407[38], A008407[39])


def inadmissible_primes(tup):
    return [p for p in sympy.primerange(2, len(tup) + 1) if len({h % p for h in tup}) == p]


def survivors(tup, w=666):
    return [n for n in range(w) if all(math.gcd(n + h, w) == 1 for h in tup)]


assert inadmissible_primes(W37) == inadmissible_primes(W38) == inadmissible_primes(W39) == []
assert sympy.factorint(666) == {2: 1, 3: 2, 37: 1} and sympy.totient(666) == 216
S37 = [41, 59, 71, 77, 125, 215, 221, 263, 281, 293, 299, 347, 437, 443, 485, 503, 515, 521, 569, 659, 665]
S39 = [41, 59, 71, 125, 215, 221, 263, 281, 293, 347, 437, 443, 485, 503, 515, 569, 659, 665]
assert survivors(W37) == survivors(W38) == S37 and survivors(W39) == S39
assert sorted(set(S37) - set(S39)) == [r for r in range(666) if r % 222 == 77]
for m in range(0, 2000):
    assert (77 + 222 * m + 182) == 37 * (7 + 6 * m)
    assert (77 + 5106 * m + 176) == 23 * (11 + 222 * m) and (77 + 5106 * m + 182) == 37 * (7 + 138 * m)
    assert (6737 + 6882 * m + 176) == 31 * (223 + 222 * m) and (6737 + 6882 * m + 182) == 37 * (187 + 186 * m)
# controls: a changed offset changes the verdict
W37_bad = W37[:-1] + [169]
assert survivors(W37_bad) != S37 or inadmissible_primes(W37_bad)
assert sorted(W37_bad) == W37_bad and max(W37_bad) == 169 != 168

# ----------------------------------------------------------------------------- section 4
basis = [(a, b, c) for a in range(12) for b in range(6) for c in range(4) if a + 2 * b + 3 * c <= 11]
assert len(basis) == 83
NUM = 3640282477547945645251818405772899489784101523485149741099225584304763250569536402253604776371667409707997960652500396091888737733044929573
DEN = 997309249088012582492393256349841278379198840431583837344414167974266371972932840592060564247168925425470800523572020055216684360168624800
Q = Fraction(NUM, DEN)
assert (len(str(NUM)), len(str(DEN))) == (139, 138) and math.gcd(NUM, DEN) == 1 and float(Q) == 3.650103998209978 and Q > Fraction("3.650103") and Q < Fraction("3.650104")
k = 37
UB = k * math.log(k) / (k - 1)
assert abs(UB - 3.7112211879954526) < 1e-12 and float(Q) < UB < 4 and (1 + 1 / 40) * UB < 4
assert 2 / float(Q) > 0.5479 and 2 / UB > 0.5389 and 2 / UB > 0.5          # theta needed, against Bombieri-Vinogradov 1/2

# ----------------------------------------------------------------------------- section 5
rules = EV.build_rules(10 ** 6)
assert len(rules) == 44992
for r in rules:
    EV.validate_rule(*r)
by_q = {q: (d, t, m0) for q, d, t, m0 in rules}
assert by_q[3] == (2, 1, 0) and by_q[37] == (36, 22, 31)
WINDOWS = {(201, 100000): (95645, 4155), (100001, 199800): (95778, 4022), (199801, 299600): (95666, 4134)}
for (lo, hi), (yes, no) in WINDOWS.items():
    s = EV.window_summary(EV.classify_window(rules, lo, hi))
    assert (s["classified"], s["unclassified"]) == (yes, no) and yes + no == hi - lo + 1
# control: without q = 3 the first window changes
no3 = [r for r in rules if r[0] != 3]
assert EV.window_summary(EV.classify_window(no3, 201, 100000))["classified"] != 95645
cover = EV.cover_summary(rules, 201, 100000)
assert (cover["universe"], cover["core"], cover["left_after_core"], cover["undominated_candidates"], cover["optimal_extra"], cover["optimum"]) == \
    (95645, 1647, 232, 215, 215, 1862)
assert cover["greedy_cover"] == 1862 and 3 in cover["core_rules"]
# the core is forced: every rule of it is the only cover of some exponent
cnt = EV.classify_window(rules, 201, 100000)
core_set = set(cover["core_rules"])
for q, d, t, m0 in rules:
    start = 201 + ((m0 - 201) % d)
    if q in core_set:
        assert (cnt[start - 201::d] == 1).any()
# even-only rules are never forced; q = 3 covers exactly the even exponents
for q, d, t, m0 in rules:
    if q != 3 and d % 2 == 0 and m0 % 2 == 0:
        assert q not in core_set
assert [201 + int(i) for i in np.flatnonzero(EV.classify_window([r for r in rules if r[0] == 3], 201, 400))] == list(range(202, 401, 2))
# bridges and lifts
a = EV.crt_pair(by_q[443][2], by_q[443][0], by_q[11783][2], by_q[11783][0])
assert a == (19428, 2603822)
b = EV.crt_pair(a[0], a[1], by_q[787][2], by_q[787][0])
assert b == (72926444, 1023302046)
assert (5 * 2 ** 19428 + 1) % (443 * 11783) == 0 and (5 * 2 ** 72926444 + 1) % (443 * 11783 * 787) == 0
assert EV.lift(37, 2) == (787, 1332) and (5 * 2 ** 787 + 1) % 37 ** 2 == 0 and (5 * 2 ** 787 + 1) % 37 ** 3 != 0
lifts = [EV.lift(37, j) for j in range(1, 6)]
assert lifts == [(31, 36), (787, 1332), (31423, 49284), (1164955, 1823508), (26694067, 67469796)]
for j, (m, order) in enumerate(lifts, 1):
    assert (5 * 2 ** m + 1) % 37 ** j == 0 and (5 * 2 ** (m + order) + 1) % 37 ** j == 0 and order == sympy.n_order(2, 37 ** j)
    assert order % 36 == 0 and m % 36 == 31                          # each lift refines the class 31 mod 36
# unclassified is not prime
un = [201 + int(i) for i in np.flatnonzero(cnt == 0)]
assert len(un) == 4155 and un[:5] == [207, 235, 325, 339, 387]
P = lambda m: 5 * 2 ** m + 1
assert all(not sympy.isprime(P(m)) for m in un[:40])
assert P(207) == 16819853 * 19891687 * 200898047533 * 15300639330599366336860372794490402207 and 16819853 > 10 ** 6
assert 1947 in un and 3313 in un and sympy.isprime(P(1947)) and sympy.isprime(P(3313))
assert not any(sympy.isprime(P(m)) for m in un if m < 1947)

# ----------------------------------------------------------------------------- section 6
chain = [31, 41, 51, 61, 71, 81, 91, 12]
sums = [21 + 31] + [chain[i] + chain[i + 1] for i in range(len(chain) - 1)]
assert sums == [52, 72, 92, 112, 132, 152, 172, 103]
dr = lambda n: 1 + (n - 1) % 9
assert [dr(x) for x in sums] == [7, 9, 2, 4, 6, 8, 1, 4]
assert [dr(x) for x in (34, 98, 97)] == [7, 8, 7] and 349897 % 9 == 787 % 9 == 4
assert 787 - 666 == 121 and pow(121, 3, 666) == 1 and 121 % 666 != 1 and pow(787, 3, 666) == 1 and pow(787, 1, 666) != 1
Pj = [101 * (j // 9 + 1) + 10 * (j % 9 + 1) for j in range(81)]
assert all(str(x) == str(x)[::-1] and 100 <= x <= 999 for x in Pj) and len(set(Pj)) == 81
states = ["111"] + [f"{Pj[j]}{Pj[(j + 8) % 81]}" for j in range(1, 81)]
GIVEN = ("111 121212 131222 141232 151242 161252 171262 181272 191282 212292 222313 232323 242333 252343 262353 272363 282373 292383 313393 323414 333424 "
         "343434 353444 363454 373464 383474 393484 414494 424515 434525 444535 454545 464555 474565 484575 494585 515595 525616 535626 545636 555646 565656 "
         "575666 585676 595686 616696 626717 636727 646737 656747 666757 676767 686777 696787 717797 727818 737828 747838 757848 767858 777868 787878 797888 "
         "818898 828919 838929 848939 858949 868959 878969 888979 898989 919999 929111 939121 949131 959141 969151 979161 989171 999181").split()
assert GIVEN == states and len(GIVEN) == 81 and f"{Pj[0]}{Pj[8]}" == "111191" != GIVEN[0]
H = lambda n: 2 * n * n - n
assert H(-18) == 666
assert all(H(n) - H(m) == (n - m) * (2 * n + 2 * m - 1) for n in range(-40, 40) for m in range(-40, 40))
assert all(8 * H(n) + 1 == (4 * n - 1) ** 2 for n in range(-60, 60))
assert all(len({H(n) % 2 ** e for n in range(2 ** e)}) == 2 ** e for e in range(1, 13))
rng = np.random.default_rng(1)
t = [int(x) for x in rng.integers(-9, 10, size=37)]
pw = lambda r: sum(x ** r for x in t)
pair = lambda r: sum((t[i] - t[j]) ** r for i in range(37) for j in range(i + 1, 37))
assert pair(2) == 37 * pw(2) - pw(1) ** 2
assert pair(4) == 37 * pw(4) - 4 * pw(1) * pw(3) + 3 * pw(2) ** 2
assert pair(6) == 37 * pw(6) - 6 * pw(1) * pw(5) + 15 * pw(2) * pw(4) - 10 * pw(3) ** 2

# ----------------------------------------------------------------------------- section 8 (the manifest's arithmetic)
assert 369 + 787 == 1156 == 34 ** 2 and 369 * 787 == 290403 and math.gcd(369, 787) == 1 and sympy.isprime(787) and sympy.factorint(369) == {3: 2, 41: 1}
assert [(369 % m, 787 % m) for m in (7, 11, 13, 17, 19)] == [(5, 3), (6, 6), (5, 7), (12, 5), (8, 8)]
assert 787 - 2 * 369 == 49 and abs((787 - 369) / 18 - 23.2222222) < 1e-6 and abs(3 * 262 / 787 - 0.9987) < 1e-4
K = 1.78207386
assert abs(K * 18 - 32.07732948) < 1e-8 and abs(22 / 18 * PHI - 1.97759710) < 1e-8 and abs(22 / 18 * K - 2.17809027) < 1e-8
assert abs(787 / 369 - 2.13279133) < 1e-8 and abs(902.715111 / 506.553140 - K) < 1e-8 and abs(K / math.sqrt(math.pi) - 1 - 0.00543) < 1e-5
assert abs((787 * 1.3824 + 369 * 1.618034) / 1156 - 1.45761534) < 2e-8 and abs(787 / 369 * 1.3824 / 1.618034 - 1.82219332) < 2e-8
assert abs(K * -0.778596 - -1.387516) < 1e-6 and 299792458 % 6 == 4 and 1836 % 6 == 0
assert 2701 == 37 * 73 and abs(2701 * 0.37 - 999.37) < 1e-9
assert abs((0.95 + 0.92 + 0.98) / 3 - 0.95) < 1e-12 and abs(1.3816 / 1.494 - 0.924) < 1e-3 and abs(PHI * 1.694 / 2 - 1.371) < 1e-3
# faults
phi_alpha = PHI ** 1.3824
assert abs(phi_alpha - 1.9449324) < 1e-6 and abs(phi_alpha - 2.287) > 0.3                       # 1
assert abs(1e6 / 2.287 - 437254.04) < 0.01 and abs(1e6 / 2.287 - 437427) > 100
assert round(1e6 / phi_alpha) == 514157 and round(1e6 / phi_alpha / 162) == 3174 and round(1e6 / phi_alpha / 162 * 0.37) == 1174
assert abs(math.log(2.287) / math.log(PHI) - 1.7190785) < 1e-6
OF = 0.02 * 0.967 * (1 / 0.0089) * (0.940 * 1.371)                                              # 2
assert abs(OF - 2.8004755) < 1e-6 and abs(OF - 2.487) > 0.3
assert abs(math.pi ** 1.5 - 5.568328) < 1e-6 and abs(math.log(787 / 369) / math.log(math.pi) - 0.6616684) < 1e-6      # 3
assert abs(math.pi ** (2 / 3) / (787 / 369) - 1 - 0.00574) < 1e-4
twin = 2 * 0.66046 * 1000 / math.log(1000) ** 2                                                 # 4
assert abs(twin - 27.6823292) < 1e-6 and sum(1 for p in sympy.primerange(2, 1000) if sympy.isprime(p + 2)) == 35
assert abs(35 / 35.4 - 0.9887) < 1e-4 and abs(35 / twin - 1.2643) < 1e-3
assert abs(2 * 0.66046 * 1e12 / math.log(1e12) ** 2 - 1.7301456e9) < 1e3 and 1870585220 > 1.73e9      # the 1.73e9 line is the formula's value; A007508: 1870585220
assert abs(PHI ** (1 / 8) - 1.0619974) < 1e-6 and abs(PHI ** (1 / (2 * math.pi)) - 1.0795964) < 1e-6    # 5
assert abs(PHI ** 8 - 46.9787138) < 1e-6 and abs(847 / 42 / PHI ** 8 - 0.4293) < 1e-3
zeros = json.load(open(ROOT / "math" / "lemmas" / "data" / "zeta_zeros_gamma_1_1000.json"))        # 6
assert len(zeros) == 1000
mean_n = lambda n: (zeros[n - 1] - zeros[0]) / (n - 1)
assert abs(mean_n(167) - 2.0012840) < 1e-6 and abs(mean_n(1000) - 1.4066945) < 1e-6 and mean_n(167) > 2.0022 - 0.002 and mean_n(168) < 2.0
assert min(range(2, 1001), key=lambda n: abs(mean_n(n) - 2.0022)) == 167
assert abs(2 * math.pi / math.log(1419.4224 / (2 * math.pi)) - 1.1592319) < 1e-6


def lucas_lehmer(p):
    m = 2 ** p - 1
    s = 4
    for _ in range(p - 2):
        s = (s * s - 2) % m
    return s == 0


assert lucas_lehmer(607) and lucas_lehmer(1279)                                                  # 7: positive controls
for p in (1033, 1327, 1489, 2111, 5233):
    assert sympy.isprime(p) and not lucas_lehmer(p) and p % 6 in (1, 5)
mp.mp.dps = 25                                                                                   # 8
s2 = mp.mpf(2)
prod = prod_e = mp.mpf(1)
for g in zeros:
    rho = mp.mpc(0.5, g)
    pair_factor = abs(1 - s2 / rho) ** 2
    prod *= pair_factor
    prod_e *= pair_factor * mp.e ** (s2 * 2 * mp.re(1 / rho))
z2 = mp.zeta(s2)
correct = mp.pi ** (s2 / 2) / (2 * (s2 - 1) * mp.gamma(1 + s2 / 2)) * prod
pasted = (1 / (s2 - 1)) * mp.e ** (mp.euler * s2) * prod_e
assert abs(correct / z2 - 1) < 2e-3 and abs(pasted / z2 - 1) > 1.0 and abs(pasted - mp.mpf("3.4689849608")) < 1e-6
assert abs(PHI ** (2 / 3) - 1.3782408) < 1e-6 and abs(PHI ** (2 / 3) / 1.3824 - 1 + 0.00301) < 1e-4 and abs(PHI - 1.6618) > 0.04
# forced / not findings
assert all(p % 6 in (1, 5) for p in sympy.primerange(5, 10000))
for sg, tt in ((0.3, 7.7), (0.5, 3.1), (0.9, 40.2)):
    assert abs(abs(mp.zeta(mp.mpc(sg, tt))) - abs(mp.zeta(mp.mpc(sg, -tt)))) < mp.mpf(10) ** -20
zs = [mp.zetazero(n).imag for n in range(1, 11)]
Sfun = lambda sg: sum(abs(mp.zeta(mp.mpc(sg, tt)) - mp.zeta(mp.mpc(sg, -tt))) ** 2 for tt in zs)
assert Sfun(0.5) < mp.mpf(10) ** -40 and all(Sfun(sg) > 0.01 for sg in (0.3, 0.4, 0.45, 0.55, 0.6, 0.7))
assert abs(Sfun(0.45) - 0.0540768) < 1e-6 and abs(Sfun(0.55) - 0.0413461) < 1e-6
UA = load("ultimate_algorithms_for_audit", "tools/ultimate_algorithms.py")
assert not hasattr(UA.UltimateMatrixOperations, "_ultimate_ldl_decomposition")
assert UA.UltimateMatrixOperations().ultimate_matrix_decomposition([[1.0, 2.0], [2.0, 5.0]], method="ldl").algorithm_name == "lu_decomposition"

print("rules", len(rules), "| windows", {f"{a}-{b}": v for (a, b), v in WINDOWS.items()}, "| first-window minimum cover", cover["optimum"],
      "(core", cover["core"], "+", cover["optimal_extra"], ") | bridges", a, b)
print("all assertions passed")
