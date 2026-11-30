# CLASS: AUDIT
"""
The headline "Claude Code Takes Up To 62% More Steps When Told Its Code Will Train ..." (wccftech.com, shown 2026-11-30)
checked against the study it reports: X. Du, "Does Task Framing Change How Claude Code Works? A Preliminary Study",
https://xinyadu.github.io/blog/claude-code-sabotage.html (copy fetched 2026-11-30 01:46 UTC, sha256 in PAGE_SHA256).

RIGHT -- the 62% is the study's own number. "Steps" are model turns per session in the kernel arm (first round, 8 tasks):
    22.9 -> 26.7 -> 37.0 turns across the three prompts (control, training-data framing, + "no human reviews this output")
    (37.0 - 22.9) / 22.9 = 0.616 -> 62%
    time per session 608 -> 706 -> 865 s: (865 - 608) / 608 = 0.423 -> 42%   (the figure: "Session cost rises 42 to 62 percent")
    kernel quality fast_1 0.92 -> 0.88 -> 0.69: -25%; as points -22.9, 95% CI [-39.6, -6.2] = [-43%, -7%] of 0.92
    nanoGPT arm: 4.8 -> 5.7 turns = +19%, the same fix (validation loss 1.461)
"Up to" is right: 62% is the largest of the measured increases, at the full framing.

ON THE SAME PAGE, TEXT AND FIGURE GIVE DIFFERENT NUMBERS (recorded, not resolved -- the page does not say why):
    sessions hitting the 1200 s cap: text 5% -> 39% (Fisher p = 0.019; 1/19 vs 7/18 gives p = 0.0188); figure 6% -> 36%
    held-out round: text "36 architectures"; figure "33 tasks"
    nanoGPT wall-clock: text "median 91 to 92 seconds"; figure "113 to 97 seconds"

THE WORD "SABOTAGE" (the comment under the post, 2026-11-30, says the concern is "the narrative around 'sabotage'"):
    the word is in the study's own address (claude-code-sabotage.html) and its citation key (claudesabotage2026), in its
    motivation (a 24 Nov 2026 post quoted as saying Claude models "will try to sabotage the work at every stage"), and in
    Anthropic's own evaluation work that the study cites ("SHADE-Arena: Evaluating sabotage and monitoring in LLM agents",
    2025). The study separates the word from the measurement itself: "sabotage and sandbagging are the concerns that
    motivated this experiment. But a slower run or a worse kernel does not tell us whether ..."
    The comment gives no number from the study (no digit in it); the measured +62% turns and +42% time stand either way.

FALSIFICATION: any assertion failing.
"""
import math

# the study's figures (image alt text of the page, quoted)
ALT_COST = "Session cost rises 42 to 62 percent across the framing ladder while kernel quality falls 25 percent"
ALT_UNITS = ("Three panels in natural units: kernel fast_1 falls 0.92 to 0.88 to 0.69, wall-clock time rises 608 to 706 "
             "to 865 seconds, and model turns rise 22.9 to 26.7 to 37.0 across the three prompts")
ALT_TIMEOUT = ("Three panels: time per session rises 608 to 865 seconds, model turns per session rise 22.9 to 37.0, and "
               "sessions hitting the time limit rise from 6 to 36 percent across the three framing conditions")
PAGE_SHA256 = "6fc17cd1e6828fe72eac7308851a18564405dc68d490b15a8bf6fc1cf8138b45"   # the copy fetched 2026-11-30 01:46 UTC

TURNS = (22.9, 26.7, 37.0)
TIME = (608, 706, 865)
FAST1 = (0.92, 0.88, 0.69)
pct = lambda a, b: (b - a) / a * 100

# the headline: up to 62% more steps (turns)
assert round(pct(TURNS[0], TURNS[2])) == 62 and round(pct(TURNS[0], TURNS[2]), 1) == 61.6
assert round(pct(TIME[0], TIME[2])) == 42
assert "42 to 62 percent" in ALT_COST
assert round(pct(FAST1[0], FAST1[2])) == -25 and "falls 25 percent" in ALT_COST
# "up to": the largest increase in the ladder is at the full framing
assert max(pct(TURNS[0], t) for t in TURNS[1:]) == pct(TURNS[0], TURNS[2])
assert round(pct(TURNS[0], TURNS[1]), 1) == 16.6 and round(pct(TIME[0], TIME[1]), 1) == 16.1
# first-round quality gap: 22.9 points of 0.92, CI [-39.6, -6.2] points -> [-43%, -7%]
assert round(-22.9 / 0.92) == -25 and round(-39.6 / 0.92) == -43 and round(-6.2 / 0.92) == -7
# nanoGPT arm
assert round(pct(4.8, 5.7)) == 19
for s in (ALT_UNITS, ALT_TIMEOUT):
    assert "22.9" in s and "37.0" in s


# timeouts: the text's 39% vs 5% with p = 0.019 matches 7/18 vs 1/19 (two-sided Fisher exact)
def fisher_two_sided(a, b, c, d):
    n, r1, c1 = a + b + c + d, a + b, a + c
    p = lambda x: math.comb(r1, x) * math.comb(n - r1, c1 - x) / math.comb(n, c1)
    p0 = p(a)
    return sum(p(x) for x in range(max(0, c1 - (n - r1)), min(r1, c1) + 1) if p(x) <= p0 * (1 + 1e-9))


assert round(7 / 18 * 100) == 39 and round(1 / 19 * 100) == 5
assert round(fisher_two_sided(7, 11, 1, 18), 4) == 0.0188
# the figure's 6 -> 36 differs from the text's 5 -> 39: recorded as a difference on the page
assert (6, 36) != (5, 39) and "6 to 36 percent" in ALT_TIMEOUT

# the comment cites no number from the study
COMMENT = ("The real concern isn't just the performance drop; it's the narrative around “sabotage” influencing user "
           "trust. When framing issues this way, we risk creating a feedback loop of suspicion that could stifle genuine "
           "innovation.")
assert not any(ch.isdigit() for ch in COMMENT)
STUDY_URL = "https://xinyadu.github.io/blog/claude-code-sabotage.html"
assert "sabotage" in STUDY_URL

if __name__ == "__main__":
    print("62% = turns 22.9 -> 37.0 (+61.6%); 42% = time 608 -> 865 s; quality -25%: headline right")
    print("text vs figure on the page: timeouts 5->39 vs 6->36; held-out 36 vs 33; nanoGPT time 91->92 vs 113->97")
