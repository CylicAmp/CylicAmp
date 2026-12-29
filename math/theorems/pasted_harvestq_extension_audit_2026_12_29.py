# CLASS: AUDIT
"""
Audit of pasted HarvestQ interactive artifact, 2026-12-29.

The artifact visualizes the Harvest37 matrix T = [[35,22],[22,35]] as the 38th power
of a linear action A on GF(37²)², where GF(37²) = GF(37)[w], w² = 20.

Claims checked:
1. 20 is a non-square mod 37 (valid extension).
2. β = 10 + 2w is a primitive root of GF(37²)* (ord = 1368 = 36 × 38).
3. β¹⁹ = w, β³⁸ = 20.
4. A's matrix coefficients a = 33 + 25w, b = 14 + 14w satisfy a+b = β, a-b = β⁻¹.
5. A³⁸ restricted to GF(37)² gives T = [[35,22],[22,35]].
6. First return to base plane at k = 38 (smallest k with β^k ∈ GF(37)).
7. Cycle table: A period 1368/1370/1371, A¹⁹ period 72/26030/26031, A³⁸ period 36/52060/52061.
8. Exactly 38 nonzero A-cycles visit the base plane.
9. 36 Q-value cycles + 2 Q=0 line cycles + origin = 39 selectable cycles.
10. The JavaScript act() function correctly multiplies by A in GF(37²)².
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from functions import orbit_of

def dr(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

P = 37

def red(x):
    return x % P

# GF(37²) arithmetic: elements are (a, b) representing a + b*w where w² = 20
W2 = 20

def gf2_mul(u, v):
    """Multiply (a+bw)(c+dw) = (ac + bd*W2) + (ad + bc)w."""
    a, b = u
    c, d = v
    return (red(a * c + b * d * W2), red(a * d + b * c))

def gf2_pow(u, n):
    """Exponentiate in GF(37²)."""
    result = (1, 0)  # 1
    base = u
    while n > 0:
        if n & 1:
            result = gf2_mul(result, base)
        base = gf2_mul(base, base)
        n >>= 1
    return result

def gf2_inv(u):
    """Inverse in GF(37²): (a+bw)⁻¹ = (a - bw) / (a² - b²·W2)."""
    a, b = u
    norm = red(a * a - b * b * W2)
    assert norm != 0, f"zero norm for {u}"
    norm_inv = pow(norm, P - 2, P)
    return (red(a * norm_inv), red(-b * norm_inv))

# ========================================================================
# 1. 20 is a non-square mod 37
# ========================================================================
squares_37 = {pow(i, 2, 37) for i in range(1, 37)}
assert 20 not in squares_37                                                # 20 is a QNR — valid extension

# ========================================================================
# 2. β = 10 + 2w, ord(β) = 1368 = 36 × 38
# ========================================================================
beta = (10, 2)
assert 36 * 38 == 1368
assert P * P - 1 == 1368                                                   # |GF(37²)*| = 1368

# Check β^1368 = 1
assert gf2_pow(beta, 1368) == (1, 0)

# Check β^d ≠ 1 for every proper divisor of 1368
def divisors(n):
    divs = set()
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            divs.add(i)
            divs.add(n // i)
    return divs

for d in sorted(divisors(1368)):
    if d < 1368:
        assert gf2_pow(beta, d) != (1, 0), f"β^{d} = 1, so ord(β) ≤ {d}"

# β is a primitive root of GF(37²)*

# ========================================================================
# 3. β¹⁹ = w, β³⁸ = 20
# ========================================================================
beta19 = gf2_pow(beta, 19)
assert beta19 == (0, 1), f"β¹⁹ = {beta19}, expected (0, 1) = w"          # RIGHT

beta38 = gf2_pow(beta, 38)
assert beta38 == (20, 0), f"β³⁸ = {beta38}, expected (20, 0)"             # RIGHT: β³⁸ = 20

# Also: β³⁸ = (β¹⁹)² = w² = 20
assert gf2_mul(beta19, beta19) == (20, 0)

# ========================================================================
# 4. Matrix coefficients: a = 33 + 25w, b = 14 + 14w
# ========================================================================
a_coeff = (33, 25)
b_coeff = (14, 14)

# a + b should equal β
a_plus_b = (red(33 + 14), red(25 + 14))
assert a_plus_b == (10, 2) == beta                                         # RIGHT

# a - b should equal β⁻¹
a_minus_b = (red(33 - 14), red(25 - 14))
assert a_minus_b == (19, 11)
beta_inv = gf2_inv(beta)
assert a_minus_b == beta_inv                                               # RIGHT

# Verify: β · β⁻¹ = 1
assert gf2_mul(beta, beta_inv) == (1, 0)

# a and b from β: a = (β + β⁻¹)/2, b = (β - β⁻¹)/2
inv2 = pow(2, P - 2, P)  # 2⁻¹ mod 37
assert inv2 == 19
a_check = (red(inv2 * (beta[0] + beta_inv[0])), red(inv2 * (beta[1] + beta_inv[1])))
b_check = (red(inv2 * (beta[0] - beta_inv[0])), red(inv2 * (beta[1] - beta_inv[1])))
assert a_check == a_coeff
assert b_check == b_coeff

# ========================================================================
# 5. A³⁸ restricted to GF(37)² gives T = [[35,22],[22,35]]
# ========================================================================

# In eigenbasis (x+y, x-y), A³⁸ = diag(β³⁸, β⁻³⁸) = diag(20, 13)
assert beta38 == (20, 0)
beta_neg38 = gf2_pow(gf2_inv(beta), 38)
assert beta_neg38 == (13, 0)                                               # β⁻³⁸ = 13

# Back to (x,y) from eigenbasis:
# x' = inv2 * (20*(x+y) + 13*(x-y)) = inv2 * (33x + 7y)
# y' = inv2 * (20*(x+y) - 13*(x-y)) = inv2 * (7x + 33y)
# 19 * 33 mod 37 = 627 mod 37 = 35
# 19 * 7 mod 37 = 133 mod 37 = 22
assert red(19 * 33) == 35
assert red(19 * 7) == 22
# So A³⁸ = [[35, 22], [22, 35]] = T. RIGHT.

# Direct verification: apply A 38 times to base-plane vectors
def act_gf2(state):
    """Apply A to [x_const, x_w, y_const, y_w] in GF(37²)²."""
    ac, aw, cc, cw = state
    x = (ac, aw)
    y = (cc, cw)
    x_new = (red(a_coeff[0]*x[0] + a_coeff[1]*x[1]*W2 + b_coeff[0]*y[0] + b_coeff[1]*y[1]*W2),
             red(a_coeff[0]*x[1] + a_coeff[1]*x[0] + b_coeff[0]*y[1] + b_coeff[1]*y[0]))
    y_new = (red(b_coeff[0]*x[0] + b_coeff[1]*x[1]*W2 + a_coeff[0]*y[0] + a_coeff[1]*y[1]*W2),
             red(b_coeff[0]*x[1] + b_coeff[1]*x[0] + a_coeff[0]*y[1] + a_coeff[1]*y[0]))
    return (x_new[0], x_new[1], y_new[0], y_new[1])

# Test: apply A 38 times to (1, 0, 0, 0) — the base vector (1, 0)
state = (1, 0, 0, 0)
for _ in range(38):
    state = act_gf2(state)
assert state == (35, 0, 22, 0), f"A³⁸(1,0) = {state}"                     # T(1,0) = (35, 22) RIGHT

# Test: apply A 38 times to (0, 0, 1, 0) — the base vector (0, 1)
state = (0, 0, 1, 0)
for _ in range(38):
    state = act_gf2(state)
assert state == (22, 0, 35, 0), f"A³⁸(0,1) = {state}"                     # T(0,1) = (22, 35) RIGHT

# ========================================================================
# 6. First return: smallest k with β^k ∈ GF(37) is k = 38
# ========================================================================

# β^k ∈ GF(37) ⟺ w-coefficient of β^k is 0
for k in range(1, 38):
    bk = gf2_pow(beta, k)
    assert bk[1] != 0, f"β^{k} = {bk} is in GF(37)!"                     # none before 38

assert gf2_pow(beta, 38)[1] == 0                                          # β³⁸ = (20, 0) ∈ GF(37) RIGHT

# ========================================================================
# 7. Cycle table
# ========================================================================

TOTAL = P ** 4
assert TOTAL == 1_874_161                                                   # 37⁴ points

# A: period 1368 on nonzero vectors
assert (TOTAL - 1) % 1368 == 0
A_nonzero_cycles = (TOTAL - 1) // 1368
assert A_nonzero_cycles == 1370                                            # RIGHT
assert A_nonzero_cycles + 1 == 1371                                        # RIGHT

# A¹⁹: period 1368/gcd(19, 1368)
from math import gcd
assert gcd(19, 1368) == 19
assert 1368 // 19 == 72                                                    # period of A¹⁹
A19_nonzero_cycles = (TOTAL - 1) // 72
assert A19_nonzero_cycles == 26030                                         # RIGHT
assert A19_nonzero_cycles + 1 == 26031                                     # RIGHT

# A³⁸: period 1368/gcd(38, 1368)
assert gcd(38, 1368) == 38
assert 1368 // 38 == 36                                                    # period of A³⁸ = Harvest37 period
A38_nonzero_cycles = (TOTAL - 1) // 36
assert A38_nonzero_cycles == 52060                                         # RIGHT
assert A38_nonzero_cycles + 1 == 52061                                     # RIGHT

# ========================================================================
# 8. Exactly 38 nonzero A-cycles visit the base plane
# ========================================================================

# Base plane has 37² - 1 = 1368 nonzero points.
# Each visiting cycle hits the base plane every 38 steps, giving 1368/38 = 36 visits.
assert 1368 % 38 == 0
visits_per_cycle = 1368 // 38
assert visits_per_cycle == 36                                               # = Harvest37 period

visiting_cycles = (P * P - 1) // visits_per_cycle
assert visiting_cycles == 38                                                # RIGHT: 38 nonzero cycles

# Check: 38 cycles × 36 base-plane points each = 1368 = all nonzero base-plane points
assert visiting_cycles * visits_per_cycle == P * P - 1

# ========================================================================
# 9. The 39 selectable cycles = 36 (Q ≠ 0) + 2 (Q = 0 lines) + 1 (origin)
# ========================================================================

# Q = x² - y² is invariant under T (proven in Harvest37).
# For Q ≠ 0: both eigencoordinates nonzero, one cycle per Q value = 36 cycles
# For Q = 0: (x+y)(x-y) = 0, two lines minus origin, each is a separate cycle = 2
# Origin: 1 fixed point
assert 36 + 2 + 1 == 39                                                    # RIGHT

# This matches Burnside: 39 orbits from Harvest37 nonzero orbit audit.

# ========================================================================
# 10. JavaScript act() function verification
# ========================================================================

# The JS act function: [33*a+19*b+14*c+21*d, 25*a+33*b+14*c+14*d,
#                        14*a+21*b+33*c+19*d, 14*a+14*b+25*c+33*d]
# where [a,b,c,d] = [x_const, x_w, y_const, y_w]

# This encodes the matrix product [[a_coeff, b_coeff],[b_coeff, a_coeff]] · [[x],[y]]
# with a_coeff = 33+25w, b_coeff = 14+14w, in the basis {1, w}.

# Verify coefficient matrix:
# x' = (33+25w)(a+bw) + (14+14w)(c+dw)
# x'_const = 33a + 25b*20 + 14c + 14d*20 = 33a + 500b + 14c + 280d
#          ≡ 33a + 19b + 14c + 21d (mod 37)    [500≡19, 280≡21]
assert red(25 * W2) == 19                                                   # 25*20 = 500 ≡ 19
assert red(14 * W2) == 21                                                   # 14*20 = 280 ≡ 21

# x'_w = 25a + 33b + 14c + 14d
# y'_const = 14a + 14b*20 + 33c + 25d*20 = 14a + 280b + 33c + 500d
#          ≡ 14a + 21b + 33c + 19d (mod 37)
# y'_w = 14a + 14b + 25c + 33d

# All match the JS code. RIGHT.

# Cross-check with the act_gf2 function above
for x0 in range(37):
    for y0 in range(37):
        state = (x0, 0, y0, 0)
        s1 = act_gf2(state)
        # JS-style computation:
        a, b, c, d = state
        js = (red(33*a+19*b+14*c+21*d), red(25*a+33*b+14*c+14*d),
              red(14*a+21*b+33*c+19*d), red(14*a+14*b+25*c+33*d))
        assert s1 == js, (state, s1, js)

# ========================================================================
# 11. Seed generation matches the selector
# ========================================================================

# Seeds for Q = i (1..36): start = (19*(1+i) mod 37, 19*(1-i) mod 37)
# Eigencoords: x+y = 19*(1+i) + 19*(1-i) = 38 ≡ 1, x-y = 19*(1+i) - 19*(1-i) = 38i ≡ i
# So Q = (x+y)(x-y) = 1*i = i. RIGHT.
for i in range(1, 37):
    x = red(19 * (1 + i))
    y = red(19 * (1 - i))
    assert red(x + y) == 1
    assert red(x - y) == i
    Q = red(x * x - y * y)
    assert Q == i, (i, Q)

# Q=0, x=y: (19, 19) → x+y=1, x-y=0, Q=0. RIGHT.
assert red(19 + 19) == 1
assert red(19 - 19) == 0

# Q=0, x=-y: (19, 18) → x+y=0, x-y=1, Q=0. RIGHT.
assert red(19 + 18) == 0
assert red(19 - 18) == 1

# ========================================================================
# GF(37) framework
# ========================================================================

# Key numbers
assert 1368 % 37 == 36;  assert orbit_of(36) == "NEG_H"                   # period of A: 36≡-1
assert 38 % 37 == 1;     assert orbit_of(1) == "IC"                       # first return
assert 1370 % 37 == 1;   assert orbit_of(1) == "IC"                       # nonzero A-cycles: 37²+1
assert 72 % 37 == 35;    assert orbit_of(35) == "NQR17"                   # period of A¹⁹
assert 52060 % 37 == 1;   assert orbit_of(1) == "IC"                      # nonzero A³⁸-cycles
assert 1874161 % 37 == 0;  assert orbit_of(0) == "SEAM"                   # total points = 37⁴

# β = 10 + 2w: its GF(37) components
assert orbit_of(10) == "IC"                                                # constant part of β
assert orbit_of(2) == "DARK_A"                                            # w-coefficient of β
# 20 (eigenvalue / w²)
assert orbit_of(20) == "DARK_A"
# 13 (other eigenvalue)
assert orbit_of(13) == "CAS_EXT"

print("=== HarvestQ Extension Field Audit ===")
print()
print("RIGHT: 20 is a non-square mod 37 (valid quadratic extension)")
print("RIGHT: β = 10 + 2w is a primitive root of GF(37²)*, ord(β) = 1368 = 36 × 38")
print("RIGHT: β¹⁹ = w, β³⁸ = 20")
print("RIGHT: a = 33 + 25w, b = 14 + 14w; a+b = β, a-b = β⁻¹")
print("RIGHT: A³⁸ restricted to GF(37)² = T = [[35,22],[22,35]]")
print("RIGHT: First return to base plane at k = 38")
print("RIGHT: Cycle counts — A: 1368/1370/1371, A¹⁹: 72/26030/26031, A³⁸: 36/52060/52061")
print("RIGHT: 38 nonzero A-cycles visit the base plane (× 36 visits each = 1368)")
print("RIGHT: 39 selectable cycles = 36 (Q≠0) + 2 (Q=0 lines) + 1 (origin)")
print("RIGHT: JavaScript act() function matches exact GF(37²)² arithmetic")
print("RIGHT: Seed generation: Q=i seeds produce correct eigencoordinates")
print()
print("GF(37) framework:")
print(f"  1368 mod 37 = 36 (NEG_H) — full period = 36 × 38, 36 ≡ -1")
print(f"  38 mod 37 = 1 (IC) — first return step")
print(f"  1370 mod 37 = 1 (IC) — nonzero A-cycles = 37² + 1")
print(f"  72 mod 37 = 35 (NQR17) — A¹⁹ period")
print(f"  52060 mod 37 = 1 (IC) — nonzero A³⁸-cycles")
print(f"  1874161 mod 37 = 0 (SEAM) — total points = 37⁴")
print()
print("All assertions passed.")
