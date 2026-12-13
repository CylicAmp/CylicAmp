# CLASS: AUDIT
"""
Audit of a pasted run summary (2026-12-13), one line of JSON with no other words; kept as given in
records/pasted_run_summary_json_as_given_2026_12_13.md. The message does not name the tool or the run it came from.

RIGHT (re-run below):
  * records: inherited 807,802 + new 47 = total 807,849.
  * tables: 105 - 102 inherited = 3 new tables (the JSON gives no count of new tables; 3 is the difference).
  * registers and carriers: 18 registers with 17 distinct carriers leaves 18 - 17 = 1 repeat, so exactly one carrier is held by two
    registers -- the one the JSON names, shared_carrier 333. The counts agree with each other.
  * mpmath 1.3.0 is a released version (the one installed here); precision_runs [35, 55] reads as two working precisions, 35 and 55
    digits, the usual way to see that a result does not move with precision.
  * 333 = 3^2 x 37 = 9 x 37. In the repo the same carrier is in FARM 124 ("Harvest the complete 333-state carrier": the permanent
    133 + 2j runs through every residue mod 333, records/pasted_farm124_as_given_2026_12_11.md) and in FARM 094 (the 37 seam, 333 | t,
    carriers 6, 37, 111, 222, 333, 666; math/theorems/pasted_farm094_double_twin_audit_2026_12_10.py).
  * factorizations: 522 = 2 x 3^2 x 29 = 18 x 29 (29 checks per register if they are split evenly -- the JSON does not say so);
    77 = 7 x 11; 47 prime; 807,849 = 3^2 x 7 x 12,823; 807,802 = 2 x 403,901.

CONNECTED IN THE OWNER'S REPO:
  * the owner's p36/run.py (records/p_files/p36/run.py, hash matches the owner's SHA256SUMS list): modulus M = 333, the units coprime
    to 333 (216 of them, laid out on a 6 x 4 grid of cells of 9 by 2 mod 9 and 2 mod 37), mpmath at mp.dps = 35 -- the same carrier,
    the same coprime test and the first of the two precisions in this summary. p36 also inherits from its parent: it reads
    p34/results.json and replays the old autocorrelation rows before adding its own, the same parent -> new records pattern as
    inherited_records + new_records here. Audit: math/theorems/pasted_p36_crt333_channels_farm059_audit_2026_12_10.py.
  * FARM 124: "Harvest the complete 333-state carrier" -- the permanent 133 + 2j runs through every residue mod 333 once.
  * FARM 094: the 37 seam, 333 | t, carriers 6, 37, 111, 222, 333, 666.
  * coprime_carriers 15 of 17: 333 = 9 x 37 is not coprime to 333's own factors, so if the test is coprime to 3 and 37 (p36's test),
    the shared carrier 333 is one of the 2 that fail it.
  * the carrier list, the 77 operators and the parent file (SHA-256 db8bc0c1..., no file in the repository has it) are not in the
    paste; every count above is checked against the others.

FALSIFICATION: any assertion failing.
"""
import json
import pathlib
import re

from sympy import factorint, isprime

ROOT = pathlib.Path(__file__).resolve().parents[2]
PASTE = ('{"checks_passed": 522, "inherited_tables": 102, "inherited_records": 807802, "tables": 105, "total_records": 807849, '
         '"operators": 77, "new_records": 47, "registers": 18, "distinct_carriers": 17, "coprime_carriers": 15, "shared_carrier": 333, '
         '"parent_sha256": "db8bc0c1706dfb3dd9c6be7be8b3432915cb79d3af2515340bba18f653cee780", "precision_runs": [35, 55], '
         '"mpmath_version": "1.3.0"}')
D = json.loads(PASTE)

# the paste as kept in records/ is this same JSON
kept = (ROOT / "records" / "pasted_run_summary_json_as_given_2026_12_13.md").read_text()
assert json.loads(re.search(r"```json\n(.*?)\n```", kept, re.S).group(1)) == D

# records
assert D["inherited_records"] + D["new_records"] == D["total_records"] == 807849
# tables
NEW_TABLES = D["tables"] - D["inherited_tables"]
assert NEW_TABLES == 3
# registers vs carriers: one repeat, one shared carrier named
REPEATS = D["registers"] - D["distinct_carriers"]
assert REPEATS == 1 and isinstance(D["shared_carrier"], int)
assert D["coprime_carriers"] <= D["distinct_carriers"] and D["distinct_carriers"] - D["coprime_carriers"] == 2
# 333 and the repo's 333 carrier
assert factorint(D["shared_carrier"]) == {3: 2, 37: 1} and D["shared_carrier"] == 9 * 37
farm124 = (ROOT / "records" / "pasted_farm124_as_given_2026_12_11.md").read_text()
assert "333-state carrier" in farm124
assert sorted({(133 + 2 * j) % 333 for j in range(333)}) == list(range(333))      # FARM 124: every residue mod 333 once
assert len({(133 + 2 * j) % 333 for j in range(333)}) == 333
farm094 = (ROOT / "math" / "theorems" / "pasted_farm094_double_twin_audit_2026_12_10.py").read_text()
assert "333 | t" in farm094
# the owner's p36/run.py: carrier 333, units coprime to 333, mpmath at 35 digits, parent results inherited
p36 = (ROOT / "records" / "p_files" / "p36" / "run.py").read_text()
assert "M=333" in p36 and "gcd(x,M)==1" in p36 and "mp.mp.dps=35" in p36 and "p34/results.json" in p36
from math import gcd
assert sum(1 for x in range(333) if gcd(x, 333) == 1) == 216 == 6 * 4 * 9
assert gcd(D["shared_carrier"], 333) == 333
# factorizations
assert factorint(D["checks_passed"]) == {2: 1, 3: 2, 29: 1} and D["checks_passed"] == D["registers"] * 29
assert factorint(D["operators"]) == {7: 1, 11: 1}
assert isprime(D["new_records"])
assert factorint(D["total_records"]) == {3: 2, 7: 1, 12823: 1}
assert factorint(D["inherited_records"]) == {2: 1, 403901: 1} and isprime(403901)
# precision and version
assert D["precision_runs"] == [35, 55] and D["mpmath_version"] == "1.3.0"
# parent hash: well-formed, and not one of the FARM 124 payload hashes
assert re.fullmatch(r"[0-9a-f]{64}", D["parent_sha256"])
assert D["parent_sha256"] not in (ROOT / "records" / "farm124" / "SHA256SUMS.txt").read_text()

print("records 807802 + 47 = 807849 right; tables 105 - 102 = 3 new; registers 18 - distinct carriers 17 = 1 shared (333 = 9 x 37)")
print("522 = 18 x 29, 77 = 7 x 11, 47 prime; parent file db8bc0c1... not in the repository")
print("all assertions passed")
