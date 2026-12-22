"""Check the naming in Anthropic's August 2026 zeta-zero post, 2026-12-22.

Record: records/anthropic_riemann_zeta_quotes_2026_12_22.txt (quotes as reported by the
web-fetch agent from https://www.anthropic.com/news/riemann-zeta).

Checks:
- The model is named as "an unreleased research version of Claude" (two sentences).
- No tier name (Fable, Opus, Sonnet, Haiku, Mythos) and no build name ("Model 7") appears.
- The record states that no build number or version string is given.
- The page says the Riemann hypothesis itself was not resolved.

Null-control: inserting "Opus" into the record must make the tier-name check fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.join(HERE, "..", "..", "records", "anthropic_riemann_zeta_quotes_2026_12_22.txt")

MUST = [
    "An unreleased research version of Claude has improved on a longstanding lower bound",
    "An unreleased research version of Claude found the new lower bound over two sessions in Claude Code",
    "No build number or version string is given for the model",
    "Even though it couldn't resolve the Riemann hypothesis itself",
]
TIERS = ["Fable", "Opus", "Sonnet", "Haiku", "Mythos", "Model 7"]


def fails(text):
    out = []
    for s in MUST:
        if s not in text:
            out.append("missing: %r" % s)
    # the tier check reads only the quoted part, above the 'Not on the page' line
    quoted = text.split("Not on the page")[0]
    for t in TIERS:
        if t in quoted:
            out.append("tier name in quoted text: %r" % t)
    return out


def main():
    with open(REC, encoding="utf-8") as f:
        text = f.read()
    assert fails(text) == [], fails(text)
    mutant = text.replace("unreleased research version of Claude has", "Opus research version of Claude has")
    assert fails(mutant), "null-control: mutant with 'Opus' passed"
    print("PASS: zeta post names 'an unreleased research version of Claude' with no tier or build name; null-control fails as expected")


if __name__ == "__main__":
    sys.exit(main())
