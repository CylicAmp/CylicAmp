# CLASS: AUDIT
"""
Audit of "EGOR -- OpenAI Developer Resources" (pasted 2026-12-15, output of an AI the owner directs; word for word in
records/pasted_egor_openai_bookmarks_as_given_2026_12_15.md). The bookmark file it offers for download did not come with the message; the
browser-importable copy records/egor_openai_developer_resources_bookmarks_2026_12_15.html is built from the table and checked here.

RESULTS:
  11 bookmarks -- right: the table has 11 rows, and all 11 repositories load on github.com/openai (checked 2026-12-15, none archived).
  The four priorities Skills, Codex, GPT-OSS, Python are rows of the table ("Python" = the OpenAI Python row, the only Python row) -- right.
  One fault that changes what is used: the first priority, github.com/openai/skills, is deprecated -- its README: "This repository is
    deprecated. For current Codex skill and plugin examples, use the OpenAI Plugins repository" (github.com/openai/plugins).
ADDED (connection to this repository): Codex reads a skill as a folder with SKILL.md that must include name and description, from
  .agents/skills (working directory up to the repo root), $HOME/.agents/skills, /etc/codex/skills (developers.openai.com/codex/skills ->
  learn.chatgpt.com/docs/build-skills, checked 2026-12-15). This repository's 30 skills are .claude/skills/<name>/SKILL.md, each with name and
  description, and each name equal to its folder -- the same format, in the folder Claude Code reads, not the one Codex reads.
No network is used here: the URLs and descriptions were checked on the day and are fixed below.
"""
import html.parser
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
BM = ROOT / "records" / "egor_openai_developer_resources_bookmarks_2026_12_15.html"

TABLE = [("Skills", "Reusable RSL workflows"), ("OpenAI Cookbook", "Research automation"),
         ("Codex", "Mathematical computation and code development"), ("Whisper", "Research transcription"),
         ("OpenAI Python", "Python integration"), ("GPT-OSS", "Locally hosted research models"), ("Tiktoken", "Token optimization"),
         ("OpenAI Node", "Application development"), ("Customer Service Agents", "Multi-agent orchestration"),
         ("Realtime Console", "Live research interfaces"), ("Apps SDK Examples", "EGOR application interfaces")]
URLS = {"Skills": "skills", "OpenAI Cookbook": "openai-cookbook", "Codex": "codex", "Whisper": "whisper", "OpenAI Python": "openai-python",
        "GPT-OSS": "gpt-oss", "Tiktoken": "tiktoken", "OpenAI Node": "openai-node", "Customer Service Agents": "openai-cs-agents-demo",
        "Realtime Console": "openai-realtime-console", "Apps SDK Examples": "openai-apps-sdk-examples"}
PRIORITY = ["Skills", "Codex", "GPT-OSS", "OpenAI Python"]                  # "Skills, Codex, GPT-OSS and Python"
DEPRECATED = {"Skills": "https://github.com/openai/plugins"}


class Bookmarks(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.folder, self.links, self._tag, self._href = None, [], None, None

    def handle_starttag(self, tag, attrs):
        self._tag = tag
        if tag == "a":
            self._href = dict(attrs)["href"]

    def handle_data(self, data):
        s = data.strip()
        if not s:
            return
        if self._tag == "h3":
            self.folder = s
        elif self._tag == "a":
            self.links.append([s, self._href, ""])
        elif self._tag == "dd" and self.links:
            self.links[-1][2] += s


p = Bookmarks()
p.feed(BM.read_text(encoding="utf-8"))
assert BM.read_text(encoding="utf-8").startswith("<!DOCTYPE NETSCAPE-Bookmark-file-1>")
assert p.folder == "EGOR — OpenAI Developer Resources"
assert len(TABLE) == 11 and len(p.links) == 11
for (name, use), (bname, href, dd) in zip(TABLE, p.links):
    assert bname == name and href == "https://github.com/openai/" + URLS[name], (name, href)
    assert dd.startswith(use), (name, dd)
    assert ("(priority)" in dd) == (name in PRIORITY), name
    if name in DEPRECATED:
        assert "deprecated" in dd and DEPRECATED[name] in dd
assert len({h for _, h, _ in p.links}) == 11 and set(PRIORITY) <= {n for n, _ in TABLE}
assert [n for n, _ in TABLE if "Python" in n] == ["OpenAI Python"]

# ---- this repository's skills in the SKILL.md format --------------------------------------------------------------------------
SK = sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md"))
FRONT = {}
for f in SK:
    lines = f.read_text(encoding="utf-8").split("\n")
    assert lines[0] == "---", f
    end = lines.index("---", 1)
    fm = dict(ln.split(":", 1) for ln in lines[1:end] if ":" in ln and not ln.startswith(" "))
    FRONT[f.parent.name] = {k.strip(): v.strip() for k, v in fm.items()}
N_SKILLS = len(FRONT)
assert N_SKILLS >= 30, N_SKILLS                                                          # 30 on 2026-12-15
assert all("name" in v and "description" in v and v["description"] for v in FRONT.values())
assert all(v["name"] == k for k, v in FRONT.items()), [k for k, v in FRONT.items() if v["name"] != k]

print("11 bookmarks, all github.com/openai; priorities", PRIORITY, "in the table; Skills deprecated ->", DEPRECATED["Skills"])
print("this repository: %d skills, each SKILL.md with name = folder and a description (Codex reads .agents/skills)" % N_SKILLS)
print("all assertions passed")
