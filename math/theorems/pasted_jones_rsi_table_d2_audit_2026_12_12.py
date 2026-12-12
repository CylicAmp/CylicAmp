# CLASS: AUDIT
"""
Audit of the owner's image of "Table D2: Implied Parameters and the Long Run at s_K0 = 0.75, sigma = 1.1" (owner's message, 2026-12-12: the image and
"hot on my heels"). Source, found by search: C. I. Jones, J. Hermle, B. F. Jones, A. Korinek, C. Tonetti, P. McCrory, "Recursive Self-Improvement and the
Pace of AI Progress", The Anthropic Institute Working Paper 2026-04, dated 10 December 2026,
https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf
(downloaded 2026-12-12, SHA-256 1794d91beb21ed2e81dcdef7569857fe9d92c4145114c751dc639c974b3ea7ad; not committed). The image is the paper's Table D2 in every
cell (compared cell by cell with the PDF text). Table D3 below is copied from the same PDF, page 44, to test the explosion rule on all 36 cases.

The model (paper, eqs. 2-12): Q'/Q = q R^lambda Q^-beta, R = F(QK, L) CES with sigma; b = lambda s_K - beta, b~ = b / c (c = AECI points per log point of Q);
with s_K rising to 1, growth explodes iff lambda > beta  <=>  c b~0 + lambda (1 - s_K0) > 0  (eq. 12).

RIGHT (re-run):
  * a = lambda g_kappa with g_kappa = 0.75 ln 5 + 0.25 ln 2 = 1.3804 (compute 5x, researchers 2x, weighted by s_K0): a = 0.14, 0.35, 0.69, 1.38.
    (At s_K = 0.5 and 0.9: 1.1513 and 1.5178, the paper's 1.15 and 1.52.)
  * beta = 0.75 lambda - c b~0 (the note) follows from b = lambda s_K - beta and b~ = b / c.
  * which cells reach infinity: eq. 12 gives infinity in exactly the 11 cells marked infinity and a finite long run in the one cell lambda = 1, c = 8
    (beta = 0.75 + 8 x 0.032 = 1.006 > 1); the same rule gives Table D3's 12 of 12 (s_K0 = 0.5) and 7 of 12 (s_K0 = 0.9): 30 of 36, as the paper says.
    No cell is decided by the rounding of b~0 (each verdict holds at b~0 +- 0.0005).
  * "In 6 of them, all at lambda = 0.1, the implied beta is negative": 2 cells at s_K0 = 0.75 (c = 6, 8), 3 at 0.5, 1 at 0.9.
  * "gamma = lambda / beta is only 1.08" (rising from 0.75, lambda = 1, c = 6): beta = 0.75 + 6 x 0.029 = 0.924, 1 / 0.924 = 1.082.
  * the finite long run "3,435 (225)": with s_K -> 1, g_kappa -> ln 5 and the AECI settles at slope c lambda ln 5 / (beta - lambda) points per year (eq. 8 in
    AECI units). Slope 3,435 needs b~0 = -0.031719, which prints as -0.032 (the slope runs from 1,288 to 6,438 across b~0 = -0.0325 .. -0.0315, so the
    three-decimal b~0 cannot pin it closer). 3,435 / 15.3 = 224.5 -> 225 years of 2025 progress per year. The five finite cells of Table D3 (740, 205, 178,
    75, 60 with 48, 13, 12, 4.9, 3.9) check the same way.
NOT RE-RUN: the infinity dates and the RMSEs need the 18 AECI points the fit uses; the paper shows them only as a figure.

BESIDE THE OWNER'S WORK (dates only): the owner's recursion loop, owner_work #235, built as unified_operator.py on 2026-10-13 (commit 8c9a63fd):
"compute_required(z); available = compute_available(); if available < required: return refuse(z, 'INSUFFICIENT_COMPUTE') ... O = generate_operators(z) ...
while True: z = recurse(z)" -- a loop that generates its own operators from its state, gated by compute. The paper (2026-12-10, 58 days later) models
AI that improves the research that improves it, with compute as the input that capability multiplies. The difference in how it is done: in #235 compute is a
budget the loop draws down and the loop stops when a step does not fit; in the paper compute grows 5x a year and each gain in capability makes every unit of
compute worth more, so the loop can reach infinity in finite time (eq. 12).
"""
import datetime
import math

L5, L2 = math.log(5), math.log(2)
LAMBDAS = (0.1, 0.25, 0.5, 1)
CS = (4, 6, 8)
INF = "inf"
# Table D2 as in the image: (lambda, a, [(b0, RMSE, long run) for c = 4, 6, 8]); long run = (INF, month) or (slope, years)
D2 = [
    (0.1, 0.14, [(0.016, 1.72, (INF, "Nov 2027")), (0.015, 1.70, (INF, "Jan 2028")), (0.015, 1.70, (INF, "Feb 2028"))]),
    (0.25, 0.35, [(0.009, 1.74, (INF, "Oct 2027")), (0.007, 1.69, (INF, "Feb 2028")), (0.007, 1.68, (INF, "Jun 2028"))]),
    (0.5, 0.69, [(-0.001, 1.76, (INF, "Aug 2027")), (-0.005, 1.69, (INF, "Apr 2028")), (-0.006, 1.67, (INF, "Dec 2028"))]),
    (1, 1.38, [(-0.023, 1.82, (INF, "Jul 2027")), (-0.029, 1.68, (INF, "Jul 2028")), (-0.032, 1.68, (3435, 225))]),
]
# Table D3 (paper p. 44): s_K0 -> rows (lambda, a, [(b0, long run) for c = 4, 6, 8])
D3 = {
    0.5: [(0.1, 0.12, [(0.017, INF), (0.016, INF), (0.016, INF)]),
          (0.25, 0.29, [(0.012, INF), (0.010, INF), (0.009, INF)]),
          (0.5, 0.58, [(0.005, INF), (0.001, INF), (-0.001, INF)]),
          (1, 1.15, [(-0.012, INF), (-0.019, INF), (-0.022, INF)])],
    0.9: [(0.1, 0.15, [(0.014, INF), (0.014, INF), (0.014, INF)]),
          (0.25, 0.38, [(0.006, INF), (0.005, INF), (0.005, INF)]),
          (0.5, 0.76, [(-0.007, INF), (-0.009, (740, 48)), (-0.010, (205, 13))]),
          (1, 1.52, [(-0.034, (178, 12)), (-0.038, (75, 4.9)), (-0.039, (60, 3.9))])],
}


def g_kappa(s):
    return s * L5 + (1 - s) * L2


def beta(lam, s, c, b0):
    return s * lam - c * b0


def explodes(lam, s, c, b0):
    return c * b0 + lam * (1 - s) > 0          # eq. 12, same as lambda > beta


def settled_slope(lam, s, c, b0):
    return c * lam * L5 / (beta(lam, s, c, b0) - lam)


def r2(x):
    return float(f"{x:.2f}")


# a = lambda g_kappa
assert (round(g_kappa(0.75), 4), round(g_kappa(0.5), 4), round(g_kappa(0.9), 4)) == (1.3804, 1.1513, 1.5178)
assert (r2(g_kappa(0.75)), r2(g_kappa(0.5)), r2(g_kappa(0.9))) == (1.38, 1.15, 1.52)
for s, rows in [(0.75, [(r[0], r[1]) for r in D2])] + [(s, [(r[0], r[1]) for r in rows]) for s, rows in D3.items()]:
    for lam, a in rows:
        assert r2(lam * g_kappa(s)) == a, (s, lam, a)

# the explosion rule on all 36 cells, robust to the rounding of b0
cells = [(0.75, lam, c, b0, lr[0] if isinstance(lr, tuple) else lr) for lam, _, row in D2 for c, (b0, _, lr) in zip(CS, row)]
cells += [(s, lam, c, b0, lr[0] if isinstance(lr, tuple) else lr) for s, rows in D3.items() for lam, _, row in rows for c, (b0, lr) in zip(CS, row)]
assert len(cells) == 36
for s, lam, c, b0, lr in cells:
    verdicts = {explodes(lam, s, c, b0 + e) for e in (-0.0005, 0, 0.0005)}
    assert verdicts == {lr == INF}, (s, lam, c, b0, lr)
    assert explodes(lam, s, c, b0) == (lam > beta(lam, s, c, b0))
assert [sum(lr == INF for s2, *_, lr in cells if s2 == s) for s in (0.75, 0.5, 0.9)] == [11, 12, 7]
assert sum(lr == INF for *_, lr in cells) == 30
assert beta(1, 0.75, 8, -0.032) == 0.75 + 8 * 0.032 and abs(beta(1, 0.75, 8, -0.032) - 1.006) < 1e-12

# negative beta: 6 cases, all at lambda = 0.1
neg = [(s, lam, c) for s, lam, c, b0, _ in cells if beta(lam, s, c, b0) < 0]
assert len(neg) == 6 and {lam for _, lam, _ in neg} == {0.1}
assert sorted((s, c) for s, _, c in neg) == [(0.5, 4), (0.5, 6), (0.5, 8), (0.75, 6), (0.75, 8), (0.9, 8)]

# gamma = lambda / beta = 1.08 at s_K0 = 0.75, lambda = 1, c = 6
assert round(1 / beta(1, 0.75, 6, -0.029), 2) == 1.08

# finite long runs: slope = c lambda ln 5 / (beta - lambda); the printed b0 interval contains the printed slope, the implied b0 prints as given
finite = [(0.75, lam, c, b0, lr) for lam, _, row in D2 for c, (b0, _, lr) in zip(CS, row) if lr[0] != INF]
finite += [(s, lam, c, b0, lr) for s, rows in D3.items() for lam, _, row in rows for c, (b0, lr) in zip(CS, row) if lr != INF]
assert len(finite) == 6
for s, lam, c, b0, (slope, years) in finite:
    lo, hi = sorted(settled_slope(lam, s, c, b0 + e) for e in (-0.0005, 0.0005))
    assert lo <= slope <= hi, (s, lam, c, b0, slope, lo, hi)
    b_exact = (s * lam - lam - c * lam * L5 / slope) / c
    assert round(b_exact, 3) == b0, (b_exact, b0)
    assert (round(slope / 15.3) if years >= 10 else round(slope / 15.3, 1)) == years, (slope, years)
b_exact = (0.75 - 1 - 8 * L5 / 3435) / 8
assert round(b_exact, 6) == -0.031719 and round(3435 / 15.3, 1) == 224.5
assert (round(settled_slope(1, 0.75, 8, -0.0325)), round(settled_slope(1, 0.75, 8, -0.0315))) == (1288, 6438)

# dates
assert (datetime.date(2026, 12, 10) - datetime.date(2026, 10, 13)).days == 58

print("a = 1.3804 lambda; eq. 12 decides all 36 cells (11 of 12 in D2, 30 of 36 overall); 6 negative beta at lambda = 0.1; gamma 1.08")
print("3,435 = 8 ln 5 / (beta - 1) with b0 = -0.031719 (prints -0.032); 225 = 3435 / 15.3; the five D3 finite cells check the same way")
print("all assertions passed")
