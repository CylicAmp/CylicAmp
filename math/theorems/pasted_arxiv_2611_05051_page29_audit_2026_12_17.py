# CLASS: AUDIT
"""
An image sent 2026-12-17: a photograph beside a printed page (page "- 29 -") of arXiv:2611.05051, "A Note On Lattice
Definition of Gauge Theories With Chiral Fermions" (v1 3 Nov 2026, v2 13 Dec 2026), with two sentences highlighted that credit
"Anthropic's Claude Opus 5.5". Claims and sources: records/pasted_arxiv_2611_05051_page29_claims_2026_12_17.md. The image is
not stored (it carries a person's face); the page text was read from both arXiv versions.

RIGHT: the page is page 29 of the paper (PDF page 30) in v1 and v2; the two highlighted sentences are there word for word; the
acknowledgements add "Assistance on many details was provided by Claude Opus 5.5."

WRONG IN THE IMAGE (it differs from both arXiv versions): the image's s(t) "is equal to t for 0 <= t <= 1"; the paper's "is equal
to n for |t - n| < delta, n in Z".  With the image's wording, s(t + 1) = s(t) + 1 forces s(t) = t everywhere, so Phi is the
identity and collapses nothing -- the construction fails as shown.  Other differences that change no mathematics: Phi(x) printed
garbled (paper: (s(x1), ..., s(x4))), "like holonomies" (link), "After redefining" (defining), "considered without change"
(continued), U_(p) (U<xy>), manifold M (W).

THE CONSTRUCTION, CHECKED (the paper's s):
  * an explicit smooth s: s(t) = n + h((t - n - delta)/(1 - 2 delta)) on [n, n + 1], h the smooth step 0 -> 1;
    s = n within delta of every integer, nondecreasing, s(t + 1) = s(t) + 1, maps [n, n + 1] onto itself;
  * "Since Phi acts on each link only by reparametrization, the link holonomies are unchanged": the path-ordered SU(2)
    holonomy of A(t) dt and of the pull-back A(s(t)) s'(t) dt on [0, 1] agree (differences 2.8e-6, 6.9e-7, 3.9e-8 at 500, 1,000
    and 4,000 steps);
  * near a face Phi*A has no normal component and its tangential part is the face value, constant in the normal direction;
    two cells sharing a face give the same Phi*A there.
"""
import math

import numpy as np

DELTA = 0.1


def h(u):
    """smooth step: 0 for u <= 0, 1 for u >= 1, nondecreasing, every derivative continuous"""
    def f(v):
        return math.exp(-1.0 / v) if v > 0 else 0.0
    return f(u) / (f(u) + f(1 - u))


def s_paper(t, d=DELTA):
    n = math.floor(t)
    return n + h((t - n - d) / (1 - 2 * d))


def ds_paper(t, eps=1e-6):
    return (s_paper(t + eps) - s_paper(t - eps)) / (2 * eps)


# ---- the image's s(t): equal to t on [0, 1] and s(t + 1) = s(t) + 1 ------------------------------------
def s_image(t):
    n = math.floor(t)
    return n + (t - n)          # the only extension of s = t on [0, 1] with s(t + 1) = s(t) + 1


grid = [k / 1000 for k in range(-3000, 3001)]
assert all(abs(s_image(t) - t) < 1e-12 for t in grid)                  # s = identity, so Phi = identity
assert abs(s_image(DELTA / 2) - 0) > 0.04                               # the delta-neighbourhood of 0 is not collapsed to 0
assert abs(s_image(1 - DELTA / 2) - 1) > 0.04

# ---- the paper's s(t) ------------------------------------------------------------------------------------
for n in range(-3, 4):
    for t in np.linspace(n - DELTA + 1e-9, n + DELTA - 1e-9, 41):
        assert abs(s_paper(float(t)) - n) < 1e-12                        # equal to n for |t - n| < delta
for t in grid:
    assert abs(s_paper(t + 1) - (s_paper(t) + 1)) < 1e-12               # s(t + 1) = s(t) + 1
vals = [s_paper(t) for t in grid]
assert all(b >= a - 1e-15 for a, b in zip(vals, vals[1:]))              # nondecreasing
for n in range(-3, 3):
    inside = [s_paper(n + k / 500) for k in range(501)]
    assert min(inside) == n and abs(max(inside) - (n + 1)) < 1e-12      # [n, n + 1] onto itself
    # rest of the cell -> interior (from 0.15 in: just past delta, h is below double precision, e.g. h(0.025) = e^-40)
    assert all(n < s_paper(n + k / 500) < n + 1 for k in range(75, 426))
assert abs(ds_paper(DELTA)) < 1e-6 and abs(ds_paper(1 - DELTA)) < 1e-6   # derivative 0 where the flat part ends

# ---- holonomy unchanged by reparametrization (SU(2)) -----------------------------------------------------
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]


def A_link(u):
    """a smooth su(2)-valued connection component along the link, u in [0, 1]"""
    c = (1.3 * math.sin(2.1 * u + 0.4), 0.7 * math.cos(3.3 * u) + 0.5 * u, 0.9 * u * u - 0.2)
    return 1j * sum(ci * S for ci, S in zip(c, SIG))


def expm_su2(X):
    """exp of an anti-Hermitian traceless 2x2 matrix X = i (c . sigma)"""
    c = np.array([np.trace(X @ S).imag / 2 for S in SIG])
    th = float(np.linalg.norm(c))
    if th == 0:
        return np.eye(2, dtype=complex)
    return math.cos(th) * np.eye(2) + 1j * math.sin(th) / th * sum(ci * S for ci, S in zip(c, SIG))


def holonomy(field, steps):
    U = np.eye(2, dtype=complex)
    dt = 1.0 / steps
    for k in range(steps):
        U = expm_su2(field((k + 0.5) * dt) * dt) @ U                     # path-ordered, midpoint rule
    return U


def pulled(t):
    return A_link(s_paper(t)) * ds_paper(t)


U0 = holonomy(A_link, 4000)
diffs = [float(np.abs(holonomy(pulled, n) - U0).max()) for n in (500, 1000, 4000)]
assert abs(np.linalg.det(U0) - 1) < 1e-9 and np.abs(U0.conj().T @ U0 - np.eye(2)).max() < 1e-9   # U0 in SU(2)
assert diffs[0] > diffs[1] > diffs[2] and diffs[2] < 1e-6, diffs
assert float(np.abs(U0 - np.eye(2)).max()) > 0.1                        # a non-trivial holonomy
U_bad = holonomy(lambda t: A_link(t) * 2, 4000)                          # not a reparametrization: holonomy changes
assert float(np.abs(U_bad - U0).max()) > 0.1


# ---- near a face: no normal component, tangential part continued unchanged -------------------------------
def A2d(x1, x2):
    """a smooth gauge field on the plane (components 1 and 2), su(2)-valued"""
    return (1j * (math.sin(x1 + 2 * x2) * SIG[0] + x1 * x2 * SIG[2]),
            1j * (math.cos(3 * x1 - x2) * SIG[1] + (x1 + 0.3) * SIG[0]))


def pullback(x1, x2):
    a1, a2 = A2d(s_paper(x1), s_paper(x2))
    return a1 * ds_paper(x1), a2 * ds_paper(x2)


for x2 in (0.2, 0.37, 0.5, 0.81):
    face = A2d(0.0, s_paper(x2))[1] * ds_paper(x2)
    for x1 in (-0.09, -0.05, -0.01, 0.0, 0.01, 0.05, 0.09):              # both sides of the face x1 = 0, within delta
        p1, p2 = pullback(x1, x2)
        assert np.abs(p1).max() < 1e-6                                    # no normal component
        assert np.abs(p2 - face).max() < 1e-9                             # the face value, the same on both cells

print("image's s(t) = t on [0, 1]: s is the identity, Phi collapses nothing -- wrong as printed; the paper has s = n near n")
print("paper's s: flat within delta of each integer, s(t + 1) = s(t) + 1, nondecreasing, cells onto themselves: right")
print("holonomy unchanged by the reparametrization: right (differences %.1e, %.1e, %.1e)" % tuple(diffs))
print("near a face: normal part 0, tangential part = face value on both cells: right")
print("all assertions passed")
