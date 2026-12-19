# CLASS: AUDIT
"""
Audit of the pasted EGOR skill-routing record (schema egor.skill.routing.v0.1, 2026-12-19, pasted with no words). Source as given, byte for
byte: records/pasted_egor_skill_routing_as_given_2026_12_19.json. EGOR is the owner's tool, so the timings and choices are the owner's results.
Later the same day the Skill Evolution package that wrote this record was uploaded; its run_001/routing.json is this file byte for
byte, and its ledger, primitive-call counts and case lists are rebuilt in math/theorems/pasted_egor_rsl_optima_skill_evolution_audit_2026_12_19.py.

VERDICTS (right / wrong, with the number)
  medians: every median_ns is the median of its nine paired samples -- right (shell_profile 172030.97 / 131149.67; period_batch
           280181.27 / 334947.17 / 307665.73).
  samples: every sample times 30 is a whole number of nanoseconds (5014017, 5160929, ... ) -- each of the 45 samples is a mean of 30 timed
           runs read in whole ns, consistent with "nine interleaved samples".
  shell_profile latency = reuse -- right: reuse / compose per pair = 0.7846 0.7624 0.7717 0.7719 0.7748 0.7810 0.6047 0.0858 0.7617,
           all <= 0.95 (5% improvement in each of the nine). At the medians reuse is 23.8% faster.
           Pair 8 of compose (1524879.6 ns, 8.86 x its median) is an outlier; the choice is the same without it (the other eight
           ratios are all <= 0.7846).
  period_batch latency = compose -- right: reuse / compose = 1.0356 .. 1.2992 (slower in all nine); normalize / compose = 0.9649 and
           0.9718 in pairs 5 and 6, 1.0851 .. 1.1320 in the rest -- never 5% better in all nine, so the composed baseline is kept.
           At the medians reuse is 19.5% slower, normalize 9.8% slower.
  sha256 = SHA-256 of the record without its sha256 field, keys sorted, separators "," and ":", no spaces, no newline -- right
           (ec66188a65e3038da60626b2f7d1f0dd16241c32fe5734fc4c9db53a874a6497); the same canonical form as kernel/sovereign_kernel_v3.py
           (_canonical: json.dumps(obj, sort_keys=True, separators=(",", ":")), hashed with sha256 for its chain).
  primitive_calls (reuse; normalize), ledger_head and cases (44; 7): the counts, the ledger and the case lists are not in the record, so
           these four values are the blocked checks.
  Reply-level faults (a number changes): none.

FALSIFICATION: any assertion failing.
"""
import hashlib
import json
import statistics
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = (ROOT / "records" / "pasted_egor_skill_routing_as_given_2026_12_19.json").read_text()
D = json.loads(RAW)
P = D["policies"]
assert D["schema"] == "egor.skill.routing.v0.1" and D["seed"] == 20281222 and len(D["ledger_head"]) == 64
assert set(P) == {"shell_profile", "period_batch"}
assert P["shell_profile"]["cases"] == 44 and P["period_batch"]["cases"] == 7
TH = "5% improvement in each of nine interleaved samples over composed version; otherwise retain baseline"
assert P["shell_profile"]["threshold"] == P["period_batch"]["threshold"] == TH

# medians and the 30-run means
TOTALS = {}
for name, p in P.items():
    for k, xs in p["paired_samples_ns"].items():
        assert len(xs) == 9 and statistics.median(xs) == p["median_ns"][k]
        t = [F(x).limit_denominator(1000) * 30 for x in xs]
        assert all(v.denominator == 1 for v in t) and all(abs(float(v) / 30 - x) < 1e-6 for v, x in zip(t, xs))
        TOTALS[(name, k)] = [int(v) for v in t]
assert TOTALS[("shell_profile", "compose")][:3] == [5014017, 5160929, 5185235]
assert sorted(TOTALS[("shell_profile", "compose")])[4] == 5160929 and sorted(TOTALS[("shell_profile", "reuse")])[4] == 3934490
assert sorted(TOTALS[("period_batch", "compose")])[4] == 8405438 and sorted(TOTALS[("period_batch", "reuse")])[4] == 10048415
assert sorted(TOTALS[("period_batch", "normalize")])[4] == 9229972


# the 5% rule, pair by pair
def choose(p, others):
    c = p["paired_samples_ns"]["compose"]
    winners = [k for k in others if all(x <= 0.95 * y for x, y in zip(p["paired_samples_ns"][k], c))]
    return winners


SP, PB = P["shell_profile"], P["period_batch"]
R_SP = [x / y for x, y in zip(SP["paired_samples_ns"]["reuse"], SP["paired_samples_ns"]["compose"])]
assert [round(v, 4) for v in R_SP] == [0.7846, 0.7624, 0.7717, 0.7719, 0.7748, 0.781, 0.6047, 0.0858, 0.7617]
assert choose(SP, ["reuse"]) == ["reuse"] and SP["latency"] == "reuse"
assert max(v for i, v in enumerate(R_SP) if i != 7) <= 0.7846 < 0.95
assert round(SP["paired_samples_ns"]["compose"][7] / SP["median_ns"]["compose"], 2) == 8.86
assert round(1 - SP["median_ns"]["reuse"] / SP["median_ns"]["compose"], 3) == 0.238
R_RE = [x / y for x, y in zip(PB["paired_samples_ns"]["reuse"], PB["paired_samples_ns"]["compose"])]
R_NO = [x / y for x, y in zip(PB["paired_samples_ns"]["normalize"], PB["paired_samples_ns"]["compose"])]
assert all(v > 1 for v in R_RE) and round(min(R_RE), 4) == 1.0356 and round(max(R_RE), 4) == 1.2992
assert [i + 1 for i, v in enumerate(R_NO) if v < 1] == [5, 6] and [round(R_NO[4], 4), round(R_NO[5], 4)] == [0.9649, 0.9718]
assert choose(PB, ["reuse", "normalize"]) == [] and PB["latency"] == "compose"
assert round(PB["median_ns"]["reuse"] / PB["median_ns"]["compose"] - 1, 3) == 0.195
assert round(PB["median_ns"]["normalize"] / PB["median_ns"]["compose"] - 1, 3) == 0.098

# the record's own hash
body = {k: v for k, v in D.items() if k != "sha256"}
CANON = json.dumps(body, sort_keys=True, separators=(",", ":"))
assert hashlib.sha256(CANON.encode()).hexdigest() == D["sha256"] == "ec66188a65e3038da60626b2f7d1f0dd16241c32fe5734fc4c9db53a874a6497"
assert hashlib.sha256((CANON + "\n").encode()).hexdigest() != D["sha256"]
assert hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != D["sha256"]
KERNEL = (ROOT / "kernel" / "sovereign_kernel_v3.py").read_text()
assert 'return json.dumps(obj, sort_keys=True, separators=(",", ":"))' in KERNEL
assert "hashlib.sha256(_canonical(" in KERNEL

print("medians right (5 of 5); every sample x 30 a whole number of ns")
print("shell_profile: reuse <= 0.95 x compose in all nine pairs (max 0.7846; pair 8 outlier 8.86 x) -> reuse, 23.8% faster at the median")
print("period_batch: reuse slower in all nine, normalize better only in pairs 5, 6 (3.5%, 2.8%) -> compose kept")
print("sha256 = SHA-256 of the canonical JSON without the hash field (sort_keys, ',' ':') -- right")
print("faults that change a number: none")
