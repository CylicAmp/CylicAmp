"""Check the terms in the Alpöge note "Remark" against its text, 2026-12-22.

Source: https://alpo.ge/remark.pdf (HTTP 200, application/pdf), fetched through the
web-fetch agent. The PDF bytes did not come through as text, so the text was extracted
locally with pdftotext -layout. Record: records/alpo_remark_note_text_2026_12_22.txt.
Pinned sha256 of the record below; the PDF bytes it came from are 3fc977...cfeb.

Checks (each stated in the owner's terms):
- "Claude" appears 12 times; "Fable", "Opus", "Model 7", "jumped" appear 0 times.
- "sparkled" and the sentence "Claude flew, and danced, and sparkled near that finish line."
  are present (the extract breaks the sentence across two lines; text is normalised first).
- "Claude far outpaced me near the finish line." is present.
- The opening sentence, as OfficeChai quotes it, is present (footnote marker 1 sits in it).
- The footnote "250, 000+ pages" is present.
- The timeline has 20 numbered steps, the last being "20. 11/16/26: GRH."

Null-control: each mutant of the note text must make the check fail, and the unchanged
text must pass.
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.join(HERE, "..", "..", "records", "alpo_remark_note_text_2026_12_22.txt")
TEXT_SHA = "9b4d7b036542308f2b619defd2d7c46ebb401df358da5efc53733b7a5f71c170"


def load_raw(path=REC):
    with open(path, encoding="utf-8") as f:
        return f.read()


def normalise(raw):
    return re.sub(r"\s+", " ", raw)


def check(raw):
    """Return a list of failed checks; empty means the note text passes."""
    fails = []
    txt = normalise(raw)
    low = txt.lower()

    if txt.count("Claude") != 12:
        fails.append("Claude count is not 12: %d" % txt.count("Claude"))
    for absent in ("Fable", "Opus", "Model 7", "jumped"):
        if absent.lower() in low:
            fails.append("%r should be absent" % absent)
    if "sparkled" not in low:
        fails.append("'sparkled' missing")
    if "No, Claude flew, and danced, and sparkled near that finish line." not in txt:
        fails.append("finish-line sentence missing")
    if "Claude far outpaced me near the finish line." not in txt:
        fails.append("'far outpaced' sentence missing")
    if "I believe I have, working with Claude, discovered a proof" not in txt:
        fails.append("opening sentence missing")
    if "250, 000+ pages" not in txt:
        fails.append("250, 000+ footnote missing")

    steps = re.findall(r"^\s+(\d+)\. \d+/\d+/26", raw, flags=re.M)
    if len(steps) != 20:
        fails.append("timeline steps: %d, expected 20" % len(steps))
    if not re.search(r"^\s+20\. 11/16/26: GRH\.", raw, flags=re.M):
        fails.append("last timeline step is not '20. 11/16/26: GRH.'")
    return fails


def mutants(raw):
    """Edits that must each make check() fail."""
    return {
        "sparkled -> jumped": raw.replace("sparkled near", "jumped near"),
        "Claude -> Fable in opening": raw.replace(
            "working with Claude, discovered", "working with Fable, discovered"),
        "adds 'Model 7'": raw + "\nModel 7\n",
        "drops timeline step 20": re.sub(r"^\s+20\. 11/16/26: GRH\.\n", "", raw, flags=re.M),
        "drops 250, 000+ footnote": raw.replace("250, 000+", "250"),
    }


def main():
    with open(REC, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    assert sha == TEXT_SHA, "record sha256 changed: %s" % sha

    raw = load_raw()
    assert check(raw) == [], "unchanged note fails: %r" % check(raw)

    for name, bad in mutants(raw).items():
        assert bad != raw, "mutant did not change text: %s" % name
        assert check(bad), "null-control: mutant passed: %s" % name

    print("PASS: note text checks hold on the record; %d mutants all fail" % len(mutants(raw)))


if __name__ == "__main__":
    sys.exit(main())
