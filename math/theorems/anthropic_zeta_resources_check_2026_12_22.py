"""Audit the resource table pasted on 2026-12-22 against Anthropic's zeta-zero post.

Record: records/anthropic_zeta_resources_quotes_2026_12_22.txt (quotes as reported by the
web-fetch agent from https://www.anthropic.com/news/riemann-zeta, read in full).

The pasted table presents these figures as Alpöge's Riemann allocation. They are the figures
of the August 2026 zeta-zero post, a different result. Checks:
- 31 million output tokens, 650 ideas, about 60 subagents, 2,400 shell commands, 54 papers,
  13 validators, 2 key-idea agents, 13 supporting, 30 unsuccessful, 2 paper writers: all present
  in the zeta post.
- The subagent split sums to 60, and 2/60 = 3.33%, 58/60 = 96.67% (the pasted percentages).
- "Approximately 36 hours" is not in the post; the post says "a day and a half".
- "EGOR", "SEED", "FARM", "RHIZOM", "SPORE", "IMMUNE", "PHYSARUM", "OPTIMA", "HARVEST",
  "Skill Evolution" are not in the post, so the paste's EGOR column is the paste's own mapping.
- The post says Claude was skeptical at first and that encouragement helped.

Null-control: adding "SEED" to the record must make the EGOR-absence check fail.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.join(HERE, "..", "..", "records", "anthropic_zeta_resources_quotes_2026_12_22.txt")

FIGURES = [
    "31 million output tokens",
    "650 ideas",
    "about 60 Claude subagents",
    "2,400 shell commands",
    "download 54 papers",
    "13 served as validators",
    "two were responsible for developing the key mathematical ideas",
    "13 contributed ideas",
    "30 attempted (but were unable)",
    "the final two helped to write the initial paper",
    "some initial skepticism",
    "messages of encouragement",
]
EGOR_NAMES = ["EGOR", "SEED", "FARM", "RHIZOM", "SPORE", "IMMUNE", "PHYSARUM", "OPTIMA", "HARVEST", "Skill Evolution"]


def fails(text):
    out = []
    for f in FIGURES:
        if f not in text:
            out.append("figure missing: %r" % f)
    if "a day and a half" not in text or "36 hours" in text:
        out.append("hours wording wrong")
    quoted = text.split("Keyword check")[0]
    for n in EGOR_NAMES:
        if re.search(r"\b%s\b" % re.escape(n), quoted):
            out.append("EGOR name in zeta post quotes: %r" % n)
    return out


def main():
    with open(REC, encoding="utf-8") as f:
        text = f.read()
    assert fails(text) == [], fails(text)
    assert 2 + 13 + 30 + 13 + 2 == 60
    assert round(100 * 2 / 60, 2) == 3.33 and round(100 * 58 / 60, 2) == 96.67
    mutant = text.replace("Keyword check", "SEED mapping\nKeyword check").replace(
        "Jarred's input", "SEED: Jarred's input")
    assert fails(mutant), "null-control: mutant with 'SEED' passed"
    print("PASS: zeta post carries the pasted figures; EGOR names and 36 hours are not in the post; sums and percentages check; null-control fails as expected")


if __name__ == "__main__":
    sys.exit(main())
