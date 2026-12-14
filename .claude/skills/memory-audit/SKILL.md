---
name: memory-audit
description: Check the repository's Claude Code memory setup -- CLAUDE.md size, path-scoped rules, hooks for the hard "never"s, contradictions between instruction files -- and replay past Bash commands through the guard hook. Use when CLAUDE.md grows, when a rule in it was broken, after editing .claude/hooks/bash_guard.py, or when an article or note about Claude memory arrives.
---

# memory-audit

Worked example: 2026-12-12, the pasted article "Claude Second Brain 2.0"
(`records/pasted_claude_second_brain_article_claims_2026_12_12.md`).

## The five checks

1. CLAUDE.md under 200 lines and 40,000 characters (memory docs: "Longer files consume more context and reduce adherence").
   `python3 -m pytest -q tests/test_memory_setup.py`. Reference material goes to `.claude/rules/<name>.md` with `paths:` on the
   files it is about and a pointer in CLAUDE.md; rules that apply to every reply stay in CLAUDE.md.
2. Every `paths:` pattern names a real file (the test checks it).
3. Auto memory is machine-local; in cloud sessions the repository is the memory. Write what must carry over into CLAUDE.md,
   `records/session_status/NEXT_SESSION.md`, a skill or a rule -- never only into chat.
4. A "never" that must hold is a hook, not a sentence: `.claude/hooks/bash_guard.py` (run chained to commit; push only to the
   Active Branch), the commit-msg hook from `.claude/git_identity.sh` (no Co-Authored-By), `.gitignore` (owner_work/messages/).
5. Search every instruction file (INSTRUCTIONS.md, AGENTS.md, METHOD.md, .claude/skills/*/SKILL.md, .claude/rules/) for each rule
   CLAUDE.md states and fix the file that disagrees, quoting and dating the superseded line. On 2026-12-12 four disagreed.

6. The start page and the index are current: `records/session_status/NEXT_SESSION.md` has a section for the last day of work, and
   `INDEX.md` (`python3 tools/build_index.py`) lists the newest files. On 2026-12-14 the start page was 5 days behind and INDEX.md lacked
   all 67 files of 12-10 .. 12-14 (post "the fix was already on github", `records/pasted_claude_knowledge_vault_post_claims_2026_12_14.md`).

## After changing the guard

```
python3 tools/replay_bash_guard.py      # every Bash command of this machine's transcripts through the guard
python3 -m pytest -q tests/test_bash_guard.py
```

A block on a command that was right means the rule is too wide -- narrow it and add the command as a negative control.
A block on a command that broke the rule goes in as a positive control. First replay (406 commands): 12 blocks, all real
(4 piped runs, 1 heredoc split, 7 framework runs joined by ;), 0 false.
