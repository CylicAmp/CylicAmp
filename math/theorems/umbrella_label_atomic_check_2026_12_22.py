"""Atomic check: does a source name a public model ID or build identifier?

Claim (one line per source): the source uses the umbrella label "Claude" and
names no specific variant ID (family + version, e.g. "Opus 5.6" or
"claude-opus-5-6") or build identifier.

Pass/Fail per source: Does the source name a specific variant ID? Yes / No.

Sources are the saved records of 2026-12-22 (quotes and note text). Nothing
here reads the web; each record carries its own source URL.

Null-control: the variant predicate must fire on a text that names a variant,
and must not fire on the umbrella-only sentence. The platform docs record is
the positive control: it names variants, so it must answer Yes.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]

# A variant ID: claude-<family>-<digits>, or "<Family> <digits>" as the docs print it.
VARIANT = re.compile(
    r"claude-(opus|sonnet|haiku|fable|mythos)-\d"
    r"|\b(Opus|Sonnet|Haiku|Fable|Mythos)\s+\d",
    re.IGNORECASE,
)

NOTE = ROOT / "records" / "alpo_remark_note_text_2026_12_22.txt"
ZETA = ROOT / "records" / "anthropic_riemann_zeta_quotes_2026_12_22.txt"
DEEPLEARNING = ROOT / "records" / "deeplearning_hurdle_model_quote_2026_12_22.txt"
PLATFORM = ROOT / "records" / "platform_models_overview_quotes_2026_12_22.txt"

UMBRELLA_SOURCES = [
    ("Alpoge note, alpo.ge/remark.pdf", NOTE, "Claude"),
    ("Anthropic zeta-zero post, anthropic.com/news/riemann-zeta", ZETA,
     "unreleased research version of Claude"),
    ("DeepLearning.ai, mathematical-hurdle-falls-to-claude", DEEPLEARNING,
     "unreleased model of Claude"),
]


def read(path):
    text = path.read_text(encoding="utf-8")
    assert text.strip(), f"empty record: {path}"
    return text


# Null-control: the predicate must fire on a variant and stay silent on the label alone.
assert VARIANT.search("claude-opus-5-6"), "predicate misses a variant ID"
assert VARIANT.search("Claude Opus 5.6"), "predicate misses a docs-style variant"
assert VARIANT.search("an unreleased research version of Claude") is None, \
    "predicate fires on the umbrella label"

# The note: 12 uses of "Claude", no variant ID, no Fable.
note = read(NOTE)
assert len(re.findall(r"\bClaude\b", note)) == 12, "note Claude count is not 12"
assert VARIANT.search(note) is None, "note names a variant"
assert "Fable" not in note, "note names Fable"

for name, path, phrase in UMBRELLA_SOURCES:
    text = read(path)
    assert phrase in text, f"{name}: phrase not found: {phrase!r}"
    names_variant = VARIANT.search(text) is not None
    assert not names_variant, f"{name}: names a variant"
    print(f"{name}: umbrella label '{phrase}' -> names a variant ID? No")

# Positive control: the platform docs name variant IDs.
platform = read(PLATFORM)
assert VARIANT.search(platform) is not None, "platform record names no variant"
assert "claude-opus-5-6" in platform, "platform record lacks claude-opus-5-6"
print("Anthropic platform docs, platform.claude.com/docs/en/models/overview: names a variant ID? Yes (positive control)")

# Mutant: adding a variant to the note must flip the answer to Yes.
assert VARIANT.search(note + " claude-opus-5-6") is not None, "mutant not caught"
print("PASS: umbrella-label check; 3 umbrella sources answer No, platform docs answer Yes; null-control and mutant fire as expected")
