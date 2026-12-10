"""Claim 37 (PROOF_OF_WORK.md:273-275): Pohlig-Hellman solves dlog in GF(37)* using only
subgroups of order 2 and 3, because the group order is 36 = 2^2 * 3^2.  Counts group multiplications."""
P, N, G = 37, 36, 2
mults = 0
def mul(a, b):
    global mults; mults += 1; return a * b % P
def pw(a, e):
    r, b = 1, a
    while e:
        if e & 1: r = mul(r, b)
        b = mul(b, b); e >>= 1
    return r
def ph(t):
    res = []
    for q, e in ((2, 2), (3, 2)):
        gq = pw(G, N // q); x = 0
        for k in range(e):
            y = mul(t, pw(pw(G, x), P - 2)) if x else t
            hk = pw(y, N // q ** (k + 1))
            d = next(d for d in range(q) if pw(gq, d) == hk)
            x += d * q ** k
        res.append((x, q ** e))
    (a1, m1), (a2, m2) = res
    return next(x for x in range(N) if x % m1 == a1 and x % m2 == a2)   # CRT, 36 candidates, no group ops
counts = []
for t in range(1, P):
    mults = 0; x = ph(t); counts.append(mults)
    assert pow(G, x, P) == t
print(f"Pohlig-Hellman correct for all 36 targets; group multiplications mean {sum(counts)/36:.1f}, max {max(counts)}")
print("largest prime subgroup searched: order 3; Shoup's generic bound is Omega(sqrt(largest prime factor of group order)) = Omega(sqrt 3), not Omega(sqrt 37)")
