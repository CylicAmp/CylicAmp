<!-- Pasted 2026-12-12 with no words of the owner's: an X article, "Claude Second Brain 2.0: The Complete Guide" (@mojeskoqq, Oct 30).
The full text is a third party's article and is not copied into the repository; this file keeps its checkable claims, each checked
against the Claude Code docs, and the article's own five-question audit applied to this repository, with what was changed.
Tests: tests/test_memory_setup.py, tests/test_bash_guard.py, tests/test_git_identity_hook.py. -->

# Claude Second Brain 2.0 -- claims checked, audit applied (2026-12-12)

## The article's claims against the docs (code.claude.com/docs/en/memory, /skills, /hooks, /commands, /context-window)

| claim in the article | verdict | docs sentence |
|---|---|---|
| CLAUDE.md is delivered as a user message after the system prompt | right | "CLAUDE.md content is delivered as a user message after the system prompt, not as part of the system prompt itself." |
| memory files are context, not enforced configuration | right | "Claude treats CLAUDE.md files as context, not enforced configuration" |
| keep CLAUDE.md under 200 lines; longer files reduce adherence | right | "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." |
| block-level HTML comments are stripped | right | "Block-level HTML comments ... are stripped before the content is injected" |
| imports chain up to 4 hops | right | "a maximum depth of four hops" |
| imports do not reduce context cost | right | "don't reduce its context cost, because imported files load together with the CLAUDE.md that imports them" |
| backticks turn an import off | right | "Import parsing skips Markdown code spans and fenced code blocks." |
| CLAUDE_CODE_NEW_INIT=1 makes /init interactive | right | "With it set, /init asks which artifacts to set up: CLAUDE.md files, skills, and hooks." |
| CLAUDE.local.md loads after CLAUDE.md | right | "Within each directory, CLAUDE.local.md is appended after CLAUDE.md." |
| .claude/rules with paths: load on matching files; without paths at launch | right | "A path-scoped rule loads when Claude uses the Read, Write, or Edit tool on a matching file." |
| skills load only when invoked or relevant | right | "only load when you invoke them or when Claude determines they're relevant to your prompt" |
| auto memory: first 200 lines / 25KB, per repository, shared across worktrees | right | "up to the first 200 lines or 25KB of MEMORY.md"; "Per repository, shared across worktrees." |
| load order "from the top of the drive down" | right except the wording | "content is ordered from the highest directory down to your working directory" (the filesystem root itself is skipped) |
| subfolder CLAUDE.md loads on first touch | right | "loads each one once Claude reads, writes, or edits another file in that subdirectory" |
| after /compact the root CLAUDE.md comes back; chat-only rules do not | right | "Project-root CLAUDE.md survives compaction: after /compact, Claude re-reads it from disk"; "Add conversation-only instructions to CLAUDE.md to make them persist." |
| on-demand files cut at 40,000 characters (200K window) | right | "200K context window: 40,000 characters" |
| /doctor prompt-audit, v2.1.283+, changes nothing until approved | right | "nothing in your files changes until you ask Claude to apply them"; "requires Claude Code v2.1.283 or later" |
| contradicting files: Claude "may pick one arbitrarily" | right | "if two instructions contradict each other, Claude may pick one arbitrarily" |
| a PreToolUse hook blocks regardless of what Claude decides | right | "To block an action regardless of what Claude decides, use a PreToolUse hook instead."; "Exit with code 2 to block the action." |

Not checked (nothing depends on them): the 13 million views and the wording of the "viral guide" the article answers (that guide
was not supplied).

What the article leaves out, and changes its layer 4 for this repository: auto memory is machine-local -- "Files are not shared
across machines or cloud environments" (memory docs). This repository's sessions run in cloud containers that are reclaimed, so
auto memory starts empty in each new session here. What carries over is what is in the repository: CLAUDE.md,
records/session_status/NEXT_SESSION.md, the skills and now the rules. (This machine: no ~/.claude/projects/-home-user-CylicAmp/memory/.)

## The article's five-question audit, applied to this repository

1. Does Claude see CLAUDE.md? Right: its content arrived in this session's context at launch.
2. Under 200 lines? Wrong before: 334 lines, 31,204 characters. Now 145 lines, 24,241 characters. The pipeline steps and the
   seed-246 fixture, the key files and constants, and the astronomical dates moved unchanged to .claude/rules/pipeline.md,
   gf37-reference.md and astronomical-dates.md, each with paths: on the files it is about, and a pointer left in CLAUDE.md.
   Every line of the old file is in the new files except the 4 lines deliberately edited (checked line by line before commit).
3. Auto memory? Empty, and in cloud sessions it would not carry over anyway (above).
4. Where do the hard "never"s live? Before: the owner's identity (SessionStart hook) and the owner's messages (.gitignore) were
   enforced; the rest were sentences. Now also:
   - .claude/hooks/bash_guard.py (PreToolUse, Bash): blocks a command in which a python / pytest run of a file reaches `git commit`
     through anything but && (a pipe right after the run, a ; or a line break), and any push to a branch other than CLAUDE.md's
     Active Branch.
   - the commit-msg hook removes Co-Authored-By lines (CLAUDE.md, 2026-10-15).
   Replaying this session's 406 Bash commands through the guard (tools/replay_bash_guard.py) blocks 12: 5 commit chains of
   2026-12-10/11 where the verification run did not reach the commit through && -- 4 piped (`python3 audit.py | tail -1 && ...
   git commit`: even-metric lattice, HARVEST 051, axis orbits, SHA256SUMS) and 1 split by a heredoc (FARM 105) -- and 7 where the
   framework run (gf37-audit/audit.py) was joined by ; before the commit. Every push that carried them passed CI (which runs every audit file of 2026-10-13 or later) and none of the 7
   framework records holds a traceback, so no wrong file went in; the chains were still broken. No command that was right is blocked.
5. Do files contradict each other? Wrong before, 4 files against CLAUDE.md:
   - INSTRUCTIONS.md ("All work connects through prime 37 ... Find the connection"), METHOD.md ("every theorem goes through 37")
     and the theorem-build skill ("a connection through 37") against CLAUDE.md since 2026-09-29 ("Do not route that through 37
     ... and do not hunt for such a link").
   - the owner-record skill ("Every message the owner writes is stored verbatim ... Commit owner_work/") against CLAUDE.md since
     2026-10-26 (the hook is off, the record removed from GitHub).
   All four corrected, each with the superseded line quoted and dated. /doctor prompt-audit is a terminal command and was not run
   from the session; the check was a search of every instruction file for the rules CLAUDE.md states.
