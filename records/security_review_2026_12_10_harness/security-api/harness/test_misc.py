"""legendre(), two servers with different HOSTNAME, the client docstring's await httpx.get."""
import importlib.util, os, sys, time, asyncio
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("pow_standalone", "/home/user/CylicAmp/security/api/proof_of_work.py")
pw = importlib.util.module_from_spec(spec); spec.loader.exec_module(pw)

squares = {x * x % 37 for x in range(1, 37)}
bad = [a for a in range(1, 37) if pw.legendre(a) != (1 if a in squares else -1)]
print(f"[{'PASS' if not bad and pw.legendre(0) == 0 and pw.legendre(37) == 0 else 'FAIL'}] legendre matches the set of squares mod 37 (bad={bad})")

# Two load-balanced servers, same second, different HOSTNAME env
diff = 0; T = 200
for k in range(T):
    t = 1796880000 + 5 * k
    def problem(host):
        os.environ["HOSTNAME"] = host
        orig = time.time
        time.time = lambda: t + 0.5
        try:
            return pw.generate_problem("1.2.3.4")
        finally:
            time.time = orig
    a, b = problem("server-a"), problem("server-b")
    diff += hash(a) != hash(b)
print(f"[{'PASS' if diff == 0 else 'FAIL'}] proof made on server-a verifies on server-b ('no session affinity needed'): hash differs in {diff}/{T} cycles")

import httpx
async def doc_example():
    return await httpx.get("http://127.0.0.1:9/")   # docstring line 13 pattern
try:
    asyncio.run(doc_example())
    print("[PASS] await httpx.get(...) works")
except Exception as e:
    print(f"[FAIL] await httpx.get(...) as in proof_of_work_client docstring: {type(e).__name__}: {str(e)[:80]}")
