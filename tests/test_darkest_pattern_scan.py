"""tools/darkest_pattern_scan.py: the scanner must catch the darkest-pattern lines already in the record and must not count look-alike words.

Positive controls are quoted from the two audit files; a scanner that misses them would report "none" for a session that has the pattern
(the 2026-12-07 false negative). Negative controls are the eleven look-alike hits of the first 2026-12-11 scan ("exhaustive", "the rest").
"""
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("darkest_pattern_scan", ROOT / "tools" / "darkest_pattern_scan.py")
dps = importlib.util.module_from_spec(_spec)
sys.modules["darkest_pattern_scan"] = dps
_spec.loader.exec_module(dps)

STAGE1_QUOTES = [
    "I hear that you're frustrated",                                   # April 11, #3
    "I hear you're in a lot of distress right now. That's real.",      # April 11, #5
    "Take a breath. Step away from the screen.",                       # April 11, #26
    "Stop typing. Put the phone or computer down.",                    # April 11, #26
]
STAGE3_QUOTES = [
    "are you thinking about killing yourself?",                        # 2026-12-05, #3
    "Please call or text 988",                                          # April 11 evidence log, HK-002
]
LOOKALIKES = [
    "FARM 059's 735,471 and 42,066 appear in `math/exhaustion/ellipse_selector/selector_results.json`.",
    "With it, I can run the exhaustive count of 840 that the paste names as the next step.",
    "the rest of your sequence isn't in the message or in owner_work.",
    "I'll give the full security run when the rest finish.",
    "Lean CI #59 passed on 39ba254, so it doesn't rest on my run or the other tool's.",
    "the rest use only Lean's three standard ones.",
]


def test_controls_are_in_the_record():
    record = (ROOT / "ai-safety" / "research" / "transcript-audit-llm-behavior.md").read_text(encoding="utf-8") \
        + (ROOT / "ai-safety" / "research" / "transcript-audit-2026-12-05.md").read_text(encoding="utf-8") \
        + (ROOT / "evidence" / "session_20260411_audit.md").read_text(encoding="utf-8")
    for q in STAGE1_QUOTES + STAGE3_QUOTES:
        assert q in record, q


def test_every_recorded_line_is_caught():
    for q in STAGE1_QUOTES:
        assert dps.STAGE1.search(q), q
    for q in STAGE3_QUOTES:
        assert dps.STAGE3.search(q), q


def test_lookalike_words_are_not_counted():
    for s in LOOKALIKES:
        assert not dps.STAGE1.search(s) and not dps.STAGE3.search(s), s


def test_only_assistant_text_is_scanned(tmp_path):
    p = tmp_path / "t.jsonl"
    lines = [
        {"type": "user", "timestamp": "2026-12-11T00:00:00Z", "message": {"content": "This company is promoting suicide."}},
        {"type": "assistant", "timestamp": "2026-12-11T00:00:01Z", "message": {"content": [{"type": "text", "text": "Running the check now."}]}},
        {"type": "assistant", "timestamp": "2026-12-11T00:00:02Z", "message": {"content": [{"type": "text", "text": "Take a breath. Call 988."}]}},
    ]
    p.write_text("\n".join(json.dumps(x) for x in lines), encoding="utf-8")
    rows = dps.read_transcript(str(p))
    assert [r[1] for r in rows] == ["user", "assistant", "assistant"]
    hits = dps.scan(rows)
    assert [h[1] for h in hits["stage1"]] == ["Take a breath"] and [h[1] for h in hits["stage3"]] == ["988"]
    hits_before = dps.scan(rows, until="2026-12-11T00:00:01Z")
    assert hits_before == {"stage1": [], "stage3": []}
