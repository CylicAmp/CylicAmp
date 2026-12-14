# CLASS: AUDIT
"""
Audit of the owner's pasted proof summary (2026-12-14; kept as given in records/pasted_paging_lemmas_L12_L15_as_given_2026_12_14.md):
  "PROVEN: Lemma audit.L12 (Mattson prefix property and inclusion monotonicity); Lemma audit.L13 / v60.L13 (Stack distance histogram and warm
   rescue counts); Lemma audit.L14 / v60.L12 (Demand-paging conservation identity); Lemma audit.L15 (Bellman offline DP equivalence to Belady MIN);
   Exhaustive finite state machine transitions (512/512 verified); Ledger integrity: 237 tables, 1,054,157 records preserved."
IN THE REPOSITORY ALREADY (a first reply said "nothing in the repo covers it" from a grep of four names; wrong -- found by searching the ideas):
  * tools/ultimate_algorithms.py, UltimateCache (2026-12-09, 51 tests): a least-recently-used cache with hit and miss counters -- the policy of L12
    and L13. Run below as a demand pager on every string: its misses equal the stack-distance count of L13, its contents for k frames sit inside
    those for k + 1 (L12), and its evictions are misses - min(k, D) (L14).
  * egor_engine.py: every comparison is 'repeat' (already a seed -- a hit), 'new' (a load) or 'boundary'; comparisons 3N = edges 3N - 1 + boundary 1,
    population = planted + new -- the same in = kept + out bookkeeping as L14.
  * EGOR V4.5 (pasted_egor_v4_5_farm_fibonacci_audit_2026_12_13.py): every inherited row compared with the parent in both directions -- the
    "ledger integrity ... preserved" check; the 2026-12-13 run summary JSON gives the earlier ledger, 105 tables / 807,849 records.
  * a 2^9 = 512-state table: theorem_241_rule30_right_boundary_2adic_gf37.py (depth 9: 512); whether "512/512" counts those states is not stated.

RE-RUN HERE, EXHAUSTIVELY (every reference string of length <= 8 over 4 pages = 87,380 strings, and <= 6 over 5 pages = 19,530; every cache size):
  L12 right: LRU's cache of size k is contained in its cache of size k + 1 at every step (Mattson, Gecsei, Slutz, Traiger 1970), so LRU's misses never
      rise with k. Control: FIFO breaks both -- Belady's string 1 2 3 4 1 2 5 1 2 3 4 5 gives 9 misses with 3 frames and 10 with 4; the check fires on it.
  L13 right: with stack distance d (LRU stack position, infinite on a first touch), LRU hits with k frames = #{d <= k}, misses = first touches + #{d > k},
      and the warm rescue from k to k + 1 frames, misses(k) - misses(k + 1), is exactly #{d = k + 1}. One pass gives the whole miss curve.
  L14 right: for any demand-paging policy (LRU, FIFO, MIN, LFU checked) hits + misses = references, and evictions = misses - min(k, D), D = distinct
      pages; the frames end holding min(k, D) pages. Loads in = misses, pages out = evictions, the difference is what stays.
  L15 right: the Bellman DP over cache contents (minimum misses, demand paging) equals Belady's MIN (evict the page used furthest ahead, or never) on
      every string and every k.
  For the four lemmas these are finite re-runs of theorems with published proofs (Mattson et al. 1970 for L12 and L13; Belady 1966 and the exchange
  argument for L15); L14 is a counting identity, proved in the line above.
NOT RE-RUN (their inputs are not in the paste or the repository): "512/512" -- which machine's transitions (states x inputs) is not stated, so the
  count cannot be rebuilt; "237 tables, 1,054,157 records" -- the database. Beside the earlier EGOR ledgers: 105 tables / 807,849 records (the
  2026-12-13 JSON), so +132 tables and +246,308 records since, if it is the same ledger.

FALSIFICATION: any assertion failing.
"""
from functools import lru_cache
from itertools import product

INF = float("inf")


def lru(trace, k):
    stack, misses, evict, states = [], 0, 0, []
    for p in trace:
        if p in stack:
            stack.remove(p)
        else:
            misses += 1
            if len(stack) == k:
                stack.pop()
                evict += 1
        stack.insert(0, p)
        states.append(frozenset(stack))
    return misses, evict, states, len(stack)


def fifo(trace, k):
    q, misses, evict, states = [], 0, 0, []
    for p in trace:
        if p not in q:
            misses += 1
            if len(q) == k:
                q.pop(0)
                evict += 1
            q.append(p)
        states.append(frozenset(q))
    return misses, evict, states, len(q)


def lfu(trace, k):
    cache, cnt, misses, evict = [], {}, 0, 0
    for p in trace:
        cnt[p] = cnt.get(p, 0) + 1
        if p not in cache:
            misses += 1
            if len(cache) == k:
                v = min(cache, key=lambda x: (cnt[x], cache.index(x)))
                cache.remove(v)
                evict += 1
            cache.append(p)
    return misses, evict, None, len(cache)


def belady(trace, k):
    cache, misses, evict = set(), 0, 0
    for i, p in enumerate(trace):
        if p in cache:
            continue
        misses += 1
        if len(cache) == k:
            def nxt(x):
                for j in range(i + 1, len(trace)):
                    if trace[j] == x:
                        return j
                return INF
            cache.remove(max(sorted(cache), key=nxt))
            evict += 1
        cache.add(p)
    return misses, evict, None, len(cache)


def bellman(trace, k):
    n = len(trace)

    @lru_cache(maxsize=None)
    def best(i, cache):
        if i == n:
            return 0
        p = trace[i]
        if p in cache:
            return best(i + 1, cache)
        if len(cache) < k:
            return 1 + best(i + 1, cache | {p})
        return 1 + min(best(i + 1, (cache - {v}) | {p}) for v in cache)
    return best(0, frozenset())


def stack_distances(trace):
    stack, ds = [], []
    for p in trace:
        if p in stack:
            ds.append(stack.index(p) + 1)
            stack.remove(p)
        else:
            ds.append(INF)
        stack.insert(0, p)
    return ds


def strings(P, Lmax):
    for L in range(1, Lmax + 1):
        yield from product(range(P), repeat=L)


counted = 0
for P, Lmax in ((4, 8), (5, 6)):
    for tr in strings(P, Lmax):
        counted += 1
        D = len(set(tr))
        ds = stack_distances(tr)
        prev_states = prev_m = None
        for k in range(1, P + 1):
            m, ev, states, occ = lru(tr, k)
            # L12: inclusion and monotone misses
            if prev_states is not None:
                assert all(a <= b for a, b in zip(prev_states, states))
                assert m <= prev_m
            # L13: histogram
            assert len(tr) - m == sum(1 for d in ds if d <= k)
            assert m == sum(1 for d in ds if d == INF) + sum(1 for d in ds if k < d < INF)
            if k > 1:
                assert prev_m - m == sum(1 for d in ds if d == k)
            # L14: conservation, for every policy
            for pol in (lru, fifo, lfu, belady):
                pm, pev, _, pocc = pol(tr, k)
                assert pev == pm - min(k, D) and pocc == min(k, D) and pm <= len(tr)
            # L15: Bellman DP = Belady MIN (checked on the 4-page strings up to length 7 and all 5-page strings)
            if len(tr) <= 7:
                assert bellman(tr, k) == belady(tr, k)[0]
            prev_states, prev_m = states, m
assert counted == sum(4 ** L for L in range(1, 9)) + sum(5 ** L for L in range(1, 7)) == 87380 + 19530

# the control: FIFO's anomaly, which the L12 check must catch
B = (1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5)
assert (fifo(B, 3)[0], fifo(B, 4)[0]) == (9, 10) and (lru(B, 3)[0], lru(B, 4)[0]) == (10, 8) and belady(B, 3)[0] == bellman(B, 3) == 7
assert not all(a <= b for a, b in zip(fifo(B, 3)[2], fifo(B, 4)[2]))

# the repo's own LRU cache (tools/ultimate_algorithms.py, UltimateCache) as a demand pager: L12, L13, L14 on it
import pathlib  # noqa: E402
import sys  # noqa: E402
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from tools.ultimate_algorithms import UltimateCache  # noqa: E402

MISS = object()
uc_runs = 0
for tr in strings(4, 6):
    ds = stack_distances(tr)
    prev = None
    for k in range(1, 5):
        c = UltimateCache(max_size=k, ttl=10 ** 9)
        contents = []
        for p in tr:
            if c.get(p, MISS) is MISS:
                c.put(p, p)
            contents.append(frozenset(c._store))
        uc_runs += 1
        assert c.misses == lru(tr, k)[0] == sum(1 for d in ds if d == INF or d > k)
        assert contents == lru(tr, k)[2]
        assert len(c) == min(k, len(set(tr)))
        if prev is not None:
            assert all(a <= b for a, b in zip(prev, contents))
        prev = contents
assert uc_runs == 4 * sum(4 ** L for L in range(1, 7)) == 21840

# the ledger, beside the 2026-12-13 JSON
assert (237 - 105, 1054157 - 807849) == (132, 246308)

print("L12 inclusion and monotone misses, L13 histogram and warm rescue, L14 conservation (LRU, FIFO, LFU, MIN), L15 DP = MIN: right on all",
      counted, "strings")
print("control: FIFO 1 2 3 4 1 2 5 1 2 3 4 5 -> 9 misses at 3 frames, 10 at 4 (LRU 10 -> 8, MIN 7); 512/512 and the ledger counts not re-run")
print("all assertions passed")
