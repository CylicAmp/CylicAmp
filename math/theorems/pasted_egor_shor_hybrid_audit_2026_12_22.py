# CLASS: AUDIT
"""
Audit of a pasted computation, 2026-12-22: "EGOR Shor Hybrid -- RSL integration, 2026-12-20"
(records/pasted_egor_shor_hybrid_as_given_2026_12_22.md, kept as given; code SHA-256 pinned below).

The code is a classical reference: an exact-order mock stands in for the quantum order finder, and Shor's classical
post-processing is run on toy semiprimes (up to 97 x 89) under 13 policies. No network, no quantum device.

Run here from a fresh temporary directory with python -I -B, --out to a temporary file. Its own assertions (fixtures,
regressions, observer controls) pass; the counts it reports are re-derived below by code that does not import it.

RIGHT
  fixtures: 880 = 55 pairs x 16 (primes 13..53); 576 = 36 pairs x 16 (primes 59..97); every policy succeeds on every trial.
  local-order checks: 65,681 = 7 x sum over pairs of primes 3..31 of ((p - 1)(q - 1) - 1) = 7 x 9,383.
  ladder checks: 20,790 = 10 x (2 + ... + 64).
  observers: 6,561 = 9^4 (orbit label, phase) pairs; 729 = 9^3 orbit labels; 9 digit-sum keys; 362,880 = 9!;
    3 exact margin candidates; pair-signature histogram {9: 3, 6: 9, 3: 3}.
  structured fixtures: 12 training and 11 holdout (pair, ell) cases.
  holdout reduction, ladder_precheck against divisor at weight 10: 1 - 15,557 / 19,957 = 0.2204740191 (from the printed rows).
  moduli: 2701 = 37 x 73 (divisor factor 73); 217 = 7 x 31 (divisor factor 31; basic returns none, its order is odd);
    137 has order 3 mod 2701; 2 has order 15 mod 217.

FAULTS THAT CHANGE A NUMBER: none found.

WORDING (kept in this file, not in replies)
  fixtures() comment says "Uniform unit prefix, then a full suffix"; the code draws one uniform random permutation of all units
  (rng.sample(units, len(units))). validate_order() is called "independent"; it reuses prime_factors from the same file.
  The structured "accepted_for_fixture_model: True" holds only on fixtures the code builds from the primes it knows; the
  file's own comment says so.

FALSIFICATION: any assertion failing.
"""
import hashlib
import itertools
import json
import math
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
REC = ROOT / "records" / "pasted_egor_shor_hybrid_as_given_2026_12_22.md"
HEAD, SEP, CODE_TEXT = REC.read_text(encoding="utf-8").partition("\n---\n\n")
assert SEP and HEAD.startswith("Pasted 2026-12-22") and "EGOR Shor Hybrid" in CODE_TEXT
CODE = CODE_TEXT.encode("utf-8")
PINNED = "a3cb675be73761847565a6d5865079bd168c0d8feeb517a1e0d6337b87a5cb4e"
assert hashlib.sha256(CODE).hexdigest() == PINNED, "the pasted file changed"


def primes(lo, hi):
    return [x for x in range(lo, hi + 1) if x > 1 and all(x % d for d in range(2, math.isqrt(x) + 1))]


with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    src = td / "shor_hybrid.py"
    src.write_bytes(CODE)
    out = td / "results.json"
    run = subprocess.run([sys.executable, "-I", "-B", str(src), "--out", str(out)], cwd=TD, capture_output=True, text=True,
                         timeout=900)
    assert run.returncode == 0, run.stderr[-500:]
    rep = json.loads(out.read_text(encoding="utf-8"))

assert rep["classification"] == "EXECUTED_CLASSICAL_EXACT_ORDER_MOCK"
assert rep["training_seed"] == 10694 and rep["holdout_seed"] == 157248369 and rep["repeats"] == 16
assert rep["source_sha256"] == PINNED
TR, HO = rep["training"], rep["holdout"]
assert len(TR) == len(HO) == 13 and set(TR) == set(HO) and "basic" in TR

# fixtures: disjoint primes and seeds
assert len(list(itertools.combinations(primes(13, 53), 2))) == 55 and len(list(itertools.combinations(primes(59, 97), 2))) == 36
assert 880 == 55 * 16 and 576 == 36 * 16
assert all(row["trials"] == 880 for row in TR.values()) and all(row["trials"] == 576 for row in HO.values())
assert all(row["success"] == row["trials"] for row in list(TR.values()) + list(HO.values()))

# regressions
LOCAL = 7 * sum((p - 1) * (q - 1) - 1 for p, q in itertools.combinations(primes(3, 31), 2))
assert LOCAL == 65681 == rep["regressions"]["local_order_checks"]
assert rep["regressions"]["ladder_checks"] == 10 * sum(range(2, 65)) == 20790

# observers, re-derived without the file's code
OB = rep["regressions"]["observers"]
sigs, orbs, sums = set(), set(), set()
for x, y, z, t in itertools.product(range(9), repeat=4):
    I = ((2 * y - 3 * x) % 9, (2 * z - 5 * x) % 9, (2 * t - 7 * x) % 9)
    S = (x + y + z + t) % 9
    sigs.add((I, S))
    orbs.add(I)
    sums.add(S)
assert len(sigs) == OB["PR94_states"] == 6561 and len(orbs) == OB["PR94_orbits"] == 729 and len(sums) == OB["PR94_sum_keys"] == 9
assert OB["PR106_register_permutations"] == math.factorial(9) == 362880
cands = [v for v in itertools.permutations(range(1, 10))
         if (sum(v[:3]), sum(v[3:6]), sum(v[6:])) == (13, 14, 18) and (sum(v[::3]), sum(v[1::3]), sum(v[2::3])) == (6, 15, 24)]
assert len(cands) == OB["PR106_exact_margin_candidates"] == 3
TARGET = (1, 5, 7, 2, 4, 8, 3, 6, 9)
assert [v for v in cands if v[4] % 2 == 0] == [TARGET] and [v for v in cands if v[1] % 2 == 1] == [TARGET]
assert OB["PR106_pair_signature_histogram"] == {"9": 3, "6": 9, "3": 3}

# structured fixtures: pairs with both p - 1 and q - 1 divisible by ell, ell in 3, 5, 7
def structured_pairs(lo, hi):
    return sum(1 for p, q in itertools.combinations(primes(lo, hi), 2) for ell in (3, 5, 7)
               if (p - 1) % ell == 0 and (q - 1) % ell == 0)


assert structured_pairs(13, 53) == 12 and structured_pairs(59, 97) == 11
assert all(row["trials"] == 12 for row in rep["structured_training"].values())
assert all(row["trials"] == 11 for row in rep["structured_holdout"].values())

# selection, re-derived from the printed rows
def score(row, w):
    return w * row["order_calls"] + row["post_mult"] + row["gcd_calls"] + row["remainder_tests"]


assert score(HO["ladder_precheck"], 10) == 15557 and score(HO["divisor"], 10) == 19957
gain10 = 1 - score(HO["ladder_precheck"], 10) / score(HO["divisor"], 10)
assert abs(gain10 - rep["selection"][0]["holdout_weighted_reduction"]) < 1e-12 and abs(gain10 - 0.2204740191) < 1e-9
assert rep["selection"][0]["training_choice"] == "ladder_precheck" and rep["selection"][0]["accepted_for_fixture_model"] is True
assert all(s["accepted_for_fixture_model"] is True for s in rep["selection"] + rep["structured_selection"])

# moduli and orders
assert 37 * 73 == 2701 and 7 * 31 == 217
R = rep["regressions"]["controls"]
assert R["structured_skip"]["divisor"]["factor"] == 73 and R["structured_reuse"]["reuse4"]["factor"] == 37
assert R["structured_skip"]["witness8"]["order_calls"] == 2 and R["structured_reuse"]["reuse4"]["order_calls"] == 2
assert R["odd_order"]["divisor"]["factor"] == 31 and R["odd_order"]["basic"]["factor"] is None
assert pow(137, 3, 2701) == 1 and pow(2, 15, 217) == 1 and pow(2, 5, 217) != 1 and pow(2, 3, 217) != 1

print("EGOR Shor Hybrid (pasted 2026-12-22): runs with -I -B, rc 0; fixtures 880 = 55 x 16 and 576 = 36 x 16; local-order checks "
      "65681 = 7 x 9383; ladder checks 20790; observers 6561 / 729 / 9 / 9! / 3 candidates; structured 12 and 11; holdout "
      "reduction 0.2204740191 at weight 10 = 1 - 15557 / 19957; no fault that changes a number")
