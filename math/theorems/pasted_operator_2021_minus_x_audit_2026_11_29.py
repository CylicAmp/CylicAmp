# CLASS: AUDIT
"""
Pasted "Algebraic & Modular Mechanics of the Operator f(x) = 787 - x + 1234" (2026-11-29). Audit on arrival.

RIGHT (every number):
  f(x) = 2021 - x; x + f(x) = 2021; f(f(x)) = x; centre 1010.5; 2021 = 43 x 47 (both prime, 4 apart).
  787: prime, the 138th; root 4; 10 by 37 (10 = 12^6, in the order-9 group <7>); 121 = 11^2 by 333.
  1234 = 2 x 617; root 1; 13 by 37; 235 by 333.   2021: root 5; 23 by 37 (= -14); 23 by 333.
  by 9: f(x) = 5 - x; f(x) = x only at x = 7 (2x = 5, 5 x 5 = 25 -> 7): f(7) = 2014 -> 7; f(5) = 2016 = 9 x 224 -> 9;
    3, 6, 9 -> 2, 8, 5.
  by 37: f(x) = 23 - x; f(23) = 1998 = 54 x 37 = 6 x 333 = 2 x 999 -> 0 by 9, 37, 333, 999;
    f(14) = 2007 = 9 x 223 -> 9 by 9, 9 by 37 (9 = 12^7 in <7>), 9 by 333.
  f(7) = 2014 leaves 16 by 37 and by 333, and 16 = 7^-1 (7 x 16 = 112 = 3 x 37 + 1).
WRONG (a label): "Fixed point: Psi(5, 23) = 23" -- Psi(n mod 9, n mod 37) = n mod 333 for EVERY n (checked to 3000);
  23 reconstructs itself like any number. Also the 7 is a fixed point by 9 only (by 37, f(7) = 2014 -> 16, not 7).
FORCED: x = 23 is the zero of f by 333 because 2021 leaves 23 by 333.
CONNECTIONS: 787 is the owner's mirror (7, 87, 787 and the walk; math/lemmas/aba_palindrome_walk.py); 1234 leaves 13 by
  37 (CLAUDE.md, cipher_123_1234.py); 1998 = 6 x 333 is the sum of the turns of 729 and of 189
  (owner_369_729_189_rotations_flips_2026_11_19.py); 2021 - x is the same kind of fold as the nines complement
  9999 - X (T364) and the row mirror 202 - x of the 99-row sums.

FALSIFICATION: any assertion failing.
"""
import pathlib

from sympy import factorint, isprime, primepi

TH = pathlib.Path(__file__).resolve().parent
f = lambda x: 787 - x + 1234
dr = lambda n: 1 + (n - 1) % 9
psi = lambda s, r: (37 * s + 297 * r) % 333
assert f(0) == 2021 and all(x + f(x) == 2021 and f(f(x)) == x for x in range(-50, 3000)) and 2021 / 2 == 1010.5
assert factorint(2021) == {43: 1, 47: 1} and 47 - 43 == 4
assert isprime(787) and primepi(787) == 138 and dr(787) == 4 and 787 % 37 == 10 == pow(12, 6, 37) and 787 % 333 == 121 == 11 ** 2
assert pow(10, 9, 37) == 1 and pow(7, 3, 37) == 10
assert factorint(1234) == {2: 1, 617: 1} and dr(1234) == 1 and 1234 % 37 == 13 and 1234 % 333 == 235
assert dr(2021) == 5 and 2021 % 37 == 23 == 37 - 14 and 2021 % 333 == 23
assert [x for x in range(9) if (5 - x) % 9 == x % 9] == [7] and dr(f(7)) == 7 and f(5) == 2016 == 9 * 224
assert [dr(f(x)) for x in (3, 6, 9)] == [2, 8, 5]
assert f(23) == 1998 == 54 * 37 == 6 * 333 == 2 * 999 and 1998 % 9 == 0
assert f(14) == 2007 == 9 * 223 and 2007 % 37 == 9 == pow(12, 7, 37) and 2007 % 333 == 9
assert f(7) % 37 == 16 == f(7) % 333 and 7 * 16 % 37 == 1
assert psi(5, 23) == 23 and all(psi(n % 9, n % 37) == n % 333 for n in range(3000))
assert 729 + 297 + 972 == 1998 == 189 + 891 + 918
assert (TH.parent / "lemmas" / "aba_palindrome_walk.py").exists() and "1998" in (TH / "owner_369_729_189_rotations_flips_2026_11_19.py").read_text()

if __name__ == "__main__":
    print("f(x) = 2021 - x: every number right; 'Psi(5,23) = 23 fixed point' is true of every n; f(23) = 1998 = the 729/189 turn sums")
