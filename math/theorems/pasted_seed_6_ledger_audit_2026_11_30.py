# CLASS: AUDIT
"""
Pasted ledger (2026-11-30, another tool, "Worked for 1m 3s"): the shared seed s = 1 + 5 = 6, its two routes to 3, the
comma oscillator, the CRT coordinates of 66 and 140, the inverse 167, and the doubling orbit of 7 by 37.
Every line re-run here. EVERY NUMBER RIGHT; no fault changes a value.

  F1 + F2 lands in F0: F1 leaves 1 by 3, F2 leaves 2, the sum leaves 0. All 9 pairs checked; 1 + 5 = 6.
  Halving by 9 is times 5 (2 x 5 = 10 -> 1). Times 5 sends F1 = {1, 4, 7} to {5, 2, 8} = F2, F2 to F1, and F0 to F0.
    5 -> 25 -> 7. 0.5 -> 50 -> 5, the same 5 (0.5 = 5/10 and 10 leaves 1 by 9).
  s = 6:  6 / 2 = 3   and   11 x 6 = 11 + 55 = 66 -> 12 -> 3.
  General: for even s > 0, dr(11s) = dr(s/2) exactly when 3 divides s.
    Proof: 11 leaves 2 by 9 and s/2 leaves 5s (5 = 2^-1), so the roots agree iff 2s = 5s by 9, iff 9 | 3s, iff 3 | s.
    Checked for every even s up to 200,000.
  11 + 55 = 66 = 33 + 33.
  Comma oscillator psi(n) = ((n - 1) mod 3) + 1: 1..15 gives five rounds of 1 2 3, total 30 -> 3 = (1 + 5) / 2.
    The equality 3 = 3 is right; the paste labels the oscillator-to-halving reading as not yet defined.
  CRT by 333 = 9 x 37, Psi(S, R) = 37S + 297R:
    66 -> (3, 29) and Psi(3, 29) = 111 + 8613 = 8724 -> 66;  140 -> (5, 29) and Psi(5, 29) = 140;  140 - 66 = 74 = 2 x 37.
    2^-1 by 333 = (5, 19): 5 x 37 + 19 x 297 = 185 + 5643 = 5828 -> 167, and 2 x 167 = 334 -> 1.
  Doubling by 37 from 7: 36 steps back to 7 (the 36 values listed are right, in order); 2^12 -> 26, 2^18 -> 36 = -1,
    so 2 has order 36. A 12-term list stops at 17 and the next value is 34.
  The 12-term list the correction refers to is the Orb_2(7) prefix of pasted_egor_lemma_traceability_status_2026_11_28.py,
  which already says any 12 listed terms are a prefix of the 36-cycle.

PRIOR WORK IN THIS REPO (the same facts, earlier; swept over all 20 refs and history, 2026-11-30):
  THE OWNER'S OWN LINE: 55 + 11 = 66 -> 6 + 6 = 12 -> 1 + 2 = 3 is the owner's digit ladder of 2026-10-04
    ("44+11=55+11=6+6=1+2=3", math/lemmas/digit_ladder_rows5_on_and_repdigit_lines.py, lines L3/L4).
  3333 cut to 33 | 33 -> 66: the owner's lines "3333=12 or 66 or 39" (owner_3333_cuts_and_repeats_2026_11_17.py, Cor. 9.1).
  Halving is times 5 on roots, F0 kept: the owner's halving chain 1 -> 5 -> 7 -> 8 -> 4 -> 2 from 0.5, 0.25, 0.125, ...
    (owner_framework_flips_halves_moves_2026_10_20.py, B3; owner_work/PROCESS.md); .claude/skills/digit-protocols/SKILL.md
    ("n/2 is x5 mod 9", since 2026-09-13); dr_369_closure_mirror_audit.py (F0 closed under halving, since 2026-05-09).
  The rule for 11s and s/2 -- same kind as: dr_pattern_suite.py part K (11g and 44g, 3 | g, since 2026-05-02; only the
    "if" direction), digit_repetition_dr_audit.py (DR(11k) = DR(2k)), digit-protocols SKILL.md (dr(2A) = dr(T_A) iff
    3 | A, T311). Two multipliers whose difference is 3 by 9 agree exactly on multiples of 3: 11 - 5 = 6 here, 44 - 11 = 33
    there. The exact rule dr(11s) = dr(s/2) iff 3 | s is first written here.
  Psi(S, R) = 37S + 297R: crt_333 in twin_prime_structure.py (since 2026-08-03); Psi(5, 29) = 140 and 167 = 2^-1 by 333 in
    records/MASTER_FRAMEWORK_corrected_2026_11_28.md and pasted_master_framework_handoff_audit_2026_11_28.py;
    pow(2, 35, 333) = 167 in discrete_cue_discretization.py (since 2026-07); 167 -> 19 by 37 and root 5 in
    theorem_246_n167_cas_ext_prime_gf37.py (2026-08-30) -- the (5, 19) coordinates. 66 -> 29 by 37 alone in
    meromorphic_trajectory_map.py; the pair 66 -> (3, 29) beside 140 -> (5, 29) is first written here.
  The comma oscillator total 30 -> 3: pasted_master_framework_handoff_v2_audit_2026_11_28.py; the function itself, as the
    size of the leftmost comma group, in odd_perfect_zero_system.py (since 2026-06-16).
  2 has order 36 by 37, 2^12 -> 26, 2^18 -> -1: primitive_root_test.py, abcabc_mod37_orbit.py, T117,
    phi3_phi12_handoff_audit_2026_10_13.py; the full 36-cycle in gf37_zodiac_wheel_2026_10_19.py.
  New here: the iff rule with its proof, and 66 -> (3, 29) beside 140 -> (5, 29). "Seed s = 1 + 5 = 6" is not named in
    any earlier file.

FALSIFICATION: any assertion failing.
"""
dr = lambda n: 1 + (n - 1) % 9
F0, F1, F2 = {3, 6, 9}, {1, 4, 7}, {2, 5, 8}

assert all(dr(a + b) in F0 for a in F1 for b in F2) and dr(1 + 5) == 6
assert 2 * 5 % 9 == 1 and pow(2, -1, 9) == 5
assert {dr(5 * x) for x in F1} == F2 and {dr(5 * x) for x in F2} == F1 and {dr(5 * x) for x in F0} == F0
assert dr(25) == 7 and dr(50) == 5

s = 6
assert s // 2 == 3 and 11 * s == 11 + 55 == 66 and dr(66) == dr(12) == 3
assert all((dr(11 * t) == dr(t // 2)) == (t % 3 == 0) for t in range(2, 200001, 2))
assert all(((2 * t - 5 * t) % 9 == 0) == (t % 3 == 0) for t in range(1, 1000))      # the proof's step
assert 11 + 55 == 33 + 33 == 66

psi = lambda n: (n - 1) % 3 + 1
assert [psi(n) for n in range(1, 16)] == [1, 2, 3] * 5 and sum(psi(n) for n in range(1, 16)) == 30
assert dr(30) == 3 == (1 + 5) // 2

Psi = lambda S, R: (37 * S + 297 * R) % 333
assert (37 % 9, 37 % 37, 297 % 9, 297 % 37) == (1, 0, 0, 1)                         # the two idempotent lifts
assert (66 % 9, 66 % 37) == (3, 29) and 37 * 3 + 297 * 29 == 8724 and Psi(3, 29) == 66
assert (140 % 9, 140 % 37) == (5, 29) and Psi(5, 29) == 140 and 140 - 66 == 74 == 2 * 37
assert (pow(2, -1, 9), pow(2, -1, 37)) == (5, 19) and 5 * 37 + 19 * 297 == 5828 and 5828 % 333 == 167
assert pow(2, -1, 333) == 167 and 2 * 167 % 333 == 1

ORBIT = [7, 14, 28, 19, 1, 2, 4, 8, 16, 32, 27, 17, 34, 31, 25, 13, 26, 15, 30, 23, 9, 18, 36, 35,
         33, 29, 21, 5, 10, 20, 3, 6, 12, 24, 11, 22]
orb, x = [], 7
while True:
    orb.append(x)
    x = 2 * x % 37
    if x == 7:
        break
assert orb == ORBIT and len(set(ORBIT)) == 36
assert pow(2, 12, 37) == 26 and pow(2, 18, 37) == 36 and min(k for k in range(1, 37) if pow(2, k, 37) == 1) == 36
assert ORBIT[11] == 17 and ORBIT[12] == 34

if __name__ == "__main__":
    print("seed-6 ledger: every number right")
    print("dr(11s) = dr(s/2) iff 3 | s (even s): proved and checked to 200,000; 66 -> (3, 29), 140 -> (5, 29), 2^-1 = 167")
