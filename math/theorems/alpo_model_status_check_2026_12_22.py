"""Check the claim "he was using an unreleased model, not available to the public", 2026-12-22.

What is checked:
- The Alpöge note "Remark" (records/alpo_remark_note_text_2026_12_22.txt) never uses
  "unreleased", "release" or "released". Its only "public" is "did not comment so publicly",
  about a Stepanov point, not about any model. So the note does not state the model's status.
- DeepLearning.ai (records/deeplearning_hurdle_model_quote_2026_12_22.txt, as reported by the
  web-fetch agent) says "using an unreleased model of Claude." It gives no model name and does
  not say in so many words that the model is not publicly available. That reading is the
  checker's inference from "unreleased".

Null-control: adding "unreleased" to the note text must make the note check fail.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NOTE = os.path.join(HERE, "..", "..", "records", "alpo_remark_note_text_2026_12_22.txt")
DL = os.path.join(HERE, "..", "..", "records", "deeplearning_hurdle_model_quote_2026_12_22.txt")

DL_SENTENCE = ("On November 20, Levent Alpöge, a mathematician who is part of the technical staff "
               "at Anthropic, claimed to prove the Riemann Hypothesis using an unreleased model of Claude.")


def norm(s):
    return re.sub(r"\s+", " ", s)


def note_fails(raw):
    txt = norm(raw).lower()
    fails = []
    for w in ("unreleased", "release"):
        if w in txt:
            fails.append("note contains %r" % w)
    return fails


def main():
    with open(NOTE, encoding="utf-8") as f:
        note = f.read()
    with open(DL, encoding="utf-8") as f:
        dl = f.read()

    assert note_fails(note) == [], "note check fails on the record: %r" % note_fails(note)
    assert DL_SENTENCE in norm(dl), "DeepLearning.ai sentence not in record"
    assert "unreleased" in DL_SENTENCE and "Fable" not in dl and "Opus" not in dl
    assert note_fails(note + "\nThe model was unreleased.\n"), "null-control: mutant passed"

    print("PASS: note does not state the model's status; DeepLearning.ai says 'unreleased model of Claude'; null-control fails as expected")


if __name__ == "__main__":
    sys.exit(main())
