"""GF(37) arithmetic, hardness and throughput claims of proof_of_work.py / PROOF_OF_WORK.md.
Imports proof_of_work.py standalone (it needs no DB)."""
import importlib.util, time, hashlib, timeit, sys
from collections import Counter
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("pow_standalone", "/home/user/CylicAmp/security/api/proof_of_work.py")
pw = importlib.util.module_from_spec(spec); spec.loader.exec_module(pw)
RES = []
def check(n, c, d=""):
    RES.append((n, bool(c))); print(f"[{'PASS' if c else 'FAIL'}] {n}" + (f" :: {d}" if d else ""))

print("== discrete_log correctness ==")
bad = [t for t in range(1, 37) if pow(2, pw.discrete_log(t), 37) != t]
check("discrete_log(t) correct for all t in 1..36", not bad, f"bad={bad}")
check("discrete_log(0) is None", pw.discrete_log(0) is None)
check("discrete_log(38) is None (target not reduced mod p)", pw.discrete_log(38) is None, pw.discrete_log(38))
for p, g in ((101, 2), (1019, 2), (65537, 3)):
    bad = [t for t in range(1, min(p, 3000)) if pow(g, pw.discrete_log(t, g, p), p) != t]
    check(f"discrete_log correct for p={p}, g={g}", not bad, f"{len(bad)} bad")

print("== hardness ==")
m = int(37 ** 0.5) + 1
print(f"   BSGS m={m}: at most {m} baby + {m} giant steps; brute force needs at most 36 exponents")
t0 = time.perf_counter(); n = 0
cl_hash = 0
while time.perf_counter() - t0 < 1.0:
    prob = pw.ProblemInstance(pw.ProblemType.DISCRETE_LOG, 1796880000 + n, "1.2.3.4", "ab" * 32, 100, pow(2, n % 36, 37))
    x = pw.discrete_log(prob.target); cl_hash ^= hash(prob); n += 1
print(f"   full proofs (hash + dlog) computed in 1 s, one core: {n}")
check("PROOF_OF_WORK.md: '100+ problems per second ... (infeasible)'", n < 100, f"{n} per second")
check("proof_of_work.py: 'Discrete log in GF(37) ... ~2^18 group operations worst case'", 36 >= 2 ** 18, "group order is 36; 2^18 = 262144")
targets = Counter()
for i in range(20000):
    seed = int(hashlib.sha256(f"ip{i}:state:{i}".encode()).hexdigest(), 16)
    targets[pw.legendre(pow(2, seed % 36, 37))] += 1
check("generate_problem comment: target is 'a random QR'", targets[-1] == 0, f"legendre counts over 20000 seeds: {dict(targets)}")
print("   PROOF_OF_WORK.md example: 2^26 mod 37 =", pow(2, 26, 37), "; dlog_2(18) =", pw.discrete_log(18))
check("PROOF_OF_WORK.md: '2^26 = 18 (mod 37)'", pow(2, 26, 37) == 18, f"2^26 mod 37 = {pow(2, 26, 37)}; x with 2^x=18 is {pw.discrete_log(18)}")
check("2 is a primitive root mod 37", len({pow(2, k, 37) for k in range(36)}) == 36)
check("26^3 = 1 mod 37 (137-map order 3)", pow(26, 3, 37) == 1 and pow(26, 1, 37) != 1)

print("== primitive_root for p != 37 ==")
def order(g, p):
    k, x = 1, g % p
    while x != 1:
        x = x * g % p; k += 1
    return k
for p in (7, 11, 13, 41, 43, 101):
    try:
        g = pw.primitive_root(p)
        check(f"primitive_root({p}) returns a primitive root", order(g, p) == p - 1, f"returned {g}, order {order(g, p)} of {p-1}")
    except Exception as e:
        check(f"primitive_root({p}) returns a primitive root", False, f"{type(e).__name__}: {e}")

print("== ProblemInstance hash ==")
a = pw.ProblemInstance(pw.ProblemType.DISCRETE_LOG, 1, "1.2.3.4", "s", 100, 5)
b = pw.ProblemInstance(pw.ProblemType.DISCRETE_LOG, 1, "1.2.3.4", "s", 999, 7, 3)
check("'Hash uniquely identifies this problem instance' (a != b)", a == b or hash(a) != hash(b), f"a==b:{a == b} hash(a)==hash(b):{hash(a) == hash(b)}")
check("hash(problem) equals the SHA-256 integer __hash__ returns", hash(a) == a.__hash__(), f"hash()={hash(a)} ({hash(a).bit_length()} bits), __hash__()={a.__hash__().bit_length()} bits; hash() = __hash__() mod (2^61-1): {hash(a) == a.__hash__() % (2**61 - 1)}")

print("== is_expired / timestamps ==")
now = int(time.time())
fut = pw.ProblemInstance(pw.ProblemType.DISCRETE_LOG, now + 5, "x", "s", 100, 1)
check("problem stamped 5 s in the future is not expired (abs())", not fut.is_expired(now), "is_expired uses abs(now - ts)")

print("== throughput (single core, this machine) ==")
prob = pw.generate_problem("1.2.3.4")
proof = pw.Proof(hash(prob), pw.discrete_log(prob.target), 100, int(time.time()))
N = 20000
tv = timeit.timeit(lambda: pw.verify_proof(proof, prob), number=N)
tg = timeit.timeit(lambda: pw.generate_problem("1.2.3.4"), number=N)
tvg = timeit.timeit(lambda: pw.verify_proof(proof, pw.generate_problem("1.2.3.4")), number=N)
print(f"   verify_proof: {N/tv:,.0f}/s   generate_problem: {N/tg:,.0f}/s   generate+verify (what /verify does): {N/tvg:,.0f}/s")
check("PROOF_OF_WORK.md: 'Verification: 1M+ proofs/second on single machine'", N / tv >= 1e6, f"{N/tv:,.0f}/s")
check("PROOF_OF_WORK.md: 'Problem generation: 100k+ instances/second'", N / tg >= 1e5, f"{N/tg:,.0f}/s")
check("PROOF_OF_WORK.md: 'Server side: <1ms verification'", tvg / N < 1e-3, f"{tvg/N*1e6:.1f} us")
print(f"{len(RES)} checks, {sum(not ok for _, ok in RES)} FAIL")
