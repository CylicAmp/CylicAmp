"""Nuclear weapons vs AI: published extinction-risk estimates, and the regulation
around each.  Requested 2026-12-05: "let's calculate how likely nuclear weapons
are to end life on the planet compared to AI. And then let's look at the
regulation that's surrounding both."

Every probability below is a published estimate, cited, not a measurement.
Nobody can measure the probability of an event that has never happened; these
are forecasts, and the forecasters disagree with each other by an order of
magnitude.  The script computes only the ratios between them.

Sources
  XPT  Forecasting Research Institute, Existential Risk Persuasion Tournament
       (2022).  "Extinction" = human population below 5,000 by 2100.
       AI:      superforecasters 0.38%, domain experts 3%   (median)
       Nuclear: superforecasters 0.074%, domain experts 0.55% (median)
  ORD  Toby Ord, The Precipice (2020), existential catastrophe within 100 years.
       Unaligned AI 1 in 10, nuclear war 1 in 1,000.
  ESPAI Grace et al., 2023 Expert Survey on Progress in AI (2,778 researchers,
       15% response rate): median 5% for extinction or similarly bad outcomes.
  AMODEI Dario Amodei, Axios AI+ Summit, Sept 2025: 25% chance things go
       "really, really badly" -- undefined, broader than extinction.
"""
from fractions import Fraction as F

ESTIMATES = {
    # source: (AI, nuclear) probability of extinction/existential catastrophe
    "XPT superforecasters": (F(38, 10000), F(74, 100000)),
    "XPT domain experts":   (F(3, 100),    F(55, 10000)),
    "Ord, The Precipice":   (F(1, 10),     F(1, 1000)),
}


def ratios():
    return {k: ai / nuc for k, (ai, nuc) in ESTIMATES.items()}


if __name__ == "__main__":
    r = ratios()
    for k, (ai, nuc) in ESTIMATES.items():
        print(f"{k:22s} AI {float(ai)*100:6.3f}%  nuclear {float(nuc)*100:6.3f}%"
              f"  AI/nuclear = {float(r[k]):6.1f}x")

    # Every source puts AI above nuclear weapons.
    assert all(x > 1 for x in r.values())
    assert round(float(r["XPT superforecasters"]), 2) == 5.14
    assert round(float(r["XPT domain experts"]), 2) == 5.45
    assert r["Ord, The Precipice"] == 100

    # The disagreement between forecaster groups is larger than the AI/nuclear gap
    # within either group: experts' AI figure is ~7.9x the superforecasters'.
    spread = ESTIMATES["XPT domain experts"][0] / ESTIMATES["XPT superforecasters"][0]
    assert 7.8 < float(spread) < 8.0
    print(f"expert/superforecaster spread on AI: {float(spread):.1f}x")
    print("all assertions pass")
