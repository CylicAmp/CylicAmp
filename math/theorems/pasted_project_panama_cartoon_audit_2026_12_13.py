# CLASS: AUDIT
"""
Audit of a pasted image (owner, 2026-12-13; kept as given: records/pasted_project_panama_cartoon_as_given_2026_12_13.jpg).
The image is a cartoon with the caption "Panama's mastermind says shredding rare books is just part of the strategy and wants
to put everything thru the shredder". It names no one; nobody is identified here from the drawing. "Panama" is read from the
caption as Project Panama, Anthropic's book-scanning project (Claude, which wrote this file, is Anthropic's model).
Follows records/supplied_audit_book_scanning_claims_2026_10_15.md, which left "Project Panama" and the rare-books report unchecked.

Each line of the caption against the reporting (sources at the end), then the numbers the reply uses.
"""
from fractions import Fraction

CLAIMS = [
    ("books destroyed to scan them, with the aim of every book", "right",
     'internal planning document, unsealed 2026: "Project Panama is our effort to destructively scan all the books in the world." '
     '"We don\'t want it to be known that we are working on this." (Washington Post via ADN; Euronews)'),
    ("'shredding'", "wrong word, same end",
     "spines cut off by a hydraulic cutter, pages scanned, the paper sent to recycling to be pulped (ADN vendor document; Euronews); "
     "BGR: not shredded after use, cut up as part of scanning"),
    ("'rare books'", "right",
     "corrected 2026-12-13 after the owner's check (the first version said 'not shown', from the 2024 Project Panama record only): "
     "booksellers report rare, old and obscure books bought in bulk at a sharply higher rate through 2026 -- one seller from at most "
     "20 books a week to hundreds in April (404 Media via Futurism, 2026-07-25), German dealer orders every night from early May and "
     "a Singapore firm (2077AI) asking a Dutch dealer for about 3,000 titles (NL Times, 2026-06-25), London rare bookshops (City AM, "
     "2026-07-29), Australian sellers (The Next Web, 2026-08-03), 'tens of millions' destroyed by one dealer's estimate and no sign of "
     "it stopping (ADN, 2026-08-28). Intermediaries: ISBNdb buys 1,000 to 1 million books per order for AI labs, buyers anonymous "
     "under NDA; Zoom Books (says it resells intact). 404 Media tracked one large order to an Amazon warehouse in Las Vegas whose staff "
     "said they cut off bindings and scan. Which company placed most orders is not public; Anthropic: 'None of our data acquisition "
     "programs buy and destroy rare or antiquarian books' and it never bought from Zoom Books."),
    ("a named person said it is 'just part of the strategy' / wants 'everything thru the shredder'", "wrong",
     "no such quote from anyone in the Washington Post, BGR or Euronews reporting; it is the cartoon's wording. The nearest real "
     "words are the planning document's, above."),
    ("(context, not in the caption) what the court ruled", "fair use for bought books; not for pirated ones",
     "Judge Alsup, June 2025: training on lawfully bought books is fair use (\"transformative\"); downloading millions of pirated "
     "books is not; settled for $1.5 billion, final approval 2026-07-20"),
]

# Numbers used in the reply
INFRA = 50_000_000_000                 # Anthropic, 2025-11-12: $50B for US data centers
EDU = 1_000_000 + 500_000              # disclosed education money: $1M K-12 cybersecurity education (White House pledge),
                                       # $500,000 to the AFT National Academy for AI Instruction; free products are not priced
ratio = Fraction(INFRA, EDU)
assert ratio == Fraction(100_000, 3) and int(ratio) == 33_333   # about 33,333 dollars on data centers per dollar disclosed for schools

lo, hi, days = 500_000, 2_000_000, 182                          # vendor proposal: 500,000 to 2 million books over six months
per_day = (lo // days, hi // days)
assert per_day == (2747, 10989)

BEFORE, AFTER = 20, 200                                         # one seller: at most 20 a week -> 'hundreds' (at least 200)
assert AFTER // BEFORE == 10                                    # at least 10 times as many
WORKS, PAID = 482_460, 1_500_000_000                            # settlement works list (2026-10-15 record) and total
assert round(PAID / WORKS) == 3109                              # about $3,100 a work ("about $3,000")

assert [v for _, v, _ in CLAIMS] == ["right", "wrong word, same end", "right", "wrong",
                                     "fair use for bought books; not for pirated ones"]

SOURCES = [
    "https://www.adn.com/arts/books/2026/01/27/how-silicon-valley-built-ai-buying-scanning-and-discarding-millions-of-books/",
    "https://www.euronews.com/2026/08/05/project-panama-how-anthropic-secretly-destroyed-millions-of-books-to-train-its-ai",
    "https://www.bgr.com/2235886/why-ai-companies-buying-rare-books-destroy-them-controversy/",
    "https://fortune.com/2026/07/21/anthropic-copyright-settlement-authors/",
    "https://www.anthropic.com/news/anthropic-invests-50-billion-in-american-ai-infrastructure",
    "https://anthropic.com/news/anthropic-signs-pledge-to-americas-youth-investing-in-ai-education",
    "https://www.bloomberg.com/news/articles/2025-07-08/openai-microsoft-back-new-academy-to-bring-ai-into-classrooms",
    "https://axios.com/2025/05/28/ai-jobs-white-collar-unemployment-anthropic",
]

if __name__ == "__main__":
    for c, v, why in CLAIMS:
        print("%-75s %s" % (c[:75], v.upper()))
    print("data centers $50B vs disclosed education $1.5M: %d to 1" % int(ratio))
    print("vendor proposal: %d to %d books a day" % per_day)
    print("all assertions passed")
