# CLASS: AUDIT
"""
Pasted shader "receipt" (2026-11-28): a one-line GLSL raymarcher said to compile, pass "every structural and modular
lock" and "lock onto the CRT(9, 37) mod 333 lattice", with its constants read as numbers of the owner's work.
Audit on arrival. Shader kept verbatim: shaders/pasted_crt333_raymarch_2026_11_28.glsl.

THE ARITHMETIC OF THE CONSTANTS -- RIGHT: 42 + 24 + 33 = 99; 12 + 21 + 8 = 41 = p_13; 140 - 41 = 99; 12 + 21 = 33 = pi(137);
  33 x 11 = 363, 33 + 11 = 44; .23 -> 23 = p_9; 281 is prime and 281 - 182 = 99. None of these numbers enters any
  computation by 333: the shader has no mod 333 (or mod 9, mod 37) step, so "locks onto the CRT lattice" says nothing.
  "140 = Psi(5, 29) mod 333": Psi is not defined in the paste -- missing.
WRONG (each changes a result):
  1. It renders nothing. The hit test is s < .001 with s = length(vec2(length(p.xz) - 1.4, .1)) - .04; the second
     coordinate is the constant .1, so s >= sqrt(.01) - .04 = .06 every time, and no ray ever hits. Rendered in headless
     Chromium WebGL (shaders/render_webgl_check.js) at iTime 0, 1.5 and 7: every one of the 320 x 180 pixels is the
     background (0, 0, 5). It compiles; it draws a blank screen.
  2. The distance is not a distance: the second fold multiplies by 1.4 / clamp(dot(p,p), .23, 1.), up to 1.4 / .23 = 6.09
     per fold, so after 7 folds the map can stretch by 6.09^7 (about 3.1 x 10^5), and nothing divides s by it. Even with
     .1 replaced by p.y the render stays blank (checked): the unscaled steps jump past everything.
  3. Size: the one-line variant is 454 bytes, not 452. (The "448-byte payload" is a version not in the message.)
FIXED (shaders/crt333_raymarch_fixed_2026_11_28.glsl, 477 bytes): the torus uses p.y, and the fold scale is carried in k
  and divided out, s = (torus) / k. Rendered: 92 distinct colours at each of the three times, the folded torus visible
  (shaders/crt333_raymarch_fixed_2026_11_28.png). The emulation below repeats both results in Python.

FALSIFICATION: any assertion failing.
"""
import math
import pathlib

import numpy as np
from sympy import isprime, prime, primepi

ROOT = pathlib.Path(__file__).resolve().parents[2]
SH = ROOT / "shaders"
orig = (SH / "pasted_crt333_raymarch_2026_11_28.glsl").read_text().strip()
fixed = (SH / "crt333_raymarch_fixed_2026_11_28.glsl").read_text().strip()
assert len(orig.encode()) == 454 and len(fixed.encode()) == 477
assert "vec2(length(p.xz)-1.4,.1)" in orig and "vec2(length(p.xz)-1.4,p.y)" in fixed and "/k" in fixed
assert 42 + 24 + 33 == 99 and 12 + 21 + 8 == 41 == prime(13) and 140 - 41 == 99 and 12 + 21 == 33 == primepi(137)
assert 33 * 11 == 363 and 33 + 11 == 44 and prime(9) == 23 and isprime(281) and 281 - 182 == 99
assert math.sqrt(0.1 ** 2) - 0.04 > 0.001 and abs((1.4 / 0.23) - 6.087) < 0.001 and 3.0e5 < (1.4 / 0.23) ** 7 < 3.2e5
assert "mod" not in orig and "333" not in orig


def render(fixed_version, W=48, H=27, time=0.0):
    ys, xs = np.mgrid[0:H, 0:W]
    u = np.stack([(xs + 0.5 - 0.5 * W) / H, (ys + 0.5 - 0.5 * H) / H], -1)
    d = np.concatenate([u, np.full((H, W, 1), 1.2)], -1)
    d /= np.linalg.norm(d, axis=-1, keepdims=True)
    c = np.cos(np.array([0.0, 33.0, 11.0, 0.0]) + time * 0.2)
    t = np.zeros((H, W))
    hit = np.zeros((H, W), bool)
    for _ in range(99):
        p = t[..., None] * d
        p[..., 2] -= 3.5
        x, y = p[..., 0].copy(), p[..., 1].copy()
        p[..., 0] = c[0] * x + c[2] * y          # GLSL mat2(a,b,c,d) is column-major: columns (a,b), (c,d)
        p[..., 1] = c[1] * x + c[3] * y
        k = np.ones((H, W))
        for _ in range(7):
            p = np.abs(p) - np.array([0.42, 0.24, 0.33])
            q = 1.4 / np.clip((p * p).sum(-1), 0.23, 1.0)
            p = p * q[..., None] - np.array([0.12, 0.21, 0.08])
            k *= q
        r = np.hypot(p[..., 0], p[..., 2]) - 1.4
        if fixed_version:
            s = (np.hypot(r, p[..., 1]) - 0.04) / k
        else:
            s = np.hypot(r, 0.1) - 0.04
        hit |= (s < 0.001) & ~hit
        t = np.where(hit, t, t + s * 0.65)
    return hit


assert not render(False).any()                     # the pasted shader: no pixel ever hits
assert render(True).mean() > 0.05                  # the fixed one draws the surface
assert (SH / "crt333_raymarch_fixed_2026_11_28.png").exists() and (SH / "render_webgl_check.js").exists()

if __name__ == "__main__":
    print("shader: constants' sums right; blank render (s >= .06 > .001), no fold-scale divisor; 454 bytes; fixed version draws")
