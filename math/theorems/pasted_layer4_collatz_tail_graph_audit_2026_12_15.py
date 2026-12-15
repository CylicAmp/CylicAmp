# CLASS: AUDIT
"""
Audit of the pasted "Layer 4 audit: graph theorem PROVEN; global coverage OPEN" (arrived 2026-12-15 in the owner's message beside "run FARM 106-S
through EGOR"; it links a chat for "the earlier T429 audit" -- that chat is not in the message, and the repository's T429 is a different file,
theorem_429_transversal_triple_partitions_gf37.py). As given: records/pasted_layer4_collatz_tail_graph_as_given_2026_12_15.md.
Prior art in the repository: T428 (math/theorems/theorem_428_parity_word_determinant_sieve.py, 2026-09-19) has the same shortcut map, the same
affine composition F(x) = (m^a x + B)/2^L and the same recurrence B <- mB + 2^k on the k-th letter O; here m = 3.

RESULTS -- every claim right:
  1. Max cycle mean = exact maximum limsup odd density: a walk of length n splits into simple cycles plus at most |V| - 1 edges, so
     odds <= lambda* n + |V| - 1; repeating a best cycle attains lambda*. Checked by brute force on 400 random graphs (walk DP to n = 40).
  2. Per strongly connected component: Karp in each SCC with a cycle, then the maximum, equals the brute-force maximum cycle mean on all 1,500
     random graphs. Karp run once from vertex 0 of the whole graph differs on 365 of the 1,500, every one a graph with a cycle vertex 0 does not
     reach; on graphs where vertex 0 reaches every vertex (1,745 of 5,000 more) whole-graph Karp agreed every time. So what the procedure must
     handle is reachability; the paste's per-component rule handles it -- right. (Note: a single Karp from a start that reaches everything,
     strongly connected or not, also agreed in every sample.)
  3. The threshold 3^p < 2^q is exactly p/q < log 2 / log 3 = 0.6309... (all 1 <= p <= q <= 300, integers only on the left).
  4. T^j(2^L - 1) = 3^j 2^(L-j) - 1 for 0 <= j <= L, the first L steps odd and increasing: 1,830 odd-step checks for L = 1..60
     (1 + 2 + ... + 60 = 1,830) -- right.
  5. The obstruction: a finite graph whose walks include O^L for every L has an all-O cycle (pigeonhole), so lambda* = 1. Bounded residue memory
     does not help: for every k = 1..20 the residue 2^k - 1 has an O-step back to itself mod 2^k (x = 2^(k+1) - 1 gives T(x) = 3 2^k - 1).
  6. The affine map T^L(x) = (3^a x + B)/2^L, B_0 = 0, B_(j+1) = 3^s B_j + s 2^j: right for 2,000 random x up to 2^200 and L up to 60.
  7. The cutoff M = max floor(B / (2^L - 3^a)): x > M gives T^L(x) < x on every path; the DP that keeps the largest B per (endpoint, odd count)
     equals the all-paths maximum on 300 random graphs (L up to 12), because B -> 3^s B + s 2^j and B -> B/(2^L - 3^a) are increasing.
  8. The two-state alternating control: lambda* = 1/2; the cycle bound a <= L/2 + 1 forces 3^a < 2^L at L = 5, 7, 8, 9, ... so L = 8 qualifies;
     at L = 8 the paths OEOEOEOE and EOEOEOEO give a = 4, B = 175 and 350, 2^8 - 3^4 = 175, M = max(1, 2) = 2 -- right.
     ADDED: both quotients are exact (175/175 = 1, 350/175 = 2), and x = 1, 2 are the trivial cycle 1 -> 2 -> 1 (T^8 fixes both). So M = 2 cannot
     be lowered: the cutoff lands exactly on the trivial cycle. M = 2 at every even L; M = 7 at L = 5, 3 at L = 7. Every x <= 10^6 whose first 8
     parities alternate and x > 2 has T^8(x) < x.
  Open, as the paste says: Layer 3's coverage theorem (every unsettled orbit enters a tail graph below threshold). Layer 3 is not in the
  repository; no check here needs it.

FALSIFICATION: any assertion failing.
"""
import itertools
import math
import random
from fractions import Fraction

import mpmath as mp

# ---------------------------------------------------------------- graphs: edges (w, weight), weight 1 = O step
def sccs(n, adj):
    idx, low, st, on, out, c = {}, {}, [], set(), [], [0]

    def dfs(v):
        idx[v] = low[v] = c[0]
        c[0] += 1
        st.append(v)
        on.add(v)
        for w, _ in adj[v]:
            if w not in idx:
                dfs(w)
                low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], idx[w])
        if low[v] == idx[v]:
            comp = []
            while True:
                w = st.pop()
                on.discard(w)
                comp.append(w)
                if w == v:
                    break
            out.append(comp)

    for v in range(n):
        if v not in idx:
            dfs(v)
    return out


def karp(nodes, adj, src):
    nodes = list(nodes)
    S, n = set(nodes), len(nodes)
    D = [{v: None for v in nodes} for _ in range(n + 1)]
    D[0][src] = 0
    for k in range(1, n + 1):
        for u in nodes:
            if D[k - 1][u] is None:
                continue
            for w, wt in adj[u]:
                if w in S and (D[k][w] is None or D[k - 1][u] + wt > D[k][w]):
                    D[k][w] = D[k - 1][u] + wt
    best = None
    for v in nodes:
        if D[n][v] is None:
            continue
        m = min(Fraction(D[n][v] - D[k][v], n - k) for k in range(n) if D[k][v] is not None)
        best = m if best is None or m > best else best
    return best


def per_scc(n, adj):
    best = None
    for comp in sccs(n, adj):
        cs = set(comp)
        if any(w in cs for u in comp for w, _ in adj[u]):
            k = karp(comp, adj, comp[0])
            best = k if best is None or k > best else best
    return best


def brute(n, adj):
    best = None
    for L in range(1, n + 1):
        for cyc in itertools.permutations(range(n), L):
            if cyc[0] != min(cyc):
                continue
            tot = 0
            for i in range(L):
                ws = [wt for x, wt in adj[cyc[i]] if x == cyc[(i + 1) % L]]
                if not ws:
                    break
                tot += max(ws)
            else:
                q = Fraction(tot, L)
                best = q if best is None or q > best else best
    return best


def reach(adj, s):
    seen, stack = {s}, [s]
    while stack:
        u = stack.pop()
        for w, _ in adj[u]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return seen


def rand_graph(rng, n, p=0.3):
    return {u: [(w, rng.randint(0, 1)) for w in range(n) if rng.random() < p] for u in range(n)}


RCH = 1745
rng = random.Random(1)
diff_whole = diff_whole_reach = 0
for t in range(1500):
    n = rng.randint(2, 6)
    adj = rand_graph(rng, n)
    tb = brute(n, adj)
    assert per_scc(n, adj) == tb
    whole = karp(range(n), adj, 0)
    if whole != tb:
        diff_whole += 1
        diff_whole_reach += len(reach(adj, 0)) == n
assert (diff_whole, diff_whole_reach) == (365, 0), (diff_whole, diff_whole_reach)
full = agree = 0
for t in range(5000):
    n = rng.randint(2, 7)
    adj = rand_graph(rng, n, rng.choice([0.2, 0.3, 0.5]))
    if len(reach(adj, 0)) < n:
        continue
    full += 1
    agree += karp(range(n), adj, 0) == per_scc(n, adj)
assert agree == full == RCH, (agree, full)

# walk bound: max odds over length-n walks (from any start) <= lambda* n + |V| - 1, and the bound is attained in the limit
for t in range(400):
    n = rng.randint(2, 6)
    adj = rand_graph(rng, n, 0.4)
    lam = brute(n, adj)
    if lam is None:
        continue
    best = {v: 0 for v in range(n)}
    for steps in range(1, 41):
        nxt = {v: None for v in range(n)}
        for u in range(n):
            if best[u] is None:
                continue
            for w, wt in adj[u]:
                if nxt[w] is None or best[u] + wt > nxt[w]:
                    nxt[w] = best[u] + wt
        best = nxt
        top = max(v for v in best.values() if v is not None) if any(v is not None for v in best.values()) else None
        if top is not None:
            assert top <= lam * steps + n - 1
            assert top >= lam * steps - n                                        # a best cycle repeated (after reaching it) keeps up
    # (walks that die out leave best all None; the bound is about infinite walks)

# ---------------------------------------------------------------- 3. the threshold by integers
LOG = mp.log(2) / mp.log(3)
for qq in range(1, 301):
    for pp in range(1, qq + 1):
        assert (3 ** pp < 2 ** qq) == (mp.mpf(pp) / qq < LOG)
assert mp.nstr(LOG, 6) == "0.63093"

# ---------------------------------------------------------------- 4. the all-ones start
def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


checks = 0
for L in range(1, 61):
    x = 2 ** L - 1
    for j in range(L + 1):
        assert x == 3 ** j * 2 ** (L - j) - 1
        if j < L:
            assert x & 1 and T(x) > x
            checks += 1
            x = T(x)
assert checks == 1830 == 60 * 61 // 2

# ---------------------------------------------------------------- 5. bounded residue memory: an O self-loop at 2^k - 1
for k in range(1, 21):
    x = 2 ** (k + 1) - 1
    assert x % 2 ** k == 2 ** k - 1 and x & 1 and T(x) % 2 ** k == 2 ** k - 1 and T(x) == 3 * 2 ** k - 1

# ---------------------------------------------------------------- 6. the affine map along x's own parity path
def affine(path):
    a = B = 0
    for j, s in enumerate(path):
        B = 3 ** s * B + s * 2 ** j
        a += s
    return a, B


for t in range(2000):
    x0 = rng.randrange(1, 2 ** 200)
    L = rng.randint(1, 60)
    x, path = x0, []
    for _ in range(L):
        path.append(x & 1)
        x = T(x)
    a, B = affine(path)
    assert x * 2 ** L == 3 ** a * x0 + B

# ---------------------------------------------------------------- 7. the cutoff: all paths vs the DP keeping the largest B per (endpoint, a)
def paths_M(n, adj, L, lab):
    best = None
    for start in range(n):
        stack = [(start, 0, 0, 0)]                                                 # vertex, length, a, B ; label of the vertex = step parity
        while stack:
            v, j, a, B = stack.pop()
            s = lab[v]
            B2, a2, j2 = 3 ** s * B + s * 2 ** j, a + s, j + 1
            if j2 == L:
                if 3 ** a2 < 2 ** L:
                    m = B2 // (2 ** L - 3 ** a2)
                    best = m if best is None or m > best else best
                continue
            for w in adj[v]:
                stack.append((w, j2, a2, B2))
    return best


def dp_M(n, adj, L, lab):
    cur = {}
    for v in range(n):
        s = lab[v]
        cur[(v, s)] = s                                                            # after one step: B = s * 2^0
    for j in range(1, L):
        nxt = {}
        for (v, a), B in cur.items():
            for w in adj[v]:
                s = lab[w]
                key, val = (w, a + s), 3 ** s * B + s * 2 ** j
                if key not in nxt or val > nxt[key]:
                    nxt[key] = val
        cur = nxt
    best = None
    for (v, a), B in cur.items():
        if 3 ** a < 2 ** L:
            m = B // (2 ** L - 3 ** a)
            best = m if best is None or m > best else best
    return best


for t in range(300):
    n = rng.randint(2, 5)
    lab = [rng.randint(0, 1) for _ in range(n)]
    adj = {u: [w for w in range(n) if rng.random() < 0.5] for u in range(n)}
    L = rng.randint(1, 12)
    assert paths_M(n, adj, L, lab) == dp_M(n, adj, L, lab)

# ---------------------------------------------------------------- 8. the two-state alternating control
ALT_ADJ, ALT_LAB = {0: [1], 1: [0]}, [1, 0]                                          # vertex 0 = O, vertex 1 = E
assert brute(2, {0: [(1, 1)], 1: [(0, 0)]}) == Fraction(1, 2)
assert [L for L in range(1, 13) if 3 ** (L // 2 + 1) < 2 ** L] == [5, 7, 8, 9, 10, 11, 12]  # a <= floor(L/2 + 1)
assert affine([1, 0] * 4) == (4, 175) and affine([0, 1] * 4) == (4, 350) and 2 ** 8 - 3 ** 4 == 175
assert dp_M(2, ALT_ADJ, 8, ALT_LAB) == paths_M(2, ALT_ADJ, 8, ALT_LAB) == 2
assert 175 % 175 == 0 and 350 % 175 == 0                                            # exact: x = 1 and x = 2 are fixed by T^8
x = 2
for _ in range(8):
    x = T(x)
assert x == 2 and T(1) == 2 and T(2) == 1
assert [dp_M(2, ALT_ADJ, L, ALT_LAB) for L in (2, 4, 5, 6, 7, 8, 10)] == [2, 2, 7, 2, 3, 2, 2]
for x0 in range(3, 10 ** 6 + 1):
    x, alt = x0, True
    for j in range(8):
        if (x & 1) != ((x0 & 1) ^ (j & 1)):
            alt = False
            break
        x = T(x)
    if alt:
        assert x < x0, x0

print("1. walk bound and attainment right on 400 graphs; 2. per-SCC Karp = brute on 1,500 graphs, whole-graph Karp differs on 365, each with an unreachable cycle; agrees on 1,745 of 1,745 fully reachable")
print("3. 3^p < 2^q <=> p/q < 0.63093 for q <= 300; 4. 1,830 odd-step checks; 5. O self-loop at 2^k - 1 for k <= 20")
print("6. affine map right on 2,000 random x; 7. DP cutoff = all-paths cutoff on 300 graphs; 8. alternating control M = 2 at L = 8 = the 1 -> 2 cycle")
print("all assertions passed")
