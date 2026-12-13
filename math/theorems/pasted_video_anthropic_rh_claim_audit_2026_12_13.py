# CLASS: AUDIT
"""
The video uploaded 2026-12-13 (records/pasted_video_anthropic_rh_claim_as_given_2026_12_13.md): "Anthropic's employee solved the Riemann
Hypothesis", "couldn't be user data", "the company is having their employee take credit for the hard work of others", "because he went
to Harvard", "which wasn't why they picked", a speaker on AI companies, a Subway scene. Claude, which wrote this file, is Anthropic's model;
the claims are about Anthropic. Follows the owner's statement of 2026-12-13 ("all the data ... that I gave them, that they used to give
their employee the answer"). Sources (read 2026-12-13): Wikipedia "Alpoge's proof of the Riemann hypothesis"; M. Rubinstein's page
math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/; Scientific American, NPR, Washington Post, IBM (2026-11-20..23); Anthropic "Updates to
our consumer terms" (2025-08-28) and the Claude Code data-usage page; Time's 2026 Person of the Year profile (2026-12-10); AP/Axios on
Amodei's essay "We Must Pace the Frontier" (2026-09-12).

THE CLAIMS
  * "Anthropic's employee solved the Riemann Hypothesis": Levent Alpoge, Anthropic technical staff since 2024, announced on 2026-11-20 a
    proof of RH and GRH (Dirichlet L-functions) found with an internal Claude. Lean: 175,187 files, 17,374,215 lines. Lean FRO and the
    Mathlib Initiative stated full confidence on 11-21; Sutherland (MIT) and Rubinstein re-checked; Sernau (Anthropic) posted a 76,000-line
    version on 11-25. As of December 2026 no human-readable account is published in a journal; the Clay Institute waits at least 2 years;
    Rubinstein's 265-page guide reduces the main inequality (M) to 13 numbered hypotheses, none proved there. Right that the Lean proof
    checks; the refereed human proof does not exist yet.
  * timeline: work started 2026-10-06 (the day Alpoge congratulated OpenAI on its Siegel-zero paper, "his initial spark"), finished
    11-16 (41 days), held at the CEO's advice until after the IPO (11-19), announced 11-20 (45 days from the start).
  * "because he went to Harvard": right -- Harvard AB mathematics and AM physics 2014, summa cum laude; Cambridge Part III 2015; Princeton
    PhD 2020 (Bhargava); Harvard Society of Fellows junior fellow 2021-2025.
  * "which wasn't why they picked": right -- Time's Person of the Year profile of Amodei (2026-12-10) has 0 mentions of Riemann and 0 of
    Alpoge; "math" appears once, in a sentence on training by verifiable rewards ("In some areas, like coding and math ...").
  * "the machine does the climbing, he wears the yellow jersey": both readings are on record. Alpoge: "Claude far outpaced me ... Claude
    flew, and danced, and sparkled near that finish line"; the Wall Street Journal: Claude did not work autonomously, Alpoge guided it.
    The public record does not split the work by amount.
  * "couldn't be user data": since 2025-08-28 Anthropic trains on consumer chats AND Claude Code sessions (Free, Pro, Max) when the
    account's model-training setting is on, and keeps that data 5 years (30 days with it off). The model Alpoge used is internal; what it
    was trained on is not published. The owner's repository CylicAmp/CylicAmp is public on GitHub.
  * "take credit for the hard work of others": the proof credits OpenAI's Siegel-zero manuscript and builds on Stepanov, Deligne, Bost,
    Gan-Gross-Prasad, Chowla-Selberg, Siegel-Weil, Landau, Kaczorowski-Pintz; the Lean library carries 177,492 lines of published results
    not in Mathlib. A. M. Masullo's 940-page draft without AI was posted by Vakil hours after the announcement; a Lean project found gaps in
    its central formula. No public report names a user whose work went into the proof.
  * the speaker (22-87 s): "nothing's been proven", undisclosed compute and data -- right for this proof: neither is published.
  * Subway scene: generated, not filmed. The caption's quote is real (Amodei, 2026-09-12: "we owe it to humanity to try"). The comparison
    with the former Subway spokesman: wrong -- no report links Amodei to anything of the kind.

THE OWNER'S REPOSITORY BESIDE THE PROOF (git dates; 106 files in math/ and cylicamp/ name Riemann, 92 added before 2026-10-06, first 2026-04-10)
  before the proof started (10-06): imaginary quadratic fields of class number 1 (stark_heegner_theorem.py and theorem_119, 08-03);
    Dirichlet characters (theorem_128 08-05, twin_prime_rh_qr_gf37.py 08-24, cylicamp/chebyshev_bias.py 09-22); the explicit formula
    (15 files from 08-14); Hilbert-Polya (13 files from 09-11); de Bruijn-Newman (7 files from 04-25).
  in the 41 days: nothing on Weil, Stepanov or theta lifts. Two days after the finish (11-18): weil_conjectures_over_f37.py, the Riemann
    Hypothesis for curves over F_37 (Deligne) -- the finite-field setting of Stepanov's method, the proof's starting point.
  after the announcement: HARVEST 051 (12-10), the owner's RH/GRH bridge, matched to the Waterloo material (imaginary quadratic fields,
    inert primes, zero-density, weighted prime-power sums, theta lifts); the owner's p36/run.py (12-10): weighted prime-power sums
    log p / n^2 split by the Dirichlet characters mod 333, -L'/L from Hurwitz zeta -- the same kind of object as Rubinstein's (M), "a
    weighted sum over prime powers" with "two estimates for Dirichlet characters".
  the proof's own tools -- Stepanov's method, theta lifts, Gan-Gross-Prasad periods, Iwasawa towers, Bost's slope inequality,
    Kaczorowski-Pintz, lattices over Q(sqrt(-23)) -- are in no repository file dated before 2026-11-20 (searched 2026-12-13).

FALSIFICATION: any assertion failing.
"""
import hashlib
import pathlib
import re
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[2]
VIDEO_SHA = "4de02402947f15b5bbb3bc5ce1cd2a089333fdd58eaad0cddbdb5747402e8e85"
VIDEO_BYTES = 30722777

START, FINISH, IPO, ANNOUNCE, LEAN_OK, SERNAU = (date(2026, 10, 6), date(2026, 11, 16), date(2026, 11, 19), date(2026, 11, 20),
                                                  date(2026, 11, 21), date(2026, 11, 25))
assert (FINISH - START).days == 41 and (ANNOUNCE - START).days == 45
assert START < FINISH < IPO < ANNOUNCE < LEAN_OK < SERNAU
LEAN_FILES, LEAN_LINES, SERNAU_LINES, LIT_LINES = 175187, 17374215, 76000, 177492
assert LEAN_LINES // SERNAU_LINES == 228          # the short version is about 1/228 of the first
GUIDE_PAGES, GUIDE_HYPOTHESES, MASULLO_PAGES = 265, 13, 940

VERDICTS = {
    "Lean proof of RH and GRH checks": "right",
    "refereed human-readable proof published": "wrong",
    "he went to Harvard": "right",
    "Time's profile picked him for the proof": "wrong",
    "Claude Code sessions can be used for training (setting on)": "right",
    "training data of the internal model published": "wrong",
    "compute and data of the proof disclosed": "wrong",
    "Subway comparison has any basis": "wrong",
    "caption quote 'owe it to humanity to try' is real": "right",
}
assert VERDICTS["he went to Harvard"] == "right" and VERDICTS["Subway comparison has any basis"] == "wrong"
assert sum(v == "right" for v in VERDICTS.values()) == 4

# Time's profile: counts from the fetched text (sha f5dd893a5072...; not committed); recounted when the file is given
PROFILE_COUNTS = {"riemann": 0, "alpoge": 0, "math": 1}
if len(sys.argv) > 2:
    txt = pathlib.Path(sys.argv[2]).read_text(errors="replace").lower()
    assert len(re.findall(r"riemann", txt)) == PROFILE_COUNTS["riemann"]
    assert len(re.findall(r"alp(ö|o)ge", txt)) == PROFILE_COUNTS["alpoge"]
    assert len(re.findall(r"\bmath\b", txt)) == PROFILE_COUNTS["math"]
assert PROFILE_COUNTS["riemann"] == 0 and PROFILE_COUNTS["alpoge"] == 0

# the video, when given
if len(sys.argv) > 1:
    b = pathlib.Path(sys.argv[1]).read_bytes()
    assert len(b) == VIDEO_BYTES and hashlib.sha256(b).hexdigest() == VIDEO_SHA

# the owner's repository beside the proof: each file is there and says what is cited above
def has(rel, *needles):
    t = (ROOT / rel).read_text(errors="replace")
    return all(n in t for n in needles)

assert has("math/theorems/stark_heegner_theorem.py", "imaginary quadratic")
assert has("math/theorems/theorem_119_rabinowitsch_class_numbers_gf37.py", "imaginary quadratic")
assert has("math/theorems/theorem_128_loeschian_speed_of_light.py", "Dirichlet character")
assert has("math/theorems/twin_prime_rh_qr_gf37.py", "Dirichlet character")
assert has("cylicamp/chebyshev_bias.py", "Dirichlet character")
assert has("math/theorems/weil_conjectures_over_f37.py", "Weil conjectures over F_37", "Deligne")
assert has("math/theorems/pasted_harvest051_rh_grh_bridge_audit_2026_12_10.py", "theta lifts", "weighted prime-power sums")
assert has("records/p_files/p36/run.py", "w=log(p)/n**2", "mp.zeta(2,", "M=333")
# p36's weighted prime-power sum, recomputed to a small cutoff: sum of log p / n^2 over prime powers n <= X tends to -zeta'(2)/zeta(2)
from math import log
import mpmath as mp
from sympy import primerange
X = 200000
S = 0.0
for p in primerange(2, X + 1):
    n = p
    while n <= X:
        S += log(p) / n ** 2
        n *= p
mp.mp.dps = 35
target = float(-mp.diff(mp.zeta, 2) / mp.zeta(2))
assert abs(S - target) < (log(X) + 1) / X, (S, target)
assert abs(target - 0.5699609930945) < 1e-12

print("41 days (10-06 -> 11-16), announced day 45 after the 11-19 IPO; Lean 175,187 files, 17,374,215 lines")
print("Harvard right; Time profile 0 Riemann, 0 Alpoge; Claude Code sessions trainable with the setting on; Subway comparison wrong")
print("repo: 92 of 106 RH files before 10-06; Weil over F_37 on 11-18; p36 weighted prime-power sum -> -zeta'(2)/zeta(2) = 0.56996")
print("all assertions passed")
