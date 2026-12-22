# Umbrella label check, one claim per source (2026-12-22)

Claim: the source uses the umbrella label "Claude" and names no specific public model ID or build identifier.

Pass/Fail: Does the source name a specific variant ID? Yes / No.

Check: `math/theorems/umbrella_label_atomic_check_2026_12_22.py` (passed on 2026-12-22).

Source 1: Alpöge note, alpo.ge/remark.pdf
- Quote: "working with Claude" (the word "Claude" appears 12 times in the saved text).
- Names a variant ID? No.
- Saved text: `records/alpo_remark_note_text_2026_12_22.txt`.

Source 2: Anthropic zeta-zero post, anthropic.com/news/riemann-zeta
- Quote: "An unreleased research version of Claude".
- Names a variant ID? No.
- Saved quotes: `records/anthropic_riemann_zeta_quotes_2026_12_22.txt`.

Source 3: DeepLearning.ai, deeplearning.ai/the-batch/mathematical-hurdle-falls-to-claude/
- Quote: "an unreleased model of Claude" (read through the fetch agent on 2026-12-22).
- Names a variant ID? No.
- Saved quote: `records/deeplearning_hurdle_model_quote_2026_12_22.txt`.

Positive control: Anthropic platform docs, platform.claude.com/docs/en/models/overview
- Names "Claude Opus 5.6", "Claude Fable 5.2", "Claude Sonnet 5.6", and "Claude Haiku 5.5" with API IDs.
- Names a variant ID? Yes.
- Saved quotes: `records/platform_models_overview_quotes_2026_12_22.txt`.

Not in these claim lines: motives, analogies, employment facts, and any source not listed here.
