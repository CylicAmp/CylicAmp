#!/usr/bin/env python3
"""
Replay every Bash command of this machine's session transcripts through .claude/hooks/bash_guard.py and list the ones it
would block (2026-12-12). Use after changing the guard: a rule that blocks commands that were right is too wide, and the
blocks it finds in past commands are rule breaks the sentence in CLAUDE.md did not stop.

    python3 tools/replay_bash_guard.py            # counts, then each block with the command around `git commit`
"""
import glob
import importlib.util
import json
import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("bash_guard", ROOT / ".claude" / "hooks" / "bash_guard.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
PROJ = os.path.expanduser("~/.claude/projects/" + str(ROOT).replace("/", "-"))


def commands():
    for f in sorted(glob.glob(PROJ + "/*.jsonl")):
        for line in open(f, encoding="utf-8"):
            try:
                msg = json.loads(line).get("message") or {}
            except ValueError:
                continue
            for c in (msg.get("content") or []) if isinstance(msg, dict) else []:
                if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") == "Bash":
                    yield c["input"].get("command", "")


def main():
    total, blocks = 0, []
    for cmd in commands():
        total += 1
        try:
            m = g.check(cmd, str(ROOT), str(ROOT))
        except Exception:
            m = None
        if m:
            blocks.append((m, cmd))
    print("%d commands, %d blocked" % (total, len(blocks)))
    for m, cmd in blocks:
        i = cmd.find("git commit")
        print("-" * 70)
        print(m)
        print(cmd[max(0, i - 400):i + 60] if i >= 0 else cmd[:400])


if __name__ == "__main__":
    main()
