# CLASS: AUDIT
"""
The owner's line (2026-12-11): "37 distinct dark patterns built on these psychological mechanics across ChatGPT, Gemini, Claude, Replika, and Character.AI."
Source: CDT, "Dark Patterns in AI Chatbots: A Taxonomy to Inform Better Design" (Joshi, Adjagbodjou, Luria, May 2026); note with quotes and URLs in
ai-safety/research/cdt-37-dark-patterns-in-ai-chatbots-2026-12-11.md. RIGHT: the report states 37 patterns and names the same five systems. Its Appendix table
has 33 rows, four of which name two patterns ("A / B"), giving 37; five areas of concern (the Introduction also says "four high level pattern categories").

FALSIFICATION: any assertion failing.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
NOTE = (ROOT / "ai-safety" / "research" / "cdt-37-dark-patterns-in-ai-chatbots-2026-12-11.md").read_text()
listing = NOTE.split("which makes the 37:")[1].split("(In table order")[0]
rows = [r.strip() for r in re.split(r",\s*", listing.replace("\n", " ")) if r.strip()]
rows[-1] = rows[-1].rstrip(".")
assert len(rows) == 33 and sum(1 for r in rows if " / " in r) == 4 and len(rows) + 4 == 37
areas = NOTE.split("Five areas of concern (Executive Summary): ")[1].split("\n\n")[0]
assert len([a for a in areas.replace("\n", " ").split(";") if a.strip()]) == 5
for name in ("ChatGPT", "Gemini", "Claude", "Replika", "Character.AI"):
    assert name in NOTE.split("The report's sentence:")[1].split("\n\n")[0]
print("CDT taxonomy: 33 table rows, 4 paired, 37 patterns; 5 areas; the five named systems")
print("all assertions passed")
