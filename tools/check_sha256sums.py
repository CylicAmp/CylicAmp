#!/usr/bin/env python3
"""Check files against a SHA256SUMS list (the `sha256sum` format: 64 hex digits, two spaces, path).

    python3 tools/check_sha256sums.py LIST ROOT

Every line is reported MATCH, MISMATCH (with the hash actually found) or MISSING, relative to ROOT. Lines that are not in the
`sha256sum` format are reported BAD LINE. Exit 0 only when every file is present and matches; 1 if any file mismatches or a line
is malformed; 2 if nothing mismatches but some files are missing.

First use: records/sha256sums_p36_p42_as_given_2026_12_10.txt (owner's upload, 2026-12-10, 12 files under p36, p40, p41, p42; the
list arrived without the files).
"""
import hashlib
import pathlib
import re
import sys

LINE = re.compile(r"([0-9a-fA-F]{64}) [ *](.+)")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def check(list_text, root):
    root = pathlib.Path(root)
    out = []
    for raw in list_text.splitlines():
        if not raw.strip():
            continue
        m = LINE.fullmatch(raw.rstrip("\r"))
        if not m:
            out.append(("BAD LINE", raw, None))
            continue
        want, rel = m.group(1).lower(), m.group(2)
        p = root / rel
        if not p.is_file():
            out.append(("MISSING", rel, None))
            continue
        got = sha256(p)
        out.append(("MATCH" if got == want else "MISMATCH", rel, None if got == want else got))
    return out


def exit_code(results):
    kinds = {k for k, _, _ in results}
    if kinds & {"MISMATCH", "BAD LINE"}:
        return 1
    if "MISSING" in kinds:
        return 2
    return 0


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 1
    results = check(pathlib.Path(argv[1]).read_text(), argv[2])
    for kind, rel, got in results:
        print(f"{kind:8}  {rel}" + (f"  (found {got})" if got else ""))
    counts = {k: sum(1 for r in results if r[0] == k) for k in ("MATCH", "MISMATCH", "MISSING", "BAD LINE")}
    print("  ".join(f"{k}: {v}" for k, v in counts.items()))
    return exit_code(results)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
