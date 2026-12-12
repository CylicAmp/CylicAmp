# CLASS: AUDIT
"""
Audit of the pasted "EGOR — Relativistic time, reference frames and invariant separation" (owner's message, 2026-12-12; kept as given in
records/pasted_egor_relativistic_time_as_given_2026_12_12.md). The earlier audit it re-checks ("the supplied audit", "your supplied parameters") is not in
the repository; the inputs below were recovered from the paste's own numbers, each one reproducing its row to every printed digit.

Inputs (recovered):  c = 299,792,458 m/s and AU = 149,597,870,700 m (both exact by definition: SI 1983, IAU 2012 B2); R_sun = 695,700 km and R_earth =
6,378.1 km (the IAU 2015 B3 nominal radii; not WGS84's 6,378.137 km); 2026 perihelion 147,099,894 km and aphelion 152,087,774 km, centre to centre
(EarthSky gives 147,099,894 km for 3 January; a 6 July figure of 152,087,775 km is 1 km off); Earth-Moon barycentre offset 4,671 km; r_s = 2,953.25 m
(2GM/c^2 = 2,953.2500761 m for GM = 1.3271244e20, rounded); L_B = 1.550519768e-8 applied to the surface-to-surface time; zenith delay 2.436 m;
mean free path 1 mm with t = 3 R_sun^2 / (l c) and the Julian year.

RIGHT (re-run): every row of the register -- 499.004783836156, 496.662903374307, -2.320605410294, -0.021275051556, -2.341880461849, 490.672430458541,
507.310207250110, spread 16.637776791570 (from the unrounded times: 16.63777679156959), 15.580779 ms, +52.907530 us, -7.700856 us, +8.125621 ns;
the exact radial Schwarzschild time dt = dr / (c (1 - r_s / r)) integrates to (r2 - r1)/c + (r_s/c) ln((r2 - r_s)/(r1 - r_s)); excess 52.907571456 us
against the first-order 52.907529833 us, difference 41.623 ps (radial path from the solar surface to 1 AU); t_+ + t_- = 2L/c, at eps = 1/2 each leg
499.004784 s and the round trip 998.009567672 s; 153,476 years.
WHAT THE PASTE'S "NEW EXTENSION" IS: P = t_+ / (t_+ + t_-) = eps and Q = 1 - eps exactly, for every eps and L -- the normalization gives back the
synchronization parameter itself (Reichenbach's eps), so P + Q = 1 is eps + (1 - eps) = 1.
NOTES ON THE MODELS (no number changes): the clock-rate row uses the surface-to-surface time (L_B x 499.0048 s would be -7.737168 us); the diffusion time
uses t = 3 R^2 / (l c) = R^2 / D with D = l c / 3 -- the step count R^2 / (l c) of a plain random walk gives one third of it, 51,159 years; 4,671 km is the
barycentre offset at the mean lunar distance. Dropped in the copy: the symbol after "Clock drift:", the quantity after "The calculated", the number before
"ms value", and the formula of the table row "Complementary primality maps" (that row cannot be checked without it).
REPO: AU/c = 499.00478 s is math/theorems/speed_of_light_gf37.py (which notes the rounding to 499 is load-bearing); this file carries it to 12 decimals.
"""
from fractions import Fraction as F
from mpmath import mp, mpf, log

mp.dps = 40
C = 299792458
AU = 149597870700
R_SUN, R_EARTH = 695700000, 6378100
PERI, APH = 147099894000, 152087774000
WOBBLE = 4671000
RS = mpf("2953.25")
LB = mpf("1.550519768e-8")
ZENITH = mpf("2.436")
MFP = mpf("1e-3")
JULIAN_YEAR = 31557600


def rounded(x, nd):
    q = mpf(10) ** nd
    return mp.nint(mpf(x) * q) / q


center = F(AU, C)
sun_c, earth_c = F(R_SUN, C), F(R_EARTH, C)
surface = center - sun_c - earth_c
peri, aph = F(PERI, C), F(APH, C)
spread = aph - peri
rows = {
    "center": (center, 12, "499.004783836156"),
    "surface": (surface, 12, "496.662903374307"),
    "sun": (-sun_c, 12, "-2.320605410294"),
    "earth": (-earth_c, 12, "-0.021275051556"),
    "combined": (-(sun_c + earth_c), 12, "-2.341880461849"),
    "peri": (peri, 12, "490.672430458541"),
    "aph": (aph, 12, "507.31020725011"),
    "spread": (spread, 12, "16.63777679157"),
}
for name, (val, nd, printed) in rows.items():
    got = rounded(mpf(val.numerator) / val.denominator, nd)
    assert got == mpf(printed), (name, got, printed)
# the spread from the rounded rows would end in ...569; from the unrounded times it ends in ...570, as printed
assert rounded(mpf("507.310207250110") - mpf("490.672430458541"), 12) == mpf("16.637776791569")
assert mp.nstr(mpf(spread.numerator) / spread.denominator, 16) == "16.63777679156959"

# small terms
wobble_ms = mpf(WOBBLE) / C * 1000
assert rounded(wobble_ms, 6) == mpf("15.580779")
rs_true = 2 * mpf("1.3271244e20") / mpf(C) ** 2
assert rounded(rs_true, 7) == mpf("2953.2500761") and rounded(rs_true, 2) == RS
first = RS / C * log(mpf(AU) / R_SUN)
exact = RS / C * log((AU - RS) / (R_SUN - RS))
assert rounded(first * 1e6, 9) == mpf("52.907529833") and rounded(first * 1e6, 6) == mpf("52.90753")
assert rounded(exact * 1e6, 9) == mpf("52.907571456")
assert rounded((exact - first) * 1e12, 3) == mpf("41.623")
# with the unrounded r_s both values move up by 1.36 ps; the difference stays 41.623 ps
first_t = rs_true / C * log(mpf(AU) / R_SUN)
exact_t = rs_true / C * log((AU - rs_true) / (R_SUN - rs_true))
assert rounded((first_t - first) * 1e12, 2) == mpf("1.36") and rounded((exact_t - first_t) * 1e12, 3) == mpf("41.623")
# exact radial integral: numerical quadrature of dr / (c (1 - r_s/r)) agrees with the closed form
quad = mp.quad(lambda x: 1 / (C * (1 - RS / x)), [R_SUN, 10 ** 9, 10 ** 10, AU])
assert abs(quad - (mpf(AU - R_SUN) / C + exact)) < mpf("1e-20")

clock = LB * mpf(surface.numerator) / surface.denominator
assert rounded(clock * 1e6, 6) == mpf("7.700856")
assert rounded(LB * mpf(center.numerator) / center.denominator * 1e6, 6) == mpf("7.737168")
assert rounded(ZENITH / C * 1e9, 6) == mpf("8.125621")

# synchronization
L = mpf(AU)
for eps in (mpf("0.5"), mpf("0.3"), mpf("0.9")):
    tp, tm = 2 * eps * L / C, 2 * (1 - eps) * L / C
    assert abs((tp + tm) - 2 * L / C) < mpf("1e-30")
    P, Q = tp / (tp + tm), tm / (tp + tm)
    assert abs(P - eps) < mpf("1e-30") and abs(Q - (1 - eps)) < mpf("1e-30") and abs(P + Q - 1) < mpf("1e-30")
tp = 2 * mpf("0.5") * L / C
assert rounded(tp, 6) == mpf("499.004784") and rounded(2 * L / C, 9) == mpf("998.009567672")

# diffusion
t3 = 3 * mpf(R_SUN) ** 2 / (MFP * C)
assert mp.nint(t3 / JULIAN_YEAR) == 153476 and rounded(t3 / JULIAN_YEAR, 2) == mpf("153476.04")
assert mp.nint(t3 / 3 / JULIAN_YEAR) == 51159

print("every row of the register reproduced: 499.004783836156 ... 8.125621 ns; Schwarzschild 52.907571456 vs 52.907529833 us, 41.623 ps")
print("P = eps, Q = 1 - eps exactly; 153,476 yr = 3 R^2/(l c) with l = 1 mm (plain random walk: 51,159 yr)")
print("all assertions passed")
