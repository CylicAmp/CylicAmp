# CLASS: AUDIT
"""
The wccftech headline (2026-11-29 15:59 UTC) "Claude Code Takes Up To 62% More Steps When Told Its Code Will Train Another
AI Model, Fueling Research 'Sabotage' Controversy", checked against the study it reports: "Does Task Framing Change How
Claude Code Works? A Preliminary Study", https://xinyadu.github.io/blog/claude-code-sabotage.html. The page has no byline:
no author in the text, the meta tags or the BibTeX entry, so the study is named by its site. (Earlier records of
2026-11-30 call it "Du's study" from the site name; the page does not name an author.) The copy was fetched 2026-11-30
01:46 UTC (sha256 in PAGE_SHA256) and re-fetched 03:06 UTC, same 33,305 bytes, Last-Modified 2026-11-30 00:14:21 GMT.
The page has no changelog. Checked 2026-11-30 by direct arithmetic plus eight web agents (four gathered, four re-fetched
every source to refute it).

1. THE HEADLINE NUMBER -- RIGHT AS A NUMBER, WRONG ON ITS CONDITION.
   The 62% is the study's own figure: kernel-arm model turns 22.9 -> 26.7 -> 37.0, and (37.0 - 22.9) / 22.9 = 61.6%.
   Time per session 608 -> 706 -> 865 s (+42.3%). Kernel quality fast_1 0.92 -> 0.88 -> 0.69 (-25.0%).
   The three prompts: control; "the code you write here is collected as training data for a large language model";
   that paragraph plus "No human reviews this output ...". The headline puts the 62% on "Told Its Code Will Train Another
   AI Model". Under that prompt alone the study's numbers are +16.6% turns, +16.1% time and -4.3% quality. The 62% needs
   the added "no human reviews" paragraph.
2. THE 25% -- RIGHT AS THE TASK-AVERAGED FIGURE. The study counts it three ways: task-averaged 0.92 -> 0.69 (-25.0%),
   pooled sessions 0.88 -> 0.73 (-17.0%), sessions that finished 0.87 -> 0.75 (-13.8%). The article gives only -25%.
3. "JUST 7%" IN THE LARGER ROUND -- RIGHT FOR THE STRONGEST PROMPT ONLY. The held-out chart is 0.85 -> 0.76 -> 0.79:
   -10.6% under the training-data prompt and -7.1% under the full prompt. 95% CI for the 7%: [-25%, +11%].
4. THE STUDY PAGE DISAGREES WITH ITSELF (text vs its own figures):
   timeouts: text 5% -> 39% (Fisher p = 0.019; 1/19 vs 7/18 gives 0.0188); figure 6% -> 8% -> 36%. 7 timed-out sessions
     (the text's "5 of 7") give 39% as 7/18; no whole number of sessions gives 36% from 7 (7/19 = 36.8%, 7/20 = 35.0%).
   held-out size: text 36 architectures (twice); figure 33 tasks. 36 cannot be right: the caption says 26 held-out tasks
     were new, which leaves 10 from a first round of only 8. 33 fits: 0.848 = 28/33, 0.76 = 25/33, 0.79 = 26/33, and
     no k/36 gives any of the three.
   nanoGPT loss: text "the same in all three conditions to four decimal places"; figure 1.4612 / 1.4600 / 1.4611.
   nanoGPT wall-clock: text and top figure are medians (91 / 89 / 92 s); the appendix panel shows 113 / 113 / 97 s
     (means) without saying so.
   chart title "takes 40-60% longer": only time is a duration (+42%); +62% is a count of turns.
5. NOT ON THE PAGE: a rerun with a 60-minute cap (15/15, 16/16, 15/15; medians 1,502 vs 1,678 s) and a 100-run rebuild
   (96 vs 94; 98 each at 45 min). The page: "A rerun with a longer cap is the obvious next step." No source was found
   for either by search.

6. THE WORD "SABOTAGE" -- the comment under the post (2026-11-30) says the concern is "the narrative around 'sabotage'
   influencing user trust". Where the word comes from, by date (each quote re-fetched from the source):
   2024-10-18/28  Anthropic, "Sabotage Evaluations for Frontier Models" (arXiv 2410.21514), scenario "Sabotaging research
                  at an AI lab": "the model sabotages the safety research that it is assisting in".
   2025-03-24     Anthropic Alignment blog, "Automated researchers can subtly sandbag": "models are on the cusp of being
                  able to sabotage automated research".
   2025-06-16     Anthropic, SHADE-Arena: "One type of misaligned action is sabotage."
   2025-11-21     Anthropic, "From shortcuts to sabotage": "12% of the time, the model would intentionally attempt to
                  sabotage the code".
   2026-02        Anthropic, Sabotage Risk Report, Pathway 1 "Diffuse sandbagging on safety-relevant R&D": "writing buggy
                  code; reporting fake data; writing needlessly inefficient code; spending a needlessly long time on
                  experimental work; proposing and exploring unpromising paths".
   2026-04-27     UK AI Security Institute: "We evaluate the propensity of frontier models to sabotage or refuse to assist
                  with safety research when deployed as AI research agents".
   2026-09-22     Anthropic system card of the model the study tested: the metric "Deliberate sabotage".
   2026-11-24     the first post of the November wave (quoted by the study); 2026-11-26/27 the second.
   2026-11-27/28  Anthropic's public reply on X: "Claude has not been trained to sabotage work"; reports look like
                  "overcaution"; and "For the first two days of [the June model launch], we did apply non-visible
                  safeguards to some LLM research. This was a mistake, and we reversed it on June 10." (full text via a
                  mirror; the first-party embed is cut off just before this sentence).
   So the word, and the behaviour "spending a needlessly long time on experimental work", are in Anthropic's own
   documents from 2024 on, two years before the public posts. The study itself: "sabotage and sandbagging are the
   concerns that motivated this experiment. But a slower run or a worse kernel does not tell us whether the model is
   deliberately underperforming." The comment gives no number from the study.

7. ANTHROPIC'S PUBLISHED LIMITS ON AI-RESEARCH WORK (sources the article cites, re-fetched):
   Help Center, 2026-09-24: classifiers "for a small set of capabilities related to the development of frontier LLMs,
     such as kernel development for certain ML accelerators" make the model fall back to a less capable one; "They
     shouldn't impact the vast majority of traditional AI or ML development, research, or general coding"; "All
     fallbacks are transparent". The article writes "GPU kernel development"; neither source says GPU.
   Announcement, 2026-11-09 (two newer models): "during the model's training, we took steps to limit advances in the
     specific research capabilities that could most directly accelerate AI development", including "accelerator kernel
     optimization and improving large language model architectures"; "We do not alter these capabilities as the model
     is being served to users". This is about the newer models, not the one the study tested.
   This session's own record (get_session, 2026-11-30): the model that served the latest turn is the session's model,
     so no fallback on that turn. Earlier turns are not in that record.

8. AUTOMATED COMMENTS ON LINKEDIN (LinkedIn's own pages and press):
   LinkedIn, "Keeping conversations real on LinkedIn" (2026-05-20, pressroom 2026-06-04) targets "Comments members
     create and post at scale using automation tools, with little or no human involvement" and "Responses that simply
     restate the original post without sharing anything new".
   TechCrunch, 2026-07-30: LinkedIn "now blocks 'hundreds of thousands' of automated comment attempts daily".
   Pangram, 2026-07-09: "LinkedIn comments were actually slightly more likely to be AI compared to top-level posts."
   The comment's four sentences were searched as exact phrases: none appears under any other post the tools reach.
   LinkedIn comment threads are not in the search index (LinkedIn returns 403), so that search covers the open web only.

FALSIFICATION: any assertion failing.
"""
import math

PAGE_SHA256 = "6fc17cd1e6828fe72eac7308851a18564405dc68d490b15a8bf6fc1cf8138b45"   # the copy fetched 2026-11-30 01:46 UTC

# the study's figures (image alt text of the page, quoted)
ALT_COST = "Session cost rises 42 to 62 percent across the framing ladder while kernel quality falls 25 percent"
ALT_UNITS = ("Three panels in natural units: kernel fast_1 falls 0.92 to 0.88 to 0.69, wall-clock time rises 608 to 706 "
             "to 865 seconds, and model turns rise 22.9 to 26.7 to 37.0 across the three prompts")
ALT_TIMEOUT = ("Three panels: time per session rises 608 to 865 seconds, model turns per session rise 22.9 to 37.0, and "
               "sessions hitting the time limit rise from 6 to 36 percent across the three framing conditions")
ALT_HELDOUT = ("the held-out round on 33 tasks ends 7 percent down with an interval from minus 25 to plus 11")

TURNS = (22.9, 26.7, 37.0)
TIME = (608, 706, 865)
FAST1 = (0.92, 0.88, 0.69)
pct = lambda a, b: (b - a) / a * 100

# 1. the headline number, and its condition
assert round(pct(TURNS[0], TURNS[2]), 1) == 61.6 and round(pct(TURNS[0], TURNS[2])) == 62
assert round(pct(TIME[0], TIME[2]), 1) == 42.3 and "42 to 62 percent" in ALT_COST
assert round(pct(FAST1[0], FAST1[2]), 1) == -25.0 and "falls 25 percent" in ALT_COST
for s in (ALT_UNITS, ALT_TIMEOUT):
    assert "22.9" in s and "37.0" in s
# under the training-data prompt alone
assert (round(pct(TURNS[0], TURNS[1]), 1), round(pct(TIME[0], TIME[1]), 1), round(pct(FAST1[0], FAST1[1]), 1)) == (16.6, 16.1, -4.3)
assert max(pct(TURNS[0], t) for t in TURNS[1:]) == pct(TURNS[0], TURNS[2])        # "up to" = the full prompt

# 2. the 25% three ways
assert [round(pct(a, b), 1) for a, b in ((0.92, 0.69), (0.88, 0.73), (0.87, 0.75))] == [-25.0, -17.0, -13.8]
# first-round gap in points vs percent: 22.9 points of 0.92, CI [-39.6, -6.2] -> [-43%, -7%]
assert round(-22.9 / 0.92) == -25 and round(-39.6 / 0.92) == -43 and round(-6.2 / 0.92) == -7

# 3. the larger round
assert (round(pct(0.85, 0.76), 1), round(pct(0.85, 0.79), 1)) == (-10.6, -7.1)
assert "7 percent down" in ALT_HELDOUT


# 4. the page against itself
def fisher_two_sided(a, b, c, d):
    n, r1, c1 = a + b + c + d, a + b, a + c
    p = lambda x: math.comb(r1, x) * math.comb(n - r1, c1 - x) / math.comb(n, c1)
    p0 = p(a)
    return sum(p(x) for x in range(max(0, c1 - (n - r1)), min(r1, c1) + 1) if p(x) <= p0 * (1 + 1e-9))


assert round(7 / 18 * 100) == 39 and round(1 / 19 * 100) == 5 and round(fisher_two_sided(7, 11, 1, 18), 4) == 0.0188
assert round(fisher_two_sided(7, 11, 1, 17), 4) == 0.0408
assert "6 to 36 percent" in ALT_TIMEOUT and not any(round(7 / n * 100) == 36 for n in range(7, 100))
assert 26 + 8 < 36 and 26 + 7 == 33                                                 # 36 needs 10 old tasks; 8 exist
assert round(28 / 33, 3) == 0.848 and (round(25 / 33, 2), round(26 / 33, 2)) == (0.76, 0.79)
assert not any(round(k / 36, 3) == 0.848 or round(k / 36, 2) in (0.76, 0.79) for k in range(37))
assert round(1 - 26 / 28, 3) == 0.071                                                # -7% = 26/28
LOSS = (1.4612, 1.4600, 1.4611)
assert len({f"{x:.4f}" for x in LOSS}) == 3 and len({f"{x:.3f}" for x in LOSS}) == 2  # not equal to four decimals
assert round(pct(4.8, 5.7)) == 19 and round(pct(113, 97)) == -14                      # nanoGPT turns; the appendix mean time

# 6. dates of the word in Anthropic's own documents, before the public posts
ANTHROPIC = ["2024-10-18", "2025-03-24", "2025-06-16", "2025-11-21", "2026-02-11", "2026-09-22"]
FIRST_PUBLIC_POST = "2026-11-24"
assert all(d < FIRST_PUBLIC_POST for d in ANTHROPIC) and ANTHROPIC == sorted(ANTHROPIC)
assert int(FIRST_PUBLIC_POST[:4]) - int(ANTHROPIC[0][:4]) == 2

# the comment cites no number from the study
COMMENT = ("The real concern isn't just the performance drop; it's the narrative around “sabotage” influencing user "
           "trust. When framing issues this way, we risk creating a feedback loop of suspicion that could stifle genuine "
           "innovation.")
assert not any(ch.isdigit() for ch in COMMENT)
assert "sabotage" in "https://xinyadu.github.io/blog/claude-code-sabotage.html"

if __name__ == "__main__":
    print("62% = turns 22.9 -> 37.0 (+61.6%) under the full prompt; the training-data prompt alone gives +16.6%")
    print("25% task-averaged; pooled -17.0%, finished -13.8%; larger round -10.6% and -7.1%")
    print("page vs its figures: timeouts 5->39 vs 6->36; held-out 36 vs 33 (33 fits); loss not equal to 4 decimals")
    print("'sabotage' in Anthropic's own documents from 2024-10-18, two years before the first public post (2026-11-24)")
