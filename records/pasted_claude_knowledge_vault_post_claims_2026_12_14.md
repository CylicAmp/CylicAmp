# Pasted post "the fix was already on github" (Claude Code knowledge vault) -- claims checked, 2026-12-14

Pasted with no other words. The post is not copied in full; its claims are kept with the verdicts. Source of the method: Andrej Karpathy's
"LLM Wiki" gist, 2026-04-04 (gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): raw sources the agent reads and never edits, a wiki the
agent writes, a schema file (CLAUDE.md in Claude Code), an index updated on each ingest, an append-only log, and lint passes.
Earlier article on the same subject: `records/pasted_claude_second_brain_article_claims_2026_12_12.md`; skill `memory-audit`.

## Claims

| claim | verdict |
|---|---|
| Separate chats do not remember each other; context is retyped | right for chat without memory; in Claude Code, CLAUDE.md loads at every session start (memory docs). Auto memory is machine-local, so in cloud sessions the repository is the only carrier |
| "the fix was already on github" | right: Karpathy's LLM Wiki gist (2026-04-04) and community repos built on it |
| step 1 `brew install obsidian` | right on a Mac with Homebrew (obsidian is a cask; `brew install` takes casks); Obsidian is only the viewer -- the method needs only markdown files |
| step 2 CLAUDE.md as rules, /raw for sources, /wiki for pages | right: the gist's three layers |
| step 4 "links it to 5 existing ones automatically" | wrong as a product feature: Claude Code links what its CLAUDE.md tells it to; there is no fixed 5. A link is worth writing only when the connection is real |
| step 4 "updates CLAUDE.md with any new pattern it noticed about how you think" | not applied here: this repository's CLAUDE.md forbids statements about the owner; patterns of METHOD go into skills (CLAUDE.md "Keep the skills current") |
| "every question goes through the vault" | right only as far as CLAUDE.md tells the session to read it; wiki pages are read on demand, not loaded |
| "every answer cites your own sources with dates and links" | right when the schema requires it; here every audit file names its sources and dates |

## This repository against the gist's layers (checked 2026-12-14)

| gist layer | here | state on 2026-12-14 |
|---|---|---|
| raw (read, never edited) | `records/pasted_*_as_given_*` (byte for byte for code) | kept |
| wiki | `math/theorems/` audit files with assertions and null-controls; `owner_work/PROCESS.md`, `TERMS.md` | kept |
| schema | `CLAUDE.md` (145 lines), `.claude/rules/`, `.claude/skills/` | no "ingest" skill: the procedure was spread over audit-supplied, owner-record, connect-theorems -> written as `.claude/skills/ingest/SKILL.md` |
| index | `INDEX.md` (tools/build_index.py), `records/INDEX_OF_RECORDS_2026_12_05.md` | INDEX.md had 1,344 files and none of 2026-12-10..14 -> regenerated, 1,411 |
| log | `records/HANDOFF_UNIFIED_2026_12_02.md` bullets (append-only) | current |
| start-of-session page | `records/session_status/NEXT_SESSION.md` | last updated 2026-12-09 -> "State on 2026-12-14" added |
| lint | skills memory-audit, dangling-cite, prior-art; `tools/repo_missing_check.py` | memory-audit now also checks the start page and the index |
