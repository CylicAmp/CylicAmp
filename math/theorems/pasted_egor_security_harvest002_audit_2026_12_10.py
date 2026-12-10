# CLASS: AUDIT
"""
Audit of the pasted "EGOR SECURITY FARM -- HARVEST 002: Stateful Authorization -> Capability Propagation -> Revocation" (owner's message, 2026-12-10; kept as given in
records/pasted_egor_security_harvest002_as_given_2026_12_10.md). The owner's words with it: "run thru all my security work" -- that run is in
records/security_work_run_2026_12_10.md.

The verification engine, its JSON receipt and the mutation witnesses the paste names are not in the message or the repository, and neither is HARVEST 001 (the 32,835
assertions) or FARM-001..012. So the counts that come out of the engine (114 states, 675 accepted, the six mutants' 675 / 140 / 110 / 110 / 88 / 88) are checked for
their arithmetic only.

RIGHT:
  * 16 + 49 + 49 = 114 states; 114 x 74 = 8,436 transitions; 675 + 7,761 = 8,436; 675 / 8,436 = 8.0014% and 7,761 / 8,436 = 91.9986%; 8,436 x 6 = 50,616 mutation
    comparisons; 675 + 140 + 110 + 110 + 88 + 88 = 1,211.
  * Capability attenuation: subset is transitive, so a chain M_0 >= M_1 >= ... >= M_n gives M_n <= M_0 -- checked on every chain of length up to 5 over the 2 permission
    bits (4 sets). It holds by the definition of the chain (forced).
  * Revocation invariance: with the guard "e = e_current", an epoch counter that only increases, and capabilities that keep the epoch they were issued with (delegated
    copies included), every capability issued before a revocation is refused after it -- checked on the paper's finite model (2 holders, 1 resource, 2 bits, epochs 0, 1,
    2): every capability (u, r, M, e) with e < e_current is refused for every request, and a live one is refused beyond M and for the other holder.
    Forced by the guard; the three assumptions the paste states are the ones it needs. (The first null-control run showed the subset guard was not tested; it is now.)
  * The scope statement (finite model; no concurrency, vendor code or live systems) matches what such a check can show.
CONNECTION: the owner's API already uses the same revocation idea for refresh tokens -- security/api/auth_postgres.py lines 252 and 262 revoke the whole token family
  when a token is replayed (a family plays the role of the delegated descendants).
NOT GIVEN: what "T" in the guard "T and (u = u_request) and ..." stands for (it is not defined in the paste).

FALSIFICATION: any assertion failing.
"""
import itertools
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]

# the counts
assert 16 + 49 + 49 == 114 and 114 * 74 == 8436 and 675 + 7761 == 8436
assert round(675 / 8436 * 100, 4) == 8.0014 and round(7761 / 8436 * 100, 4) == 91.9986
assert 8436 * 6 == 50616 and 675 + 140 + 110 + 110 + 88 + 88 == 1211

# capability attenuation over the 2 permission bits
SETS = [frozenset(s) for n in range(3) for s in itertools.combinations("rw", n)]
assert len(SETS) == 4
for n in range(1, 6):
    for chain in itertools.product(SETS, repeat=n + 1):
        if all(chain[i + 1] <= chain[i] for i in range(n)):
            assert chain[-1] <= chain[0]

# revocation invariance on the finite model
HOLDERS, RESOURCES, EPOCHS = ("A", "B"), ("R",), (0, 1, 2)
CAPS = [(u, r, M, e) for u in HOLDERS for r in RESOURCES for M in SETS if M for e in EPOCHS]
REQUESTS = [(u, r, M) for u in HOLDERS for r in RESOURCES for M in SETS if M]


def permitted(cap, req, e_current):
    u, r, M, e = cap
    ru, rr, rM = req
    return u == ru and r == rr and rM <= M and e == e_current


for e_current in EPOCHS:
    for cap in CAPS:
        if cap[3] < e_current:
            assert not any(permitted(cap, req, e_current) for req in REQUESTS)          # revoked: refused for every request
        if cap[3] == e_current:
            assert permitted(cap, (cap[0], cap[1], cap[2]), e_current)                  # live: its own request is accepted
            assert not any(permitted(cap, (cap[0], cap[1], q), e_current) for q in SETS if q and not q <= cap[2])   # live: nothing beyond M
            assert not any(permitted(cap, (v, cap[1], cap[2]), e_current) for v in HOLDERS if v != cap[0])          # live: not for another holder
    delegated = [(v, r, N, e) for (u, r, M, e) in CAPS for v in HOLDERS for N in SETS if N and N <= M]
    assert all(not permitted(c, q, e_current) for c in delegated if c[3] < e_current for q in REQUESTS)   # descendants keep the stale epoch

# the connection in the owner's API
src = (ROOT / "security" / "api" / "auth_postgres.py").read_text().splitlines()
assert "_revoke_token_family(family_id, db)" in src[251] and "_revoke_token_family(family_id, db)" in src[261]
print("HARVEST 002: every count adds up; attenuation and revocation right on the finite model (forced by their definitions); engine, receipt and HARVEST 001 not here")
print("all assertions passed")
