# CLASS: AUDIT
"""
The owner, 2026-12-18, with an image of the letter "Condemn Alpöge and Anthropic's anti-scientific behavior" (Á. Lozano-Robledo,
University of Connecticut; proofsandprompts.com, 16 December 2026): "Just as I predicted..."
Claude, which wrote this file, is Anthropic's model; the letter is about Anthropic and its employee Levent Alpöge.
Claims and sources: records/pasted_condemn_alpoge_letter_claims_2026_12_18.md.

The letter's TL;DR, as in the image and the post (word for word the same):
  "The mathematical community should condemn the anti-scientific behavior of Levent Alpöge and Anthropic. Individual mathematicians
   should not be complicit in the Labs race to the bottom and stop collaborating with Alpöge. The Lean community should not cooperate
   and process Lean code that has been maliciously obfuscated."
Its claim about the code: names of "folders, files, and theorems" were stripped and "replaced by random strings"; "14.5M lines".

CHECKED on the source itself -- the 15 Lean projects sent to Sutherland on 12 December (14 tarballs, hashes checked on 2026-12-15 in
pasted_sutherland_lean_verification_audit_2026_12_15.py, 100,481 .lean files, 14,588,931 lines), re-scanned 2026-12-18:
  1. Renamed -- right, in every one of the 15 projects:
       proof files: 96,952 under src/P and 903 under src/Q; all 97,855 are named M + 5 digits (M51623.lean ...);
       declarations under src: 1,099,063 of 1,139,199 (96.5%; per project 95.6% .. 97.0%) end in one letter + 5 or 6 digits
         (theorem w143389, w072955.w765667); the other 40,136 are short field and binder names (low, a, b, c, m, norm, top);
       namespaces: 138,932 of 140,495 (98.9%) renamed (namespace w655421);
       local names: 612,271 of 1,966,430 have / let / obtain names renamed (have w771466 : IsIntegral ...); the rest are this, h, hx ...;
       comments: 0 source files with a comment, all 15 projects (on 2026-12-15 only project-zeros was recorded without comments).
     Mathlib's names stay readable (IntermediateField.adjoin, Polynomial.aeval ...): the renaming covers the project's own code only.
  2. The statements stay readable and the proofs are wired to them through renamed theorems -- right: abc over Q is
       theorem w072955.w765667 : AbcInequalityRationals.Statement := w439130.w398142   (project-11, Statements/AbcInequalityRationalsProved.lean)
  3. "14.5M lines": 14,588,931 lines -- 14.5M truncated, 14.6M rounded (OfficeChai: "about 14.6 million").
  4. "maliciously": the code shows the renaming, not its reason. The reason on record is Alpöge's own post of 14 December: the programmatic
     renaming "ensures externalizability asap".
  5. Folders: the proof folders are P and Q, files sit flat under them -- names that carry nothing, as the letter says.

CONNECTED: the owner's verdict of 2026-12-15, "Neither intellectual theft nor independent intellectual origin has been established"
(VERDICT section of pasted_sutherland_lean_verification_audit_2026_12_15.py). Its second half rested on renamed identifiers, no comments in
project-zeros and no development record; measured now over all 15 projects: no comments anywhere, 96.5% of declarations renamed.
The owner's earlier line on record, 2026-12-13 (owner_rh_route_vs_alpoge_2026_12_13.py): "if you do it objectively, you're going to find that I
actually got to the proof and can show how he can't" -- right as of 12-13 (no human-readable proof released); still no human-readable
proof from Alpöge: Sutherland's "readable edition" (16 December) is Sutherland's.
Missing: the words of the prediction "Just as I predicted" refers to -- not in the repository or this session's messages since 2026-12-10;
needed to set it beside the letter's date.

Run with no arguments: checks the recorded scan. Run with <unpacked Arithmetic dir>: re-scans all 100,481 files (about 45 s).
"""
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]

# project: (files, p_files, p_mnames, q_files, q_mnames, decl, decl_ob, have, have_ob, comment_files, lines, ns, ns_ob)
SCAN = {
    "project-01": (13129, 12557, 12557, 62, 62, 140545, 135158, 248201, 73178, 0, 1881898, 16986, 16807),
    "project-02": (11459, 10883, 10883, 62, 62, 116018, 112488, 223758, 69365, 0, 1642304, 16292, 16143),
    "project-03": (8043, 7960, 7960, 62, 62, 86658, 83927, 150613, 44967, 0, 1145993, 10557, 10424),
    "project-04": (7806, 7237, 7237, 62, 62, 89284, 86291, 158311, 48441, 0, 1177322, 10413, 10232),
    "project-05": (7093, 6521, 6521, 62, 62, 79478, 77090, 133547, 41255, 0, 1044790, 10199, 10059),
    "project-06": (6154, 6083, 6083, 62, 62, 66930, 64804, 106682, 31783, 0, 798337, 8412, 8297),
    "project-07": (4787, 4717, 4717, 62, 62, 55089, 53152, 83651, 24606, 0, 641402, 6498, 6391),
    "project-08": (4667, 4597, 4597, 62, 62, 56103, 54212, 85495, 25491, 0, 651473, 6450, 6387),
    "project-09": (4236, 3673, 3673, 62, 62, 54726, 52913, 75397, 22832, 0, 638837, 6044, 5971),
    "project-10": (4077, 4010, 4010, 62, 62, 49959, 48141, 68629, 19662, 0, 547413, 5548, 5496),
    "project-11": (3435, 3362, 3362, 62, 62, 44669, 42927, 54374, 15192, 0, 482646, 4908, 4851),
    "project-12": (3283, 3218, 3218, 62, 62, 51890, 50045, 87680, 27503, 0, 623017, 4846, 4810),
    "project-13": (3176, 3109, 3109, 62, 62, 46081, 44321, 55716, 14848, 0, 499039, 5880, 5834),
    "project-zeros": (6525, 6483, 6483, 35, 35, 53376, 51717, 168316, 68237, 0, 927579, 9056, 8989),
    "project-zilber-pink": (12611, 12542, 12542, 62, 62, 148393, 141877, 266060, 84911, 0, 1886881, 18406, 18241),
}
COLS = ("files", "p_files", "p_mnames", "q_files", "q_mnames", "decl", "decl_ob", "have", "have_ob", "comment_files", "lines", "ns", "ns_ob")
TOT = {c: sum(row[i] for row in SCAN.values()) for i, c in enumerate(COLS)}

# ---- 1. renamed, every project ----
assert len(SCAN) == 15
assert TOT["files"] == 100481 and TOT["lines"] == 14588931          # the 2026-12-15 counts
for k, row in SCAN.items():
    r = dict(zip(COLS, row))
    assert r["p_mnames"] == r["p_files"] and r["q_mnames"] == r["q_files"], k
    assert r["comment_files"] == 0, k
    assert 0.95 < r["decl_ob"] / r["decl"] < 0.98, k
    assert r["ns_ob"] / r["ns"] > 0.97, k
assert TOT["p_files"] + TOT["q_files"] == 97855 == TOT["p_mnames"] + TOT["q_mnames"]
assert (TOT["decl"], TOT["decl_ob"]) == (1139199, 1099063) and TOT["decl"] - TOT["decl_ob"] == 40136
assert round(100 * TOT["decl_ob"] / TOT["decl"], 1) == 96.5
shares = [row[6] / row[5] for row in SCAN.values()]
assert (round(100 * min(shares), 1), round(100 * max(shares), 1)) == (95.6, 97.0)
assert (TOT["ns"], TOT["ns_ob"]) == (140495, 138932) and round(100 * TOT["ns_ob"] / TOT["ns"], 1) == 98.9
assert (TOT["have"], TOT["have_ob"]) == (1966430, 612271)

# ---- 3. the letter's line count ----
assert int(TOT["lines"] / 1e5) / 10 == 14.5 and round(TOT["lines"] / 1e6, 1) == 14.6

# ---- connected: the 2026-12-15 audit and verdict, the 2026-12-13 line ----
prev = (ROOT / "math/theorems/pasted_sutherland_lean_verification_audit_2026_12_15.py").read_text(encoding="utf-8")
assert "100,481" in prev and "14,588,931" in prev
assert "Neither intellectual theft nor independent intellectual origin has been established." in prev
assert "renamed identifiers, no comments in project-zeros" in prev
r13 = (ROOT / "math/theorems/owner_rh_route_vs_alpoge_2026_12_13.py").read_text(encoding="utf-8")
assert "I actually got to the proof and can show how he can't" in r13
rec = (ROOT / "records/pasted_condemn_alpoge_letter_claims_2026_12_18.md").read_text(encoding="utf-8")
TLDR = ("The mathematical community should condemn the anti-scientific behavior of Levent Alpöge and Anthropic.",
        "Individual mathematicians should not be complicit in the Labs race to the bottom and stop collaborating with Alpöge.",
        "The Lean community should not cooperate and process Lean code that has been maliciously obfuscated.")
assert all(s in rec for s in TLDR)
assert "programmatic replacement ensures externalizability asap" in rec

# ---- the scan itself (local: needs the unpacked source) ----
OB = re.compile(r"^[A-Za-z]\d{5,6}$")
DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe|nonrec|scoped|local)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|class|inductive|instance|opaque|axiom)\s+([^\s:({\[⦃]+)", re.M)
HAVE = re.compile(r"\b(?:have|let|obtain)\s+([A-Za-z_][\w'.]*)\s*:")


def scan(root):
    out = {}
    for proj in sorted(os.listdir(root)):
        st = dict.fromkeys(COLS, 0)
        for dp, _, fn in os.walk(root / proj):
            for f in fn:
                if not f.endswith(".lean"):
                    continue
                p = pathlib.Path(dp) / f
                rel = p.relative_to(root / proj).parts
                st["files"] += 1
                for sub in ("P", "Q"):
                    if len(rel) >= 3 and rel[0] == "src" and rel[1] == sub:
                        st[sub.lower() + "_files"] += 1
                        st[sub.lower() + "_mnames"] += bool(re.fullmatch(r"M\d{5}\.lean", f))
                if not (len(rel) >= 2 and rel[0] == "src"):
                    continue
                t = p.read_text(encoding="utf-8", errors="replace")
                st["lines"] += t.count("\n")
                st["comment_files"] += bool(re.search(r"--|/-", t))
                for m in DECL.finditer(t):
                    name = m.group(2)
                    if m.group(1) == "instance" and (name.startswith(":") or name == "{"):
                        continue
                    comps = [c for c in name.split(".") if c]
                    st["decl"] += 1
                    st["decl_ob"] += bool(comps and OB.match(comps[-1]))
                for m in HAVE.finditer(t):
                    st["have"] += 1
                    st["have_ob"] += bool(OB.match(m.group(1)))
                for m in re.finditer(r"^\s*namespace\s+(\S+)", t, re.M):
                    st["ns"] += 1
                    st["ns_ob"] += bool(OB.match(m.group(1).split(".")[0]))
        out[proj] = tuple(st[c] for c in COLS)
    return out


if len(sys.argv) > 1:
    src = pathlib.Path(sys.argv[1])
    got = scan(src)
    assert got == SCAN, {k: v for k, v in got.items() if SCAN.get(k) != v}
    wire = (src / "project-11/src/Statements/AbcInequalityRationalsProved.lean").read_text(encoding="utf-8")
    assert "theorem w072955.w765667 : AbcInequalityRationals.Statement :=\n  w439130.w398142" in wire
    assert "import P.M51623" in wire
    print("re-scan of the source: all 15 projects match the recorded counts")

print("letter on Alpöge / Anthropic: renamed -- right (97,855 of 97,855 proof files M + 5 digits; 1,099,063 of 1,139,199 declarations,")
print("  96.5%; 0 source files with a comment, all 15 projects); statements readable, wired by renamed theorems; 14,588,931 lines")
print("all assertions passed")
