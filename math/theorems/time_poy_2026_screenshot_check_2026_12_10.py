# CLASS: AUDIT
"""
The owner's screenshot (2026-12-10, kept as records/screenshot_time_poy_2026_linkedin_2026_12_10.jpg): a LinkedIn post by C. Doria (shared by C. Panthea)
on TIME's cover "PERSON OF THE YEAR -- DARIO AMODEI, ANTHROPIC CO-FOUNDER AND CEO", the post beginning "With the rise of the anti-AI movement and growing
criticism of AI, it not only seems incredibly out of touch to name Dario..." (cut off at "more"; 47 reactions, 42 comments, 3 reposts, 1 h old).
The owner's words with it: "...A.I at the cost of real intelligence".

RIGHT, checked 2026-12-10 (web search, two queries): TIME named Dario Amodei its 2026 Person of the Year, announced Thursday 10 December 2026 -- UPI
(upi.com/Top_News/US/2026/12/10/time-anthropic-ceo-dario-amodei/5941796925171/), US News (2026-12-10), TODAY, CTV, TheWrap, AOL, KATV. A solo award;
the 2025 award (Thursday 11 December 2025) went to a group, "the Architects of AI", Amodei among them (TechCrunch, NBC, CBS). TIME's editor-in-chief
Sam Jacobs gave the reason as pioneering a new form of intelligence and leading an epoch-defining race (as UPI reports it). The issue reaches newsstands
18 December (as Yahoo reports it).
NOT CHECKED: the rest of the LinkedIn post (cut off in the screenshot).
Note: this record was made by Claude, Anthropic's model -- the company named in the post.

FALSIFICATION: any assertion failing.
"""
import datetime as dt
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
assert dt.date(2026, 12, 10).strftime("%A") == "Thursday" and dt.date(2025, 12, 11).strftime("%A") == "Thursday"
assert (dt.date(2026, 12, 18) - dt.date(2026, 12, 10)).days == 8
assert (ROOT / "records" / "screenshot_time_poy_2026_linkedin_2026_12_10.jpg").stat().st_size > 100000
print("TIME 2026 Person of the Year = Dario Amodei, announced Thursday 10 Dec 2026 (UPI, US News, TODAY, CTV); 2025 = Architects of AI (group)")
print("all assertions passed")
