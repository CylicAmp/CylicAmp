# CLASS: AUDIT
"""
Audit of the pasted "EGOR RSL -- FARM 106-S: Asymptotic RH spectral bound" (owner's message, 2026-12-15, computed in the owner's EGOR; no owner text
beside it). As given: records/pasted_farm106s_single_harmonic_as_given_2026_12_15.md. Builds on the FARM 091 audit (a3, S, RH <=> block bound,
pasted_farm091_block_criterion_audit_2026_12_14.py) and the FARM 099 audit (L_N gate, Lemma 77, pasted_farm099_certified_fourier_diamond_audit_2026_12_15.py).

Definitions as given: a(n) = sum_{d^3 | n} mu(n/d^3) (FARM 091's a3), S(N) = sum_{n<=N} a(n), C(X) = sum_{n<=X} a(n) sin(pi n / X),
I(s) = int_0^1 t^(s-1) sin(pi t) dt, R(X) = sum_{n<=X} a(n)(1 - n/X), G_N = sum_{m=N}^{9N-1} C(m)^2.
Symbols lost in the paste's rendering were recovered where only one value fits: the table's columns are (level r, N = 9^r, C(N), C(N)^2/N) --
all 7 rows fit; the Lipschitz constant is pi (16 pi^2 N = 2 x 8N x pi^2); the analytic bound 1 - 2/pi^2 comes from t^(3/2) <= (t + t^2)/2;
the obstruction table's lost column is beta = 0.50, 0.55, 0.60, 0.75, 0.90 (exponent 1 + 2 beta = 2.00 ... 2.80); "bounds of order X^alpha for
alpha > 1/3" in the cube transfer (sum_d d^(-3 alpha) = zeta(3 alpha) is finite exactly for alpha > 1/3).

RESULTS -- every check right:
  section 5 table: C(9^r) = -1.586343, -1.924269, -4.914955, -6.650924, -15.744479, -40.595228, 41.489036 and C^2/N = 0.27960924 ... 0.00035989,
    all 14 numbers to the printed digit; S(9^r) = FARM 091's level sums. C(N) = Im A_N(1/2N) = Im((1 - z_1) B_1)/2 (FARM 099 Lemma 77, j = 1).
  section 2: the Mellin transform (term by term: int_n^oo sin(pi n/X) X^(-s-1) dX = n^(-s) I(s)); s(s+1) I(s) = pi - pi^2 I(s+2) (two
    integrations by parts; also from the series I(s) = sum_k (-1)^k pi^(2k+1) / ((2k+1)! (s + 2k + 1))); I(2) = 1/pi; I(s) != 0 for Re s > 0;
    RH <=> C(X) = O(X^(1/2+eps)), with |C(X)| <= 2 max_{y<=X} |S(y)| for the forward direction (sin(pi t/X) has total variation 2 on [0, X]).
  section 3: C(X) = pi R(X) - pi^2 int_0^1 t sin(pi t) R(Xt) dt holds term by term: int_u^1 (t - u) sin(pi t) dt = (1 - u)/pi - sin(pi u)/pi^2;
    kappa_alpha = pi I(alpha + 2), kappa_{1/2} = 0.7589496874 (= 0.758949687412), < 1 - 2/pi^2 = 0.797357 < 4/5.
  section 4: C is continuous (the new term at X = n is a(n) sin(pi) = 0) and |C'(X)| <= pi sum_{n<=X} n/X^2 <= pi; int_N^{9N} C^2 <= 2 G_N + 16 pi^2 N
    checked at N = 1, 9, 81; both directions of RH <=> G_{9^r} = O(9^((2+eps) r)) right. Every scale through 6,560: G_N/N^2 = 13.415373 (N = 1),
    1.886882 (9), 0.935064 (81), 0.428740 (729).
  section 6: the null sequence built (g(9^R - n) = -g(n) for every R, middle block +1 / -1): C_g(9^r) = 0 exactly, V_g(9^r)/9^(3r) -> 0.0393,
    L_N(g)/N^3 -> 0.0786 (r = 1..6) -- right: endpoint cancellation does not bound L_N.
  section 7: if zeta(rho) = 0, rho = beta + i gamma, then limsup log G_{9^r} / log 9^r >= 1 + 2 beta -- right (G = O(9^(theta r)) makes the Mellin
    transform holomorphic for Re s > (theta - 1)/2). ADDED: the same argument at the known zero rho_1 = 1/2 + 14.1347...i (zeta(3 rho_1) != 0,
    I(rho_1) != 0) gives limsup >= 2 unconditionally, so the table's first row 2.00 is a proven lower bound, and RH <=> the exponent is exactly 2.
    The pole of zeta(3s) at s = 1/3 alone gives >= 5/3.
  next seed: C_a(X) = sum_{d <= X^(1/3)} C_mu(X/d^3) and C_mu(X) = sum_d mu(d) C_a(X/d^3) -- right (checked at 9^1 .. 9^5 and at 100.5, 1000.25).
  FARM 099 correction: with each product divided by Q before the three butterfly terms are added, the largest int64 intermediate at level 7 is
    (9^7/3) M_7 Q = 1,594,323 x 1,779 x 2^31 = 6,090,909,195,819,810,816 < 2^63 - 1 = 9,223,372,036,854,775,807 -- right (adding the three products first
    would reach 3 x that = 1.83 x 10^19 and overflow). M_7 = max |b_n| = 1,779 recomputed. The code itself is not in the message.
  Not re-run (counts of the archive's own tests, archive not in the message): "16 Mellin checks", "65 Volterra checks", the checksums.
  Wording (no number changes): the paste says the FARM 099 audit proposed a "mandatory int128 requirement"; that audit said the butterfly question
    needs the transform code (egor_farm099_through_egor_2026_12_15.py lines 22-24).
Prior art: no repository file names Riesz means; the search of 2026-12-15 found Riesz-type RH criteria with other kernels (Riesz 1916, exp(-x/n^2);
Hardy-Littlewood) and no source for this sine kernel; the paste says novelty was not established.
"""
import math

import mpmath as mp
import numpy as np

mp.mp.dps = 40
PI = math.pi

# ---- a(n) to 9^7: Mobius sieve, then the cube convolution ----
NMAX = 9 ** 7
mu = np.ones(NMAX + 1, np.int8)
mu[0] = 0
IDX = np.arange(NMAX + 1, dtype=np.int64)
prod = np.ones(NMAX + 1, np.int64)
sv = np.ones(math.isqrt(NMAX) + 1, bool)
sv[:2] = False
for i in range(2, math.isqrt(math.isqrt(NMAX)) + 1):
    if sv[i]:
        sv[i * i::i] = False
for p in map(int, np.nonzero(sv)[0]):
    mu[p::p] *= -1
    mu[p * p::p * p] = 0
    prod[p::p] *= p
mu[prod < IDX] *= -1
del prod, IDX
a = np.zeros(NMAX + 1, np.int16)
d = 1
while d ** 3 <= NMAX:
    c = d ** 3
    a[c::c] += mu[1:NMAX // c + 1]
    d += 1
S = np.cumsum(a, dtype=np.int64)
assert [int(S[9 ** r]) for r in range(1, 8)] == [-1, -5, -7, -24, -117, -102, -447]       # FARM 091's level sums
for n, v in ((1, 1), (2, -1), (4, 0), (8, 1), (16, -1), (12, 0), (24, -1), (64, 1)):          # a(p^k) = 1, -1, 0 for k = 0, 1, 2 mod 3
    assert a[n] == v, n


def C(X, coef=a):
    m = int(math.floor(X))
    if m < 1:
        return 0.0
    k = np.arange(1, m + 1)
    return float(np.dot(coef[1:m + 1].astype(np.float64), np.sin(PI * k / X)))


# ---- section 5: the table ----
TABLE = [(1, 9, -1.586343, 0.27960924), (2, 81, -1.924269, 0.04571371), (3, 729, -4.914955, 0.03313687), (4, 6561, -6.650924, 0.00674208),
         (5, 59049, -15.744479, 0.00419802), (6, 531441, -40.595228, 0.00310095), (7, 4782969, 41.489036, 0.00035989)]
CV = {}
for r, N, c_g, e_g in TABLE:
    assert N == 9 ** r
    CV[r] = C(N)
    assert abs(CV[r] - c_g) <= 5e-7 + 1e-9, (r, CV[r])
    assert abs(CV[r] ** 2 / N - e_g) <= 5e-9 + 1e-12, (r, CV[r] ** 2 / N)
    assert abs(CV[r]) <= 2 * int(np.abs(S[1:N + 1]).max())                                  # partial summation, total variation 2
E = [CV[r] ** 2 / 9 ** r for r in range(1, 8)]
assert all(E[i] > E[i + 1] for i in range(6))                                                # the seven endpoint energies decrease

# C(N) = Im A_N(1/2N) = Im((1 - z_1) B_1)/2, FARM 099 Lemma 77 at j = 1
for r in (1, 2, 3, 4):
    N = 9 ** r
    n = np.arange(1, N + 1)
    z = np.exp(1j * PI * n / N)
    b = 2 * S[1:N + 1] - S[N]
    B1 = complex(np.dot(b.astype(np.float64), z))
    lhs = ((1 - np.exp(1j * PI / N)) * B1 / 2).imag
    assert abs(lhs - CV[r]) < 1e-7 * N, r

# ---- section 2: Mellin ----
def I_quad(s):
    return mp.quad(lambda t: t ** (s - 1) * mp.sin(mp.pi * t), [0, 0.5, 1])


def I_series(s):
    return mp.nsum(lambda k: (-1) ** int(k) * mp.pi ** (2 * k + 1) / (mp.factorial(2 * k + 1) * (s + 2 * k + 1)), [0, mp.inf])


assert abs(I_quad(2) - 1 / mp.pi) < mp.mpf(10) ** -30
for s in (mp.mpf("0.3"), mp.mpf(2), mp.mpc("0.25", "14.134725"), mp.mpc("0.7", "-3"), mp.mpc(3, 50)):
    Iq = I_quad(s)
    assert abs(Iq - I_series(s)) < mp.mpf(10) ** -20
    assert abs(s * (s + 1) * Iq - (mp.pi - mp.pi ** 2 * I_series(s + 2))) < mp.mpf(10) ** -20
    assert abs(Iq) > 0
    if mp.re(s) > 0:
        assert abs(I_series(s + 2)) <= I_series(mp.re(s) + 2) < 1 / mp.pi                  # so pi^2 |I(s+2)| < pi, s(s+1) I(s) != 0
for n_ in (1, 2, 7):                                                                         # int_n^oo sin(pi n/X) X^(-s-1) dX = n^(-s) I(s)
    s = mp.mpc("1.5", "2")
    lhs = mp.quad(lambda t: (n_ / t) ** (-s - 1) * mp.sin(mp.pi * t) * n_ / t ** 2, [0, 0.5, 1])
    assert abs(lhs - n_ ** (-s) * I_quad(s)) < mp.mpf(10) ** -20
D2 = float(np.dot(a[1:].astype(np.float64), 1.0 / np.arange(1, NMAX + 1, dtype=np.float64) ** 2))
assert abs(D2 - float(mp.zeta(6) / mp.zeta(2))) < 1e-6                                       # sum a(n) n^-2 = zeta(6)/zeta(2)

# ---- section 3: Riesz mean identity (term by term) and the contraction constant ----
F = lambda u: (1 - u) / mp.pi - mp.sin(mp.pi * u) / mp.pi ** 2
for u in (mp.mpf(0), mp.mpf("0.1"), mp.mpf("0.5"), mp.mpf("0.93")):
    assert abs(mp.quad(lambda t: (t - u) * mp.sin(mp.pi * t), [u, 1]) - F(u)) < mp.mpf(10) ** -30
    assert abs(mp.pi * (1 - u) - mp.pi ** 2 * F(u) - mp.sin(mp.pi * u)) < mp.mpf(10) ** -30
for X in (9, 81, 100.5, 6561):
    m = int(X)
    k = np.arange(1, m + 1)
    u = k / X
    R = float(np.dot(a[1:m + 1], 1 - u))
    rhs = PI * R - PI ** 2 * float(np.dot(a[1:m + 1], (1 - u) / PI - np.sin(PI * u) / PI ** 2))
    assert abs(rhs - C(X)) < 1e-8 * max(1, m), X
# the integral form itself, by quadrature with breakpoints at n/X (X = 9, 81)
for X in (9, 81):
    Rf = lambda Y: sum(int(a[n]) * (1 - n / Y) for n in range(1, int(mp.floor(Y)) + 1)) if Y >= 1 else 0
    brk = [mp.mpf(0)] + [mp.mpf(n) / X for n in range(1, X + 1)]
    integ = mp.quad(lambda t: t * mp.sin(mp.pi * t) * Rf(X * t), brk)
    assert abs(mp.pi * Rf(mp.mpf(X)) - mp.pi ** 2 * integ - C(X)) < 1e-9, X
kappa = lambda al: mp.pi * I_series(al + 2)
K12 = kappa(mp.mpf(1) / 2)
assert abs(K12 - mp.mpf("0.7589496874")) < 5e-11 and mp.nstr(K12, 12) == "0.758949687412"
assert K12 < 1 - 2 / mp.pi ** 2 < mp.mpf(4) / 5                                             # t^(3/2) <= (t + t^2)/2
assert abs((kappa(1) + kappa(0)) / 2 - (1 - 2 / mp.pi ** 2)) < mp.mpf(10) ** -30            # pi I(3) = 1 - 4/pi^2, pi I(2) = 1
assert all(kappa(mp.mpf(x)) < 1 for x in ("0.01", "0.5", "1", "3"))

# ---- section 4: the scale-averaged gate ----
MS = 9 * 729
Cm = np.array([0.0] + [C(m) for m in range(1, MS)])
G = {N: float(np.sum(Cm[N:9 * N] ** 2)) for N in (1, 9, 81, 729)}
assert 9 * 729 - 1 == 6560
for m in range(1, MS):
    assert abs(Cm[m]) <= 2 * int(np.abs(S[1:m + 1]).max()) + 1e-9
# continuity at integers and Lipschitz <= pi
for n in (2, 10, 81, 500):
    assert abs(C(n - 1e-9) - C(n)) < 1e-5
for N in (1, 9, 81):
    xs = np.linspace(N, 9 * N, 16 * 8 * N + 1)
    cs = np.array([C(x) for x in xs])
    h = xs[1] - xs[0]
    assert np.abs(np.diff(cs)).max() / h <= PI
    integral = float(np.sum((cs[:-1] ** 2 + cs[1:] ** 2) / 2) * h)
    assert integral <= 2 * G[N] + 16 * PI ** 2 * N, N
GN2 = {N: G[N] / N ** 2 for N in G}
assert [round(GN2[N], 6) for N in (1, 9, 81, 729)] == [13.415373, 1.886882, 0.935064, 0.42874]

# ---- section 6: the null sequence ----
RN = 6
LIM = 9 ** RN
g = np.zeros(LIM + 1, np.int64)
g[1:5], g[5:9] = 1, -1                                                                        # g(9 - n) = -g(n)
for R in range(2, RN + 1):
    M, lo = 9 ** R, 9 ** (R - 1)
    g[lo:(M + 1) // 2] = 1
    g[(M + 1) // 2:M - lo + 1] = -1
    g[M - lo + 1:M] = -g[lo - 1:0:-1]                                                         # g(M - n) = -g(n) for n < 9^(R-1)
g[LIM] = 1
for R in range(1, RN + 1):
    M = 9 ** R
    n = np.arange(1, M)
    assert np.array_equal(g[M - n], -g[n])                                                    # reflection antisymmetry at every 9^R
Sg = np.cumsum(g)
VG, LG = {}, {}
for r in range(1, RN + 1):
    N = 9 ** r
    assert abs(C(N, g)) < 1e-9 * N                                                            # pairs cancel: C_g(9^r) = 0
    VG[r] = float(np.sum(Sg[1:N + 1].astype(np.float64) ** 2)) / N ** 3
    b = (2 * Sg[1:N + 1] - Sg[N]).astype(np.float64)
    x = np.zeros(2 * N)
    x[1:N + 1] = b
    Bj = np.fft.ifft(x) * 2 * N                                                               # B_j = sum b_n e^(2 pi i j n / 2N)
    js = np.arange(1, math.isqrt(N) + 1, 2)
    LG[r] = float(np.sum(np.abs(Bj[js]) ** 2)) / N / N ** 3
assert min(VG[r] for r in range(2, RN + 1)) > 0.02 and min(LG[r] for r in range(2, RN + 1)) > 0.005
assert abs(VG[RN] - VG[RN - 1]) < 1e-3 and abs(LG[RN] - LG[RN - 1]) < 1e-3
assert round(VG[RN], 4) == 0.0393 and round(LG[RN], 4) == 0.0786                  # settled: V_g, L_N(g) of order N^3

# ---- section 7: obstruction exponents, and the unconditional lower bound ----
for beta, ex in ((0.5, 2.0), (0.55, 2.1), (0.6, 2.2), (0.75, 2.5), (0.9, 2.8)):
    assert abs(1 + 2 * beta - ex) < 1e-12
rho1 = mp.zetazero(1)
assert abs(mp.re(rho1) - mp.mpf(1) / 2) < mp.mpf(10) ** -30 and abs(mp.im(rho1) - mp.mpf("14.134725141734693790")) < 1e-15
assert abs(mp.zeta(rho1)) < mp.mpf(10) ** -25 and abs(mp.zeta(3 * rho1)) > mp.mpf("0.1") and abs(I_series(rho1)) > mp.mpf("0.01")
assert 1 + 2 * mp.re(rho1) == 2                                                               # limsup exponent >= 2, unconditionally
assert mp.zeta(mp.mpf(1) / 3) < 0 and I_series(mp.mpf(1) / 3) > 0                            # pole of zeta(3s) at 1/3 survives: >= 1 + 2/3
assert abs(1 + 2 * mp.mpf(1) / 3 - mp.mpf(5) / 3) < mp.mpf(10) ** -30

# ---- next seed: the cube transfer ----
def C_mu(Y):
    return C(Y, mu)


for X in [9 ** r for r in range(1, 6)] + [100.5, 1000.25]:
    dmax = int(round(X ** (1 / 3))) + 1
    ds = [dd for dd in range(1, dmax + 1) if dd ** 3 <= X]
    assert abs(sum(C_mu(X / dd ** 3) for dd in ds) - C(X)) < 1e-8 * X
    assert abs(sum(int(mu[dd]) * C(X / dd ** 3) for dd in ds) - C_mu(X)) < 1e-8 * X
for al in ("0.34", "0.5", "0.51"):
    assert mp.zeta(3 * mp.mpf(al)) < 100                                                      # sum_d d^(-3 alpha) finite for alpha > 1/3

# ---- FARM 099 correction: int64 inside the radix-3 butterfly at level 7 ----
N7, Q = 9 ** 7, 2 ** 31
b7 = 2 * S[1:N7 + 1] - S[N7]
M7 = int(np.abs(b7).max())
assert M7 == 1779
worst = (N7 // 3) * M7 * Q                                                                    # last stage: sums of N/3 inputs times a root entry
assert N7 // 3 == 3 ** 13 == 1594323 and worst == 6090909195819810816
assert worst < 2 ** 63 - 1 < 3 * worst                                                        # divide first: fits; add three first: overflows

print("table: 7 of 7 rows right (C and C^2/N); S(9^r) = FARM 091; C(N) = Im((1 - z_1) B_1)/2")
print("Mellin: s(s+1)I(s) = pi - pi^2 I(s+2), I(2) = 1/pi, I != 0 on Re s > 0; Riesz identity term by term; kappa_1/2 = %s < 1 - 2/pi^2" % mp.nstr(K12, 12))
print("G_N/N^2: " + ", ".join("N=%d %.6f" % (N, GN2[N]) for N in sorted(GN2)) + "; int C^2 <= 2G + 16 pi^2 N at N = 1, 9, 81")
print("null g: C_g(9^r) = 0, V_g/N^3 = %s, L_N(g)/N^3 = %s" % (["%.4f" % VG[r] for r in VG], ["%.4f" % LG[r] for r in LG]))
print("limsup exponent of G >= 2 unconditionally (rho_1 = 1/2 + 14.1347i); cube transfer right; int64 worst %d < 2^63" % worst)
print("all assertions passed")
