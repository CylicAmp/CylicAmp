"""Inbetween Flow: every result kept, every result a new seed, hits recorded (inbetween_flow.py)."""
import importlib.util
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("inbetween_flow", ROOT / "inbetween_flow.py")
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)
N = 14134725141


def test_first_step_gives_the_pasted_arithmetic():
    ledger, seen = F.flow([N], steps=1)
    got = {(e["op"], e["value"]) for e in ledger}
    for want in [("blocks", 1014), ("digits", 33), ("root", 6), ("mod37", 15), ("mod73", 58),
                 ("factor", 3), ("factor", 23), ("factor", 204851089), ("flip", 14152743141)]:
        assert want in got, want
    assert all(e["new"] for e in ledger)                                   # nothing seen before at step 1


def test_every_result_becomes_a_seed_and_hits_are_kept():
    ledger, seen = F.flow([N], steps=2)
    step2_sources = {e["from"] for e in ledger if e["step"] == 2}
    step1_new = {e["value"] for e in ledger if e["step"] == 1 and e["new"]}
    assert step1_new <= step2_sources                                      # each new result was expanded
    hits = [e for e in ledger if not e["new"]]
    assert ("mod37", 15) in {(e["op"], e["value"]) for e in hits if e["from"] == 1014}   # 1014 -> 15 again: a hit
    assert len(ledger) == len(hits) + (len(seen) - 1)                      # every event is new or a recorded hit


def test_provenance_chain():
    ledger, seen = F.flow([N], steps=2)
    assert F.path(seen, 15) == [("seed", N), ("mod37", 15)]
    assert F.path(seen, 6)[0] == ("seed", N)
    assert F.blocks(N) == 1014 and F.root(33) == 6 and F.flip(N) == 14152743141
