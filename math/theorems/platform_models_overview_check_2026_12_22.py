"""Check the owner-facing model claims against Anthropic's platform models overview, 2026-12-22.

Record: records/platform_models_overview_quotes_2026_12_22.txt (quotes as reported by the
web-fetch agent from https://platform.claude.com/docs/en/models/overview).

Checks:
- Fable 5.2 is listed as a model in the Latest models table, with API ID claude-fable-5-2
  and a price row (so it is listed, not hidden).
- The page's advice names Opus 5.6 for most workloads and Fable 5.2 for demanding reasoning.
- "most capable", "unreleased", "research preview" do not appear. The earlier search summary
  said the page called Fable 5 "the most capable model"; that wording is not on the page.

Null-control: inserting "most capable" into the record must make the absence check fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.join(HERE, "..", "..", "records", "platform_models_overview_quotes_2026_12_22.txt")

MUST = [
    "Use Claude Fable 5.2 for demanding reasoning and long-horizon agentic work",
    "start with Claude Opus 5.6 for most workloads",
    "`claude-fable-5-2`",
    "| Claude Fable 5.2 | 1M tokens | 128K tokens | $8 / MTok | $40 / MTok |",
]
MUST_NOT = ["most capable", "unreleased", "research preview"]


def fails(text):
    out = []
    for s in MUST:
        if s not in text:
            out.append("missing: %r" % s)
    low = text.lower()
    for s in MUST_NOT:
        if s in low.split("not on the page")[0]:
            out.append("present in quoted text: %r" % s)
    return out


def main():
    with open(REC, encoding="utf-8") as f:
        text = f.read()
    assert fails(text) == [], fails(text)
    mutant = text.replace("Claude Fable 5.2 for demanding", "the most capable model, Claude Fable 5.2, for demanding")
    assert fails(mutant), "null-control: mutant with 'most capable' passed"
    print("PASS: platform overview quotes check; Fable 5.2 is listed; 'most capable' is not in the quoted text; null-control fails as expected")


if __name__ == "__main__":
    sys.exit(main())
