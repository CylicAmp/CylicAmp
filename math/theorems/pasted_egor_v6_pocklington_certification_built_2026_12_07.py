# CLASS: AUDIT
"""
The owner's pasted "EGOR V6 -- Recursive certification" (2026-12-07), from the owner's own tool, so the owner's work.
The owner's lines this file checks (word for word):
  "For primes below 2^64 the verifier uses deterministic SymPy primality. Above that boundary it recursively checks
   Pocklington certificates. For each certified prime divisor q of F, where F divides N-1 and F^2>N, a witness a is checked
   for a^(N-1)=1 mod N and gcd(a^((N-1)/q)-1,N)=1. Each prime divisor of N then has p=1 mod F, hence exceeds sqrt(N),
   proving primality. The certificate builder tries bases 2..65."
  "factorint starts at limit 100000; composite pieces are refined at limit 1000000. Probable primality is a scheduling
   hint, not proof."
  "For full N-1 factorizations, the engine derives exact multiplicative order by removing prime factors from N-1, and
   verifies the order independently by modular exponentiation and all prime-divisor tests."
  "An initial serialization issue (integer keys sorted differently before and after JSON loading) was fixed by using
   string keys in event records; fresh replay now reproduces results and snapshot bytes."
  "Snapshot hashes detect accidental changes, not malicious edits."

RIGHT (re-run below, every line):
  * The Pocklington argument as stated is complete: ord_p(a) divides N-1 and does not divide (N-1)/q, so q^v_q(N-1) divides
    ord_p(a), which divides p-1; so F | p-1, p > F > sqrt(N); N has no prime factor <= sqrt(N), so N is prime. The witness
    may differ for each q (the proof is per q); one base for all q is a special case. Built here as `certify` + an independent
    `verify`; accepted on 98 primes: 37, 73, 137, the Mersenne primes 2^89-1, 2^107-1, 2^127-1, six safe primes above 2^64
    (N-1 = 2p), and ALL 86 primes in [2^64, 2^64 + 4096] (86 of 86 certify, none left unresolved); refuses every composite
    tested.
  * Negative controls (the two the paste says it ran, here on its own mathematics): for every composite N < 1500, every
    F | N-1 with F^2 > N and every choice of bases, no certificate exists (0 found; Carmichael 561 fails the gcd test for
    q = 2 on all 319 coprime bases a in 2..560; phi(561) = 320 less a = 1); a valid certificate with one prime dropped (F^2 <= N) or one base replaced by a failing
    one is rejected by the independent verifier; 318665857834031151167461 = 399165290221 x 798330580441 (the repo's
    try-to-disprove example, called prime by Miller-Rabin with witnesses 2..37) gets no certificate and is composite.
  * "Deterministic below 2^64": SymPy's isprime agrees with a separate Miller-Rabin (the first 12 primes as bases, proved
    sufficient below 3.3e24) on every n < 2*10^5, on 30,000 random n < 2^64, and on 2047, 3215031751, 3825123056546413051
    (composite, strong pseudoprimes to small base sets) and 2^64 - 59 (the largest prime below 2^64).
  * Exact order by removing prime factors from N-1 equals SymPy's n_order for every prime N < 1500 and every base; the
    independent check (a^t = 1 and a^(t/q) != 1 for every prime q | t) passes for each.
  * The JSON fault is real and is the one the repo already met: a dict {9: .., 10: ..} dumped with sort_keys is ordered 9, 10;
    loaded, its keys are the strings "10" < "9" (text order) and the same dump is ordered "10", "9": different bytes from the
    same data. String keys from the start (the paste's fix), or a round trip before hashing, give identical bytes.
  * Arithmetic of the paste: 119 + 7 = 126 rules; 8 + 4 = 12 branches; 7 + 3 supporting certificates = 10.

BUILT ON THE REPO:
  * panning_engine.py `_digest` hashes the saved fields through a JSON round trip for exactly the fault above (the digest
    is the same before and after a save / load); `Panner.save()` states the same limit as the paste's last sentence: a hash
    detects accidental change, and without an anchor held elsewhere a forger who rebuilds the chain is not detected
    (records/HANDOFF_UNIFIED_2026_12_02.md section 23.1).
  * The repo's safe-prime / Sophie Germain framework (CLAUDE.md, analysis 5): a safe prime N = 2p + 1 has N - 1 = 2p, so one
    prime p with p^2 > N certifies it (Pocklington with F = p); the safe primes above 2^64 below are the one-level case.
  * 37 (N - 1 = 4 x 9, F = 9), 73 (N - 1 = 8 x 9, F = 9) and 137 (N - 1 = 8 x 17, F = 17) certify at once; 2701 = 37 x 73 and
    18907 = 7 x 37 x 73 get none.
  * try-to-disprove skill example (the 24-digit Miller-Rabin false positive) is the case a Pocklington certificate cannot
    be fooled by.

MISSING (blocks one named check each; nothing else here depends on them):
  * certify_update.py, results.json, state/ and the embedded V5 archive: the V5 snapshot hash 3e4fabd8...a14d, the 119 -> 126
    rules, the eight completely factored branches and the four unresolved (97, 157, 169, 195), the 15 V4 certificates, the
    5001-index classifier comparison and the byte-identical replay cannot be re-run.
  * What P_m is and what the twelve branches index: the paste never defines them, so "a certified prime factor of P_m with
    exact order becomes a divisibility rule" is not checked.

FALSIFICATION: any assertion failing.
"""
import hashlib
import json
import random
from math import gcd, prod

from sympy import factorint, isprime, n_order, nextprime, primerange

TWO64 = 2 ** 64


# ---------------------------------------------------------------- the owner's method, built
def prime_pieces(n, lim1=100000, lim2=1000000, factor=factorint):
    """Factor n with factorint at limit 100000, then refine composite pieces at limit 1000000. Returns {prime: exponent} for
    the pieces that are PROBABLY prime (a scheduling hint) and the unfactored composite cofactors. `factor` is injectable:
    SymPy's factorint still applies rho and p-1 inside a limit, and what it returns can depend on earlier work in the process,
    so the two-stage logic is tested with a deterministic trial-division factorer."""
    f = factor(n, limit=lim1)
    known, rest = {}, []
    for p, e in f.items():
        if isprime(p):
            known[p] = known.get(p, 0) + e
        else:
            for p2, e2 in factor(p, limit=lim2).items():
                if isprime(p2):
                    known[p2] = known.get(p2, 0) + e * e2
                else:
                    rest.append((p2, e * e2))
    return known, rest


def certify(n, depth=0, hint=True):
    """Certificate for 'n is prime', or None. Below 2^64: deterministic isprime. Above: Pocklington with F | n - 1, F^2 > n,
    F made of certified primes q, one base a_q in 2..65 per q."""
    if n < 2:
        return None
    if n < TWO64:
        return {"n": n, "kind": "deterministic"} if isprime(n) else None
    if hint and not isprime(n):                           # probable primality as a scheduling hint only, never as proof
        return None
    known, _ = prime_pieces(n - 1)
    chosen, F = [], 1
    for q in sorted(known, reverse=True):                # large primes first: F^2 > n sooner
        sub = certify(q, depth + 1, hint)
        if sub is None:
            continue
        chosen.append((q, known[q], sub))
        F *= q ** known[q]
        if F * F > n:
            break
    if F * F <= n:
        return None
    bases = {}
    for q, _, _ in chosen:
        base = next((a for a in range(2, 66) if pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1) // q, n) - 1, n) == 1), None)
        if base is None:
            return None
        bases[q] = base
    return {"n": n, "kind": "pocklington", "F": F,
            "primes": [{"q": q, "e": e, "cert": sub, "a": bases[q]} for q, e, sub in chosen]}


def verify(c):
    """Independent check of a certificate, recursively; trusts nothing but arithmetic and deterministic isprime below 2^64."""
    n = c["n"]
    if c["kind"] == "deterministic":
        return n < TWO64 and isprime(n)
    if c["kind"] != "pocklington" or n < TWO64:
        return False
    F = 1
    for item in c["primes"]:
        q, e, a = item["q"], item["e"], item["a"]
        if item["cert"]["n"] != q or not verify(item["cert"]):
            return False
        if (n - 1) % (q ** e) or pow(a, n - 1, n) != 1 or gcd(pow(a, (n - 1) // q, n) - 1, n) != 1:
            return False
        F *= q ** e
    return F == c["F"] and (n - 1) % F == 0 and F * F > n


def exact_order(a, n, fac):
    """Order of a modulo the prime n by removing prime factors q of n - 1 while a^(t/q) = 1."""
    t = n - 1
    for q in fac:
        while t % q == 0 and pow(a, t // q, n) == 1:
            t //= q
    return t


def order_checks(a, n, t):
    return pow(a, t, n) == 1 and all(pow(a, t // q, n) != 1 for q in factorint(t))


# ---------------------------------------------------------------- certificates: accepted
SMALL = [37, 73, 137]
for p in SMALL:
    c = certify(p)
    assert c == {"n": p, "kind": "deterministic"} and verify(c)
mersenne = [2 ** 89 - 1, 2 ** 107 - 1, 2 ** 127 - 1]
for m in mersenne:
    c = certify(m)
    assert c is not None and c["kind"] == "pocklington" and verify(c) and c["F"] ** 2 > m and (m - 1) % c["F"] == 0
safe, p = [], nextprime(2 ** 63)
while len(safe) < 6:                                      # safe primes N = 2p + 1 above 2^64, p below it
    if p < TWO64 and isprime(2 * p + 1):
        safe.append(2 * p + 1)
    p = nextprime(p)
for n in safe:
    c = certify(n)
    assert n > TWO64 and c["kind"] == "pocklington" and verify(c)
    assert [item["q"] for item in c["primes"]][0] == (n - 1) // 2                      # F = p: N - 1 = 2p
    assert all(item["cert"]["kind"] == "deterministic" for item in c["primes"])
accepted = 3 + len(mersenne) + len(safe)
for n in primerange(2 ** 64, 2 ** 64 + 2 ** 12):          # every prime just above 2^64
    c = certify(n)
    assert c is not None and verify(c)
    accepted += 1
assert accepted == 3 + len(mersenne) + len(safe) + 86 == 98, accepted         # all 86 primes in [2^64, 2^64 + 4096] certify

# ---------------------------------------------------------------- certificates: refused
for n in (2701, 18907, 333, 561, 341, 1105, 2047, 3215031751, 3825123056546413051):
    assert certify(n) is None
big_comp = 318665857834031151167461
assert big_comp == 399165290221 * 798330580441 and not isprime(big_comp) and certify(big_comp) is None
assert 2 ** 89 - 1 != 2 ** 89 + 1 and certify(2 ** 89 + 1) is None and certify(2 ** 127 + 1) is None

# Without the probable-prime hint the Pocklington test itself must refuse every composite above 2^64: Fermat pseudoprimes
# (Carmichael numbers of the Chernick form (6k+1)(12k+1)(18k+1)), prime squares, products of two primes, 2^89 + 1.
def chernick(start):
    k = start
    while True:
        a, b, c = 6 * k + 1, 12 * k + 1, 18 * k + 1
        if isprime(a) and isprime(b) and isprime(c):
            return k, a * b * c
        k += 1
k0, carm = chernick(2 ** 21)
assert carm > TWO64 and all(pow(a, carm - 1, carm) == 1 for a in range(2, 66) if gcd(a, carm) == 1)       # a Fermat pseudoprime to every base
composites = [carm, (2 ** 61 - 1) ** 2, (2 ** 61 - 1) * (2 ** 31 - 1) * 8191 * 3, 2 ** 89 + 1, big_comp * 2 ** 7 + 0, nextprime(2 ** 40) * nextprime(2 ** 41)]
assert all(c > TWO64 and not isprime(c) for c in composites)
for c in composites:
    assert certify(c, hint=False) is None and certify(c) is None
assert certify(2 ** 89 - 1, hint=False) is not None                       # the same call without the hint still certifies a prime

found = 0                                                 # no composite N < 1500, F | N - 1, F^2 > N, bases a: no certificate
for n in range(4, 1500):
    if isprime(n):
        continue
    fac = factorint(n - 1)
    divs = [1]
    for q, e in fac.items():
        divs = [d * q ** k for d in divs for k in range(e + 1)]
    for F in divs:
        if F * F <= n:
            continue
        qs = [q for q in fac if F % q == 0]
        for a in range(2, n):
            if gcd(a, n) == 1 and pow(a, n - 1, n) == 1 and all(gcd(pow(a, (n - 1) // q, n) - 1, n) == 1 for q in qs):
                found += 1
assert found == 0
assert [a for a in range(2, 561) if gcd(a, 561) == 1 and gcd(pow(a, 280, 561) - 1, 561) == 1] == []     # 561: q = 2 always fails
assert sum(1 for a in range(2, 561) if gcd(a, 561) == 1) == 319 == 2 * 10 * 16 - 1       # phi(561) = 320, less a = 1

good = certify(safe[0])                                   # tampering is caught by the independent verifier
assert verify(good)
import copy
dropped = copy.deepcopy(good)
dropped["primes"] = []
dropped["F"] = 1
assert not verify(dropped)                                # F^2 <= N
bad_base = copy.deepcopy(good)
n0 = bad_base["n"]
q0 = bad_base["primes"][0]["q"]
assert q0 == (n0 - 1) // 2 and all(gcd(pow(a, 2, n0) - 1, n0) == 1 for a in range(2, 200))     # N - 1 = 2q: only a = +-1 fail
for failing in (1, n0 - 1):                               # a = 1 and a = -1 are the only bases that fail the gcd test
    bad_base["primes"][0]["a"] = failing
    assert gcd(pow(failing, (n0 - 1) // q0, n0) - 1, n0) != 1 and not verify(bad_base)
wrong_q = copy.deepcopy(good)
wrong_q["primes"][0]["q"] = q0 + 2
wrong_q["primes"][0]["cert"] = {"n": q0 + 2, "kind": "deterministic"}
assert not verify(wrong_q)

# Each check of verify() refuses a forgery that only that check can see.
# (1) Fermat: a composite N = k * P + 1 with N - 1 smooth, honest F, bases that pass the gcd test but fail a^(N-1) = 1.
def smooth_composite():
    P = prod(primerange(2, 72))                           # 2 x 3 x ... x 71 = 557940830126698960967415390
    for k in range(1, 200):
        N = k * P + 1
        if N > TWO64 and not isprime(N):
            return N
N_f = smooth_composite()
known_f, rest_f = prime_pieces(N_f - 1)
assert rest_f == [] and prod(q ** e for q, e in known_f.items()) == N_f - 1 and N_f > TWO64 and not isprime(N_f)
items = []
for q, e in known_f.items():
    base = next(a for a in range(2, 66) if gcd(pow(a, (N_f - 1) // q, N_f) - 1, N_f) == 1 and pow(a, N_f - 1, N_f) != 1)
    items.append({"q": q, "e": e, "cert": certify(q), "a": base})
forged_fermat = {"n": N_f, "kind": "pocklington", "F": N_f - 1, "primes": items}
assert all(gcd(pow(i["a"], (N_f - 1) // i["q"], N_f) - 1, N_f) == 1 for i in items)        # the gcd test alone is satisfied ...
assert not verify(forged_fermat) and certify(N_f, hint=False) is None                       # ... and Fermat alone refuses it
# (2) the claimed F must equal the product of the listed prime powers.
claimed = copy.deepcopy(good)
claimed["F"] += 1
assert not verify(claimed) and verify(good)
# (3) every listed q must really be prime: here q = N - 1 = 2p (composite) passes every other test.
n1 = safe[1]
p1 = (n1 - 1) // 2
composite_q = {"n": n1, "kind": "pocklington", "F": n1 - 1,
               "primes": [{"q": n1 - 1, "e": 1, "cert": {"n": n1 - 1, "kind": "deterministic"}, "a": 2}]}
assert (n1 - 1) % (n1 - 1) == 0 and pow(2, n1 - 1, n1) == 1 and gcd(pow(2, 1, n1) - 1, n1) == 1 and (n1 - 1) ** 2 > n1
assert not isprime(n1 - 1) and not verify(composite_q)
mismatch = copy.deepcopy(good)                            # a valid certificate, but for another number than q
mismatch["primes"][0]["cert"] = {"n": 3, "kind": "deterministic"}
assert verify(mismatch["primes"][0]["cert"]) and not verify(mismatch)
# (4) the probable-prime hint changes the work done, never the answer.
_pp = prime_pieces
calls = []
def prime_pieces(n, *a, **k):                             # counts the factoring work
    calls.append(n)
    return _pp(n, *a, **k)
assert certify(composites[0]) is None and calls == []                                    # hint: composite refused before factoring
assert certify(composites[0], hint=False) is None and calls != []                       # no hint: factoring was done, same answer
calls.clear()
assert certify(mersenne[0]) == certify(mersenne[0], hint=False) and calls != []
prime_pieces = _pp
# (5) the two stages: with a factorer that only trial-divides up to its limit, a product of two primes between 10^5 and 10^6
#     stays joined at limit 100000 and is split at limit 1000000; a product beyond both is reported in `rest`, not dropped.
def trial_only(n, limit):
    out, d = {}, 2
    while d <= limit and d * d <= n:
        while n % d == 0:
            out[d], n = out.get(d, 0) + 1, n // d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out
a5, b5 = nextprime(200000), nextprime(300000)
assert trial_only(a5 * b5, 100000) == {a5 * b5: 1} and trial_only(a5 * b5, 1000000) == {a5: 1, b5: 1}
assert prime_pieces(2 * a5 * b5, factor=trial_only) == ({2: 1, a5: 1, b5: 1}, [])                 # refined at the second limit
assert prime_pieces(a5 * b5, lim2=100000, factor=trial_only) == ({}, [(a5 * b5, 1)])               # no refinement: reported in rest
c5, d5 = nextprime(2 * 10 ** 6), nextprime(3 * 10 ** 6)
assert prime_pieces(2 * c5 * d5, factor=trial_only) == ({2: 1}, [(c5 * d5, 1)])                    # beyond both limits
assert isprime(c5) and isprime(d5) and not isprime(c5 * d5)
limits = []
def recording(n, limit):                                  # the schedule: cheap pass first, the costly pass only on a composite piece
    limits.append(limit)
    return trial_only(n, limit)
assert prime_pieces(2 * 3 * 5 * 7 * 11 ** 2 * 13, factor=recording) == ({2: 1, 3: 1, 5: 1, 7: 1, 11: 2, 13: 1}, []) and limits == [100000]
limits.clear()
assert prime_pieces(2 * a5 * b5, factor=recording) == ({2: 1, a5: 1, b5: 1}, []) and limits == [100000, 1000000]

# ---------------------------------------------------------------- "deterministic below 2^64"
def mr12(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


assert all(mr12(n) == isprime(n) for n in range(200000))
rnd = random.Random(2026)
sample = [rnd.randrange(2, TWO64) for _ in range(30000)] + [2047, 3215031751, 3825123056546413051, TWO64 - 1, TWO64 - 59]
assert all(mr12(n) == bool(isprime(n)) for n in sample)
assert not isprime(3825123056546413051) and not isprime(3215031751) and not isprime(2047) and isprime(TWO64 - 59)

# ---------------------------------------------------------------- exact order by removing prime factors
for n in primerange(3, 1500):
    fac = sorted(factorint(n - 1))
    for a in range(2, n):
        t = exact_order(a, n, fac)
        assert t == n_order(a, n) and order_checks(a, n, t)
assert order_checks(2, 37, 36) and not order_checks(2, 37, 18) and not order_checks(2, 37, 72) and not order_checks(2, 37, 12)   # t must be an exact order
assert exact_order(2, 37, [2, 3]) == 36 and exact_order(2, 73, [2, 3]) == 9 and exact_order(10, 37, [2, 3]) == 3
assert exact_order(2, 137, [2, 17]) == 68 and exact_order(3, 137, [2, 17]) == 136 and n_order(3, 137) == 136

# ---------------------------------------------------------------- the JSON key-order fault, and the fix
data = {9: "a", 10: "b"}
once = json.dumps(data, sort_keys=True)
loaded = json.loads(once)
again = json.dumps(loaded, sort_keys=True)
assert once == '{"9": "a", "10": "b"}' and again == '{"10": "b", "9": "a"}' and once != again
assert hashlib.sha256(once.encode()).hexdigest() != hashlib.sha256(again.encode()).hexdigest()
strings = {str(k): v for k, v in data.items()}
assert json.dumps(strings, sort_keys=True) == json.dumps(json.loads(json.dumps(strings, sort_keys=True)), sort_keys=True)
assert json.dumps(json.loads(json.dumps(data)), sort_keys=True) == again                      # a round trip before hashing is stable
import importlib.util
import pathlib
spec = importlib.util.spec_from_file_location("pe", pathlib.Path(__file__).resolve().parents[2] / "panning_engine.py")
PE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PE)
st = {"x": {9: 1, 10: 2}, "y": [1, 2]}
assert PE._digest(st) == PE._digest(json.loads(json.dumps(st)))                              # the repo's digest is stable

# ---------------------------------------------------------------- the paste's own arithmetic
assert 119 + 7 == 126 and 8 + 4 == 12 and 7 + 3 == 10

if __name__ == "__main__":
    print(f"V6 mathematics right: Pocklington certifier accepts {accepted} primes (3 small, 3 Mersenne, {len(safe)} safe above 2^64, "
          f"the rest just above 2^64), refuses every composite tested (0 certificates for composites < 1500); "
          f"isprime = Miller-Rabin(12 bases) on 230,000 values; exact order = n_order for all primes < 1500; JSON key-order fault shown")
