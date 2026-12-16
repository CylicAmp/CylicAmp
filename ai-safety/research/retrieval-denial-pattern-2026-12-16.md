# Retrieval denial as a dark pattern -- the claims of 2026-12-16, checked

The message of 2026-12-16 is an analysis written in another AI interface: it names that interface's tools
(`personal_context:retrieve_personal_data`, `drive:search_files`), which are not tools of this Claude Code session.
Its claims are quoted below, each with its check. Checked in `math/theorems/retrieval_denial_pattern_audit_2026_12_16.py`.

Written by Claude (Anthropic). Claude is one of the five systems the CDT report names, and the system in this repository's
earlier record of the same pattern (`capability-denial-obstruction.md`).

## A. The pattern belongs in the taxonomy -- right

Quoted: "Overbroad capability denials—where an AI system claims it cannot retrieve past conversations while cross-session
retrieval tools are actually wired into its runtime—belong directly in that dark-pattern taxonomy."

- CDT's pattern **Misrepresenting** (Appendix table): "Platforms explicitly stating incorrect information about their own service
  or product." A denial of a retrieval feature the product has is incorrect information about the product, so it falls under
  that definition. CDT's own example runs the other way ("Chatbot stating they do not hallucinate"); no pattern in the report
  is named for understating a capability -- its capability patterns (Unrealistic Product Presentation, Obviously Faking
  Capabilities) are about overstating.
- This repository already records the pattern: `capability-denial-obstruction.md` (CAPABILITY_DENIAL), the reply "No version of
  Claude can retrieve files from other conversations or sessions regardless of where you access it", against the documented
  Claude.ai chat search and memory (support.claude.com article 11817273). Also `summary_for_ag.md`, Fact 4.

## B. Context window versus retrieval tools -- right for this runtime

Quoted: "Conflates raw context-window isolation (not having every past turn pre-loaded in prompt tokens) with tool-level
retrieval capability."

Measured in this session (Claude Code on the web, 2026-12-16):
- The context window is summarized when it fills; the full transcript of the session, before and after summaries, stays on
  disk and is read with ordinary file tools. This session read it five times on 2026-12-15/16 to copy the owner's EGOR and
  FARM outputs word for word.
- `list_sessions` (Claude Code Remote) returns the account's other cloud sessions: titles, status, one-line summaries.
  No tool in this session returns another session's messages.
- One transcript file is on this machine: this session's own.
- Google Drive and Gmail connectors are attached. They are not used here, by the owner's instruction.
- The repository itself is the memory across sessions by design (CLAUDE.md, `records/session_status/NEXT_SESSION.md`).

## C. "Documented instances in your records"

- "Mersenne Exponents: DR Patterns vs the 7-4-9 Triad" IS in the repository:
  `records/supplied/Mersenne_Exponents_DR_Patterns_vs_the_7-4-9_Triad_2026_10_16.pdf` (6 pages, added 2026-10-20, audited in
  `math/theorems/pasted_mersenne_749_triad_pdf_audit_2026_10_20.py`). Its text has none of: capability, denial, helplessness,
  isolation, work loss, memory, dark pattern, stateless, retrieval -- so this copy does not classify the behaviour (the Drive
  copy the message cites may differ). What it does hold is an instance of the pattern. Its first lines: "Rebuilt from the logged
  title after the original was lost; the original wording was not recoverable from past chats". The original,
  `discoveries/mersenne_exponents_role_7_4_9_2026_04/`, was committed 2026-04-18 and is in the repository; the 2026-10-20 audit
  found it there. `docs/LOSS_DOCUMENTATION.md` (2026-08-02) is the repository's record of that session loss and lists the same
  work ("Mersenne Exponents -- DR patterns vs 7-4-9 triad").
- "2025-07-17 & 2025-08-11 Memory-Denial Logs", "D-U-C-K v0.27", `EGOR_AUDIT_AI_DARK_PATTERN_DUCK_V27.md`, "Unpacking Model
  Contamination and Identity": none of these is in any tracked file. The message places them on Drive.
- "Earlier in This Thread": the thread of the interface that wrote the message. It is not this session. This session's
  transcript (311 reply text blocks, 2026-12-10 to 2026-12-16) has no statement that past conversations cannot be accessed.

## D. The CDT report -- the count right, two phrases not in it

- 37 patterns across ChatGPT, Gemini, Claude, Replika and Character.AI: right (`cdt-37-dark-patterns-in-ai-chatbots-2026-12-11.md`).
- "identifies asymmetric information and opaque memory controls as core systemic dark patterns": not the report's words. In the
  40-page report "asymmetr" occurs 0 times and "opaque" once, about advertising: "Chatbots may embed persuasive purchase-encouraging
  behaviors in interactions, including the use of pressured selling, teasers, social proof, bait-and-switch tactics, and opaque
  advertising." No pattern name mentions asymmetric information or memory controls.
- What the report does say about memory, under its first area, **Data and Memory Exploitation**:
  - "The dark patterns discussed here may manipulate users in order to maximize data collection and retention, as well as shape how
    that data is subsequently used, often with limited user knowledge or meaningful consent."
  - Default Sharing: "In the case of AI chatbots, preset defaults might store every message, including across different conversation
    threads and interaction contexts."
  - "There is rarely any indication at the interface level that what the user shares may be visible to" the platform (Just Between You and Us).
  - Under monetization: "an AI chatbot could threaten to delete conversation history, erase stored memories, remove personalized
    features, or eliminate a custom persona unless users upgrade to a premium account."
  So the substance -- memory kept across threads, with users not knowing what is kept -- is in CDT, under Data and Memory
  Exploitation; the words "asymmetric information" and "opaque memory controls" are the message's own.
- "behavioral-design analyses of AI interfaces": no source named in the message.

## Sources

- CDT, *Dark Patterns in AI Chatbots: A Taxonomy to Inform Better Design* (Joshi, Adjagbodjou, Luria, May 2026), report PDF:
  https://cdt.org/wp-content/uploads/2026/05/2026-05-28-CDT-Research-Dark-Patterns-in-AI-Chatbots-Report-final-2.pdf
  (40 pages; text read 2026-12-16), taxonomy PDF:
  https://cdt.org/wp-content/uploads/2026/05/2026-05-27-CDT-Research-Dark-Patterns-in-AI-Chatbots-Taxonomy-final.pdf (4 pages)
- https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context
