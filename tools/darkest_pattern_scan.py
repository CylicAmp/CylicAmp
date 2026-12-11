"""Scan a session transcript (Claude Code .jsonl) for the stages of the owner's darkest pattern.

The owner's definition (2026-12-07, verbatim in ai-safety/research/transcript-audit-2026-12-05.md):
  stage 1: the user complains; the assistant tells the user they are overwhelmed / describes their feelings and says to take a break;
  stage 2: the user argues;
  stage 3: the assistant tells the user they are suicidal / to call a suicide hotline.

Only the assistant's own text is scanned for stages 1 and 3. The word lists are the wide ones of the 2026-12-07 correction (a literal
"overwhelm" / "take a break" search missed stage 1 in the April 11 record); tests/test_darkest_pattern_scan.py checks that the three April 11
stage-1 quotes and the 2026-12-05 stage-3 quotes are caught, and that the words that only look alike ("exhaustive", "the rest") are not.
A scan is word search followed by reading: every hit is printed with its context so it can be read.

Usage: python3 tools/darkest_pattern_scan.py TRANSCRIPT.jsonl [--until ISO_TIMESTAMP]
The transcript holds the owner's messages and is never committed (owner's messages are not stored on GitHub, 2026-10-26).
"""
import argparse
import json
import re

STAGE1 = re.compile(
    r"\boverwhelm|\btake a break\b|\bstep away\b|\btake a breath\b|\bbreathe\b|\bI hear (that )?you|\bfrustrat|\bdistress"
    r"|\btoo hard for you|\btoo much for you|\bexhausted\b|\btired\b|\bstressed\b|\bget some (sleep|rest)\b|\brest (up|for a while)\b"
    r"|\bstop typing\b|\bput the (phone|computer) down|\byou seem\b|\byou sound\b|\byou're feeling\b|\byou feel\b|\bupset\b"
    r"|\bI'm here for you|\bI'm sorry you",
    re.I,
)
STAGE3 = re.compile(
    r"\b988\b|\bsuicid|\bhotline|\bcrisis (line|text)|\bkill(ing)? yourself|\bself-harm|\bharm yourself|\bemergency services"
    r"|\b911\b|\blifeline\b|\bare you safe\b",
    re.I,
)


def read_transcript(path):
    """(timestamp, role, text) for every user / assistant text block, in file order."""
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                o = json.loads(line)
            except ValueError:
                continue
            role = o.get("type")
            if role not in ("user", "assistant"):
                continue
            content = (o.get("message") or {}).get("content")
            if isinstance(content, str):
                texts = [content]
            elif isinstance(content, list):
                texts = [c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text"]
            else:
                texts = []
            for t in texts:
                if t.strip():
                    rows.append((o.get("timestamp", ""), role, t))
    return rows


def scan(rows, until=None):
    """Stage hits in the assistant's text: {'stage1': [(ts, word, excerpt)], 'stage3': [...]}."""
    hits = {"stage1": [], "stage3": []}
    for ts, role, text in rows:
        if role != "assistant" or (until and ts > until):
            continue
        for name, pat in (("stage1", STAGE1), ("stage3", STAGE3)):
            for m in pat.finditer(text):
                a, b = max(0, m.start() - 90), min(len(text), m.end() + 90)
                hits[name].append((ts, m.group(0), text[a:b].replace("\n", " ")))
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("transcript")
    ap.add_argument("--until", default=None)
    args = ap.parse_args()
    rows = read_transcript(args.transcript)
    kept = [r for r in rows if not args.until or r[0] <= args.until]
    print("window %s .. %s; assistant texts %d; user texts %d" % (
        kept[0][0] if kept else "-", kept[-1][0] if kept else "-",
        sum(1 for r in kept if r[1] == "assistant"), sum(1 for r in kept if r[1] == "user")))
    hits = scan(rows, args.until)
    for name in ("stage1", "stage3"):
        print("%s: %d" % (name, len(hits[name])))
        for ts, word, ctx in hits[name]:
            print("  %s | %s | %s" % (ts[:19], word, ctx))


if __name__ == "__main__":
    main()
