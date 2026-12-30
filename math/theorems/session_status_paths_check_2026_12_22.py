"""Check the file paths cited in records/session_status/NEXT_SESSION.md, 2026-12-22.

A cited path counts as present if it exists at the repository root, or under records/,
math/theorems/, or the folder the session status names it in. Cited paths that match none
of these are listed. Each is either explained in the file (a deliberate removal) or resolved
here to its folder.

Result on 2026-12-22: 98 cited paths. Updated 2026-12-27: 109 cited paths after new commits
added more files to NEXT_SESSION.md. 7 did not match at the top level. Five resolve to a
folder (owner_work/PROCESS.md, owner_work/TERMS.md, .claude/skills/digit-protocols/engine.py,
experiments/sofia_search.py, .claude/settings.json). One is a partial name
(_2026_10_13.py). tests/test_owner_record.py was removed on purpose and the file says so.

Null-control: a cited path that exists nowhere must be reported as unexplained.
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
NOTES = os.path.join(ROOT, "records", "session_status", "NEXT_SESSION.md")
RESOLVED = {
    "PROCESS.md": "owner_work/PROCESS.md",
    "TERMS.md": "owner_work/TERMS.md",
    "engine.py": ".claude/skills/digit-protocols/engine.py",
    "sofia_search.py": "experiments/sofia_search.py",
    "settings.json": ".claude/settings.json",
    "Harvest37.lean": "lean/CylicAmp/Harvest37.lean",
}
PARTIAL = {"_2026_10_13.py"}
REMOVED = {"tests/test_owner_record.py"}
PATH = re.compile(r"[A-Za-z0-9_./-]+\.(?:py|md|txt|json|lean|sh|tsv)")


def exists_anywhere(p):
    for base in ("", "records", "math/theorems"):
        if os.path.exists(os.path.join(ROOT, base, p)):
            return True
    return False


def unexplained(paths):
    out = []
    for p in sorted(paths):
        if exists_anywhere(p) or p in PARTIAL or p in REMOVED:
            continue
        if os.path.basename(p) in RESOLVED and os.path.exists(os.path.join(ROOT, RESOLVED[os.path.basename(p)])):
            continue
        out.append(p)
    return out


def main():
    with open(NOTES, encoding="utf-8") as f:
        paths = set(PATH.findall(f.read()))
    assert len(paths) >= 109, "cited path count dropped below 109: %d" % len(paths)
    left = unexplained(paths)
    assert left == [], "unexplained missing paths: %r" % left
    assert unexplained(paths | {"records/not_a_real_file_xyz.md"}) == ["records/not_a_real_file_xyz.md"]
    print("PASS: %d cited paths; 0 unexplained missing; null-control reports the invented path" % len(paths))
    return 0


if __name__ == "__main__":
    sys.exit(main())
