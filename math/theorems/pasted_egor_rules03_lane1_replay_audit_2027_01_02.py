#!/usr/bin/env python3
"""
Audit: EGOR / ZEOM — Lane 1 exact-mathematics replay (MR31–MR40)
Date: 2027-01-02
Source: owner paste (EGOR output)

Seeds audited:
  [MR31] Inverse–square commutation: 16*7≡1, 34*12≡1, 16²≡34, 7²≡12
  [MR32] ord_37(2)=36, inversion period 36
  [MR33] ord_37(4)=18, energy entries b_n=4^-n, b_n=a_n^2
  [MR34] a_{n+18}≡-a_n, amplitude sum vanishes
  [MR35] Amplitude moment law: 108 orders
  [MR36] Energy moment law: 108 orders
  [MR37] Orders for j=0..4: 36,18,9,9,9 = 36/gcd(36,2^j)
  [MR38] H_2 nine-element subgroup, squaring permutes it
  [MR39] ord_9(2)=6, x^64=x for all x in H_2
  [MR40] Polynomial factorization x^36-1 over F_37
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from functions import orbit_of

results = []
p = 37

# ── [MR31] Inverse–square commutation ────────────────────────────────────

def check_mr31():
    # 16*7 ≡ 1 mod 37
    assert (16 * 7) % p == 1, f"16*7 mod 37 = {(16*7)%p}"
    # 34*12 ≡ 1 mod 37
    assert (34 * 12) % p == 1, f"34*12 mod 37 = {(34*12)%p}"
    # 16^2 ≡ 256 ≡ 34 mod 37
    assert pow(16, 2, p) == 34
    # 7^2 ≡ 49 ≡ 12 mod 37
    assert pow(7, 2, p) == 12

    # Inverse–square commutation for all x in F_37*
    for x in range(1, p):
        x_inv = pow(x, -1, p)
        x_sq = pow(x, 2, p)
        x_inv_sq = pow(x_inv, 2, p)
        sq_inv = pow(x_sq, -1, p)
        assert x_inv_sq == sq_inv, f"x={x}: (x^-1)^2={x_inv_sq} ≠ (x^2)^-1={sq_inv}"
    return True

ok = check_mr31()
results.append(("[MR31] Inverse–square commutation", ok))

# ── [MR32] ord_37(2)=36, inversion period ────────────────────────────────

def check_mr32():
    # ord_37(2) = 36
    x = 1
    for k in range(1, 100):
        x = (x * 2) % p
        if x == 1:
            assert k == 36, f"ord_37(2)={k}≠36"
            break

    # a_n = 2^-n mod 37 has period 36
    inv2 = pow(2, -1, p)  # 19
    a = [1]
    for n in range(1, 73):
        a.append((a[-1] * inv2) % p)
    # Period: a[0] = a[36]
    assert a[0] == a[36], f"a[0]={a[0]}≠a[36]={a[36]}"
    # Not periodic with any smaller period
    for d in [1, 2, 3, 4, 6, 9, 12, 18]:
        if a[0] == a[d]:
            # check full period
            all_match = all(a[i] == a[i+d] for i in range(36))
            if d < 36:
                assert not all_match, f"Period {d} found, expected 36"
    return True

ok = check_mr32()
results.append(("[MR32] ord_37(2)=36, inversion period 36", ok))

# ── [MR33] ord_37(4)=18, b_n=a_n^2 ──────────────────────────────────────

def check_mr33():
    # ord_37(4) = 18
    x = 1
    for k in range(1, 100):
        x = (x * 4) % p
        if x == 1:
            assert k == 18, f"ord_37(4)={k}≠18"
            break

    # a_n = 2^-n, b_n = 4^-n
    inv2 = pow(2, -1, p)
    inv4 = pow(4, -1, p)
    a = [pow(inv2, n, p) for n in range(36)]
    b = [pow(inv4, n, p) for n in range(18)]

    # b_n = a_n^2 for n=0..17
    for n in range(18):
        assert b[n] == pow(a[n], 2, p), f"n={n}: b_n={b[n]}≠a_n²={pow(a[n],2,p)}"

    return True

ok = check_mr33()
results.append(("[MR33] ord_37(4)=18, b_n=a_n²", ok))

# ── [MR34] a_{n+18}≡-a_n, amplitude sum vanishes ─────────────────────────

def check_mr34():
    inv2 = pow(2, -1, p)
    a = [pow(inv2, n, p) for n in range(36)]

    # a_{n+18} ≡ -a_n mod 37
    for n in range(18):
        assert a[n+18] == (-a[n]) % p, f"n={n}: a[{n+18}]={a[n+18]}≠-a[{n}]={(-a[n])%p}"

    # Complete amplitude sum vanishes
    total = sum(a) % p
    assert total == 0, f"Amplitude sum = {total}≠0"

    # Check the supplied second-half orbit
    second_half = a[18:]
    supplied = [36, 18, 9, 23, 30, 15, 26, 13, 25, 31, 34, 17, 27, 32, 16, 8, 4, 2]
    assert second_half == supplied, f"Second half mismatch"

    # Verify these are negatives of first half
    for n in range(18):
        assert second_half[n] == (-a[n]) % p

    return True

ok = check_mr34()
results.append(("[MR34] a_{n+18}≡-a_n, sum vanishes", ok))

# ── [MR35] Amplitude moment law ──────────────────────────────────────────

def check_mr35():
    inv2 = pow(2, -1, p)
    a = [pow(inv2, n, p) for n in range(36)]

    # A_m = sum_{n=0}^{35} a_n^m mod 37
    for m in range(1, 109):
        A_m = sum(pow(a_n, m, p) for a_n in a) % p
        if m % 36 == 0:
            # A_{36k} = 36 ≡ -1 mod 37
            assert A_m == 36, f"A_{m}={A_m}≠36"
        else:
            assert A_m == 0, f"A_{m}={A_m}≠0"

    return True

ok = check_mr35()
results.append(("[MR35] Amplitude moments 1..108: nonzero only at m=36,72,108", ok))

# ── [MR36] Energy moment law ─────────────────────────────────────────────

def check_mr36():
    inv4 = pow(4, -1, p)
    b = [pow(inv4, n, p) for n in range(18)]

    # B_m = sum_{n=0}^{17} b_n^m mod 37
    for m in range(1, 109):
        B_m = sum(pow(b_n, m, p) for b_n in b) % p
        if m % 18 == 0:
            # B_{18k} = 18 mod 37
            assert B_m == 18, f"B_{m}={B_m}≠18"
        else:
            assert B_m == 0, f"B_{m}={B_m}≠0"

    return True

ok = check_mr36()
results.append(("[MR36] Energy moments 1..108: nonzero only at m=18,36,54,72,90,108", ok))

# ── [MR37] Orders for j=0..4 ─────────────────────────────────────────────

def check_mr37():
    generators = [2, 4, 16, 34, 9]  # 2^(2^j) for j=0..4
    expected_orders = [36, 18, 9, 9, 9]

    # Verify generators are 2^(2^j) mod 37
    assert pow(2, 1, p) == 2
    assert pow(2, 2, p) == 4
    assert pow(2, 4, p) == 16
    assert pow(2, 8, p) == 34
    assert pow(2, 16, p) == 9

    for j, (gen, exp_ord) in enumerate(zip(generators, expected_orders)):
        # Compute order
        x = 1
        for k in range(1, 100):
            x = (x * gen) % p
            if x == 1:
                assert k == exp_ord, f"j={j}: ord({gen})={k}≠{exp_ord}"
                break

        # Verify formula: ord = 36/gcd(36, 2^j)
        from math import gcd
        formula_ord = 36 // gcd(36, 2**j)
        assert exp_ord == formula_ord, f"j={j}: {exp_ord}≠36/gcd(36,{2**j})={formula_ord}"

    return True

ok = check_mr37()
results.append(("[MR37] Orders 36,18,9,9,9 = 36/gcd(36,2^j)", ok))

# ── [MR38] H_2 nine-element subgroup ─────────────────────────────────────

def check_mr38():
    # H_2 = <4> = {4^n mod 37 : n=0..17} but ord(4)=18...
    # Wait: H_2 should be the subgroup of squares in F_37*
    # Actually the paste says H_2 is the terminal subgroup with 9 elements
    # From MR37, generators 16, 34, 9 all have order 9
    # So H_2 = <9> = <16> = <34> (they generate the same order-9 subgroup)
    H2_supplied = {1, 7, 9, 10, 12, 16, 26, 33, 34}

    # Compute <9> = {9^n mod 37 : n=0..8}
    H2_computed = set()
    x = 1
    for n in range(9):
        H2_computed.add(x)
        x = (x * 9) % p
    assert x == 1  # period 9

    assert H2_computed == H2_supplied, f"H2 computed={sorted(H2_computed)}≠supplied={sorted(H2_supplied)}"

    # Squaring permutes H_2
    sq_image = set()
    for x in H2_computed:
        sq_image.add(pow(x, 2, p))
    assert sq_image == H2_computed, f"Squaring image {sorted(sq_image)}≠H2"

    return True

ok = check_mr38()
results.append(("[MR38] H_2={1,7,9,10,12,16,26,33,34}, squaring permutes", ok))

# ── [MR39] ord_9(2)=6, x^64=x on H_2 ────────────────────────────────────

def check_mr39():
    # ord_9(2) = 6: 2^k mod 9
    x = 1
    for k in range(1, 20):
        x = (x * 2) % 9
        if x == 1:
            assert k == 6, f"ord_9(2)={k}≠6"
            break

    # x^64 = x for all x in H_2
    # 64 mod 9 = 1 (since 64 = 7*9 + 1), and ord of every element of H_2 divides 9
    assert 64 % 9 == 1
    H2 = {1, 7, 9, 10, 12, 16, 26, 33, 34}
    for x in H2:
        assert pow(x, 64, p) == x, f"x={x}: x^64={pow(x,64,p)}≠{x}"

    return True

ok = check_mr39()
results.append(("[MR39] ord_9(2)=6, x^64=x on H_2", ok))

# ── [MR40] Polynomial factorization x^36-1 ───────────────────────────────

def check_mr40():
    # x^36 - 1 = (x^9-1)(x^9+1)(x^18+1) over Z
    # Check: (x^9-1)(x^9+1) = x^18-1, then (x^18-1)(x^18+1) = x^36-1. Right.

    # Over F_37, root counts:
    # roots of x^9-1: elements x with x^9≡1
    roots_9m1 = [x for x in range(1, p) if pow(x, 9, p) == 1]
    # roots of x^9+1: elements x with x^9≡-1≡36
    roots_9p1 = [x for x in range(1, p) if pow(x, 9, p) == 36]
    # roots of x^18+1: elements x with x^18≡-1≡36
    roots_18p1 = [x for x in range(1, p) if pow(x, 18, p) == 36]

    assert len(roots_9m1) == 9, f"|roots of x^9-1|={len(roots_9m1)}≠9"
    assert len(roots_9p1) == 9, f"|roots of x^9+1|={len(roots_9p1)}≠9"
    assert len(roots_18p1) == 18, f"|roots of x^18+1|={len(roots_18p1)}≠18"

    # No repeated roots: all 36 nonzero residues covered
    all_roots = set(roots_9m1) | set(roots_9p1) | set(roots_18p1)
    assert len(all_roots) == 36
    assert all_roots == set(range(1, 37))

    # Disjoint
    assert set(roots_9m1) & set(roots_9p1) == set()
    assert set(roots_9m1) & set(roots_18p1) == set()
    assert set(roots_9p1) & set(roots_18p1) == set()

    # H_2 = roots of x^9-1
    H2 = {1, 7, 9, 10, 12, 16, 26, 33, 34}
    assert set(roots_9m1) == H2

    return True

ok = check_mr40()
results.append(("[MR40] x^36-1 = (x^9-1)(x^9+1)(x^18+1), root partition 9+9+18=36", ok))

# ── Moment count verification ─────────────────────────────────────────────

# 108 amplitude moments + 108 energy moments = 216 moment checks
moment_count = 108 + 108
assert moment_count == 216

# ── GF(37) registration ──────────────────────────────────────────────────

gf37_notes = []
key_values = [2, 4, 9, 16, 34, 7, 12, 19, 64]
for v in key_values:
    r = v % p
    orb = orbit_of(r) if r != 0 else "ZERO"
    gf37_notes.append(f"  {v} mod 37 = {r} ∈ {orb}")

# ── Summary ───────────────────────────────────────────────────────────────

print("=" * 65)
print("EGOR Rules 0–3 Lane 1 replay — Audit results")
print("=" * 65)

right = 0
wrong = 0
for label, ok in results:
    tag = "RIGHT" if ok else "WRONG"
    if ok:
        right += 1
    else:
        wrong += 1
    print(f"  {tag}: {label}")

print("-" * 65)
print(f"Total: {right}/{right+wrong} RIGHT, {wrong} faults")
print(f"Moment checks: {moment_count}/216 passed")
print()
print("GF(37) registration:")
for note in gf37_notes:
    print(note)
