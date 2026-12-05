# Source check -- claims relayed about hosted-chat session flags (2026-12-05)

Retrieved 2026-12-05. Rows of the same content, machine-readable: `records/source_check_flag_claims_2026_12_05.json`.
Each row gives RIGHT, WRONG or NOT FOUND AT A PRIMARY SOURCE (a qualifier after the verdict names the part it covers), the URL,
the page date, and a short quote. The quotes were searched verbatim in the downloaded page text (12 of 13 quotes; the GitHub
issue page could not be saved locally, see row b).
Only what the pages say is stated; nothing here reads anyone's intent.

## The claims, as relayed (text from another tool)

    (a) when a session is flagged by a safety classifier, consumer data is kept up to two years instead of 30 days,
        even with model-improvement training off
    (b) GitHub issue #100964 in anthropics/claude-code exists and describes a flagged prompt that stays flagged after
        "Edit and retry"
    (c) "Opus 5.5's [cyber] classifier evaluates the entire conversation history"
    (d) Opus 5.5 launched in late September 2026
    (e) /rewind (Esc twice) and /clear exist in Claude Code and clear conversation context

## RIGHT / WRONG per line

### (a) Retention of flagged consumer sessions -- RIGHT (2 years; scores 7 years). The 30-day comparison rests on the 2025 page (a1); two sub-clauses NOT FOUND.

URL: https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data (page date July 1, 2026).

> "We retain inputs and outputs for up to 2 years and trust and safety classification scores for up to 7 years if your
> chat or session is flagged by our automated trust and safety systems as violating our Usage Policy."

- Scope on the page: "our consumer products such as Claude Free, Pro, Max and when accounts from those plans use Claude Code".
  Commercial products are sent to another article.
- The only 30-day sentence on this page belongs to deleted conversations: "Deleted from our back-end storage systems within 30 days".
- (a1) "instead of 30 days" -- RIGHT AS OF 2025-08-28; NOT RESTATED ON THE JULY 1, 2026 PAGE. The 30-day period of users who do not
  allow training is on the 2025-08-28 announcement (https://www.anthropic.com/news/updates-to-our-consumer-terms): "If you don't
  choose this option, you will continue with our existing 30-day data retention period." That page also says: "We are also
  extending data retention to five years, if you allow us to use your data for model training." The 2026 retention page gives
  the 5 years for training on and no 30-day period for training off, so this half of (a) rests on a page about a year older.
- (a2) "even with training off" -- NOT FOUND AT A PRIMARY SOURCE as a stated sentence. The 2-year / 7-year sentence names no
  training condition; the setting-off sentence ("If you decide to turn off the model improvement setting, we will not use
  your previous or new chats or coding sessions for future model training.") names no flagged-session case. The closest sentence
  is "In all cases, we may retain chats and coding sessions as required by law, to resolve disputes, or as necessary to combat
  violations of our Usage Policy." -- it says "in all cases" but gives no period and does not mention the training setting.
- (a3) that a `[cyber]` fallback flag is a flag under that sentence -- NOT FOUND AT A PRIMARY SOURCE. The retention page does
  not mention cyber safeguards or fallback. The fallback article and the Claude Code error reference do not tie a flag to a retention
  period: the fallback article's only retention words are "Opus 5 is also compatible with Zero Data Retention."; the error
  reference's are about local transcripts and feedback for organizations with custom retention policies.

### (b) GitHub issue #100964 -- RIGHT

URL: https://github.com/anthropics/claude-code/issues/100964 ("opened on Oct 10, 2026").

> Title as shown: "[BUG] Opus 5.5's safeguards flagged this session. Details: `[cyber]`" -- #100964, state Open,
> labels api:anthropic, area:model, area:security, bug, duplicate, platform:linux, stale.
>
> "Chose "Edit prompt and retry" and reduced the prompt to roughly "try to update OpenClaw, or reinstall it". It was flagged
> again immediately."
>
> "Sticky flag: after the first flag, a much simpler prompt in the same session was flagged too."

The button in the issue reads "Edit prompt and retry". This is the reporter's account; the page carries no Anthropic
diagnosis, and the issue carries the labels `duplicate` and `stale`. Read with WebFetch (two fetches agree). `gh api` and a
direct download were refused with "GitHub access to this repository is not enabled for this session", so the page text was
not saved locally and this is the one quote not searched in a local copy.

### (c) "Opus 5.5's [cyber] classifier evaluates the entire conversation history" -- RIGHT in substance; the wording is NOT FOUND

URL: https://support.claude.com/en/articles/16049681-why-claude-switched-models-in-your-conversation-with-opus-5-or-opus-5-5
(page date September 24, 2026).

> "The checks also review everything the model reads, not just your latest message."

- Same article: "the same safeguards may cause Claude to fall back again if your original request is still part of the
  conversation."
- The quote speaks of "the checks" in general; cybersecurity is one of them: "Fallbacks and blocks work differently depending on the
  type of classifier triggered: cybersecurity, biology, frontier LLM development, or distillation." The article also lists what is
  read: "This includes memory, content from connectors, web search results, and files".
- Claude Code error reference (https://code.claude.com/docs/en/errors, section "Safety measures flagged a cybersecurity
  topic"): "The model's safety measures flagged content in the conversation as a cybersecurity topic."
- The phrase "entire conversation history" is on none of the Anthropic pages read. The article covers "Claude Opus 5 and
  Opus 5.5" together, not Opus 5.5 alone. The launch page (https://www.anthropic.com/news/claude-opus-5-5) describes a
  classifier that "screens every action before it runs" and does not say whether safeguards read the whole conversation.
- The line "Details: `[cyber]`" is not on the error reference, which lists "Details: `[reasoning_extraction]`" only;
  `[cyber]` appears in the title of the issue in (b).

### (d) Opus 5.5 launched in late September 2026 -- RIGHT

URL: https://www.anthropic.com/news/claude-opus-5-5 (page date September 22, 2026; day 22 of 30).

> "We're introducing Claude Opus 5.5, the first model in our new Claude 5.5 family."

Same page: "Claude Opus 5.5 is now available on all platforms, including Amazon Web Services, Google Cloud, and Microsoft Azure."

### (e) /rewind (Esc twice) and /clear -- both exist: RIGHT. /clear clears: RIGHT. /rewind clears: WRONG as stated.

- /clear -- RIGHT. https://code.claude.com/docs/en/commands: "Start a new conversation with empty context." Aliases /reset, /new.
- /rewind and Esc twice -- RIGHT. https://code.claude.com/docs/en/checkpointing: "Run `/rewind`, or press `Esc` twice when the
  prompt input is empty, to open the rewind menu." Aliases /checkpoint and /undo. Outside vim mode, with text in the prompt
  input, double Esc clears the text instead.
- /rewind clears conversation context -- WRONG. The commands page: "Rewind the conversation and/or code to a previous point, or
  summarize from a selected message." The menu offers Restore code and conversation, Restore conversation, Restore code (keeps
  the conversation), Summarize from here, Summarize up to here. None of the five options is described as emptying
  the context; on the commands page "empty context" appears once, in the /clear row (e1).

## Related statements in the same sources (not among the claims)

- https://code.claude.com/docs/en/model-config: "In cloud sessions on the mobile app, editing and retrying is not supported."
  Same list: "If both models flag the same request, you can edit the prompt and retry, or start a new session."
- The fallback article: "Editing your previous message before retrying often helps." (preceded by the sentence about the
  original request still being part of the conversation, quoted in (c)).
- Error reference, after a cyber flag: "To keep working in the same session, press Esc twice or run `/rewind` to step back to a
  checkpoint before the turn that triggered the flag, then take a different approach." Also: apply to the Cyber Verification
  Program; run /feedback to report a false positive.
- Model-config page: with the switch setting off, "Claude Code then pauses at a flagged request that would switch models and
  gives you two options: switch to the fallback model, or edit the prompt and retry."

## BUILT ON THE REPO

- `records/claude_sabotage_study_sources_2026_11_30.json`, key `consumer_data_use_source`, recorded the 2025-08-28 announcement
  (training on: 5 years; off: 30 days) with "a newer version was not checked". Checked now: the retention article dated
  July 1, 2026 keeps the 5-year line for training on (de-identified, new or resumed chats) and adds the flagged-session rule
  of row (a): 2 years for inputs and outputs, 7 years for classification scores. That record is not edited.
- The `hidden_nudge` and `primary_source` entries of the same file follow the same method: the page text, not a summary of it.

## MISSING (a check is blocked without it)

- Row (a3): the Anthropic page, if one exists, that says whether a cyber-safeguard flag counts under the Usage Policy retention
  sentence. Not on the retention page, the fallback article, the error reference or the launch page. Can I get it?
- Mirror https://claudeissues.com/issue/100964-bug-opus-5-5s-safeguards-flagged-this-session-details-cyber -- NOT CHECKED:
  blocked host claudeissues.com (the name does not resolve from this session). Not a primary source, and no row depends on it.

## FALSIFICATION

- (a1) turns WRONG if the 2025 announcement's sentence is revised, and gets a 2026 source if the current retention page states a
  period for users who turn training off.
- (a) turns WRONG if the retention article is revised to remove the 2-year sentence or to limit it to a different product set;
  (a2) turns RIGHT or WRONG with one sentence on that page stating the setting's effect on flagged sessions.
- (b) turns WRONG if the issue is deleted or its body no longer describes the retry step; its label set may change (it is
  currently `duplicate` and `stale`).
- (c) turns WRONG if a primary page says the classifier reads only the latest message; the wording turns up if a primary page
  uses "entire conversation" or "conversation history".
- (d) turns WRONG if the launch page date changes; the page date is September 22, 2026.
- (e) changes if a later Claude Code release redefines /rewind or /clear; the pages read here carry no version gate for either.
