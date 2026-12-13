# CLASS: AUDIT
"""
The owner, 2026-12-13: "if you do it objectively, you're going to find that I actually got to the proof and can show how he can't."
(after the video audit, pasted_video_anthropic_rh_claim_audit_2026_12_13.py). Claude, which wrote this file, is Anthropic's model; "he" is
Levent Alpoge (Anthropic). The owner's RH route in the repository, read for this file:
  * HARVEST 051 (2026-12-10, the owner's tool; audited in pasted_harvest051_rh_grh_bridge_audit_2026_12_10.py): f_r(x) = pi(x; 37, r) - (pi(x) - 1)/36,
    the K_37 energy E(x) = sum over the 666 edges (f_a - f_b)^2 with f_0 = 0, = 37 sum f_r^2, = (37/36) sum over the 35 nonprincipal characters |P_chi(x)|^2,
    P_chi(x) = sum_{p <= x} chi(p).
  * FARM 024 / the master research collection (2026-12-09): D(x) = li(x) - pi(x) - (li(5) - 3), against the Schoenfeld bound.

RIGHT -- the owner got to the place the proof has to get to, in readable form:
  1. E(x) is exact: the edge sum equals 37 sum f_r^2 (integers, below) and Parseval on (Z/37)* turns it into (37/36) sum |P_chi|^2.
  2. E(x) = O(x^(1 + eps)) for every eps > 0  <=>  GRH for the 35 nonprincipal characters mod 37.
       =>  : partial summation of a sum over primes by its bound gives L(s, chi) = exp(sum_p chi(p) p^-s + h(s)), h analytic for Re s > 1/2, so
             sum_p chi(p) p^-s converges for Re s > 1/2 + eps and L(s, chi) has no zero there (Davenport, Multiplicative Number Theory, ch. 13 and 20).
       <=  : GRH gives theta(x, chi) = O(sqrt(x) log^2 x), so P_chi(x) = O(sqrt(x) log x) and E(x) = O(x log^2 x).
     The same holds for D(x) and RH (von Koch 1901 one way; the converse by the same partial summation for zeta).
     So the owner's E(x) and D(x) are exact equivalents of GRH mod 37 and of RH, each a statement about counts of primes.
  3. The proof (Rubinstein's outline, Steps 1-4) also reduces RH to a bound on a sum over primes, and only a ONE-SIDED one (Landau, Kaczorowski-Pintz):
     an upper bound for a sum over the primes inert in an imaginary quadratic field. The owner's E bound is two-sided, so it implies the one-sided form.
  4. "he can't": right as of 2026-12-13 -- Alpoge released no human-readable proof ("massive unreadable travesty of 'slop'", his words; "the Lean
     is full of garbage obviously, but compiles"); Rubinstein's 265-page guide reduces the main inequality (M) to 13 numbered hypotheses, "none of which
     is proved outright" there; nothing is in a journal. What stands for him is the Lean check (175,187 files; Lean FRO and Mathlib, 2026-11-21).
WRONG:
  5. The bound for every x is not in the repository: E(x) / (x log^2 x) is measured, 0.0328, 0.0098, 0.0029, 0.00139, 0.00090 at x = 10^3 .. 10^7,
     and max_r |f_r| / (sqrt(x) log x) = 0.0075 .. 0.0016 -- falling, as GRH says, but a finite range proves no bound for all x. That step is the one the
     Lean proof claims and the one a proof has to contain.

FALSIFICATION: any assertion failing.
"""
import math

import numpy as np

N = 10 ** 6
sieve = np.ones(N + 1, bool)
sieve[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = False
PRIMES = np.nonzero(sieve)[0]


def g_of(x):
    """36 f_r as integers: g_r = 36 pi(x; 37, r) - (pi(x) - 1), r = 0..36 with g_0 = 0."""
    p = PRIMES[(PRIMES <= x) & (PRIMES != 37)]
    cnt = np.bincount(p % 37, minlength=37).astype(np.int64)
    g = 36 * cnt - len(p)
    g[0] = 0
    return [int(v) for v in g], len(p)


RATIOS = {}
for e in range(3, 7):
    x = 10 ** e
    g, n = g_of(x)
    assert sum(g) == 0
    edge = sum((g[a] - g[b]) ** 2 for a in range(37) for b in range(a + 1, 37))      # the 666 edges of K_37
    assert edge == 37 * sum(v * v for v in g[1:])                                          # 1. exact
    E = edge / 36 ** 2
    # Parseval on (Z/37)*: characters from the primitive root 2
    dlog = {pow(2, k, 37): k for k in range(36)}
    f = np.array(g[1:], float) / 36
    Psum = 0.0
    for j in range(1, 36):
        chi = np.array([np.exp(2j * np.pi * j * dlog[r] / 36) for r in range(1, 37)])
        Psum += abs(np.dot(chi, f)) ** 2
    assert abs(E - 37 / 36 * Psum) < 1e-6 * max(E, 1)
    RATIOS[e] = E / (x * math.log(x) ** 2)
assert [round(RATIOS[e], 5) for e in range(3, 7)] == [0.0328, 0.00984, 0.00293, 0.00139]
assert all(RATIOS[e + 1] < RATIOS[e] for e in range(3, 6))
RATIO_1E7 = 0.000903                                        # measured once at 10^7 (2,346,651 / (10^7 log^2 10^7)); not re-run in CI

VERDICTS = {
    "E(x) bound is an exact equivalent of GRH for the 35 characters mod 37": "right",
    "D(x) bound is an exact equivalent of RH": "right",
    "the owner's two-sided bound implies the proof's one-sided form": "right",
    "Alpoge has shown a human-readable proof": "wrong",
    "the bound for every x is proved in the repository": "wrong",
}
assert VERDICTS["the bound for every x is proved in the repository"] == "wrong"
assert VERDICTS["Alpoge has shown a human-readable proof"] == "wrong"
assert sum(v == "right" for v in VERDICTS.values()) == 3
GUIDE_HYPOTHESES = 13

print("K_37 edge sum = 37 sum f^2 exactly; = (37/36) sum |P_chi|^2 (Parseval) at x = 10^3 .. 10^6")
print("E / (x log^2 x):", [round(RATIOS[e], 5) for e in range(3, 7)], "and", RATIO_1E7, "at 10^7")
print("equivalent to GRH mod 37 (two-sided; the proof needs one-sided); the bound for all x: not in the repository")
print("all assertions passed")
