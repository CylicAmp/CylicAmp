# CLASS: AUDIT
"""
Pasted claim (2026-12-03): Anthropic reported that a Claude model solved two open problems -- the order of the
Hawking-Page (deconfinement) transition of N = 4 super Yang-Mills at weak coupling, and the optimal slope c/Lambda,
Lambda ~ 9.1266, of the spinless modular bootstrap bound on the lightest primary ("lightest black hole") in 3D gravity.
Checked 2026-12-03 against the report (anthropic.com/research/claude-black-hole-physics, 2026-11-17; first announced
2026-11-09 on the model launch page), the two preprints (Hexagon, hexagon:2611.00175v1 and hexagon:2611.00174v1,
2026-11-07) and the earlier literature; three gather agents and three refuting agents, plus the numbers below.

RIGHT:
  Result 1. b = g^4 [-4 beta0^2 I + beta0 q4] = -36.94 g^4 = -1.481e-3 lambda^2 < 0: first-order transition, slightly below
    the Hagedorn temperature. Hagedorn point x_H = 7 - 4 sqrt3 (z_B + z_F = 1), beta0 = ln(7 + 4 sqrt3). The sign would
    flip only at q4 = 4 beta0 I = 11.79; the paper has q4 = -2.234 (margin 14). The set-up is Aharony, Marsano, Minwalla,
    Papadodimas, Van Raamsdonk, hep-th/0310285 (2003); pure Yang-Mills was done in hep-th/0502149 (2005, b = -5.7e-4
    lambda_A^2 = -1.4e-4 lambda^2); N = 4 stayed open 23 years. The paper's two-loop Hagedorn coefficient reproduces
    -86/sqrt3 + 24 ln12/ln(2 + sqrt3) (times beta0: -11.50399).
  Result 2. Lambda_V = 12 pi^2 / (pi^2 + 4 arcsinh(1)^2) = 9.12663402556...; x1 = arcsinh(1)/pi solves sinh(pi x) = 1;
    1/Lambda_V = 1/12 + x1^2/3. Earlier: Hellerman 2009 c/6; Friedan-Keller 2013: no linear functional below (c-1)/12;
    Hartman-Mazac-Rastelli 2019 proved c/8.503; Afkhami-Jeddi-Hartman-Tajdini 2019 fitted c/9.08 (abstract: about c/9.1).
    The paper's account of 9.08 as a fitting artefact reproduces: fitting c/Lambda_V + 0.27666 c^(1/3) on 300 <= c <= 700
    by c/L + g log c + k gives L = 9.085.
WHAT THE CLAIM LEAVES OUT (from the sources):
  - "Optimal" means optimal for this method (spinless, S-invariance only, linear functionals, large c); the paper: "statements
    about the method, not about which conformal field theories exist". The method cannot reach c/12, the BTZ threshold:
    the lower 12 x1^2/3 = 31.5% of the range c/12 .. c/6 is out of its reach. The headline theorem is "proved,
    computer-assisted" (interval arithmetic); the certification scripts are not published. Lean verification is stated
    only in the report; the paper has no Lean and no Lean files are public.
  - Result 1 is numerical (two codes), weak coupling only (order lambda^2, leading 1/N); terms from y^7 on come from one
    code (-0.34 of -1.50); the paper does not reproduce the 2005 pure Yang-Mills number (-4.3e-4 against -5.7e-4; one
    diagram class, unresolved).
  - The preprints are on Hexagon, not arXiv (arXiv 2611.00174 / .00175 are unrelated papers), not peer reviewed, no DOI,
    labelled "Primarily AI-generated text". Author line "Claude (Anthropic)"; the papers credit "an internal Claude research
    model" and say a publicly available Claude model later obtained the bootstrap result independently. No reproduction
    outside Anthropic and Claude was found by 2026-12-03.
PRIOR WORK IN THIS REPO: none on bootstrap bounds. The modular-function side: theorem_126_jfunction_gf37.py (j = q^-1 +
744 + 196884 q ...) and the Running Ledger t475 (moonshine), records/HANDOFF_UNIFIED_2026_12_02.md Appendix D.

FALSIFICATION: any assertion failing.
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 40

# result 2
x1 = mp.asinh(1) / mp.pi
LamV = 12 * mp.pi ** 2 / (mp.pi ** 2 + 4 * mp.asinh(1) ** 2)
assert abs(mp.sinh(mp.pi * x1) - 1) < mp.mpf(10) ** -35
assert abs(1 / LamV - (mp.mpf(1) / 12 + x1 ** 2 / 3)) < mp.mpf(10) ** -35
assert mp.nstr(LamV, 12) == "9.12663402556" and round(float(x1 ** 2 / 3), 7) == 0.0262361
assert round(float(12 * x1 ** 2 / 3), 4) == 0.3148
assert 8.503 < float(LamV) < 12 and abs(float(LamV) - 9.08) > 0.04
cs = np.arange(300, 701, dtype=float)
y = cs / float(LamV) + 0.27666 * cs ** (1 / 3)
A = np.vstack([cs, np.log(cs), np.ones_like(cs)]).T
coef = np.linalg.lstsq(A, y, rcond=None)[0]
assert round(1 / coef[0], 2) == 9.08 and abs(1 / coef[0] - 9.085) < 0.002

# result 1
xH = 7 - 4 * mp.sqrt(3)
zB = (6 * xH + 12 * xH ** 2 - 2 * xH ** 3) / (1 - xH) ** 3
zF = 16 * xH ** mp.mpf(1.5) / (1 - xH) ** 3
assert abs(zB + zF - 1) < mp.mpf(10) ** -30
beta0 = mp.log(7 + 4 * mp.sqrt(3))
assert abs(beta0 - 2 * mp.log(2 + mp.sqrt(3))) < mp.mpf(10) ** -35 and mp.nstr(beta0, 8) == "2.6339158"
I, q4 = mp.mpf("1.11918"), mp.mpf("-2.234")
b = -4 * beta0 ** 2 * I + beta0 * q4
assert abs(b - (-36.94)) < 0.01
assert abs(b / (256 * mp.pi ** 4) - (-1.481e-3)) < 2e-6
assert abs(4 * beta0 * I - 11.79) < 0.01 and abs(4 * beta0 * I - q4 - 14.03) < 0.01
assert abs((-86 / mp.sqrt(3) + 24 * mp.log(12) / mp.log(2 + mp.sqrt(3))) * beta0 - (-11.50399)) < 1e-4
assert abs(-5.7e-4 / 4 - (-1.425e-4)) < 1e-12 and round(1.481e-3 / 1.425e-4, 1) == 10.4
assert 2026 - 2003 == 23

if __name__ == "__main__":
    print(f"Lambda_V = {mp.nstr(LamV, 15)}; b = {mp.nstr(b, 5)} g^4 = {mp.nstr(b / (256 * mp.pi ** 4), 4)} lambda^2: both right")
