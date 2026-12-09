#!/usr/bin/env python3
"""repo_missing_check.py -- what the repository names but does not contain, and what has gone stale.

    python3 tools/repo_missing_check.py [--out records/repo_missing_check_2026_12_09.md] [--sweep records/script_sweep_2026_12_09.json]

Checks (each prints a count and the first entries):
  1. file references in the tracked .md files that resolve to nothing: renamed or moved files (found through `git log -M`: the file exists under a new path), files that were never on
     any branch, and references inside the as-given pastes (which name files of other tools' workspaces);
  2. theorem numbers cited in the corpus that have no theorem file (the dangling-cite skill);
  3. Python files that do not compile;
  4. INDEX.md and INDEX_ALL.md against the tree (file counts in their headers);
  5. origin/main against this branch (commits each lacks);
  6. recent records not named in records/INDEX_OF_RECORDS_*.md;
  7. the script sweep (tools/run_all_scripts_sweep.py) if its JSON exists: scripts that no longer run, by cause.
Nothing here edits a file. The fixes are made by hand from the lists.
"""
import argparse
import collections
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOKEN = re.compile(r"(?<![\w/.-])((?:[\w.-]+/)*[\w.-]+\.(?:py|md|json|csv|txt|tsv|tex|sh|yml|yaml|lean|html|png|svg|jpg|rs|toml|lock|pdf))(?![\w/-])")
EXTERNAL_DOCS = re.compile(r"^(ai-safety/|forensic/|introduced/|records/(HANDOFF|pasted_|MASTER_FRAMEWORK|RUNNING_LEDGER)|owner_work/|discoveries/|baserate/)")


def git(*a, z=False):
    out = subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, errors="replace").stdout
    return [x for x in out.split("\0") if x] if z else out


def rename_map():
    parts = [p for p in git("log", "--all", "-M", "--name-status", "--diff-filter=R", "--format=", "-z").split("\0") if p]
    ren, i = {}, 0
    while i < len(parts):
        if parts[i].startswith("R") and i + 2 < len(parts):
            ren[parts[i + 1]] = parts[i + 2]
            i += 3
        else:
            i += 1
    return ren


def section_refs(tracked):
    tset = set(tracked)
    base = collections.defaultdict(list)
    for t in tracked:
        base[pathlib.PurePosixPath(t).name].append(t)
    ren = rename_map()

    def final(p):
        for _ in range(10):
            if p not in ren:
                break
            p = ren[p]
        return p
    stale, never, external = collections.defaultdict(set), collections.defaultdict(set), collections.defaultdict(set)
    for d in (t for t in tracked if t.endswith(".md")):
        parent = pathlib.PurePosixPath(d).parent
        for m in TOKEN.finditer((ROOT / d).read_text(errors="ignore")):
            s = m.group(1)
            if "://" in s or s.startswith(("http", "www.")):
                continue
            if s in tset or (parent / s).as_posix() in tset or ("/" not in s and s in base) or ("/" in s and any(b.endswith("/" + s) for b in base.get(pathlib.PurePosixPath(s).name, []))):
                continue
            moved = [final(o) for o in ren if o == s or o.endswith("/" + s)]
            moved = [x for x in moved if x in tset]
            if moved:
                stale[d].add((s, moved[0]))
            elif EXTERNAL_DOCS.match(d):
                external[d].add(s)
            else:
                never[d].add(s)
    return stale, never, external


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="")
    ap.add_argument("--sweep", default="records/script_sweep_2026_12_09.json")
    a = ap.parse_args(argv)
    L = []
    P = L.append
    tracked = git("ls-files", "-z", z=True)
    P("# Repository check: what is named but absent, what is stale\n")
    P("Tracked files: %d (%d Python)\n" % (len(tracked), sum(1 for t in tracked if t.endswith(".py"))))
    stale, never, external = section_refs(tracked)
    P("## 1. File references that resolve to nothing\n")
    P("- renamed or moved (the file exists under a new path): %d references in %d documents" % (sum(len(v) for v in stale.values()), len(stale)))
    for d, v in sorted(stale.items()):
        P("  - %s: %s" % (d, "; ".join("%s -> %s" % x for x in sorted(v)[:4]) + (" ..." if len(v) > 4 else "")))
    P("- never on any branch, named by repository documents: %d references in %d documents" % (sum(len(v) for v in never.values()), len(never)))
    for d, v in sorted(never.items()):
        P("  - %s: %s" % (d, ", ".join(sorted(v)[:10]) + (" ..." if len(v) > 10 else "")))
    P("- named inside as-given pastes, research notes and records (other tools' workspaces): %d distinct names in %d documents\n" % (len({x for v in external.values() for x in v}), len(external)))
    r = subprocess.run([sys.executable, ".claude/skills/dangling-cite/dangling.py"], cwd=ROOT, capture_output=True, text=True)
    P("## 2. Theorem numbers cited with no theorem file\n")
    P("```\n" + "\n".join(r.stdout.strip().splitlines()[:6]) + "\n```\n")
    bad = []
    for f in (t for t in tracked if t.endswith(".py")):
        try:
            compile((ROOT / f).read_text(encoding="utf-8", errors="strict"), f, "exec")
        except Exception as e:
            bad.append((f, type(e).__name__))
    P("## 3. Python files that do not compile: %d %s\n" % (len(bad), bad[:5]))
    idx = (ROOT / "INDEX.md").read_text().splitlines()[0]
    ida = (ROOT / "INDEX_ALL.md").read_text().splitlines()[2]
    n_idx = len([t for t in tracked if re.match(r"(math/(theorems|lemmas|primes|turbulence)|cylicamp)/", t) and t.endswith((".py", ".md"))])
    P("## 4. Indexes\n")
    P("- INDEX.md header: `%s`; INDEX_ALL.md header: `%s`; tracked files in the indexed folders: %d\n" % (idx, ida, n_idx))
    P("## 5. origin/main against this branch\n")
    P("- commits on origin/main that this branch lacks: %s; on this branch that main lacks: %s\n" % (git("rev-list", "--count", "HEAD..origin/main").strip(), git("rev-list", "--count", "origin/main..HEAD").strip()))
    recs = [t for t in tracked if t.startswith("records/") and re.search(r"_2026_(11_[23]\d|12_\d\d)", t)]
    index_text = "".join((ROOT / f).read_text(errors="ignore") for f in tracked if f.startswith("records/INDEX_OF_RECORDS"))
    missing_rec = [t for t in recs if pathlib.PurePosixPath(t).name not in index_text]
    P("## 6. Records dated 2026-11-20 or later not named in INDEX_OF_RECORDS: %d\n" % len(missing_rec))
    for t in missing_rec:
        P("  - " + t)
    sweep = ROOT / a.sweep
    if sweep.exists():
        data = json.loads(sweep.read_text())
        P("\n## 7. Script sweep: %d scripts, timeout %d s: %s\n" % (data["scripts"], data["timeout_seconds"], data["counts"]))
        by = collections.defaultdict(list)
        for x in data["results"]:
            if x["status"] != "ok":
                by[x["status"]].append(x)
        for k, v in sorted(by.items(), key=lambda kv: -len(kv[1])):
            P("- %s: %d" % (k, len(v)))
    text = "\n".join(L) + "\n"
    if a.out:
        (ROOT / a.out).write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
