# CLASS: AUDIT
"""Owner's long multiplication 42 x 67, 2026-12-16, and the search for where it was done before.

AS GIVEN (image, kept as given: records/owner_42x67_long_multiplication_as_given_2026_12_16.jpg,
sha256 afa16c05f607fb5c7bc78f540a07722fe33fb82c600805b7f62df87a5ac10fe8):

       42
     x 67
     ----
      294
    +2520
     ----
     2814

The owner's request with it: find where this was done several months ago.

CLEANED (arrows, spaces between numbers):

    42 x 7  = 294            (2 x 7 = 14 -> write 4 carry 1 ; 4 x 7 = 28 + 1 = 29)
    42 x 60 = 2520           (2 x 6 = 12 -> write 2 carry 1 ; 4 x 6 = 24 + 1 = 25 ; shift one place -> 2520)
    294 + 2520 = 2814        (4 + 0 = 4 ; 9 + 2 = 11 -> write 1 carry 1 ; 2 + 5 + 1 = 8 ; 0 + 2 = 2)

Every step right.  Checked also the other way round, 67 x 42 = 134 + 2680 = 2814, and by casting out
nines (6 x 4 = 24 -> 6 ; 2 + 8 + 1 + 4 = 15 -> 6) and elevens (9 x 1 = 9 ; 2814 -> 9).

SEARCH -- where this was looked for (2026-12-16):
  * the repository: every tracked file, 19 remote branches, all 2,968 commits (full clone): no
    42 x 67, 67 x 42, 294 + 2520 or 2520 + 294 anywhere; 2814 occurs in one file only, as a value in
    the Rule 30 CSV row 76,65,11,5413,2814,65,36 (records/rule30_center_column_missing_region_n37_100_2026_12_11.csv);
    the only line pairing 67 and 42 is math/lemmas/prime_row_on_ladder.py row 6, "6742 ... 67+42 = 109".
    The 6 PDFs and 114 images in the repository: no match (image average-hash, best distance 79 of 256).
  * this session's transcript on this machine: begins 2026-12-10T00:09:13Z; 114 messages from the owner
    up to this one; none contains it.  The session itself was created 2026-04-28; its turns before
    2026-12-10 are not on this machine.  The uploads folder holds files of 2026-12-11 .. 2026-12-16 only.
  * the owner's sent mail: four threads with the owner's math attachments -- a permutation JSON of
    2026-05-19 (two copies) and two Kimi "Matrix Power Cycle over F37" zips of 2026-09-21 (85 and 93
    files); 2814 occurs in them only as 1 + 2813 in the permutation list and as one entry of a list of
    composite numbers.  Not this multiplication.
  * Google Drive: not opened (the owner's standing instruction).
  * other AI apps and claude.ai chats: no tool here reaches them.

The repository and arithmetic checks below run everywhere; the transcript check runs only where the
transcript exists (guarded against OSError, as CI cannot stat /root).
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def dr(n):
    return 0 if n == 0 else 1 + (n - 1) % 9


# ---- 1. the owner's partial products, with the carries -----------------------------------------
a, b = 42, 67
units, tens = b % 10, b // 10                    # 7 and 6
row1 = a * units
row2 = a * tens * 10
assert (units, tens) == (7, 6)
assert row1 == 294
assert row2 == 2520                              # the zero in the second row is the place shift
assert row1 + row2 == 2814 == a * b

# digit by digit, as written
d0, c0 = (2 * 7) % 10, (2 * 7) // 10             # 14 -> 4 carry 1
assert (d0, c0) == (4, 1) and 4 * 7 + c0 == 29
e0, f0 = (2 * 6) % 10, (2 * 6) // 10             # 12 -> 2 carry 1
assert (e0, f0) == (2, 1) and 4 * 6 + f0 == 25
assert int("25" + str(e0)) * 10 == row2
# the column addition 294 + 2520
cols = [(4, 0), (9, 2), (2, 5), (0, 2)]
carry, out = 0, []
for x, y in cols:
    s = x + y + carry
    out.append(s % 10)
    carry = s // 10
assert carry == 0 and int("".join(map(str, reversed(out)))) == 2814
assert out == [4, 1, 8, 2]

# the other way round
assert 67 * 2 == 134 and 67 * 40 == 2680 and 134 + 2680 == 2814

# the second row without the shift is the usual slip: 294 + 252 = 546, not 2814
assert 294 + 252 == 546 != 2814

# casting out nines and elevens
assert dr(42) == 6 and dr(67) == 4 and dr(6 * 4) == 6 and dr(2814) == 6
assert 42 % 11 == 9 and 67 % 11 == 1 and 2814 % 11 == 9

# factorizations
assert 2814 == 2 * 3 * 7 * 67 and 42 == 2 * 3 * 7
assert 294 == 2 * 3 * 7 * 7 and 2520 == 2 ** 3 * 3 ** 2 * 5 * 7
assert all(67 % p for p in range(2, 9))          # 67 prime

# ---- 2. the frameworks (gf37 audit, records/gf37_audit_42x67_2026_12_16.txt) ---------------------
ORB = {5: "CAS_EXT", 30: "C3", 35: "NQR17", 4: "C3", 2: "DARK_A"}
for n, r in [(42, 5), (67, 30), (294, 35), (2520, 4), (2814, 2)]:
    assert n % 37 == r and r in ORB
gf = (ROOT / "records/gf37_audit_42x67_2026_12_16.txt").read_text()
for name in ("CAS_EXT", "C3", "NQR17", "DARK_A"):
    assert name in gf
# 67: cousin (67, 71) and sexy (61, 67), (67, 73); not twin (65, 69 composite); 2 x 67 + 1 = 135 composite
assert "twin=False cousin=True sexy=True" in gf
assert 65 % 5 == 0 and 69 % 3 == 0 and 135 % 5 == 0

# ---- 3. the repository search (tracked files) ----------------------------------------------------
PAT = re.compile(r"(^|[^0-9])(42 ?[x×*X] ?67|67 ?[x×*X] ?42|294 ?\+ ?2520|2520 ?\+ ?294)([^0-9]|$)", re.M)
P2814 = re.compile(r"(^|[^0-9])2814([^0-9]|$)", re.M)
SKIP = {
    "math/theorems/owner_42x67_long_multiplication_audit_2026_12_16.py",
    "math/theorems/owner_42x67_long_multiplication_nullcontrol_2026_12_16.py",
    "records/gf37_audit_42x67_2026_12_16.txt",
    "math/theorems/github_work_inventory_audit_2026_12_16.py",
    "owner_work/PROCESS.md",
    "records/HANDOFF_UNIFIED_2026_12_02.md",
    "records/MISSING_AND_OPEN_2026_12_09.md",
    "INDEX.md",
}
# files written on or after the day of the search (named with a date, as every audit and record file here is) record the
# search itself; they are skipped by date, so a later file that mentions 42 x 67 cannot break this check (Tests #859-#861 failed
# when the skip list named files one by one and a record written later quoted "42 x 67")
DATED = re.compile(r"(20\d\d)[_-](\d\d)[_-](\d\d)")


def from_search_day(path):
    m = DATED.search(path)
    return bool(m) and m.groups() >= ("2026", "12", "16")


assert from_search_day("records/pasted_ci_timeout_and_recovery_reading_claims_2026_12_16.md")
assert from_search_day("x/y_2027-01-05.md") and not from_search_day("records/rule30_center_column_missing_region_n37_100_2026_12_11.csv")
files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
CITES = "owner_42x67_long_multiplication_audit"
mult_hits, hits_2814, cited = [], [], []
scanned = 0
for f in files:
    if not f or f in SKIP or from_search_day(f) or f.startswith("egor_source_records/"):
        continue
    p = ROOT / f
    try:
        if p.stat().st_size > 50_000_000:
            continue
        raw = p.read_bytes()
    except OSError:
        continue
    if b"\0" in raw[:4096]:
        continue
    t = raw.decode("utf-8", "replace")
    if CITES in t:                       # a file that names this audit is a record of the search (logs, skills, INDEX.md)
        cited.append(f)
        continue
    scanned += 1
    if PAT.search(t):
        mult_hits.append(f)
    if P2814.search(t):
        hits_2814.append(f)
assert scanned > 1000, scanned
assert ".claude/skills/ingest/SKILL.md" in cited, cited
assert mult_hits == [], mult_hits
assert hits_2814 == ["records/rule30_center_column_missing_region_n37_100_2026_12_11.csv"], hits_2814
csv = (ROOT / hits_2814[0]).read_text()
assert "76,65,11,5413,2814,65,36" in csv.splitlines()
# the digit boundaries matter: without them "167 x 429" and "67*421" would read as 67 x 42
assert PAT.search("D = 358 x 358 - 167 x 429") is None and PAT.search("53*67*421") is None
assert re.search(r"67 ?[x×*X] ?42", "167 x 429") is not None
# the one line pairing 67 and 42
ladder = (ROOT / "math/lemmas/prime_row_on_ladder.py").read_text()
assert "6742" in ladder and "67+42 = 109" in ladder and 67 + 42 == 109

# ---- 4. this session's transcript (local only) ---------------------------------------------------
TR = Path("/root/.claude/projects/-home-user-CylicAmp/98ad5857-685b-52cf-858d-0ceafb944d3b.jsonl")
try:
    lines = TR.read_text().splitlines()
except OSError:
    lines = None
if lines is not None:
    first, owner_hits, n_user = None, 0, 0
    for line in lines:
        try:
            d = json.loads(line)
        except ValueError:
            continue
        ts = d.get("timestamp")
        if ts and (first is None or ts < first):
            first = ts
        if d.get("type") != "user":
            continue
        n_user += 1
        if n_user > 200:
            break
        c = d.get("message", {}).get("content")
        texts = [c] if isinstance(c, str) else [
            x.get("text", "") for x in (c or []) if isinstance(x, dict) and x.get("type") == "text"]
        for t in texts:
            if t.startswith("<system-reminder>") or "This session is being continued" in t:
                continue
            if PAT.search(t) or P2814.search(t):
                owner_hits += 1
    assert first.startswith("2026-12-10"), first
    assert owner_hits == 0, owner_hits

print("42 x 7 = 294 -> 42 x 60 = 2520 -> 294 + 2520 = 2814 = 42 x 67: right")
print(f"repository: {scanned} tracked text files, 0 matches; 2814 only in the Rule 30 CSV row")
print("transcript:", "checked, 0 matches, begins 2026-12-10" if lines is not None else "not on this machine")
