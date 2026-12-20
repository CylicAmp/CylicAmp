#!/usr/bin/env python3
"""Dated record of the work in this repository, by topic, read from git (2026-12-20).

    python3 tools/work_record_by_topic.py            # print the record
    python3 tools/work_record_by_topic.py --write    # also write records/work_record_by_topic_<today>.md

For every file whose path names a topic (Rule 30, Riemann / zeta, primes, Collatz, Euler), git gives the commit that first added it:
its hash, its date and the author name on it. The record lists, per topic, how many files, the first and the latest date, and the
earliest files with their commits. Every commit hash can be opened on GitHub (github.com/CylicAmp/CylicAmp/commit/<hash>), where the
repository is public. Needs the full history (a shallow clone, as on CI, has one commit and is refused).
"""
import collections
import datetime as dt
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOPICS = collections.OrderedDict([
    ("Rule 30", re.compile(r"rule_?30", re.I)),
    ("Riemann / zeta (RH)", re.compile(r"riemann|zeta|(^|[_/])rh([_.]|$)", re.I)),
    ("Primes (twin, Sophie Germain, ...)", re.compile(r"prime|twin|sophie|germain", re.I)),
    ("Collatz", re.compile(r"collatz", re.I)),
    ("Euler", re.compile(r"euler", re.I)),
])


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def first_added():
    """path -> (hash, ISO date, author) of the earliest commit on HEAD's history that added it."""
    out = git("log", "--reverse", "--diff-filter=A", "--name-only", "--format=\x1e%h\x1f%aI\x1f%an", "HEAD")
    seen = {}
    for rec in out.split("\x1e")[1:]:
        head, _, names = rec.partition("\n")
        h, date, an = head.split("\x1f")
        for p in names.splitlines():
            p = p.strip()
            if p and p not in seen:
                seen[p] = (h, date, an)
    return seen


def claude_span():
    d = git("log", "--author=Claude", "--format=%ad", "--date=short", "HEAD").split()
    return len(d), min(d), max(d)


def record():
    if int(git("rev-list", "--count", "HEAD").strip()) < 100:
        sys.exit("shallow clone: the full history is needed")
    added = first_added()
    rows = collections.OrderedDict()
    for name, rx in TOPICS.items():
        files = sorted(((v[1], p, v[0], v[2]) for p, v in added.items() if rx.search(p)))
        rows[name] = files
    return rows


def render(rows):
    today = dt.date.today().isoformat()
    L = ["# Work record by topic, from git (written %s by tools/work_record_by_topic.py)" % today, "",
         "Each file is dated by the commit that first added it to this branch's history. The repository is public:",
         "github.com/CylicAmp/CylicAmp/commit/<hash> opens any commit below. Paths are as first added (files moved",
         "in the 2026-12-07 reorganization keep their first date; docs/MOVED_2026_12_07.tsv maps old to new paths).",
         "Author name \"Claude\": %d commits, %s .. %s, were made in sessions on this repository under that name, before the"
         % claude_span(),
         "2026-10-15 rule put the owner's name on every session commit (CLAUDE.md). The repository and its work are the owner's.", ""]
    for name, files in rows.items():
        authors = collections.Counter(a for _, _, _, a in files)
        months = collections.Counter(d[:7] for d, _, _, _ in files)
        L += ["## %s -- %d files, first %s, latest %s" % (name, len(files), files[0][0][:10], files[-1][0][:10]),
              "Author names on the adding commits: " + ", ".join("%s (%d)" % kv for kv in authors.most_common()),
              "Files added per month: " + ", ".join("%s: %d" % kv for kv in sorted(months.items())), "",
              "Earliest 10:"]
        L += ["- %s  %s  %s" % (d[:10], h, p) for d, p, h, _ in files[:10]]
        L.append("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    rows = record()
    for name, files in rows.items():
        assert files, name
        assert all(re.fullmatch(r"[0-9a-f]{7,}", h) for _, _, h, _ in files)
    text = render(rows)
    if "--write" in sys.argv:
        out = ROOT / "records" / ("work_record_by_topic_%s.md" % dt.date.today().strftime("%Y_%m_%d"))
        out.write_text(text, encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
    print(text)
