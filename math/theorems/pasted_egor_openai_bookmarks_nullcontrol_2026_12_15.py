# CLASS: AUDIT
"""
Null-control for pasted_egor_openai_bookmarks_audit_2026_12_15.py: one change per mutant (12 links, a wrong repository path, Whisper as a
priority, the deprecation pointing elsewhere, a changed table entry, a changed folder title, fewer than 30 skills, name = folder + "x", "Python" as a row
name, an HTML doctype in place of the bookmark doctype); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_openai_bookmarks_audit_2026_12_15.py"
RUN = SRC.read_text()
MUTANTS = [
    ("12 links", "len(p.links) == 11", "len(p.links) == 12"),
    ("wrong repository path", '"Customer Service Agents": "openai-cs-agents-demo"', '"Customer Service Agents": "openai-customer-service-agents"'),
    ("Whisper as priority", '"GPT-OSS", "OpenAI Python"]', '"GPT-OSS", "Whisper"]'),
    ("deprecation elsewhere", '"https://github.com/openai/plugins"}', '"https://github.com/openai/agents"}'),
    ("table entry changed", '("Tiktoken", "Token optimization")', '("Tiktoken", "Token counting")'),
    ("folder title", 'p.folder == "EGOR — OpenAI Developer Resources"', 'p.folder == "EGOR — OpenAI Resources"'),
    ("fewer than 30 skills", "assert N_SKILLS >= 30", "assert N_SKILLS < 30"),
    ("name = folder + x", 'v["name"] == k for k', 'v["name"] == k + "x" for k'),
    ("Python row name", '== ["OpenAI Python"]', '== ["Python"]'),
    ("HTML doctype", 'startswith("<!DOCTYPE NETSCAPE-Bookmark-file-1>")', 'startswith("<!DOCTYPE html>")'),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert RUN.count(old) == 1, label
    f = SRC.parent / ("_nc_bookmarks_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=120)
    finally:
        f.unlink()
    if r.returncode == 0 or "AssertionError" not in r.stderr:
        survived.append(label)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=120)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
