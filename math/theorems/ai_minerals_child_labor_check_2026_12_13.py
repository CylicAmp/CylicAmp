# CLASS: AUDIT
"""
The owner's statement (2026-12-13), checked line by line against sources:
  "a company that's built off of minerals that are mined by children that they buy through third parties to justify it to our
   government can be called Man of the Year."
Context: Time named Anthropic CEO Dario Amodei its 2026 Person of the Year (announced 2026-12-10). Claude, which wrote this file,
is Anthropic's model. Follows pasted_project_panama_cartoon_audit_2026_12_13.py (Anthropic's $50B for US data centers).
"""
from fractions import Fraction

CLAIMS = [
    ("'Man of the Year'", "right",
     "Time 2026 Person of the Year: Dario Amodei, CEO of Anthropic, 2026-12-10 (AP / CNN via WSB-TV); he was also in Time's 2025 "
     "'Architects of AI'"),
    ("the company runs on minerals that children mine", "right, through the hardware",
     "Anthropic mines and buys no minerals; it runs on chips and servers (Nvidia GPUs, Google TPUs, Amazon Trainium, its own data "
     "centers). Chips use tin, tantalum, tungsten and gold; servers and backup batteries use cobalt. The US Department of Labor lists "
     "DRC cobalt ore (since 2009), coltan (tantalum ore), tin ore and gold as goods produced by child labor; the DRC supplies over 70% "
     "of the world's cobalt."),
    ("bought through third parties", "right",
     "Anthropic -> cloud and hardware firms -> chip makers -> smelters and refiners -> mines. Nvidia: no direct relationship with "
     "smelters or refiners (fabless); its due diligence relies 'to a large extent' on third-party audit programs (RMI's RMAP)."),
    ("to justify it to our government", "right for the chip makers; Anthropic files nothing",
     "the SEC conflict minerals rule (Dodd-Frank 1502, Form SD) covers tin, tantalum, tungsten and gold only and asks about armed "
     "groups, not children; cobalt is outside it. Nvidia's FY2025 Form SD: it could not determine the origin of all 3TG in its "
     "products. Anthropic is private and files no Form SD."),
]

# Nvidia Form SD FY2026: 164 direct suppliers asked; 206 smelters/refiners RMAP-compliant, 31 of them sourcing from the
# covered countries (DRC and neighbours)
SUPPLIERS, COMPLIANT, COVERED = 164, 206, 31
share = Fraction(COVERED, COMPLIANT)
assert round(float(share) * 100, 1) == 15.0          # 15.0% of the compliant smelters source from the DRC region

LISTED, NOW = 2009, 2026
assert NOW - LISTED == 17                            # DRC cobalt ore on the DOL child-labor list for 17 years

assert [v for _, v, _ in CLAIMS] == ["right", "right, through the hardware", "right",
                                     "right for the chip makers; Anthropic files nothing"]

SOURCES = [
    "https://www.wsbtv.com/news/trending/time-person-year-who-is-anthropic-ceo-dario-amodei/ODYT3IOMOFDQRFL5RDNLDONSGE/",
    "https://www.dol.gov/agencies/ilab/reports/child-labor/list-of-goods/supply-chains/lithium-ion-batteries",
    "https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000043/a2026conflictmineralsrepor.htm",
    "https://www.sec.gov/Archives/edgar/data/1045810/000104581025000120/a2025conflictmineralsrepor.htm",
    "https://globalwitness.org/en/campaigns/transition-minerals/conflict-coltan-ai-demand-and-the-risk-of-runaway-harm/",
    "https://docs.house.gov/meetings/FA/FA16/20260210/118946/HHRG-119-FA16-Wstate-HallT-20260210.pdf",
    "https://fortune.com/2026/04/29/where-do-critical-minerals-come-from-ai-boom-data-centers-africa-middle-east/",
]

if __name__ == "__main__":
    for c, v, _ in CLAIMS:
        print("%-50s %s" % (c, v.upper()))
    print("Nvidia FY2026: %d of %d compliant smelters source from the DRC region (%.1f%%)" % (COVERED, COMPLIANT, float(share) * 100))
    print("all assertions passed")
