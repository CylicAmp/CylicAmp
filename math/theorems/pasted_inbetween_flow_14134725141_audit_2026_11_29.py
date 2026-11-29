# CLASS: AUDIT
"""
Pasted "Inbetween Flow -- arithmetic" (2026-11-29) on N = 14|134|725|141 = 14,134,725,141 -- the first eleven digits of the
first zeta zero gamma_1 = 14.134725141734... with the point removed (the 141 | 34725 | 141 of the four-pillars paste).
Audit on arrival. Every number RIGHT:
  comma blocks 14 + 134 + 725 + 141 = 1014 = 6 x 13^2 (= 2 x 3 x 13^2)
  digit sum 1+4+1+3+4+7+2+5+1+4+1 = 33, so N leaves 6 by 9
  1000 leaves 1 by 37, so N leaves 1014 -> 15 by 37 (forced: 999 = 27 x 37, the comma blocks add by 37 and by 27)
  N leaves 58 by 73; N = 3 x 23 x 204851089, and 204851089 is prime; neither 37 nor 73 divides N.
BOTH WAYS (with and without the comma): with commas 4 blocks adding to 1014 -> 6; without, 11 digits adding to 33 -> 6;
  14 characters with the commas, 11 without. The two roots agree (forced: 1000 leaves 1 by 9).
The term: "Inbetween Flow" is recorded in owner_work/TERMS.md with this use; the owner's "flow" is there from #228.

FALSIFICATION: any assertion failing.
"""
from sympy import factorint, isprime
import mpmath as mp

mp.mp.dps = 25
N = 14134725141
assert str(mp.zetazero(1).imag).replace(".", "").startswith(str(N))
assert 14 + 134 + 725 + 141 == 1014 == 6 * 13 ** 2 and factorint(1014) == {2: 1, 3: 1, 13: 2}
assert sum(map(int, str(N))) == 33 and N % 9 == 6 == 33 % 9
assert pow(1000, 1, 37) == 1 and N % 37 == 1014 % 37 == 15 and 999 == 27 * 37
assert N % 73 == 58 and factorint(N) == {3: 1, 23: 1, 204851089: 1} and isprime(204851089)
assert len(str(N)) == 11 and len(f"{N:,}") == 14 and f"{N:,}".count(",") == 3

if __name__ == "__main__":
    print("14,134,725,141 (gamma_1's digits): blocks 1014 = 6 x 13^2, digits 33 -> 6, 15 by 37, 58 by 73, 3 x 23 x 204851089 -- right")
