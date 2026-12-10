"""Standalone (no DB) re-check of F05 numbers, F15, F19, F25, F26 and doc throughput claims."""
import importlib.util, sys, time, hashlib, os, timeit
from collections import Counter
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("pw", "/home/user/CylicAmp/security/api/proof_of_work.py")
pw = importlib.util.module_from_spec(spec); spec.loader.exec_module(pw)

print("== F05 ==")
# instrumented copy of discrete_log loop counting
def iters(target, base=2, p=37):
    m = int(p ** 0.5) + 1; table = {}; power = 1; n = 0
    for j in range(m):
        n += 1
        if power == target: return n, j
        table[power] = j; power = power * base % p
    factor = pow(base, (p - 1) - m, p); gamma = target
    for i in range(m):
        n += 1
        if gamma in table: return n, (i * m + table[gamma]) % (p - 1)
        gamma = gamma * factor % p
    return n, None
res = [iters(t) for t in range(1, 37)]
assert all(pow(2, x, 37) == t for t, (n, x) in zip(range(1, 37), res))
assert all(pw.discrete_log(t) == x for t, (n, x) in zip(range(1, 37), res))
ns = [n for n, x in res]
print(f"m={int(37**0.5)+1}; loop iterations max {max(ns)}, mean {sum(ns)/36:.3f}; group order {37-1}; 2^18={2**18}")
# full proofs per second: build problem instance, hash it, solve dlog (what an attacker does)
t0 = time.perf_counter(); n = 0
while time.perf_counter() - t0 < 1.0:
    prob = pw.ProblemInstance(pw.ProblemType.DISCRETE_LOG, 1796880000 + n, "1.2.3.4", "ab" * 32, 100, pow(2, n % 36, 37))
    pf = pw.Proof(hash(prob), pw.discrete_log(prob.target), 100, prob.timestamp); n += 1
print(f"full proofs (instance + hash + BSGS dlog) in 1 s on one core: {n}")
prob = pw.generate_problem("1.2.3.4"); proof = pw.Proof(hash(prob), pw.discrete_log(prob.target), 100, int(time.time()))
N = 20000
tv = timeit.timeit(lambda: pw.verify_proof(proof, prob), number=N)
tg = timeit.timeit(lambda: pw.generate_problem("1.2.3.4"), number=N)
print(f"verify_proof {N/tv:,.0f}/s  generate_problem {N/tg:,.0f}/s")

print("== F15 HOSTNAME ==")
diff = 0; T = 200; orig = time.time
for k in range(T):
    t = 1796880000 + 5 * k
    hs = []
    for host in ("server-a", "server-b"):
        os.environ["HOSTNAME"] = host
        time.time = lambda: t + 0.5
        try:
            hs.append(hash(pw.generate_problem("1.2.3.4")))
        finally:
            time.time = orig
    diff += hs[0] != hs[1]
print(f"hash differs in {diff}/{T} cycles (expected about {T*35/36:.1f} if seeds are uniform mod 36)")

print("== F19 primitive_root ==")
def order(g, p):
    k, x = 1, g % p
    while x != 1: x = x * g % p; k += 1
    return k
for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 101):
    try:
        g = pw.primitive_root(p); print(f"p={p}: returned {g}, order {order(g,p)} of {p-1} -> {'OK' if order(g,p)==p-1 else 'NOT a primitive root'}")
    except Exception as e:
        print(f"p={p}: {type(e).__name__}: {e}")

print("== F25 ==")
cnt = Counter()
for i in range(20000):
    seed = int(hashlib.sha256(f"10.0.0.{i%256}:{i}:{i*7}".encode()).hexdigest(), 16)
    cnt[pw.legendre(pow(2, seed % 36, 37))] += 1
print("legendre(target) counts:", dict(cnt), "| legendre(2) =", pw.legendre(2))

print("== F26 ==")
print("2^26 mod 37 =", pow(2, 26, 37), "| discrete_log(18) =", pw.discrete_log(18), "| 2^17 mod 37 =", pow(2, 17, 37))
print("26^3 mod 37 =", pow(26, 3, 37))
