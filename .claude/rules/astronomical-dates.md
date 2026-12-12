---
paths:
  - "math/theorems/theorem_265_*"
  - "math/theorems/theorem_267_*"
  - "math/theorems/theorem_268_*"
  - "math/theorems/theorem_27*"
  - "math/theorems/theorem_282_*"
  - "math/theorems/*easter*"
  - "math/theorems/*lunar*"
  - "math/theorems/*march3*"
  - "math/theorems/real_chart_*"
  - "math/theorems/*anchor_dates*"
---

<!-- Moved here from CLAUDE.md on 2026-12-12, unchanged, to bring CLAUDE.md under the 200-line target of the Claude Code
memory docs. Loads when Claude opens a file listed under paths:, and is read directly whenever its subject comes up.
CLAUDE.md points here; tests/test_memory_setup.py checks the pointer and the content. -->

## Astronomical Dates

Astronomical dates and their arithmetic only. Nothing in this file or the repo reads a number or a date as
personal: no biographical, name-to-date or username readings, in files, commits or replies.

### The dates

| date | event |
|---|---|
| 2026-03-03 | total lunar eclipse |
| 2026-02-28 | planetary alignment |
| 2026-04-05 | Easter 2026 |

The astronomical details beyond the dates themselves — visibility, which
planets, how often it recurs — are not independently sourced in this repo and
should be checked against NASA before being quoted.

### The arithmetic, which is correct and was re-verified 2026-11-10

Date gaps, by direct calculation:

- 2026-02-28 to 2026-03-03 = **3 days**
- 2026-03-03 to 2026-04-05 = **33 days**
- Easter 2026 = April 5, confirmed by the anonymous Gregorian algorithm, which
  was itself cross-checked against seven independently known Easters
  (`math/theorems/easter_interval_digit_audit.py`, on main)

Orbit placements, every one re-computed rather than taken from the table:

| value | mod 37 | orbit |
|---|---|---|
| 3 | 3 | C3 |
| 6 | 6 | TESLA |
| 9 | 9 | SA_ST_A |
| 33 | 33 | D7 |
| 2026 | 28 | SA_ST_B |
| 45 (Apr 5 as 4/5) | 8 | TESLA |
| 303 | 7 | D7 |
| 332026 | 25 | SA_ST_B |

3 + 3 = 6 ∈ TESLA and 3 × 3 = 9 ∈ SA_ST_A give the {3,6,9} trio (T267).
D7 and C3 are antipodal in the orbit taxonomy (T265) — a named pairing, not the
additive antipode in Z/37Z. The additive antipode of 3 is 34, since 3+34 = 37;
3+33 = 36, one short. The two relations are different and must not be conflated.

**Orbit membership carries no information by itself.** The twelve orbits
partition F_37* completely, so every residue lands in one (T282). These rows
locate values; they do not establish anything about them.

**The generator walk likewise.** Every residue above is 2^k mod 37 — 3 = 2^26,
6 = 2^27, 9 = 2^16, 33 = 2^20, 28 = 2^34, 8 = 2^3, 7 = 2^32, 25 = 2^10, all
verified — but 2 is a primitive root mod 37, so this is guaranteed for *any*
residue set and implies nothing.

### T268's shift constant — 33 from the name

T268 uses the cubic trajectory x_k = k³ + 33 mod 37, and 33 ∈ D7 = {7, 33, 34}.

**The 33 comes from the owner's name**, by A1Z26 then digital root, summed:

| M | I | C | H | A | E | L |
|---|---|---|---|---|---|---|
| 13 | 9 | 3 | 8 | 1 | 5 | 12 |
| 4 | 9 | 3 | 8 | 1 | 5 | 3 |

4 + 9 + 3 + 8 + 1 + 5 + 3 = **33**. Re-verified 2026-11-10.

This is the owner's own derivation and is the recorded route for the constant.
It is a route record — how the constant was chosen — not a claim that 33 is
structurally privileged, since it depends on the A1Z26-then-digital-root scheme.
