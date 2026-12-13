# CLASS: AUDIT
"""
The owner's question (2026-12-13): "Did Time's profile mention the minerals at all" -- with the owner's four-panel collage
(records/pasted_ai_value_chain_collage_as_given_2026_12_13.jpg) and another tool's review of it
(records/pasted_collage_review_as_given_2026_12_13.md). Claude, which wrote this file, is Anthropic's model; the profile is of
Anthropic's CEO. Follows ai_minerals_child_labor_check_2026_12_13.py and pasted_project_panama_cartoon_audit_2026_12_13.py.

1. Time's profile (Billy Perrigo, 2026-12-10, read in full: it ends with the reporting credits) and the editor's note (Sam Jacobs),
   fetched 2026-12-13 and searched word by word. The pages are not committed (Time's text); their SHA-256 are kept, and if the
   fetched files are given on the command line the counts are recomputed from them.
2. Every number and source line of the collage, against the primary sources.
"""
import hashlib
import re
import sys

PROFILE_SHA = "989871557c13f3d95b7d54b0fa937591ba8798382b736925b66316b2e262cfb0"   # time.com/article/2026/12/10/person-of-the-year-2026-dario-amodei/
NOTE_SHA = "8a5469802a1eb876c7a362ad2ac51609bef4e5f9550274af10d30a81a8a82b60"      # .../person-of-the-year-2026-dario-amodei-choice/
TERMS = {
    "mineral": r"\bminerals?\b", "cobalt": r"cobalt", "Congo": r"congo", "mine / mining": r"\bmin(e|es|ing)\b",
    "child labor": r"child labou?r", "data center": r"data.cent", "electricity": r"electricity", "energy": r"\benergy\b",
    "water": r"\bwater\b", "Panama": r"panama", "scanning": r"scanning", "copyright": r"copyright",
    "chip": r"\bchips?\b", "supply chain": r"supply.chain", "Nvidia": r"nvidia", "children": r"\bchild(ren)?\b", "book": r"\bbooks?\b",
}
PROFILE_COUNTS = {"mineral": 0, "cobalt": 0, "Congo": 0, "mine / mining": 0, "child labor": 0, "data center": 0, "electricity": 0,
                  "energy": 0, "water": 0, "Panama": 0, "scanning": 0, "copyright": 0,
                  "chip": 2,           # "a majority of OpenAI's chips"; "squeeze more intelligence out of their limited chips"
                  "supply chain": 1,   # "Hegseth threatened to label Anthropic a supply-chain risk" (the Pentagon, not minerals)
                  "Nvidia": 1,         # Jensen Huang on shutting down unsafe labs
                  "children": 4,       # 20 African children (a charity calculation); "children in a fireworks warehouse" (x2); "Oh, children"
                  "book": 1}           # "one of his favorite books, The Making of the Atomic Bomb"
NOTE_COUNTS = dict.fromkeys(TERMS, 0)
NOTE_COUNTS["data center"] = 1          # "the industry's tremendous data-center build-out helped define the midterm elections this fall"

MINERAL_TERMS = ["mineral", "cobalt", "Congo", "mine / mining", "child labor"]
assert sum(PROFILE_COUNTS[t] for t in MINERAL_TERMS) == 0 and sum(NOTE_COUNTS[t] for t in MINERAL_TERMS) == 0


def recount(path, sha, counts):
    raw = open(path, encoding="utf-8", errors="replace").read()
    assert hashlib.sha256(raw.encode("utf-8", errors="surrogateescape")).hexdigest() == sha or \
        hashlib.sha256(open(path, "rb").read()).hexdigest() == sha, path
    import html
    text = "\n".join(html.unescape(re.sub(r"<[^>]+>", "", p)) for p in re.findall(r"<p[^>]*>(.*?)</p>", raw, re.S))
    got = {k: len(re.findall(v, text, re.I)) for k, v in TERMS.items()}
    assert got == counts, {k: (got[k], counts[k]) for k in TERMS if got[k] != counts[k]}


# The collage, line by line
COLLAGE = [
    ("Oregon AG v. OpenAI: $2.035 billion, Multnomah County Circuit Court, 2026-11-17", "right",
     "complaint (56 pages): 'not less than $2,035,000,000'; Oregon DOJ release of 2026-11-17"),
    ("Section 3 lists unjust enrichment; the top-left summary does not", "Section 3 right",
     "the complaint's five claims: UTPA (misrepresentation), UTPA (unconscionability), negligence, UNJUST ENRICHMENT, public nuisance; "
     "the DOJ release says 'profited unfairly'. All are allegations; nothing has been decided or paid."),
    ("DRC share of global cobalt mining 2025: 73% (Cobalt Institute, 2026)", "right",
     "Cobalt Market Report 2025 (published May 2026): 270 kt mined, DRC 73% (77% in 2024), Indonesia 14%"),
    ("40,000 children: UNICEF 2014, cited by Amnesty 2016; all mining in southern DRC, not a current census", "right",
     "Amnesty AFR 62/3183/2016: 'UNICEF estimated in 2014 that approximately 40,000 boys and girls work in all the mines across "
     "southern DRC, many of them involved in cobalt mining.' Newer UNICEF figure (2024-06-24): 361,000 children in hazardous work "
     "of all kinds in Haut-Katanga and Lualaba -- not mines only."),
    ("3TG linked to child / forced labor by the US Department of Labor", "right",
     "DOL List: DRC tin ore, coltan (tantalum), gold (child labor), tungsten ore / wolframite (forced labor)"),
    ("silicon, copper, lithium on federal child / forced labor lists", "right",
     "DOL List: polysilicon (China, forced labor, added 2021), copper ore (DRC, child labor), lithium (Zimbabwe, child labor)"),
    ("Bartz v. Anthropic PBC order of June 23, 2025", "right",
     "N.D. Cal. No. 3:24-cv-05417, order on fair use 6/23/25 (Bloomberg Law)"),
    ("(review's point) AI's share of mineral demand is not given", "right -- no source publishes it",
     "Cobalt Institute 2025: EVs the largest use, 39% of demand (113 kt); AI named only as a 'small but growing' use; no data-center share"),
]
assert all(v.startswith("right") or v.startswith("Section 3 right") for _, v, _ in COLLAGE)

EV_KT, EV_SHARE = 113, 39
assert round(EV_KT * 100 / EV_SHARE) == 290                # total cobalt demand implied by the two Cobalt Institute figures, kt
MINED_KT, DRC_PCT = 270, 73
assert round(MINED_KT * DRC_PCT / 100) == 197              # DRC mined about 197 kt of 270 kt in 2025

if __name__ == "__main__":
    if len(sys.argv) == 3:
        recount(sys.argv[1], PROFILE_SHA, PROFILE_COUNTS)
        recount(sys.argv[2], NOTE_SHA, NOTE_COUNTS)
        print("recounted from the fetched pages: match")
    print("Time profile: minerals / cobalt / Congo / mining / child labor = 0; editor's note: 0 (one 'data-center build-out')")
    for c, v, _ in COLLAGE:
        print("%-95s %s" % (c[:95], v.upper()))
    print("all assertions passed")
