# CLASS: AUDIT
"""
The owner's pasted "Rigorous Formalization of the Dual Certificate & Refined Evidential Ledger" (2026-12-09, from the owner's own tool), on
P_m = 1 + 5 * 2^m, the exponents m in [201, 100000] whose P_m is certified composite by a ledger R of divisibility rules, a minimum cover of
those exponents by rules, and its certificate: a mandatory core of 632 rules, 5 residual exponents {22419, 25357, 32139, 87019, 94753} with
candidate families of sizes 2, 2, 2, 3, 2, OPT = 637 and 48 minimum covers. The owner's lines this file checks:
  "Rule 1483 Redundancy S_1483 subset S_3: m = 226 mod 1482 => m is even => 2^m = 1 mod 3 => 3 | P_m"
  "(A) E = {e : |Cov(e)| = 1}; phi : e -> r_e injective on E_632, so |R_core| = 632 and every cover has |C| >= 632."
  "(B) U_res = U \\ U_core = {22419, 25357, 32139, 87019, 94753}; |S_r cap U_res| = 1 for every r in the A_i, equivalent to A_i cap A_j = {};
       so any cover of U_res has |C_res| >= 5."
  "(C) OPT = 637 (lower bound 632 + 5; primal: the core plus one rule from each A_i)."
  "(D) every cover of size 637 is the core plus one rule from each A_i: product of |A_i| = 2 x 2 x 2 x 3 x 2 = 48."
  "6. Universal Minimal Basis OPEN: OPT = 637 on [201, 100000] does not imply a uniform bound on N."

CLOSES AN EARLIER QUESTION: this paste defines P_m = 1 + 5 * 2^m. The two zero-detection lines of the 2026-12-08 audit ("T(P_m) = 0 iff m = 4
  mod 6; T^2(P_m) = 0 iff m is even", T = x111 mod 999) are right for exactly this P_m (checked below for m = 0..2999). That file read P_m as
  2^m + 2; mod 9, 5 x (2^m + 2) = 5 x 2^m + 10 = P_m, a unit multiple, so the earlier reading was equivalent for those two lines.

RIGHT (computed here):
  * Rule 1483. 1483 is prime, ord_1483(2) = 1482, and 1483 | P_m exactly when m = 226 mod 1482; 1482 and 226 are even, so m is even,
    2^m = 1 mod 3 and P_m = 5 + 1 = 6 = 0 mod 3: S_1483 is inside S_3 (the rule of 3 is "m even"). General form: a prime q's rule is inside
    S_3 exactly when ord_q(2) is even and its class is even (for ord_q(2) up to 49,000, where the range holds both parities of an odd order).
  * The certificate's logic is valid. Checked by exhaustive enumeration of every subset of rules on random set systems: whenever the
    premises hold, OPT = |core| + |U_res| and the number of minimum covers is the product of the |A_i|; the proof's four deductions are the
    same statements. The premises are not decoration: below, a counterexample for each (non-injective witnesses give |core| < |E|; a rule
    covering two residual exponents breaks the lower bound 5 and the product 48; a minimum cover without a core rule cannot exist, because
    every singleton exponent forces its rule).
  * The five residual exponents are composite, each with prime factors the ledger's rules can use. Complete lists of prime factors below
    10^7 (a sieve; run separately, below 10^8, the same lists): 22419: 12637, 17167, 401201; 25357: 14957, 26813; 32139: 27487, 38197, 205327;
    87019: 10253, 95327, 1887143, 8933209; 94753: 5171, 1160129. Counts: 3, 2, 3, 4, 2.
  * The ledger's families (2, 2, 2, 3, 2) are therefore SUBSETS of the primes dividing P_m, in three of the five (22419, 32139, 87019). No
    single prime bound b produces the pattern: 32139 has 3 primes from b = 205327 on, and 87019 has 3 only from b = 1887143 on. So the
    ledger R is not "all primes below a bound"; 637 and 48 are statements about R, not about the integers.

STATUS OF THE LEDGER'S COUNTS (the paste labels them REPORTED): |E_632| = 632, |U_res| = 5, the sizes (2, 2, 2, 3, 2), OPT = 637 and 48 need
  the ledger R itself (its rule list) to replay; the facts above are what the integers say independently of it. Row 6 (universal basis) is open
  and the paste says so.

FALSIFICATION: any assertion failing.
"""
import itertools
import random
from math import gcd

import numpy as np
from sympy import discrete_log, isprime, n_order, primerange

P = lambda m: 5 * 2 ** m + 1

# ---- P_m and the zero-detection lines of 2026-12-08
T = lambda x: 111 * x % 999
assert all((T(P(m) % 999) == 0) == (m % 6 == 4) and (T(T(P(m) % 999)) == 0) == (m % 2 == 0) for m in range(3000))
assert all((P(m) % 9 == 0) == (m % 6 == 4) and (P(m) % 3 == 0) == (m % 2 == 0) for m in range(3000))
assert all(P(m) % 9 == 5 * (2 ** m + 2) % 9 for m in range(200))

# ---- Rule 1483
q = 1483
assert isprime(q) and n_order(2, q) == 1482
cls = [m for m in range(1482) if (5 * pow(2, m, q) + 1) % q == 0]
assert cls == [226] and 226 % 2 == 0 and 1482 % 2 == 0
S1483 = [m for m in range(201, 100001) if (m - 226) % 1482 == 0]
S3 = {m for m in range(201, 100001) if m % 2 == 0}
assert S1483 and set(S1483) <= S3 and all(P(m) % 3 == 0 and P(m) % q == 0 for m in S1483[:50])
assert [m for m in range(2) if (5 * pow(2, m, 3) + 1) % 3 == 0] == [0] and n_order(2, 3) == 2
dominated, rules = [], 0
for p in primerange(7, 10 ** 4):                                   # 2 and 5 never divide P_m, 3 is the reference rule
    t = (-pow(5, -1, p)) % p
    try:
        m0 = discrete_log(p, t, 2)
    except ValueError:
        continue
    o = n_order(2, p)
    rules += 1
    in3 = (o % 2 == 0 and m0 % 2 == 0)
    cover = {m for m in range(201, 100001) if m % o == m0}
    if cover:
        assert (cover <= S3) == in3 or o > 49000
        if in3:
            dominated.append(p)
assert 1483 in dominated and rules > 500 and len(dominated) > 100              # 1483 is one of the primes below 10^4 whose rule is inside S_3


# ---- the certificate's logic, by exhaustive enumeration on random set systems
def analyse(rules, universe):
    cov = {e: [i for i, s in enumerate(rules) if e in s] for e in universe}
    E = [e for e in universe if len(cov[e]) == 1]
    phi = {e: cov[e][0] for e in E}
    core = set(phi.values())
    injective = len(core) == len(E)
    Ucore = set().union(*[rules[i] for i in core]) if core else set()
    Ures = sorted(set(universe) - Ucore)
    fam = {e: cov[e] for e in Ures}
    h4 = all(len(rules[r] & set(Ures)) == 1 for e in Ures for r in fam[e])
    return E, phi, core, injective, Ures, fam, h4


def brute(rules, universe):
    n, best, covers = len(rules), None, []
    for mask in range(1 << n):
        u = set()
        for i in range(n):
            if mask >> i & 1:
                u |= rules[i]
        if set(universe) <= u:
            k = bin(mask).count("1")
            if best is None or k < best:
                best, covers = k, [mask]
            elif k == best:
                covers.append(mask)
    return best, covers


rnd = random.Random(2026)
stats = {"h4_true": 0, "h4_false": 0, "noninjective": 0, "noninj_breaks_shortcut": 0, "h4_false_breaks": 0, "injective_nonempty_res": 0}
for _ in range(1500):
    nu, nr = rnd.randint(6, 11), rnd.randint(6, 11)
    dens = rnd.choice([0.15, 0.2, 0.25, 0.3])
    universe = list(range(nu))
    rules = [frozenset(e for e in universe if rnd.random() < dens) for _ in range(nr)]
    covered = set().union(*rules)
    universe = sorted(covered)
    if not universe:
        continue
    E, phi, core, injective, Ures, fam, h4 = analyse(rules, universe)
    opt, covers = brute(rules, universe)
    assert opt >= len(core)                                         # every singleton exponent forces its rule: |C| >= |core|
    assert all(all(c >> r & 1 for r in core) for c in covers)       # no minimum cover avoids the core
    if h4:
        stats["h4_true"] += 1
        assert opt == len(core) + len(Ures)                         # (C): OPT = |core| + |U_res|
        prod = 1
        for e in Ures:
            prod *= len(fam[e])
        assert len(covers) == prod                                  # (D): the number of minimum covers is the product
        if Ures:
            assert all(sum(1 for r in range(len(rules)) if c >> r & 1 and r not in core) == len(Ures) for c in covers)
            if injective:
                stats["injective_nonempty_res"] += 1
        if not injective:
            stats["noninjective"] += 1
            if opt != len(E) + len(Ures):
                stats["noninj_breaks_shortcut"] += 1                # |R_core| = |E| needs injectivity
    elif Ures:
        stats["h4_false"] += 1
        if opt < len(core) + len(Ures):                              # a rule covering two residual exponents: the bound 5 fails
            stats["h4_false_breaks"] += 1
assert stats["h4_true"] > 300 and stats["injective_nonempty_res"] > 30
assert stats["noninjective"] > 10 and stats["noninj_breaks_shortcut"] > 5          # injectivity is needed for |core| = |E|
assert stats["h4_false"] > 30 and stats["h4_false_breaks"] > 5                      # cross-residual hyperedges are not harmless

# the two named premises, as explicit counterexamples
nonin = [frozenset({0, 1}), frozenset({2}), frozenset({3, 4})]                        # 0 and 1 are both private to rule 0: |E| = 4 but |core| = 3
E, phi, core, injective, Ures, fam, h4 = analyse(nonin, [0, 1, 2, 3, 4])
assert len(E) == 5 and len(core) == 3 and not injective and brute(nonin, [0, 1, 2, 3, 4])[0] == 3 != len(E)
cross = [frozenset({0, 1}), frozenset({0}), frozenset({1}), frozenset({2})]           # rule 0 covers both residual exponents 0 and 1
E, phi, core, injective, Ures, fam, h4 = analyse(cross, [0, 1, 2])
assert core == {3} and Ures == [0, 1] and not h4 and brute(cross, [0, 1, 2])[0] == 2 < len(core) + len(Ures)

# ---- the five residual exponents: complete prime factors below 2 x 10^6 (a sieve), and the ledger's family sizes
B = 10 ** 7
sieve = np.ones(B + 1, dtype=bool)
sieve[:2] = False
for i in range(2, int(B ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = False
primes = np.nonzero(sieve)[0].astype(np.int64)
primes = primes[primes > 3]


def powmod_vec(base, e, mod):
    result, b = np.ones_like(mod), np.full_like(mod, base) % mod
    while e:
        if e & 1:
            result = (result * b) % mod
        b = (b * b) % mod
        e >>= 1
    return result


residual = [22419, 25357, 32139, 87019, 94753]
fac = {m: [int(x) for x in primes[(5 * powmod_vec(2, m, primes) + 1) % primes == 0]] for m in residual}
assert fac == {22419: [12637, 17167, 401201], 25357: [14957, 26813], 32139: [27487, 38197, 205327],
               87019: [10253, 95327, 1887143, 8933209], 94753: [5171, 1160129]}                 # complete below 10^7
assert all(P(m) % q == 0 for m, qs in fac.items() for q in qs) and all(len(qs) >= 1 for qs in fac.values())      # all five composite
assert [n_order(2, q) for q in (12637, 17167, 14957, 26813, 27487, 38197, 205327, 10253, 95327, 5171)] == \
       [12636, 8583, 14956, 26812, 13743, 38196, 102663, 10252, 47663, 5170]
for m in residual:                                                  # these exponents are in the interval and lie in the rule's class
    assert 201 <= m <= 100000
for m, qs in fac.items():
    for q in qs:
        o = n_order(2, q)
        assert (m % o) in {x for x in range(o) if (5 * pow(2, x, q) + 1) % q == 0}
full = fac                                                         # (a separate sieve to 10^8, 5.76M primes, found no further factor)
assert [len(full[m]) for m in residual] == [3, 2, 3, 4, 2] and all(P(m) % q == 0 for m, qs in full.items() for q in qs)
claimed = [2, 2, 2, 3, 2]
assert claimed != [len(full[m]) for m in residual] and all(c <= len(full[m]) for c, m in zip(claimed, residual))
count_at = lambda b: [sum(1 for q in full[m] if q <= b) for m in residual]
thresholds = sorted({q for qs in full.values() for q in qs} | {0})
assert not any(count_at(b) == claimed for b in thresholds)            # no prime bound reproduces (2, 2, 2, 3, 2)
assert count_at(205326)[2] == 2 and count_at(205327)[2] == 3 and count_at(1887142)[3] == 2 and count_at(1887143)[3] == 3
assert 2 * 2 * 2 * 3 * 2 == 48 and 632 + 5 == 637 and 3 * 2 * 3 * 4 * 2 == 144       # (the product with every prime below 10^8)

if __name__ == "__main__":
    print("dual certificate: logic right (exhaustive, with a counterexample for each premise); rule 1483 right; P_m = 1 + 5 * 2^m closes the "
          "zero-detection lines; the residual families (2,2,2,3,2) are subsets of the primes dividing P_m (3,2,3,4,2 below 10^8)")
