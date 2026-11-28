# CLASS: AUDIT
"""
Pasted #tsubuyakiGLSL "tweet shader" (2026-11-28), said to reconstruct key frames of a video 1000274429.mp4, to be
284 characters, to "pass your static scanner cleanly", and to run orange to cobalt-blue. Audit on arrival.
Verbatim: shaders/pasted_tsubuyaki_butterfly_2026_11_28.glsl.

RIGHT: 140 - 41 = 99; 281 - 182 = 99; 42 + 24 + 33 = 99; the second fold vector's digits 1.4 / 1.03 / .99 read 140, 103, 99.
  The step is divided by the accumulated fold scale s (g += .../s), the usual safe pattern.
WRONG (each changes a result):
  1. It does not compile. vec3 p = vec3(...) * rotate3D(t + length(p.xy)*.4, ...) uses p inside its own declaration;
     in GLSL the name is not in scope there. WebGL2 with the twigl geekest wrapper (shaders/render_twigl_check.js):
     "'p' : undeclared identifier".
  2. 311 characters, not 284.
  3. The static scanner (.claude/skills/shader-de/de_check.py scan) does not pass it cleanly: no fold operation found,
     no Lipschitz bound inferred, no rotate3D axis found, uninitialised locals i, g, e, s, and the ray direction is not
     normalised.
  4. No cobalt blue: the hue is .06 + .09 sin(...), between -.03 and .15 -- red, orange, gold. The fixed render is gold.
  5. The ripple sin(p.y*18.2)*.14 can tilt the distance by up to 18.2 x .14 = 2.55, so a step can overshoot by up to
     3.55x (tolerable in a glow shader; not a distance bound).
  "Modulated by 37 (3.7), normalized by 333 (3330.)": these are scale constants; nothing in the code computes by 37 or 333.
FIXED (shaders/tsubuyaki_butterfly_fixed_2026_11_28.glsl, 314 characters): declare p, then p *= rotate3D(...). It
  compiles and renders (about 15,000-17,000 distinct colours at t = 0, 1.5, 7; shaders/tsubuyaki_butterfly_fixed_2026_11_28.png).
NOT CHECKED: the frame-by-frame reading -- the video is not in the message.

FALSIFICATION: any assertion failing.
"""
import math
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
SH = ROOT / "shaders"
orig = (SH / "pasted_tsubuyaki_butterfly_2026_11_28.glsl").read_text().strip()
fixed = (SH / "tsubuyaki_butterfly_fixed_2026_11_28.glsl").read_text().strip()
assert len(orig) == 311 and len(fixed) == 314
assert re.search(r"vec3 p=[^;]*length\(p\.xy\)", orig)                    # p used in its own initializer
assert not re.search(r"vec3 p=[^;]*length\(p\.xy\)", fixed) and "p*=rotate3D(" in fixed
hues = [0.06 + math.sin(x / 1000) * 0.09 for x in range(7000)]
assert -0.031 < min(hues) and max(hues) < 0.151 and all(abs(h - 0.65) > 0.4 for h in hues)
assert abs(18.2 * 0.14 - 2.548) < 1e-9 and 140 - 41 == 99 == 281 - 182 == 42 + 24 + 33
assert "mod" not in orig and "%" not in orig
assert (SH / "tsubuyaki_butterfly_fixed_2026_11_28.png").exists() and (SH / "render_twigl_check.js").exists()

if __name__ == "__main__":
    print("tweet shader: does not compile ('p' undeclared), 311 chars, scanner flags it, hue never blue; fixed version renders")
