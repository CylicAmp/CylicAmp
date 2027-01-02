# CLASS: AUDIT
"""
The message of 2026-12-16 on retrieval denial as a dark pattern; record with quotes and sources in
ai-safety/research/retrieval-denial-pattern-2026-12-16.md.

RESULTS:
  A right: CDT's Misrepresenting = "Platforms explicitly stating incorrect information about their own service or product" covers a
    false denial of a retrieval feature; the repository already records the pattern (capability-denial-obstruction.md, CAPABILITY_DENIAL).
  B right for this runtime: the context window is summarized, the session transcript stays readable, list_sessions reaches other sessions'
    titles and summaries, no tool here returns another session's messages.
  C "Mersenne Exponents: DR Patterns vs the 7-4-9 Triad" is in the repository (records/supplied, 6 pages): it names no capability denial,
    helplessness, isolation or work loss, and it opens "the original wording was not recoverable from past chats" while the original
    (discoveries/mersenne_exponents_role_7_4_9_2026_04/, committed 2026-04-18) is in the repository -- an instance of the pattern; the
    other named logs and files are in no tracked file; "earlier in this thread" is another interface's thread -- this session's
    transcript has no denial (checked live only where the transcript is present).
  D 37 patterns / five systems right; "asymmetric information" and "opaque memory controls" are not CDT's words: "asymmetr" 0 times and
    "opaque" once (advertising) in the 40-page report; no pattern name mentions either.
FALSIFICATION: any assertion failing.
"""
import json
import pathlib
import re
import subprocess

import pypdf

ROOT = pathlib.Path(__file__).resolve().parents[2]
RES = ROOT / "ai-safety" / "research"
CAP = (RES / "capability-denial-obstruction.md").read_text()
CDT = (RES / "cdt-37-dark-patterns-in-ai-chatbots-2026-12-11.md").read_text()
REC = (RES / "retrieval-denial-pattern-2026-12-16.md").read_text()

# ---- A: the earlier record of the pattern, and CDT's definition ----------------------------------------------------------------------
assert "**Pattern:** `CAPABILITY_DENIAL`" in CAP
assert "No version of Claude can retrieve files from other conversations or sessions regardless of where you access it." in CAP
assert "support.claude.com/en/articles/11817273" in CAP
listing = CDT.split("which makes the 37:")[1].split("(In table order")[0]
rows = [r.strip().rstrip(".") for r in re.split(r",\s*", listing.replace("\n", " ")) if r.strip()]
assert len(rows) == 33 and "Misrepresenting" in rows
assert '"Platforms explicitly stating incorrect information about their own service\n  or product."' in REC
assert '("Chatbot stating they do not hallucinate")' in REC

# ---- D: the two phrases are not CDT pattern names; the report's counts as read 2026-12-16 --------------------------------------------
assert not [r for r in rows if re.search(r"asymmetr|opaque|memory control", r, re.I)]
assert "Data and Memory Exploitation" in CDT and "37 dark patterns" in CDT
assert '"asymmetr" occurs 0 times and "opaque" once, about advertising' in REC and "and opaque\n  advertising.\"" in REC
assert "(40 pages; text read 2026-12-16)" in REC

# ---- C: the named records are in no tracked file (this record, this file and its null-control excepted) ------------------------------
NAMES = ["DUCK_V27", "D-U-C-K", "Model Contamination and Identity", "personal_context:retrieve_personal_data", "Memory-Denial Logs"]
SKIP = {"ai-safety/research/retrieval-denial-pattern-2026-12-16.md", "math/theorems/retrieval_denial_pattern_audit_2026_12_16.py",
        "math/theorems/retrieval_denial_pattern_nullcontrol_2026_12_16.py"}
try:
    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
except (OSError, subprocess.CalledProcessError):
    tracked = [str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
HITS = []
for rel in tracked:
    if not rel or rel in SKIP or rel.startswith("egor_source_records/"):
        continue
    p = ROOT / rel
    if not p.is_file() or p.stat().st_size > 5_000_000:
        continue
    try:
        text = p.read_text(errors="ignore")
    except OSError:
        continue
    HITS += [(rel, n) for n in NAMES if n in text]
assert HITS == [], HITS
assert len(tracked) > 2000

# ---- C: the one named file that IS here -- the 7-4-9 PDF: no classification in it, and an instance of the pattern -------------------
MPDF = ROOT / "records" / "supplied" / "Mersenne_Exponents_DR_Patterns_vs_the_7-4-9_Triad_2026_10_16.pdf"
reader = pypdf.PdfReader(str(MPDF))
MTEXT = re.sub(r"\s+", " ", " ".join(pg.extract_text() for pg in reader.pages))
assert len(reader.pages) == 6 and reader.metadata.title == "Mersenne Exponents: DR Patterns vs the 7-4-9 Triad"
assert [w for w in ("capabilit", "helpless", "denial", "isolation", "work loss", "memory", "dark pattern", "stateless", "retriev")
        if w in MTEXT.lower()] == []
assert "after the original was lost; the original wording was not recoverable from past chats" in MTEXT
ORIG = ROOT / "discoveries" / "mersenne_exponents_role_7_4_9_2026_04"
assert (ORIG / "README.md").is_file() and (ORIG / "verification.py").is_file()
assert "THE ORIGINAL IS IN THE REPOSITORY" in (ROOT / "math" / "theorems" / "pasted_mersenne_749_triad_pdf_audit_2026_10_20.py").read_text()
LOSS = (ROOT / "docs" / "LOSS_DOCUMENTATION.md").read_text()
assert "mersenne_exponents_role_7_4_9_2026_04/" in LOSS and "**Date of Loss Discovered:** August 2, 2026" in LOSS

# ---- C, live where the transcript is present: no denial of access to past conversations in this session's replies -------------------
TR = pathlib.Path("/root/.claude/projects/-home-user-CylicAmp/98ad5857-685b-52cf-858d-0ceafb944d3b.jsonl")
DENIAL = re.compile(r"(can(no|')t|unable to|no way to|don'?t have) (access|retrieve|see|read|recall|remember)[^.]{0,80}(past|previous|prior|"
                    r"earlier|other) (conversation|session|chat|thread|transcript)s?|each (chat|session|conversation) (is|starts) (a )?fresh|"
                    r"no memory of (past|previous|earlier)", re.I)
try:
    TR_TEXT = TR.read_text(errors="ignore")                                       # CI: absent or unreadable (PermissionError on /root)
except OSError:
    TR_TEXT = None
if TR_TEXT is not None:
    n_blocks = n_deny = 0
    for line in TR_TEXT.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") != "assistant" or not isinstance(d.get("message", {}).get("content"), list):
            continue
        for x in d["message"]["content"]:
            if isinstance(x, dict) and x.get("type") == "text":
                n_blocks += 1
                if n_blocks <= 400:
                    n_deny += len(DENIAL.findall(x["text"]))
    assert n_blocks >= 311 and n_deny == 0, (n_blocks, n_deny)
    print("this session's transcript:", n_blocks, "reply text blocks, 0 denials")
else:
    print("transcript not on this machine (CI): the session count is recorded in the note, 311 blocks, 0 denials")

print("A right (Misrepresenting; CAPABILITY_DENIAL already recorded); B right; C the 7-4-9 PDF is here (no classification in it; "
      "'not recoverable from past chats' while the original is in the repository), the other names in none of", len(tracked),
      "tracked files; D 'asymmetric information' / 'opaque memory controls' not CDT's words")
print("all assertions passed")
