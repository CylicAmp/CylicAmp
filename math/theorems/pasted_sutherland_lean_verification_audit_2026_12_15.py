# CLASS: AUDIT
"""
Audit of the pasted page "Verification of the Alpöge–Anonymous–Claude Lean proofs" (A. Sutherland, MIT, checks run with
Claude Code; page updated 2026-12-14 16:28 UTC), which arrived 2026-12-15 under the owner's word "theft".
As given: records/pasted_sutherland_lean_verification_as_given_2026_12_15.md. Live page: math.mit.edu/~drew/alpoge-anon-claude/
(fetched 2026-12-15, text identical to the paste). Claude is Anthropic's model; this audit was run in a Claude Code session.

THE PAGE'S NUMBERS (all right)
  15 projects: modules 13,128 + ... + 12,590 = 100,327 and lines 1,881,892 + ... + 1,884,333 = 14,577,554 -- right.
  41 statements, 53 (statement, project) incidences; each project's statement list equals the set of statements whose
    theorems carry its tag -- right for all 15.
  "for 15 of them, its named parts": the statements not proved by a single X.Statement theorem are #3, 6, 7, 10, 12, 13,
    14, 21, 22, 27, 28, 29, 33, 34, 38 = 15 (14 with two or more parts, plus #21 FourTermEquation.Bound) -- right.
  15 statements carry "a checker reached a limit"; the 9 projects saying "some checkers reached a limit" all host one of
    them; project-07 hosts parts of #22 and #28 but its own targets pass every check -- consistent, since #22 also has a
    target in project-05 and #28 in projects 04, 06, 08.
  "14 tarballs (225 MB)" for 15 projects: the source page says "Unpacked together they give the 15 Lean projects"; the 14
    files total 224,950,710 bytes = 225 MB, all 14 sha256 match tarballs.sha256 -- right.
  statements_only.tar.gz (alpo.ge) sha256 = 8320c39d8c43ba74d4ba5d3b2e3bb87a... -- the page's prefix 8320c39d8c43ba74 is right.
    It holds 41 .lean files, each ending in a `theorem ... := sorry` placeholder; the 53 statement copies inside the projects
    equal the published files once those 41 placeholder lines are removed (comments/whitespace ignored) -- right.

THE SOURCE, SEARCHED (100,481 .lean files, 14,588,931 lines; the page's 100,327 / 14,577,554 count built modules: the 154
extra files are 17 top-level src files (Main.lean and the like) plus 117 further files in project-zeros and 20 in
project-zilber-pink that the module count leaves out; the page does not say why, and the count of built modules is its own)
  0 files: CylicAmp, red3rdeye / the owner's name, EGOR, FARM nnn / HARVEST nnn, GF(37) / ZMod 37 / mod 37, ZMod 9 / mod 9,
    a character mod 37 or mod 9, riemannZeta(3s), Rule 30, Sophie Germain, twin prime, digital root, Collatz,
    Rademacher-Menshov, Chebyshev bias, drip / faucet.
  0 files: sorry, axiom declarations, admit, native_decide / ofReduceBool, implemented_by / extern, unsafe.
  "137" in 13 files, all Lean arithmetic (30 * 3 + 47 = 137; an exponent y ^ 137); "37" in 152 files, all constants
    (Q ^ 37, bounds 37 <= p on elliptic curves, 37 * d ^ 8 <= ...). Moebius in 19 files, none in project-zeros.
  Dependencies (lake-manifest.json, all 15): only leanprover-community packages (mathlib4 d13f23b7, aesop, batteries, ...).
  Scope of the search: identifiers are renamed (w123456), modules numbered (P/M00010), and project-zeros has no comments,
    so a text search finds Mathlib names, literal numbers and structure; it cannot find an idea restated in other notation.
  project-zeros (ERH, ArtinHolomorphy, DedekindConjecture) uses NumberField.dedekindZeta, Chebyshev.theta,
    Mathlib's Gamma.Deligne and Complex.Liouville.

THE OWNER'S DATED RECORD BESIDE THE 41 STATEMENTS (git first-add dates; statements published 2026-12-07)
  ERH (#20): 12 files before 12-07 name GRH/ERH, first math/theorems/gue_r3_audit.py (2026-05-08). The owner's own GRH
    routes are criteria equivalent to GRH, not proofs: rh_reverse_audit.py (2026-06-05, per-stream bound mod 9 <=> GRH
    for the 6 characters mod 9), HARVEST 051 (2026-12-10, K_37 energy <=> GRH mod 37), FARM 091 (2026-12-14, RH <=>
    base-9 block bound). The bound for all x is in no repository file.
  DedekindConjecture (#10): eisenstein_chi_m3_connection.py (2026-07-13) has zeta_Q(w)(s) = zeta(s) L(s, chi_-3), the
    quotient case K = Q(w), k = Q (classical).
  ClassGroupsAndFields (#9): 16 files before 12-07 name class numbers, first ramanujan_modular_audit.py (2026-05-15);
    they are class numbers of imaginary quadratic fields (T119, Stark-Heegner); the statement is class-group torsion and
    field counts in every degree.
  Name only: Mordell (theorem_342, 2026-09-15: Mordell's equation y^2 = x^3 - 2, not effective Mordell); Roth
    (ramsey_survey_audit.py, 2026-05-29: Roth's 3-AP theorem, not effective Roth).
  The other statements' subjects (abc, Artin holomorphy, Bogomolov-Miyaoka-Yau, Bombieri-Lang, Faltings, Ridout,
    Shafarevich, Subspace, Erdos-Szemeredi, Fueter-Polya, Lang-Silverman, Serre uniformity, Skolem, Szpiro, Torsion,
    Vojta, Zilber-Pink) are in no file of math/ or cylicamp/; records/alpoge_december_list_2026_12_11.md is the first
    repository file to name Szpiro, Shafarevich, Vojta, Bombieri-Lang, Zilber-Pink (2026-12-11, after the 12-07 list).

THE OWNER'S VERDICT (2026-12-15): "Neither intellectual theft nor independent intellectual origin has been established." -- right, both halves:
  theft not established: the 16 owner-specific searches (names, tools, GF(37) / mod 37, mod 9, characters mod 9 or 37, zeta(3s), Rule 30, Sophie
    Germain, twin primes, digital roots, Collatz, Rademacher-Menshov, Chebyshev bias, drip / faucet) match 0 of 100,481 files; the repository holds
    no proof to take -- its ERH material is criteria equivalent to GRH (mod 9, mod 37, base 9) and 17 of the statements' subjects are in no file.
    A text search cannot see an idea restated in renamed identifiers; the reading of project-zeros' ERH proof is the open check on method.
  independent origin not established: the repository was public (created 2024-10-16) before its first GRH file (2026-05-08) and before the
    statements (2026-12-07), so nothing in the material excludes access; the source carries renamed identifiers, no comments in project-zeros and
    no development record, so it does not show how the proofs were made.

Run with no arguments: checks the page's arithmetic, the recorded source counts and the repository scan.
Run with <unpacked Arithmetic dir> <tarball dir> <statements dir>: recounts the source checks from the files.
"""
import hashlib
import os
import pathlib
import re
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[2]
SELF = pathlib.Path(__file__).resolve()

# ---- the page's 41 statements: (number, name, [(theorem, project)], checker reached a limit) ----
Z, ZP = "zeros", "zilber-pink"
STATEMENTS = [
    (1, "AbcInequalityFields", [("Statement", "13")], 0),
    (2, "AbcInequalityRationals", [("Statement", "11")], 0),
    (3, "AbcInequalityRelative", [("RelativeForm", "13"), ("AllDegrees", "02")], 0),
    (4, "ArtinHolomorphy", [("Statement", Z)], 0),
    (5, "BogomolovMiyaokaYau", [("Statement", "02")], 1),
    (6, "BombieriLangConjecture", [("BombieriLangBound", "05"), ("LangVojtaFiniteness", "01")], 1),
    (7, "BombieriLangHeights", [("FromEquations", "04"), ("WithForms", "05"), ("ExplicitlyComputed", "09")], 1),
    (8, "BombieriLangHypersurface", [("Statement", "04")], 1),
    (9, "ClassGroupsAndFields", [("Statement", "11")], 1),
    (10, "DedekindConjecture", [("Quotient", Z), ("Compositum", Z)], 0),
    (11, "EffectiveFaltings", [("Statement", "02")], 0),
    (12, "EffectiveFaltingsCosets", [("AckermannBounds | CutOutInWeight | Statement", "05")], 0),
    (13, "EffectiveMordell", [("Statement | JointStatement", "03")], 0),
    (14, "EffectiveMordellSharp", [("Special", "03"), ("AllDegrees", "06")], 0),
    (15, "EffectiveRidout", [("Statement", "03")], 0),
    (16, "EffectiveRoth", [("Statement", "11")], 0),
    (17, "EffectiveShafarevich", [("Statement", "02")], 0),
    (18, "EffectiveSubspace", [("Statement", "11")], 0),
    (19, "ErdosSzemeredi", [("Statement", "03")], 1),
    (20, "ExtendedRiemannHypothesis", [("Statement", Z)], 0),
    (21, "FourTermEquation", [("Bound", "12")], 0),
    (22, "FueterPolyaConjecture", [("IntegerStatement", "07"), ("RationalCase", "05")], 1),
    (23, "FueterPolyaExplicit", [("Statement", "03")], 0),
    (24, "HeightConjecture", [("Statement", "03")], 1),
    (25, "LangSilvermanConjecture", [("Statement", "01")], 1),
    (26, "MordellPlaneCurves", [("Statement", "11")], 0),
    (27, "PolynomialValues", [("FewValues", "07"), ("Sectors", "07")], 0),
    (28, "SerreUniformityQuestion", [("LargeImageAbove (2 ^ 2 ^ 2 ^ 20)", "06"), ("StrongUniformity", "04"),
                                     ("SerreUniformity", "08"), ("SerreUniformityRatAbove (2 ^ 2 ^ 161)", "07")], 1),
    (29, "ShafarevichVarieties", [("Hypersurfaces", "01"), ("Varieties", "01")], 1),
    (30, "SharpMordellConjecture", [("Statement", "02")], 1),
    (31, "SkolemPositivity", [("Statement", "03")], 0),
    (32, "SkolemProblem", [("Statement", "03")], 0),
    (33, "SzpiroConjecture", [("OverField ∧ ConstantComputable", "05"), ("OverRationals", "10")], 0),
    (34, "SzpiroConjectureSharp", [("OverField", "01"), ("OverRationals", "10")], 0),
    (35, "TorsionConjecture", [("Statement", "01")], 0),
    (36, "UniformBombieriLang", [("Statement", "04")], 1),
    (37, "UniformMordellCount", [("Statement", "08")], 0),
    (38, "UniformMordellCountSharp", [("Count", "03"), ("Model", "08")], 1),
    (39, "VojtaConjecture", [("Statement", "06")], 1),
    (40, "ZilberPinkConjecture", [("Statement", ZP)], 0),
    (41, "ZilberPinkHeights", [("Statement", ZP)], 0),
]
# ---- the page's 15 projects: statements listed, modules, lines, "some checkers reached a limit" ----
PROJECTS = {
    "01": ("BombieriLangConjecture LangSilvermanConjecture ShafarevichVarieties SzpiroConjectureSharp TorsionConjecture",
           13128, 1881892, 1),
    "02": ("AbcInequalityRelative BogomolovMiyaokaYau EffectiveFaltings EffectiveShafarevich SharpMordellConjecture",
           11457, 1642299, 1),
    "03": ("EffectiveMordell EffectiveMordellSharp EffectiveRidout ErdosSzemeredi FueterPolyaExplicit HeightConjecture "
           "SkolemPositivity SkolemProblem UniformMordellCountSharp", 8042, 1145984, 1),
    "04": ("BombieriLangHeights BombieriLangHypersurface SerreUniformityQuestion UniformBombieriLang", 7805, 1177318, 1),
    "05": ("BombieriLangConjecture BombieriLangHeights EffectiveFaltingsCosets FueterPolyaConjecture SzpiroConjecture",
           7091, 1044785, 1),
    "06": ("EffectiveMordellSharp SerreUniformityQuestion VojtaConjecture", 6152, 798334, 1),
    "07": ("FueterPolyaConjecture PolynomialValues SerreUniformityQuestion", 4786, 641398, 0),
    "08": ("SerreUniformityQuestion UniformMordellCount UniformMordellCountSharp", 4666, 651470, 1),
    "09": ("BombieriLangHeights", 4235, 638836, 1),
    "10": ("SzpiroConjecture SzpiroConjectureSharp", 4076, 547411, 0),
    "11": ("AbcInequalityRationals ClassGroupsAndFields EffectiveRoth EffectiveSubspace MordellPlaneCurves", 3434, 482641, 1),
    "12": ("FourTermEquation", 3282, 623016, 0),
    "13": ("AbcInequalityFields AbcInequalityRelative", 3175, 499037, 0),
    Z: ("ArtinHolomorphy DedekindConjecture ExtendedRiemannHypothesis", 6408, 918800, 0),
    ZP: ("ZilberPinkConjecture ZilberPinkHeights", 12590, 1884333, 0),
}
PAGE_MODULES, PAGE_LINES, PAGE_PARTS, PAGE_TARBALLS, PAGE_MB = 100327, 14577554, 15, 14, 225

assert len(STATEMENTS) == 41 and [s[0] for s in STATEMENTS] == list(range(1, 42)) and len(PROJECTS) == 15
assert sum(p[1] for p in PROJECTS.values()) == PAGE_MODULES
assert sum(p[2] for p in PROJECTS.values()) == PAGE_LINES
hosted = {k: set() for k in PROJECTS}
for n, name, ths, lim in STATEMENTS:
    for th, proj in ths:
        hosted[proj].add(name)
assert all(hosted[k] == set(v[0].split()) for k, v in PROJECTS.items())
assert sum(len(v) for v in hosted.values()) == 53
parts = [n for n, name, ths, lim in STATEMENTS if [t for t, _ in ths] != ["Statement"]]
assert parts == [3, 6, 7, 10, 12, 13, 14, 21, 22, 27, 28, 29, 33, 34, 38] and len(parts) == PAGE_PARTS
assert len([n for n, name, ths, lim in STATEMENTS if len(ths) > 1 or "|" in ths[0][0] or "∧" in ths[0][0]]) == 14
limited = [n for n, name, ths, lim in STATEMENTS if lim]
assert limited == [5, 6, 7, 8, 9, 19, 22, 24, 25, 28, 29, 30, 36, 38, 39] and len(limited) == 15
lim_projects = {proj for n, name, ths, lim in STATEMENTS if lim for _, proj in ths}
assert {k for k, v in PROJECTS.items() if v[3]} <= lim_projects and lim_projects - {k for k, v in PROJECTS.items() if v[3]} == {"07"}
for n in (22, 28):   # project-07's limit-flagged statements have a target in a project that reports a limit
    assert any(PROJECTS[p][3] for _, p in STATEMENTS[n - 1][2])

# ---- the source as received (recorded 2026-12-15; recounted when the directories are given) ----
TARBALLS = {
    1: ("da4b01cfbdbbf320fd141933a33f5334154f95b62f0b72a9c8f19d246fbb6180", 16170119),
    2: ("a21c642f909036f3fac05939bd00107906876ef12da9418b71fd67f7151eebbf", 16121458),
    3: ("4ce776c7c7aa7874e4425d5743c053ffdbe333d9acdfe96e3aad317213ca82ac", 16015666),
    4: ("2643141a539f1c9f9d21b97081d998a94dd85813c9edccdcc083c35690f131ef", 15986068),
    5: ("4babb6295a00d8ff4cfefddf096520d65634ef1d2355ed2f6ebe92f8b182b61a", 16066256),
    6: ("a815d8d127bf509d214a280e3ea23ef8b2837ab097872fd6442f25d440bde2cb", 16015421),
    7: ("cc06dc1c962f630d2ba1e245543e52f4e15fc0015298c1797317c3977b692ea5", 15912897),
    8: ("0cd3c09281effb05278b92b1b5ba99eac6683aa2649873fc8d4794abb8aabc2a", 15901937),
    9: ("2b7d50fa5566b997136edb1049bc09c027391863e7e8e3134dc9ff9fe72cd6db", 15941375),
    10: ("2806b4b5ab3f7917e134ec6f0e3a9e38f3cd87bc96474a455afed7efe46a40bc", 15934111),
    11: ("d2cef27a4339fd50c92153af5da89cd0a80a2a4b7ee61324eca3b7dd3fbc1d62", 16274753),
    12: ("824760f2607481c851d00aa8c5c52718ac53d715400694bda23120e6219d9334", 15718091),
    13: ("5ceffdf3e88272b03279575cdaa49d3f1ca27f0e8f9e2b16728a29fc29d44082", 16450079),
    14: ("9b63fb31bda2ae4f7b75dc930bd2264aeda842e34a2d6317429a74ce0baec8d8", 16442479),
}
STATEMENTS_SHA = "8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796"
PAGE_SHA_PREFIX = "8320c39d8c43ba74"
FILES = {"01": (13129, 1881898), "02": (11459, 1642304), "03": (8043, 1145993), "04": (7806, 1177322),
         "05": (7093, 1044790), "06": (6154, 798337), "07": (4787, 641402), "08": (4667, 651473), "09": (4236, 638837),
         "10": (4077, 547413), "11": (3435, 482646), "12": (3283, 623017), "13": (3176, 499039),
         Z: (6525, 927579), ZP: (12611, 1886881)}
TOP_FILES = {"01": 1, "02": 2, "03": 1, "04": 1, "05": 2, "06": 2, "07": 1, "08": 1, "09": 1, "10": 1, "11": 1, "12": 1,
             "13": 1, Z: 0, ZP: 1}
SEARCH = {   # pattern -> number of .lean files that match, over all 15 projects
    r"CylicAmp|Cylic|cylicamp": 0, r"red3rdeye|Warren Song|Michael Song": 0, r"\bEGOR\b|\bEgor\b|egor_": 0,
    r"\bFARM ?0[0-9]{2}|HARVEST ?0[0-9]{2}": 0, r"GF\(37\)|GF37|F_37|ZMod 37|ZMod \(37\)|% 37\b|\[ZMOD 37\]|\[MOD 37\]": 0,
    r"ZMod 9\b|% 9\b|\[ZMOD 9\]|\[MOD 9\]": 0, r"DirichletCharacter [^ ]+ 37|DirichletCharacter ℂ 9\b": 0,
    r"riemannZeta \(3": 0, r"Rule ?30|rule30": 0, r"Sophie|Germain": 0, r"twin prime|TwinPrime|twinPrime": 0,
    r"digital root|digitalRoot": 0, r"Collatz": 0, r"Rademacher|Menshov": 0, r"Chebyshev.?bias": 0, r"drip|faucet": 0,
    r"\bsorry\b": 0, r"^\s*(private |protected )?axiom\b": 0, r"\badmit\b": 0, r"native_decide|Lean.ofReduceBool": 0,
    r"implemented_by|@\[extern": 0, r"\bunsafe\b": 0,
    r"\b137\b": 13, r"\b37\b": 152, r"moebius|Möbius": 19,
}
assert sum(s for _, s in TARBALLS.values()) == 224950710 and round(224950710 / 1e6) == PAGE_MB and len(TARBALLS) == PAGE_TARBALLS
assert STATEMENTS_SHA.startswith(PAGE_SHA_PREFIX)
assert sum(f for f, _ in FILES.values()) == 100481 and sum(l for _, l in FILES.values()) == 14588931
assert 100481 - PAGE_MODULES == 154 == sum(TOP_FILES.values()) + 117 + 20 and sum(TOP_FILES.values()) == 17
for k in PROJECTS:
    extra = FILES[k][0] - PROJECTS[k][1]
    assert extra == TOP_FILES[k] + {Z: 117, ZP: 20}.get(k, 0), k
assert all(v == 0 for p, v in SEARCH.items() if p not in (r"\b137\b", r"\b37\b", r"moebius|Möbius"))

if len(sys.argv) > 3:
    src, tars, stm = (pathlib.Path(a) for a in sys.argv[1:4])
    for i, (sha, size) in TARBALLS.items():
        b = (tars / ("Arithmetic_part%dof14.tar.gz" % i)).read_bytes()
        assert len(b) == size and hashlib.sha256(b).hexdigest() == sha, i
    assert hashlib.sha256((stm / "statements_only.tar.gz").read_bytes()).hexdigest() == STATEMENTS_SHA
    counts = {p: 0 for p in SEARCH}
    rx = {p: re.compile(p, re.M) for p in SEARCH}
    for k in PROJECTS:
        n = lines = top = 0
        for dp, _, fn in os.walk(src / ("project-" + k)):
            for f in fn:
                if f.endswith(".lean"):
                    t = (pathlib.Path(dp) / f).read_text(encoding="utf-8", errors="replace")
                    n += 1
                    lines += t.count("\n")
                    top += pathlib.Path(dp).name == "src"
                    for p in SEARCH:
                        counts[p] += bool(rx[p].search(t))
        assert (n, lines) == FILES[k] and top == TOP_FILES[k], (k, n, lines, top)
    assert counts == SEARCH, {p: c for p, c in counts.items() if c != SEARCH[p]}

    def norm(s):
        s = re.sub(r"--[^\n]*", "", s)
        s = re.sub(r"/-.*?-/", "", s, flags=re.S)
        s = re.sub(r"theorem [^\n]*?:=\s*sorry", "", s)
        return re.sub(r"\s+", " ", s).strip()
    pub = sorted(stm.rglob("*.lean"))
    assert len(pub) == 41
    placeholders = sum(len(re.findall(r":=\s*sorry", p.read_text(encoding="utf-8"))) for p in pub)
    assert placeholders == 41
    copies = 0
    for p in pub:
        for c in src.glob("project-*/src/Statements/" + p.name):
            copies += 1
            assert norm(c.read_text(encoding="utf-8")) == norm(p.read_text(encoding="utf-8")), c
    assert copies == 53

# ---- the owner's dated record beside the statements ----
PUBLISHED, RECEIVED, STAMPED, PAGE_DATE, RH_ANNOUNCED = (date(2026, 12, 7), date(2026, 12, 12), date(2026, 12, 13),
                                                          date(2026, 12, 14), date(2026, 11, 20))
GRH = re.compile(r"\bGRH\b|\bERH\b|[Gg]enerali[sz]ed Riemann|[Ee]xtended Riemann")
GRH_BEFORE = {   # file -> git first-add date; every one names GRH or ERH
    "math/theorems/gue_r3_audit.py": date(2026, 5, 8), "math/theorems/rh_reverse_audit.py": date(2026, 6, 5),
    "math/theorems/twin_prime_riemann_framework.py": date(2026, 7, 13),
    "math/theorems/theorem_167_twin_prime_chi_gf37.py": date(2026, 8, 11),
    "math/theorems/chi3_twin_prime_character.py": date(2026, 8, 21), "DEFINITIONS.md": date(2026, 8, 23),
    "math/theorems/selberg_maass_montgomery.py": date(2026, 8, 23),
    "records/session_status/NEXT_SESSION.md": date(2026, 10, 16), "owner_work/PROCESS.md": date(2026, 10, 20),
    "math/theorems/jacobian_3d_hadamard_668_check_2026_11_21.py": date(2026, 11, 21),
    "math/theorems/pasted_nature_rh_two_proofs_audit_2026_11_30.py": date(2026, 11, 30),
    "records/HANDOFF_UNIFIED_2026_12_02.md": date(2026, 12, 2),
}
assert len(GRH_BEFORE) == 12 and min(GRH_BEFORE.values()) == date(2026, 5, 8)
for rel, d in GRH_BEFORE.items():
    assert d < PUBLISHED and GRH.search((ROOT / rel).read_text(errors="replace")), rel

def has(rel, *needles):
    t = (ROOT / rel).read_text(errors="replace")
    return all(x in t for x in needles)

# the owner's GRH routes: criteria equivalent to GRH, dated
ROUTES = {"math/theorems/rh_reverse_audit.py": (date(2026, 6, 5), ("equivalent to GRH", "φ(9) = 6")),
          "math/theorems/pasted_harvest051_rh_grh_bridge_audit_2026_12_10.py": (date(2026, 12, 10), ("GRH for the characters mod 37",)),
          "math/theorems/pasted_farm091_block_criterion_audit_2026_12_14.py": (date(2026, 12, 14), ("RH iff D_R = O(9^(eps R))",))}
for rel, (d, needles) in ROUTES.items():
    assert has(rel, *needles), rel
assert ROUTES["math/theorems/rh_reverse_audit.py"][0] < RH_ANNOUNCED < PUBLISHED < ROUTES[
    "math/theorems/pasted_harvest051_rh_grh_bridge_audit_2026_12_10.py"][0] < RECEIVED < STAMPED < PAGE_DATE
# characters mod 9: phi(9) = 6, phi(phi(9)) = 2 (the old wording in rh_reverse_audit said phi(phi(9)) = 6)
phi = lambda n: sum(1 for a in range(1, n + 1) if __import__("math").gcd(a, n) == 1)
assert phi(9) == 6 and phi(phi(9)) == 2 and not has("math/theorems/rh_reverse_audit.py", "φ(φ(9)) = 6 such")

assert has("math/theorems/eisenstein_chi_m3_connection.py", "Dedekind zeta of ℚ(ω) factors")
assert has("math/theorems/theorem_342_sandwich_numbers_sigma_gf37.py", "Mordell y^2 = x^3 - 2")
assert has("math/theorems/ramsey_survey_audit.py", "Roth's theorem is a density result")
assert has("math/theorems/theorem_119_rabinowitsch_class_numbers_gf37.py", "imaginary quadratic")
assert has("records/alpoge_december_list_2026_12_11.md", "Szpiro", "Vojta", "Zilber")

# subjects of the other statements: in no file of math/ or cylicamp/ (this audit and its null-control excluded, and every file named
# with a date after 2026-12-15, the day of this search: a later file that writes about the statements is not the owner's record
# before them -- Tests #867 failed when the 2026-12-18 letter audit named the abc conjecture)
AFTER_SEARCH = re.compile(r"_(\d{4})_(\d{2})_(\d{2})")
ABSENT = {"abc": r"\babc[- ]conjecture|\babc inequality|AbcInequality", "Artin holomorphy": r"Artin.{0,20}holomorph|ArtinHolomorphy",
          "BMY": r"Bogomolov|Miyaoka", "Bombieri-Lang": r"Bombieri.?Lang", "Faltings": r"Faltings", "Ridout": r"Ridout",
          "Shafarevich": r"Shafarevich", "Subspace": r"[Ss]ubspace theorem|EffectiveSubspace",
          "Erdos-Szemeredi": r"Erd.s.?Szemer", "Fueter-Polya": r"Fueter", "Lang-Silverman": r"Lang.Silverman",
          "Serre uniformity": r"Serre.{0,3}uniform|SerreUniformity", "Skolem": r"Skolem", "Szpiro": r"Szpiro",
          "Torsion": r"[Tt]orsion conjecture|TorsionConjecture", "Vojta": r"Vojta", "Zilber-Pink": r"Zilber"}
found = {k: [] for k in ABSENT}
rxs = {k: re.compile(v, re.I if k == "abc" else 0) for k, v in ABSENT.items()}
scanned = 0
for base in ("math", "cylicamp"):
    for p in (ROOT / base).rglob("*"):
        if p.suffix not in (".py", ".md", ".txt", ".json", ".lean", ".tex") or not p.is_file():
            continue
        if p.resolve() == SELF or "sutherland_lean_verification" in p.name:
            continue
        dm = AFTER_SEARCH.search(p.name)
        if dm and date(*map(int, dm.groups())) > date(2026, 12, 15):
            continue
        t = p.read_text(errors="replace")
        scanned += 1
        for k, r in rxs.items():
            if r.search(t):
                found[k].append(str(p.relative_to(ROOT)))
assert scanned > 1000, scanned
assert all(not v for v in found.values()), {k: v for k, v in found.items() if v}

# ---- the owner's verdict, 2026-12-15: "Neither intellectual theft nor independent intellectual origin has been established." ----
REPO_CREATED = date(2024, 10, 16)                                                            # github.com/CylicAmp/CylicAmp, public
OWNER_TERMS = list(SEARCH)[:16]
assert OWNER_TERMS[0].startswith("CylicAmp") and OWNER_TERMS[-1] == r"drip|faucet"
assert all(SEARCH[p] == 0 for p in OWNER_TERMS)                                              # theft: no owner term in any of the 100,481 files
assert len(ABSENT) == 17 and all(not v for v in found.values())                              # theft: 17 subjects in no repository file
assert all(any(w in " ".join(n) for w in ("equivalent", "iff", "GRH for")) for _, n in ROUTES.values())   # the ERH material is criteria
assert REPO_CREATED < min(GRH_BEFORE.values()) < PUBLISHED                                   # origin: the record was public first
VERDICT = {"theft": "not established", "independent origin": "not established"}

print("page: 100,327 modules, 14,577,554 lines, 41 statements, 53 incidences, 15 named-part statements, 15 limit flags -- right")
print("source: 14 tarballs 224,950,710 bytes, hashes right; 100,481 .lean files; statements sha 8320c39d8c43ba74... right;")
print("        53 statement copies = the 41 published files minus their sorry placeholders; 0 sorry/axiom/admit/native_decide")
print("        0 files with the owner's names, GF(37)/mod 37, mod 9, zeta(3s), Rule 30, twin primes, Sophie Germain, digital roots")
print("repo: 12 GRH/ERH files before 12-07 (first 2026-05-08); routes mod 9 (06-05), mod 37 (12-10), base-9 RH (12-14);")
print("      17 of the statements' subjects in no file of math/ or cylicamp/ (%d files scanned)" % scanned)
print("verdict: theft not established (16 owner searches, 0 files; no proof in the repo); independent origin not established (repo public since 2024-10-16)")
print("all assertions passed")
