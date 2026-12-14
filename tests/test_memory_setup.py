"""
The repository's Claude Code memory setup, checked (2026-12-12; audit of the pasted article "Claude Second Brain 2.0",
records/pasted_claude_second_brain_article_claims_2026_12_12.md). The article's five audit questions, applied here:

1. CLAUDE.md is seen: it is the file Claude Code loads at launch from the project root (checked in session; not testable here).
2. Under 200 lines: the memory docs' target ("Longer files consume more context and reduce adherence"). 334 lines before
   2026-12-12; the pipeline fixture, key files, constants and astronomical dates moved, unchanged, to .claude/rules/.
3. Auto memory: machine-local ("Files are not shared across machines or cloud environments"), so in this repo's cloud
   sessions the repository itself carries what is learned (CLAUDE.md, records/session_status/NEXT_SESSION.md, skills, rules).
4. The hard "never"s are hooks, not sentences: the Bash guard (tests/test_bash_guard.py) and the commit-msg hook
   (tests/test_git_identity_hook.py).
5. No instruction file contradicts CLAUDE.md on the two points found contradicting it on 2026-12-12.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
CLAUDE = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
RULES = ROOT / ".claude" / "rules"


def frontmatter_paths(text):
    m = re.match(r"---\npaths:\n((?:  - \"[^\"]+\"\n)+)---\n", text)
    assert m, "rules file without a paths: frontmatter"
    return re.findall(r'"([^"]+)"', m.group(1))


def test_claude_md_under_the_docs_targets():
    lines = CLAUDE.count("\n") + (not CLAUDE.endswith("\n"))
    assert lines <= 200, lines                       # docs: "target under 200 lines per CLAUDE.md file"
    assert len(CLAUDE) < 40000, len(CLAUDE)          # docs: size warning from 40,000 characters (200K window)


def test_rules_files_point_at_real_files_and_are_pointed_to():
    files = sorted(RULES.glob("*.md"))
    assert [f.name for f in files] == ["astronomical-dates.md", "gf37-reference.md", "pipeline.md"]
    for f in files:
        text = f.read_text(encoding="utf-8")
        for pat in frontmatter_paths(text):
            assert any(ROOT.glob(pat)), (f.name, pat)   # every path pattern names at least one file in the repo
        assert ".claude/rules/" + f.name in CLAUDE, f.name


def test_moved_content_is_kept():
    pipe = (RULES / "pipeline.md").read_text(encoding="utf-8")
    for line in ("seed ≡ 246  (mod 333),    333 = 9 × 37", "Insight Score:     104832.0000",
                 "Heartbeat 3-cycle: 24 -> 32 -> 18 -> 24", "| 14 | `math/theorems/theorem_120/121` |"):
        assert line in pipe, line
    ref = (RULES / "gf37-reference.md").read_text(encoding="utf-8")
    for line in ("| Cascade base | {8, 13, 24} | generates exactly 37 elements |", "| ord₃₇(2) | 36 | 2 is a primitive root mod 37 |",
                 "`cipher_123_1234.py`"):
        assert line in ref, line
    astro = (RULES / "astronomical-dates.md").read_text(encoding="utf-8")
    for line in ("- 2026-03-03 to 2026-04-05 = **33 days**", "| 332026 | 25 | SA_ST_B |", "4 + 9 + 3 + 8 + 1 + 5 + 3 = **33**."):
        assert line in astro, line


def test_rules_that_must_load_every_session_stay_in_claude_md():
    for phrase in ("## Active Branch", "never pipe the run", "No statements about the user", "Say right or wrong",
                   "Audit every pasted computation on arrival", "reads a number or a date as", "Orbit membership carries no information",
                   "never cite a line of it as a property of 246".lower()):
        assert phrase.lower() in CLAUDE.lower(), phrase


def test_no_file_contradicts_claude_md():
    assert "Do not route that through 37" in CLAUDE
    assert "- All work connects through prime 37 and the GF(37) in SYNTHESIS.md." not in (ROOT / "INSTRUCTIONS.md").read_text(encoding="utf-8")
    assert "3. A connection to the GF(37) — every theorem goes through 37" not in (ROOT / "METHOD.md").read_text(encoding="utf-8")
    tb = (ROOT / ".claude" / "skills" / "theorem-build" / "SKILL.md").read_text(encoding="utf-8")
    assert "- a connection through 37, stated as arithmetic" not in tb
    orc = (ROOT / ".claude" / "skills" / "owner-record" / "SKILL.md").read_text(encoding="utf-8")
    assert "Every message the owner writes is stored verbatim" not in orc
    assert "appends each message the moment it\n  is sent. Commit `owner_work/`" not in orc
    assert "owner_work/messages/" in (ROOT / ".gitignore").read_text(encoding="utf-8")


def test_ingest_skill_and_start_page_2026_12_14():
    sk = (ROOT / ".claude" / "skills" / "ingest" / "SKILL.md").read_text(encoding="utf-8")
    assert sk.startswith("---\nname: ingest\n")
    for step in ("**Raw.**", "**Re-run.**", "**Search before \"missing\".**", "**Connect.**", "**Frameworks.**", "**Log.**", "**Index.**", "**Commit.**"):
        assert step in sk, step
    nxt = (ROOT / "records" / "session_status" / "NEXT_SESSION.md").read_text(encoding="utf-8")
    assert nxt.index("## State on 2026-12-14") < nxt.index("## State on 2026-12-09")
    assert "6. The start page and the index are current" in (ROOT / ".claude" / "skills" / "memory-audit" / "SKILL.md").read_text(encoding="utf-8")
