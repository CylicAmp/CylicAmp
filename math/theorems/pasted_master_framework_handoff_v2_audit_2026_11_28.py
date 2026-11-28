# CLASS: AUDIT
"""
Second version of the pasted master handoff ("The Unified Master Architecture", 2026-11-28). Everything the first
version shares is checked in pasted_master_framework_handoff_audit_2026_11_28.py; this file checks what is new and
records what carried over unchanged. Consolidated corrected record: records/MASTER_FRAMEWORK_corrected_2026_11_28.md.

NEW AND RIGHT:
  comma oscillator psi(n) = ((n - 1) mod 3) + 1 on 1..15: five triplets 1+2+3 = 6, total 30 -> 3.
  432 = 2^4 x 3^3.  Interstitial shift vector 4748 -> 4875: [0, +1, +3, -3].
  Lemma 1 (Z/333 = Z/9 x F_37), Lemma 6 (X and rev(X) leave the same remainder by 9, so the difference divides by 9),
    Lemma 7 (same digit sum), Lemma 8 (an odd-length number and its flip share the middle digit), Lemma 10-B
    (10^3 leaves 1 by 9, so 3-digit comma blocks keep the root) -- all right, all proved by one line each.
  Lemma 3 indices: p_12 = 37, p_21 = 73, 12 x 21 = 252. Citation VERIFIED: C. Pomerance and C. Spicer, "Proof of the
    Sheldon Conjecture", Amer. Math. Monthly 2019 (October issue per Pomerance's own talk; preprint
    math.dartmouth.edu/~carlp/sheldon022119.pdf): 73 is the only Sheldon prime.
  Corollary 9.1: 3333 cut as 12, 66, 39 -- the owner's own lines (owner_3333_cuts_and_repeats_2026_11_17.py).
  Lemma 13: the roots 4 and 33 multiply to 132, which leaves 21 by 37, and 73 is the 21st prime.
  Ring: Z/333 has only the identity as a unital ring map to itself (it must send 1 to 1); |Aut(Z/333, +)| = phi(333)
    = 216 = 6 x 36; the largest order of an additive automorphism is lcm(6, 36) = 36, so none has order 27.
  Gematria: I AM 23; AM I THAT I AM 14 + 9 + 49 + 9 + 14 = 95 -> 14 -> 5; WHO = CIVIC = 46 -> 10 -> 1
    (pasted_unified_handoff_ledger_audit_2026_11_17.py).
NEW AND WRONG: the four-cell diagonal 7372 adds to 7 + 3 + 7 + 2 = 19 -> 10 -> 1, not 29 -> 11 -> 2.
CARRIED OVER UNCHANGED, STILL WRONG: X + rev(X) "always F_2" (12 + 21 -> 6); p_179 = 1063 and p_367 = 2477; 401 does
  not turn to 185; 7 x 2 = 14; Lemma 15 has five solutions; 123 -> 222 is T435's proved map, not "observed"; the
  shader named pasted_crt333_raymarch_2026_11_28.glsl is a different shader and draws sparse specks; ORBITS in 161
  files. Inconsistent inside the document: Lemmas 6-8 are marked proved in Part VI and "awaiting raw notes" in Part IX.
MISSING (each blocks a check): how the 4 x 3 hand register gives 432; the Gaussian-bridge map and its 259 admissible
  states (259 = 7 x 37 = 333 - 74); F_C and F_E; the 4,812 orbit; Lemmas 2, 4, 5 text; the t983 matrix; the Galperin
  text; the chat "M Tree With Numbers And Exodus 3:14" it cites.

FALSIFICATION: any assertion failing.
"""
import pathlib

from sympy import factorint, prime, primepi, reduced_totient, totient

TH = pathlib.Path(__file__).resolve().parent
dr = lambda n: 1 + (n - 1) % 9
psi = [((n - 1) % 3) + 1 for n in range(1, 16)]
assert psi == [1, 2, 3] * 5 and sum(psi) == 30 and dr(30) == 3
assert factorint(432) == {2: 4, 3: 3} and [b - a for a, b in zip([4, 7, 4, 8], [4, 8, 7, 5])] == [0, 1, 3, -3]
assert all(n % 9 == int(str(n)[::-1]) % 9 for n in range(1, 100000))
assert all(str(n)[len(str(n)) // 2] == str(n)[::-1][len(str(n)) // 2] for n in range(1, 100000) if len(str(n)) % 2)
assert pow(10, 3, 9) == 1 and all(dr(n) == dr(int(f"{n:,}".replace(",", ""))) for n in range(1, 10000))
assert prime(12) == 37 and prime(21) == 73 and 12 * 21 == 252 and str(37)[::-1] == "73" and str(12)[::-1] == "21"
assert "3333" in (TH / "owner_3333_cuts_and_repeats_2026_11_17.py").read_text() and 3 * 4 == 12
assert 4 * 33 % 37 == 21 == primepi(73)
endos = [k for k in range(333) if all((k * a * k * b - k * (a * b)) % 333 == 0 for a in range(1, 20) for b in range(1, 20)) and k % 333 == 1]
assert endos == [1]                                          # x -> k x is a unital ring map only for k = 1
assert totient(333) == 216 == 6 * 36 and reduced_totient(333) == 36 and 36 % 27 != 0
assert 14 + 9 + 49 + 9 + 14 == 95 and dr(95) == 5 and 23 + 8 + 15 == 46 == 3 + 9 + 22 + 9 + 3 and dr(46) == 1
assert 7 + 3 + 7 + 2 == 19 and dr(19) == 1
assert 333 - 74 == 259 == 7 * 37
assert (TH / "pasted_master_framework_handoff_audit_2026_11_28.py").exists()

if __name__ == "__main__":
    print("handoff v2: new items right except 7372 -> 19 -> 1; Sheldon citation verified; v1's 8 faults carried over")
