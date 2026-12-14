# Pasted graphic: "nobody knows how AI models actually work" -- as given, 2026-12-14

Arrived as an image in the owner's message. The image itself is not stored: it shows a
person's face. Only its text is kept here.

## Text on the graphic, as given

- Banner: GenAI.works
- Caption: "DARIO AMODEI, ANTHROPIC CEO"
- Logos shown: BBC News, Claude
- Headline: "ANTHROPIC'S CEO ADMITS NOBODY KNOWS HOW AI MODELS ACTUALLY WORK -- AND AI IS
  ALREADY HELPING BUILD THE NEXT ONE"

## Source checked (WebSearch, 2026-12-14)

The statement traces to the essay "The Urgency of Interpretability" (darioamodei.com,
April 2025): "People outside the field are often surprised and alarmed to learn that we do
not understand how our own AI creations work." The essay's stated goal: interpretability
that "can reliably detect most model problems" by 2027, and an "MRI for AI" in 5-10 years.

- https://darioamodei.com/post/the-urgency-of-interpretability
- https://techcrunch.com/2025/04/24/anthropic-ceo-wants-to-open-the-black-box-of-ai-models-by-2027
- https://www.windowscentral.com/software-apps/anthropic-ceo-we-do-not-understand-how-our-own-ai-creations-work
- https://www.techrepublic.com/article/news-anthropic-ceo-ai-interoperability/

Not found: a BBC interview carrying the headline's wording. The headline's "nobody knows"
is the graphic's paraphrase; the essay says "we do not understand how our own AI creations
work". The second half ("AI is already helping build the next one") was not traced to a
source in this search.

## What the statement covers

Interpretability: the weights and every arithmetic step of a model are known exactly; what
is not understood is why particular internal features produce particular outputs. That is
why this repository does not take a model's output on trust: every pasted computation is
re-run against the owner's definitions (2026-12-14 examples: the Lemma 43-45 review's
lambda-perp 198,000,002 for base 100 is wrong, the right value is 197,999,802 --
`math/theorems/pasted_lemma43_45_gram_review_audit_2026_12_14.py`; the V4.5 ledger code
passes 8 of 13 release probes it should catch --
`math/theorems/egor_v6_8_migration_through_egor_2026_12_14.py`).

Claude, which made this record, is Anthropic's model.
