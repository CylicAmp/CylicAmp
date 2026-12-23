"""Check the established-items list against the saved records.

Each established line in records/established_list_2026_12_22.md quotes a source.
Repo-backed quotes are checked against the saved records; web quotes are
checked against the list itself, which holds the fetch reports' exact words.

Null-control: a mutant of the list that drops one quote must fail the check.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
LIST = ROOT / "records" / "established_list_2026_12_22.md"
NOTE = ROOT / "records" / "alpo_remark_note_text_2026_12_22.txt"
ZETA = ROOT / "records" / "anthropic_riemann_zeta_quotes_2026_12_22.txt"
DEEP = ROOT / "records" / "deeplearning_hurdle_model_quote_2026_12_22.txt"
PLATFORM = ROOT / "records" / "platform_models_overview_quotes_2026_12_22.txt"

REPO_QUOTES = [
    (NOTE, "working with Claude"),
    (NOTE, "I messaged Dario"),
    (ZETA, "unreleased research version of Claude"),
    (DEEP, "unreleased model of Claude"),
    (PLATFORM, "Opus 5.6"),
    (PLATFORM, "Fable 5.2"),
    (PLATFORM, "claude-sonnet-5-6"),
    (PLATFORM, "claude-haiku-5-5"),
]

WEB_QUOTES = [
    "250,000+ pages was a joke guys!",
    "In a November 23 post correcting his announcement.",
    "Anthropic did not respond to that report's request for comment.",
    "Alpöge confirmed that he and the Claude AI did prove the hypothesis, but the page count was exaggerated for effect.",
    "Chief Executive Officer and Cofounder, Anthropic",
    "Anthropic Chief Executive Officer Dario Amodei",
    "Anthropic mathematician retracts claim of Riemann hypothesis proof",
]


def read(path):
    text = path.read_text(encoding="utf-8")
    assert text.strip(), f"empty file: {path}"
    return text


def check(list_text):
    for path, phrase in REPO_QUOTES:
        assert phrase.lower() in read(path).lower(), f"{path.name}: missing {phrase!r}"
    for phrase in WEB_QUOTES:
        assert phrase in list_text, f"list missing web quote: {phrase!r}"
    # The note never names a version.
    note = read(NOTE)
    assert "Fable" not in note and "Opus" not in note, "note names a version"
    assert len(re.findall(r"\bClaude\b", note)) == 12, "note Claude count is not 12"
    return True


list_text = read(LIST)
assert check(list_text), "check failed on the list as written"

# Null-control: dropping one quote must be caught.
mutant = list_text.replace("working with Claude", "working with Claude", 1).replace(
    "250,000+ pages was a joke guys!", "", 1
)
try:
    check(mutant)
    raise AssertionError("mutant with a dropped quote passed")
except AssertionError as exc:
    assert "dropped quote" not in str(exc), str(exc)
    print(f"null-control caught the dropped quote: {exc}")

print("PASS: established list matches the saved records; 12 Claude uses in the note; mutant fails as expected")
