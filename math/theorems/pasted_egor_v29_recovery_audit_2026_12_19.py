"""EGOR V29 Physarum record, recovered (pasted 2026-12-19) -- audited against the recovered files.

Sources, kept as given:
  records/pasted_egor_v29_recovery_as_given_2026_12_19.md        the recovery message
  records/supplied/egor_v29_physarum_recovery_2026_12_19/          the three files + SHA256SUMS.txt, byte for byte
  records/supplied/egor_rsl_optima_v0_1_2026_12_19/run_002/receipt.json   OPTIMA's core manifest (123 files of the
                                                                   owner's egor_v29_project), used to place the file

Every line of the message is right:
  file sizes 22,023 / 17,827 / 3,956 bytes; SHA256SUMS all match;
  32 rounds, 8 families, 25 PROVED_KNOWN_METHOD + 5 REFUTED_WITH_WITNESS + 2 FINITE_VERIFIED = 32, remaining 60 - 32 = 28;
  max residual 5.551115123125783e-16;
  weights 0.55 0.45 0.66 0.04 0.00, times 0.20 = 0.110 0.090 0.132 0.008 0.000; 0.132 > 0.110 (a counterexample earns more
  than a known-method proof);
  evidence term only on the chosen family's two edges (indices 2i, 2i+1); x0.85 on EXECUTION_FAILURE; round to 9 decimals
  after the clip -- the update u = 0.945 D + 0.33|Q| + 0.20 I c, v = u * 0.85^(I J), D' = round9(clip(v, 0.035, 4)) is the
  code's advance_conductances (1 - 0.055 is the float 0.945 exactly as written);
  32/32 event hashes, event chain b2fa69e7... rebuilt;
  closing qualification: with no evidence and constant |Q| the recurrence D' = 0.945 D + 0.33|Q| has fixed point 6|Q|, which
  is 4 at |Q| = 2/3 (the formula the paste lost). In exact arithmetic D_n = 4 - 3 * 0.945^n from D_0 = 1: below 4 for every n.
  With the V29 rounding D stops at 3.999999991 (round9(0.945 * 3.999999991 + 0.22) = 3.999999991), with plain floats at
  3.999999999999996. The cap 4 is reached in finitely many rounds only for |Q| > 2/3.

Correction to the earlier audit (math/theorems/pasted_egor_rsl_slime_mold_audit_2026_12_19.py, 2026-12-19): it said the cap 4
is reached "once |Q| >= 2/3". Wrong at |Q| = 2/3, by the line above; right for |Q| > 2/3. That file now says so.

Replay (independent, numpy): from the recorded grades alone, the Kirchhoff solve, the keyed RNG sha256(f"{seed}/{round}/physarum")
and the update reproduce all 32 choices, task indices and probabilities (rounded to 8), all 32 event hashes, the chain, and the
eight final source-edge conductances exactly.

What the replay adds (found here, not in the message):
  every family's two edges keep the same conductance in every round (they start equal and always get the same update), so
  every family node sits at half the source pressure and the seven bridges carry no current -- each is multiplied by 0.945 and rounded to 9
  decimals 32 times, ending at 0.163613023, the minimum D (0.945^32 = 0.1636130243; the 32 roundings take off 1.25e-9). The flow weight is then w_i = D_i p_s / 2, and the selection rule reduces to
  p_i = 0.82 D_i / sum(D over open families) + 0.18 / m. The bridges never change a choice.

The theorem file writes the normaliser as "sum_finished_or_open(w)"; the code and the record sum over open families only.
Summed over all eight, the probabilities of rounds 16..32 (spectral closed after its 6th task in round 15) come out different
-- 17 recorded probabilities would not match. The code is the one the record follows.

Witnesses re-checked without the missing modules: Fibonacci cubic (a+b)^3 - a^3 - b^3 = 3ab(a+b) = 360, 1560, 6552;
Frechet bounds for the four evidence cases (exact floats); wheel ratios N sin(pi/N) and N sin(pi/N) / (1 + sin(pi/N)) at
N = 3, 4, 6, 12; falsifications 231 != 123, ('111', '2') != ('2', '111'), 2.598... != pi, (1+1+2) % 3 = 1 != 0;
Langton 10288 = 9976 + 3 * 104 with 3 cycles, on the owner's highway table (math/theorems/langton_ant_highway_2026_10_14.py:
onset 9976, period 104). The orbit counts 1 5 29 185 1313, the hierarchy counts 2 4 6 9, the spectral ranks 33/34, the
falsification-3 gate, the Langton grid hash and the checkpoint hash need the five imported modules (igor_commuting_orbits_v21,
igor_dual_reflection_v24, igor_wheel_zeom_v28, igor_langton_mask_v18, igor_checkpoint_v25). They are in the owner's
egor_v29_project -- OPTIMA's manifest lists each with its sha256 -- and not in this upload.

The recovered igor_physarum_direction_v29.py has sha256 fdc4d8a3...: the same as the egor_v29_project entry in OPTIMA's
core manifest, so the file recovered is the file that was in the owner's project when OPTIMA ran.
"""
import ast
import hashlib
import json
import math
import random
from collections import Counter
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SUP = ROOT / "records" / "supplied" / "egor_v29_physarum_recovery_2026_12_19"
OPT = ROOT / "records" / "supplied" / "egor_rsl_optima_v0_1_2026_12_19"
PASTE = ROOT / "records" / "pasted_egor_v29_recovery_as_given_2026_12_19.md"

# ---- files -------------------------------------------------------------------------------------------------------------
SIZES = {"igor_physarum_audit_v29.json": 22023, "igor_physarum_direction_v29.py": 17827,
         "EGOR_V29_PHYSARUM_DIRECTED_RESEARCH_THEOREM.md": 3956}
for name, size in SIZES.items():
    assert (SUP / name).stat().st_size == size, name
sums = {}
for line in (SUP / "SHA256SUMS.txt").read_text().splitlines():
    h, name = line.split("  ", 1)
    sums[name] = h
    assert hashlib.sha256((SUP / name).read_bytes()).hexdigest() == h, name
assert sorted(sums) == sorted(SIZES)
PY_SHA = sums["igor_physarum_direction_v29.py"]
assert PY_SHA == "fdc4d8a39fcc60c4559341aebb7d2d5d9f3fd90985c10d29e2abdc4b72fcef85"
manifest = json.loads((OPT / "run_002" / "receipt.json").read_text())["core_sha256_manifest"]
assert len(manifest) == 123
assert manifest["egor_v29_project/igor_physarum_direction_v29.py"] == PY_SHA
MISSING_MODULES = ("igor_checkpoint_v25", "igor_commuting_orbits_v21", "igor_dual_reflection_v24",
                   "igor_wheel_zeom_v28", "igor_langton_mask_v18")
for mod in MISSING_MODULES:
    assert f"egor_v29_project/{mod}.py" in manifest, mod                    # in the owner's project
    assert not (SUP / f"{mod}.py").exists()                                 # not in this upload

paste = PASTE.read_text()
for s in ("22,023 bytes", "17,827 bytes", "3,956 bytes", "5.551115123125783", "| 0.55 | 0.110", "| 0.45 | 0.090",
          "| 0.66 | 0.132", "| 0.04 | 0.008", "| 0.00 | 0.000", "32/32 matched"):
    assert s in paste, s

# ---- constants, read from the source without importing it (its imports are the missing modules) ------------------------
src = (SUP / "igor_physarum_direction_v29.py").read_text()
const = {}
for node in ast.parse(src).body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        try:
            const[node.targets[0].id] = ast.literal_eval(node.value)
        except ValueError:
            pass
FAM = const["FAMILIES"]
BR = const["BRIDGES"]
LIM = const["TASK_LIMITS"]
W = const["WEIGHTS"]
DECAY, GAIN, FLOOR, CEIL = const["DECAY"], const["GAIN"], const["FLOOR"], const["CEILING"]
assert FAM == ("orbits", "hierarchy", "fibonacci", "wheel", "spectral", "langton", "evidence", "falsification")
assert len(BR) == 7 and sum(LIM.values()) == 60 and const["MAX_RECENT"] == 24 and const["SEED"] == 20261012
assert (DECAY, GAIN, FLOOR, CEIL) == (0.055, 0.33, 0.035, 4.0)
assert 1 - DECAY == 0.945
assert "physical+=0.20*WEIGHTS[grade]" in src and "physical*=.85" in src
assert "round(min(CEILING,max(FLOOR,physical)),9)" in src and "if k in (fidx,fidx+1):" in src

# weights x 0.20, exactly as the message's table
credit = {g: Fraction(str(w)) * Fraction(1, 5) for g, w in W.items()}
assert credit == {"PROVED_KNOWN_METHOD": Fraction(110, 1000), "FINITE_VERIFIED": Fraction(90, 1000),
                  "REFUTED_WITH_WITNESS": Fraction(132, 1000), "UNRESOLVED": Fraction(8, 1000),
                  "EXECUTION_FAILURE": 0}
assert credit["REFUTED_WITH_WITNESS"] > credit["PROVED_KNOWN_METHOD"]

# ---- the record ----------------------------------------------------------------------------------------------------------
rec = json.loads((SUP / "igor_physarum_audit_v29.json").read_text())
ev = rec["events"]
assert len(ev) == 32 == rec["generation_rounds"] == rec["total_rounds"]
assert set(e["family"] for e in ev) == set(FAM)
grades = Counter(e["grade"] for e in ev)
assert grades == Counter(rec["grades"]) == Counter({"PROVED_KNOWN_METHOD": 25, "REFUTED_WITH_WITNESS": 5,
                                                    "FINITE_VERIFIED": 2})
assert Counter(e["family"] for e in ev) == Counter(rec["selected_families"])
assert rec["remaining_tasks"] == 60 - 32 == 28
assert max(e["flux_residual"] for e in ev) == 5.551115123125783e-16
assert "EXECUTION_FAILURE" not in grades                                    # the x0.85 never fired in this run


# ---- independent replay ------------------------------------------------------------------------------------------------
def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), allow_nan=False)


EDGES = [e for f in FAM for e in (("source", f, 1.0), (f, "sink", 1.0))] + [(a, b, 3.0) for a, b in BR]
NODES = ("source",) + FAM
IX = {n: i for i, n in enumerate(NODES)}


def kirchhoff(D):
    A = np.zeros((9, 9))
    b = np.zeros(9)
    b[0] = 1
    for (u, v, L), c in zip(EDGES, D):
        g = c / L
        if u != "sink":
            A[IX[u], IX[u]] += g
        if v != "sink":
            A[IX[v], IX[v]] += g
        if u != "sink" and v != "sink":
            A[IX[u], IX[v]] -= g
            A[IX[v], IX[u]] -= g
    p = np.linalg.solve(A, b)
    res = float(np.max(np.abs(A @ p - b)))
    P = {n: float(p[IX[n]]) for n in NODES}
    P["sink"] = 0.0
    return [c / L * (P[u] - P[v]) for (u, v, L), c in zip(EDGES, D)], P, res


def probs(Q, cur, over_all=False):
    avail = [f for f in FAM if cur[f] < LIM[f]]
    flux = {f: abs(Q[2 * FAM.index(f)]) for f in (FAM if over_all else avail)}
    s = sum(flux.values())
    return {f: 0.82 * flux[f] / s + 0.18 / len(avail) for f in avail}


def update(D, Q, chosen, grade):
    fi = 2 * FAM.index(chosen)
    out = []
    for k, (c, q) in enumerate(zip(D, Q)):
        u = c * (1 - DECAY) + GAIN * abs(q)
        if k in (fi, fi + 1):
            u += 0.20 * W[grade]
            if grade == "EXECUTION_FAILURE":
                u *= 0.85
        out.append(round(min(CEIL, max(FLOOR, u)), 9))
    return out


D = [1.0] * len(EDGES)
cur = {f: 0 for f in FAM}
chain = "0" * 64
alt_mismatch = []
bridge_flow_max = 0.0
reduced_ok = 0
for r, e in enumerate(ev):
    Q, P, res = kirchhoff(D)
    assert res < 1e-9
    pr = probs(Q, cur)
    x = random.Random(int.from_bytes(hashlib.sha256(f"{rec['seed']}/{r}/physarum".encode()).digest()[:8], "big")).random()
    run, ch = 0.0, None
    for f in FAM:
        if f in pr:
            run += pr[f]
            if x < run:
                ch = f
                break
    assert (ch, cur[ch], r + 1) == (e["family"], e["task_index"], e["round"]), r
    assert round(pr[ch], 8) == e["probability"], r
    # the theorem file's "sum_finished_or_open": normaliser over all eight families
    if round(probs(Q, cur, over_all=True)[ch], 8) != e["probability"]:
        alt_mismatch.append(r + 1)
    # family edges equal, family nodes at half the source pressure, bridges idle
    for i, f in enumerate(FAM):
        assert D[2 * i] == D[2 * i + 1], (r, f)
        assert abs(P[f] - P["source"] / 2) < 1e-12 * P["source"]
    bridge_flow_max = max(bridge_flow_max, max(abs(q) for q in Q[16:]))
    open_f = [f for f in FAM if cur[f] < LIM[f]]
    sD = sum(D[2 * FAM.index(f)] for f in open_f)
    reduced_ok += abs(0.82 * D[2 * FAM.index(ch)] / sD + 0.18 / len(open_f) - pr[ch]) < 1e-12
    body = {k: v for k, v in e.items() if k != "event_sha256"}
    assert hashlib.sha256(canon(body).encode()).hexdigest() == e["event_sha256"], r
    chain = hashlib.sha256((chain + e["event_sha256"]).encode()).hexdigest()
    D = update(D, Q, ch, e["grade"])
    cur[ch] += 1

assert chain == rec["event_chain"] == "b2fa69e791ef5cafbb4687f481c11134910a07b3ab5b437407fc9f87201d838f"
assert {f: D[2 * i] for i, f in enumerate(FAM)} == rec["conductances"]
assert sum(LIM.values()) - sum(cur.values()) == 28
assert reduced_ok == 32 and bridge_flow_max < 1e-15
assert alt_mismatch == list(range(16, 33)) and len(alt_mismatch) == 17
assert [e["round"] for e in ev if e["family"] == "spectral"][-1] == 15 and LIM["spectral"] == 6
bridge = 1.0
for _ in range(32):
    bridge = round(bridge * (1 - DECAY), 9)
assert D[16:] == [bridge] * 7 == [0.163613023] * 7 and min(D) == 0.163613023 and max(D) == 1.217623265
assert round(0.945 ** 32, 9) == 0.163613024 and 1.2e-9 < 0.945 ** 32 - bridge < 1.3e-9

# ---- witnesses checkable without the missing modules ---------------------------------------------------------------------
by = {}
for e in ev:
    by.setdefault(e["family"], []).append(e)
for e in by["fibonacci"]:
    a, b = 1, 1
    for _ in range(e["task_index"] + 3):
        a, b = b, a + b
    c = a + b
    assert e["witness"] == {"lhs": c ** 3 - a ** 3 - b ** 3, "rhs": 3 * a * b * c}
assert [e["witness"]["lhs"] for e in by["fibonacci"]] == [360, 1560, 6552]
A_ = (.74, .60, .45, .30, .55, .20, .85, .40)
B_ = (.98, .70, .90, .50, .80, .65, .30, .60)
for e in by["evidence"]:
    a, b = A_[e["task_index"]], B_[e["task_index"]]
    lo, hi = max(0, a + b - 1), min(a, b)
    assert e["witness"] == {"marginals": [a, b], "joint_bounds": [lo, hi], "covariance_bounds": [lo - a * b, hi - a * b]}
for e in by["wheel"]:
    n = (3, 4, 6, 12, 24, 48, 100, 256)[e["task_index"]]
    s = math.sin(math.pi / n)
    w = e["witness"]
    assert abs(w["center_ratio"] - n * s) < 1e-12 and abs(w["outer_diameter_ratio"] - n * s / (1 + s)) < 1e-12
    assert w["outer_diameter_ratio"] < w["center_ratio"] < math.pi
fals = {e["task_index"]: e["witness"] for e in by["falsification"]}
assert sorted(fals) == [0, 1, 2, 3, 4]
assert fals[0] == {"asserted_value": 123, "observed_counterexample": int("".join(map(str, (2, 3, 1))))}
assert fals[1] == {"asserted_value": ["2", "111"], "observed_counterexample": ["111", "2"]}
assert fals[2] == {"asserted_value": math.pi, "observed_counterexample": 3 * math.sin(math.pi / 3)}
assert fals[3] == {"asserted_value": True, "observed_counterexample": False}           # value needs igor_wheel_zeom_v28
assert fals[4] == {"asserted_value": 0, "observed_counterexample": (1 + 1 + 2) % 3}
(lang,) = by["langton"]
assert lang["witness"]["steps"] == 10288 == 9976 + 3 * 104 and lang["witness"]["cycles"] == 3
assert 11120 == 9976 + 11 * 104
hw = (ROOT / "math" / "theorems" / "langton_ant_highway_2026_10_14.py").read_text()
assert "onset step 9,976" in hw and "period 104" in hw
spec = by["spectral"]
assert [e["witness"]["symbolic_rank"] for e in spec] == [33, 34, 34, 34, 34, 34]
assert [e["grade"] for e in spec].count("FINITE_VERIFIED") == 1 == [e["witness"]["precision_gate"] for e in spec].count("PRECISION_LIMIT")
assert [e["witness"]["formula"] for e in by["orbits"]] == [e["witness"]["independent_enumeration"] for e in by["orbits"]] == [1, 5, 29, 185, 1313]
assert [e["witness"]["formula"] for e in by["hierarchy"]] == [e["witness"]["enumerated"] for e in by["hierarchy"]] == [2, 4, 6, 9]

# ---- the cap at |Q| = 2/3 ------------------------------------------------------------------------------------------------
q = Fraction(2, 3)
assert Fraction(33, 100) * q / Fraction(55, 1000) == 4                     # fixed point 6|Q| = 4
x = Fraction(1)
for n in range(1, 400):
    x = Fraction(945, 1000) * x + Fraction(33, 100) * q
    assert x == 4 - 3 * Fraction(945, 1000) ** n and x < 4
x = 1.0
for _ in range(2000):
    x = round(min(CEIL, max(FLOOR, x * (1 - DECAY) + GAIN * (2 / 3))), 9)
assert x == 3.999999991 and round(3.999999991 * (1 - DECAY) + GAIN * (2 / 3), 9) == 3.999999991
x = 1.0
for _ in range(5000):
    x = x * (1 - DECAY) + GAIN * (2 / 3)
assert x == 3.999999999999996
x, n = 1.0, 0
while x < CEIL:                                                             # |Q| above 2/3: the cap in finite time
    x = round(min(CEIL, max(FLOOR, x * (1 - DECAY) + GAIN * 0.7)), 9)
    n += 1
assert x == 4.0 and n == 50                                                # |Q| = 0.7: fixed point 4.2, cap at round 50

print("EGOR V29 recovery: 32/32 choices, probabilities, hashes; chain and final D exact; bridges idle; "
      f"normaliser over all eight changes rounds {alt_mismatch[0]}..{alt_mismatch[-1]}; cap at |Q| = 2/3 not reached")
