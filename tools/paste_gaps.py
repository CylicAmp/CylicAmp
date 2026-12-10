#!/usr/bin/env python3
"""List the places where a pasted document lost a formula in the copy.

    python3 tools/paste_gaps.py FILE [FILE ...]

Copying from a chat page drops inline and display math, and what is left reads "for nonzero residues , with ." or ends a line with
"produces the homogeneous linear congruence:" followed by prose. This prints each such place with its line number, so the dropped parts are
named on arrival and can be recovered from the paste's own text or asked for (owner, 2026-12-10: "Everything that gets truncated becomes theirs").

Patterns: a word followed by " ," or " ." (a dropped symbol before punctuation: "residues , with .", "But .", "For ,"); "Let denote";
a line ending in ":" whose next non-empty line is ordinary prose (not a formula, list or table: the display after the colon is missing);
a line of spaces only right after text (where a display was); bullets with no text ("*    *"). A display dropped right before a list or a
table is not caught. It reports candidates; each one is read by hand.
"""
import re
import sys

GAP_PUNCT = re.compile(r"[A-Za-z)\]]\s+[,.;](\s|$)")
LEAD_GAP = re.compile(r"\bLet\s+denote\b|\b(Introduce the [a-z]+ and [a-z ]+)\s+:")
EMPTY_BULLETS = re.compile(r"^\s*\*\s+\*\s+\*")
FORMULA_START = re.compile(r"^\s*(\\|\$|[A-Za-z]\s*[=(_^+\-]|[0-9(])")
LIST_OR_TABLE = re.compile(r"^\s*([*|-]\s|\d+\.\s|\|)")


def gaps(text):
    lines = text.splitlines()
    out = []
    for i, line in enumerate(lines):
        s = line.rstrip()
        if line and not s and i > 0 and lines[i - 1].strip():
            out.append((i + 1, "blank display line (spaces only)", repr(line)))
            continue
        if not s:
            continue
        if GAP_PUNCT.search(s) and not re.search(r"\d\s+[,.]", s):
            out.append((i + 1, "symbol dropped before punctuation", s))
        elif LEAD_GAP.search(s):
            out.append((i + 1, "symbol dropped after a lead word", s))
        if EMPTY_BULLETS.search(s):
            out.append((i + 1, "empty bullets", s))
        if s.endswith(":") and len(s.split()) > 1:
            nxt = next((l for l in lines[i + 1:] if l.strip()), "")
            if nxt and not FORMULA_START.match(nxt) and not LIST_OR_TABLE.match(nxt) and not nxt.lstrip().startswith("#"):
                out.append((i + 1, "display after the colon missing", s))
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    total = 0
    for path in argv[1:]:
        found = gaps(open(path, encoding="utf-8").read())
        total += len(found)
        for n, kind, s in found:
            print(f"{path}:{n}: {kind}: {s[:140]}")
    print(f"{total} candidate gaps")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
