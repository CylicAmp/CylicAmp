---
paths:
  - "cylicamp/**"
  - "pipeline_output.json"
  - "math/primes/meta_engine.py"
  - "math/primes/field_simulation.py"
  - "math/primes/ulam_spiral.py"
  - "math/theorems/cascade_8_13_24.py"
  - "math/theorems/medusa_v3_sovereign.py"
  - "math/lemmas/**"
  - "math/theorems/lucas_abbc_chain.py"
  - "math/theorems/sovereign_qr_closure.py"
  - "math/theorems/theorem_120_*"
  - "math/theorems/theorem_121_*"
  - "math/theorems/theorem_316_*"
---

<!-- Moved here from CLAUDE.md on 2026-12-12, unchanged, to bring CLAUDE.md under the 200-line target of the Claude Code
memory docs. Loads when Claude opens a file listed under paths:, and is read directly whenever its subject comes up.
CLAUDE.md points here; tests/test_memory_setup.py checks the pointer and the content. -->

## The Pipeline

The main entry point is `cylicamp/engine_integration.py`. Run it with:

```
python3 cylicamp/engine_integration.py
```

After every run it saves a complete JSON to `pipeline_output.json` — this is the user's independent verification copy. It must be committed to GitHub after every meaningful run.

### Pipeline Steps (seed 246, the reference seed)

| Step | Module | What it does |
|------|--------|--------------|
| 1 | `math/primes/meta_engine.py` | MetaEngine evolves a multiplier from the seed |
| 2 | `math/primes/field_simulation.py` | Field simulation; threshold feeds trajectory angle |
| 3 | `cylicamp/trajectory.py` | TrajectoryGenerator — PHI/PSI spiral |
| 4 | `cylicamp/insights.py` | InsightEngine — modular filter + weighted score |
| 5 | `cylicamp/duality.py` | DualityVerifier — DR=7 prime stability check |
| 6 | `math/primes/ulam_spiral.py` | Ulam spiral through GF(37) classification |
| 7 | `math/theorems/cascade_8_13_24.py` | Cascade {8,13,24} — 37 elements |
| 8 | `math/theorems/medusa_v3_sovereign.py` | Sovereign LOCKED/GATED/PURGE classification |
| 9 | `math/lemmas/abcabc_mod37_orbit.py` | ABCABC orbit position |
| 10 | `math/theorems/lucas_abbc_chain.py` | Lucas sequence orbit intersection |
| 11 | `math/theorems/sovereign_qr_closure.py` | Legendre symbol on orbit nodes |
| 12 | `math/lemmas/heartbeat_3cycle.py` | Heartbeat 3-cycle from seed residue |
| 13 | `cylicamp/provenance.py` | Provenance tracking — source of every claim |
| 14 | `math/theorems/theorem_120/121` | T120/121 digit pair (0.007, 0.008) → seed orbit |

### Reference Output (seed=246) — a REGRESSION FIXTURE, not a property of 246

**Read this block as a fixture.** It is the correct thing to diff against after a
code change, and a wrong value here means something broke. It is *not* evidence
that seed 246 is distinguished. A sweep over seeds 1..1110 (T316,
`math/theorems/theorem_316_t120_seed_class_mod_333_gf37.py`) splits its sixteen
values three ways:

- **8 are constant for every seed** — `Meta multiplier 8`, `Field threshold
  0.9500`, `Insight Score 104832`, `Spectrum Status FAIL`, `Stability Ratio
  0.0000`, and the G5 `all_checks_pass`/`aggregate_mod_p 11`/cage-integrity
  lines. `Insight Score` is byte-identical across all 1110 seeds tested. These
  carry **zero** information about which seed was supplied.
- **7 are pure functions of `seed mod 37`** (`Seed DR` is mod 9) — the 137-orbit
  `(18,24,32)`, `Heartbeat 24→32→18→24`, `Cascade 7/37`, `ABCABC pos 0`,
  `Sovereign status`, `Orbit QR`, `seed mod 37` itself. Every seed ≡ 24 (mod 37)
  reproduces them identically. These are facts about the **residue class**, not
  about 246.
- **1 distinguishes 246 from its own residue class** — the T120/121 line. It
  holds for 1 seed in 333.

The T120/121 gate reduces to two conditions, not five: `m1=7, m2=8, s=3` are
constants, so `m1+m2+s=18∈orbit`, `m2*(s+1)=32∈orbit` and
`DR(seed%37)=DR(m1+m2)` are all **forced** once `seed ≡ 24 (mod 37)` fixes the
orbit to {18,24,32}. What remains is `dr(seed)=3` (i.e. `seed ≡ 3 mod 9`) and
`seed ≡ 24 (mod 37)`; gcd(9,37)=1, so by CRT the passing set is exactly

    seed ≡ 246  (mod 333),    333 = 9 × 37

verified against the live pipeline outside the swept range. **So 246 is the
smallest member of that class, not a unique seed** — 579, 912, 1245, … all
reproduce this entire block. Do not cite any line of it as a property of 246.

(333 here is the same fact as T311's sub-grid difference `333 = 37 × 9` — "the 9
and the 37 together" — one fact, not two sightings.)


```
Seed:              246
Meta multiplier:   8
Field threshold:   0.9500
Insight Score:     104832.0000
Spectrum Status:   FAIL
Stability Ratio:   0.0000
Seed DR:           3
Seed mod 37:       24  (sovereign: False)
Seed 137-orbit:    (18, 24, 32)
Cascade orbit hits: 7/37
Sovereign status:  Node 24 -> Res 32 [PURGE]: res not in ST
ABCABC orbit pos:  0  (orbit start)
Lucas orbit hits:  [(5, 18)]
Orbit QR status:   {24: -1, 18: -1, 32: -1}  all non-QR: True
Heartbeat 3-cycle: 24 -> 32 -> 18 -> 24
T120/121 (0.007/0.008 → seed): s=3=DR(seed):True  m2*s=24=seed%37:True  m1+m2+s=18∈orbit:True  m2*(s+1)=32∈orbit:True  DR(seed%37)=6=DR(m1+m2):True
```
