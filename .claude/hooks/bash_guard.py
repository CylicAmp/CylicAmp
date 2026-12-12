#!/usr/bin/env python3
"""
PreToolUse hook for Bash (2026-12-12). Two rules of CLAUDE.md that were sentences only become blocks:

1. "Keep the run and the commit in one && chain" -- a python / pytest run that comes before `git commit`
   in the same command must reach it through && only. A newline or ; between them (CI #546, #558,
   2026-10-23: a heredoc line ended the chain) or a pipe after the run (CI #655, 2026-11-21:
   `python3 f.py | head` exits 0 when f.py fails) lets a failing file be committed.
2. "All development goes on this branch. Push here." -- `git push` may only update the branch named
   under "## Active Branch" in CLAUDE.md; --all, --mirror, --delete and pushes to any other branch are blocked.

Why a hook: the Claude Code memory docs say CLAUDE.md is read "as context, not enforced configuration";
"To block an action regardless of what Claude decides, use a PreToolUse hook" (code.claude.com/docs/en/memory).
Exit 2 blocks the call and the message on stderr goes back to Claude. Anything the lexer cannot parse is let
through (exit 0): the guard never blocks on its own failure.
"""
import json
import os
import re
import subprocess
import sys

RUNNERS = re.compile(r"^(python(\d+(\.\d+)?)?|pytest|py\.test)$")
PREFIXES = {"env", "time", "nohup", "command", "exec", "nice"}


class Cmd:
    def __init__(self, sep):
        self.sep = sep      # operator before this simple command: start, &&, ||, |, ;, newline, &
        self.words = []


def scan(s, i=0, stop_at_paren=False):
    """Split shell text into simple commands with the operator before each. Handles quotes, escapes,
    comments, heredocs (bodies skipped), $( ) and backticks (skipped as part of a word), ( ) subshells."""
    cmds = [Cmd("start")]
    word = None
    heredocs = []
    depth = 0
    n = len(s)

    def end_word():
        nonlocal word
        if word is not None:
            cmds[-1].words.append(word)
            word = None

    while i < n:
        c = s[i]
        if c == "\\":
            if i + 1 < n and s[i + 1] == "\n":
                i += 2
                continue
            word = (word or "") + s[i:i + 2]
            i += 2
            continue
        if c == "'":
            j = s.index("'", i + 1)
            word = (word or "") + s[i + 1:j]
            i = j + 1
            continue
        if c == '"':
            j = i + 1
            buf = ""
            while True:
                if j >= n:
                    raise ValueError("unclosed double quote")
                d = s[j]
                if d == "\\" and j + 1 < n:
                    buf += s[j + 1]
                    j += 2
                elif d == '"':
                    break
                elif s.startswith("$(", j):
                    _, j = scan(s, j + 2, stop_at_paren=True)
                    buf += "$(...)"
                elif d == "`":
                    j = s.index("`", j + 1) + 1
                    buf += "`...`"
                else:
                    buf += d
                    j += 1
            word = (word or "") + buf
            i = j + 1
            continue
        if s.startswith("$(", i):
            _, i = scan(s, i + 2, stop_at_paren=True)
            word = (word or "") + "$(...)"
            continue
        if c == "`":
            i = s.index("`", i + 1) + 1
            word = (word or "") + "`...`"
            continue
        if c == "#" and word is None:
            while i < n and s[i] != "\n":
                i += 1
            continue
        if s.startswith("<<", i) and not s.startswith("<<<", i):
            end_word()
            j = i + 2
            strip_tabs = j < n and s[j] == "-"
            if strip_tabs:
                j += 1
            while j < n and s[j] in " \t":
                j += 1
            m = re.match(r"""(['"]?)([^\s'"<>|&;()]+)\1""", s[j:])
            if not m:
                raise ValueError("heredoc without delimiter")
            heredocs.append((m.group(2), strip_tabs))
            i = j + m.end()
            continue
        if c == "\n":
            end_word()
            i += 1
            for delim, strip_tabs in heredocs:
                while True:
                    if i >= n:
                        raise ValueError("heredoc not closed")
                    k = s.find("\n", i)
                    line = s[i:] if k < 0 else s[i:k]
                    i = n if k < 0 else k + 1
                    if (line.lstrip("\t") if strip_tabs else line) == delim:
                        break
            heredocs = []
            last = cmds[-1]
            if last.words:
                cmds.append(Cmd("\n"))
            continue
        if c in " \t":
            end_word()
            i += 1
            continue
        if c == "(":
            end_word()
            depth += 1
            i += 1
            continue
        if c == ")":
            end_word()
            if stop_at_paren and depth == 0:
                return cmds, i + 1
            depth -= 1
            i += 1
            continue
        if c in "&|;":
            prev = s[i - 1] if i else ""
            nxt = s[i + 1] if i + 1 < n else ""
            if c == "&" and (prev in "<>" or nxt == ">"):      # 2>&1, >&2, &>file
                word = (word or "") + c
                i += 1
                continue
            if c == "|" and prev == ">":                       # >| clobber
                word = (word or "") + c
                i += 1
                continue
            two = s[i:i + 2]
            if two in ("&&", "||"):
                o, step = two, 2
            elif two == "|&":
                o, step = "|", 2
            elif two == ";;":
                o, step = ";", 2
            else:
                o, step = c, 1
            end_word()
            if cmds[-1].words:
                cmds.append(Cmd(o))
            else:
                cmds[-1].sep = o
            i += step
            continue
        word = (word or "") + c
        i += 1
    end_word()
    if stop_at_paren:
        raise ValueError("unclosed $(")
    if heredocs:
        raise ValueError("heredoc not closed")
    return [c for c in cmds if c.words], i


REDIRECT = re.compile(r"^(\d*|&)(>>|>&|>\||>|<&|<>|<)(.*)$")


def strip_redirects(words):
    """Drop redirections and their targets: `> out`, `2>&1`, `>out`, `&> f`."""
    out, skip = [], False
    for t in words:
        if skip:
            skip = False
            continue
        m = REDIRECT.match(t)
        if m:
            skip = m.group(3) == ""
            continue
        out.append(t)
    return out


def core(words):
    """Drop redirections, leading assignments and wrappers (env, timeout N, nohup ...)."""
    w = strip_redirects(words)
    while w:
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", w[0]):
            w.pop(0)
        elif w[0] in PREFIXES:
            w.pop(0)
            while w and (w[0].startswith("-") or re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", w[0])):
                w.pop(0)
        elif w[0] == "timeout":
            w.pop(0)
            while w and w[0].startswith("-"):
                w.pop(0)
            if w:
                w.pop(0)
        else:
            break
    return w


def git_sub(words):
    w = core(words)
    if not w or os.path.basename(w[0]) != "git":
        return None, []
    k = 1
    while k < len(w):
        if w[k] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace"):
            k += 2
        elif w[k].startswith("-"):
            k += 1
        else:
            return w[k], w[k + 1:]
    return None, []


def is_run(words):
    """A python / pytest run of a file or module. `python3 -` (a script on stdin) and `python3 -c` edit files
    rather than verify them, so they are not runs."""
    w = core(words)
    if not w or not RUNNERS.match(os.path.basename(w[0])):
        return False
    if os.path.basename(w[0]).startswith("py") and "test" in w[0]:
        return True
    rest = [a for a in w[1:] if a not in ("-u", "-I", "-B", "-O", "-OO", "-E", "-s", "-S", "-q")]
    return bool(rest) and rest[0] not in ("-", "-c")


def active_branch(root):
    try:
        text = open(os.path.join(root, "CLAUDE.md"), encoding="utf-8").read()
    except OSError:
        return None
    m = re.search(r"^## Active Branch\s*\n(.*?)(?=^## )", text, re.S | re.M)
    if not m:
        return None
    b = re.search(r"`([^`\s]+)`", m.group(1))
    return b.group(1) if b else None


def current_branch(cwd):
    try:
        return subprocess.run(["git", "-C", cwd, "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True,
                              text=True, timeout=10).stdout.strip() or None
    except Exception:
        return None


def check(command, root, cwd):
    """Return a block message, or None to allow."""
    cmds, _ = scan(command)
    for k, c in enumerate(cmds):
        sub, _ = git_sub(c.words)
        if sub != "commit":
            continue
        for j in range(k):
            if not is_run(cmds[j].words):
                continue
            # pipelines bind tighter than && : a pipe right after the run loses its exit code; pipes between
            # later commands do not. Every other operator from the run to the commit must be &&.
            bad = ["|"] if cmds[j + 1].sep == "|" else [cmds[t].sep for t in range(j + 1, k + 1) if cmds[t].sep not in ("&&", "|")]
            if bad:
                how = {"|": "a pipe after the run (its exit code is lost: CI #655)",
                       "\n": "a new line (a heredoc or a line break ends the && chain: CI #546, #558)",
                       ";": "a ; (the commit runs whether the run passed or not)"}.get(bad[0], "'%s'" % bad[0])
                return ("CLAUDE.md, Verify before committing: `%s` reaches `git commit` through %s. Send the run's output to a "
                        "file (> out 2>&1), and join run and commit with && only." % (" ".join(cmds[j].words)[:80], how))
        break
    want = active_branch(root)
    if not want:
        return None
    for c in cmds:
        sub, args = git_sub(c.words)
        if sub != "push":
            continue
        flags = [a for a in args if a.startswith("-")]
        for f in flags:
            if f in ("--all", "--mirror", "--delete", "-d", "--prune") or f.startswith("--branches"):
                return "CLAUDE.md, Active Branch: `git push %s` would touch branches other than %s." % (f, want)
        pos, skip = [], False
        for a in args:
            if skip:
                skip = False
                continue
            if a in ("-o", "--push-option", "--repo", "--receive-pack", "--exec"):
                skip = True
                continue
            if a.startswith("-"):
                continue
            pos.append(a)
        refs = pos[1:]
        targets = []
        for r in refs:
            dst = r.split(":")[-1].lstrip("+")
            if dst.startswith("refs/heads/"):
                dst = dst[len("refs/heads/"):]
            targets.append(current_branch(cwd) if dst in ("HEAD", "") and ":" not in r else dst)
        if not refs:
            targets = [current_branch(cwd)]
        for t in targets:
            if t != want:
                return ("CLAUDE.md, Active Branch: pushes go to %s only; this push targets %s. Pushing to another branch "
                        "needs the owner's explicit permission." % (want, t or "an unknown branch"))
    return None


def main():
    try:
        data = json.load(sys.stdin)
        if data.get("tool_name") != "Bash":
            return 0
        command = data.get("tool_input", {}).get("command", "")
        root = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        cwd = data.get("cwd") or root
        msg = check(command, root, cwd)
    except Exception:
        return 0
    if msg:
        sys.stderr.write(msg + "\n")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
