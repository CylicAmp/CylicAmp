# Igor / Egor v0.22 — Novelty-gated mathematical exploration

An executed, bounded research expansion of v0.21. In the earlier v0.20 checkpoint, **31 of 36** events have `NEW_TO_INTERNAL_LEDGER`. None of those 31 is independently certified as original to the world's mathematics. The novelty adapter separately records exact evidence validity, previous Egor inclusion, and prior art status. No search result alone creates a `WORLD_FIRST` label.

New theorems: a zero-sum adjacent-difference representation of digit strings modulo uniform symbol translation, and a Burnside formula counting necklaces and bracelets under the **simultaneous** global cyclic color action. Independently verified counts include `C_9(3)=29`, `D_9(3)=19`, and `D_5(5)=77`.

New modules:

- `igor_novelty_gate_v22.py`: independent algebraic formula, difference representation, exact enumeration, novelty-axes ledger, explicit prior-art entries.
- `igor_recursive_novelty_v22.py`: non-destructive replay of v0.20 research events and corrected novelty-aware feedback scores.
- `egor_v22.py`: integrated end-to-end coordinator.
- `test_igor_novelty_gate_v22.py`: deliberately independent math and classification assertions.
- `EGOR_V22_ORIGINALITY_AND_GAUGE_THEOREM.md`: derivations and partial literature audit with URLs.

## Execute

```bash
python3 igor_novelty_gate_v22.py --max-length 9 --output fresh_novelty.json --csv fresh_orbits.csv
python3 igor_recursive_novelty_v22.py --state igor_v20_state.json --output fresh_regrade.json
python3 egor_v22.py
python3 -m unittest discover -q
```

Old source files and artifacts have not been edited. Replaying/checking the old learning results does not automatically alter the original v0.20 search policy; the v0.22 adapter provides verified adjusted scores for the next search-policy implementation. The grid search stops upon completion; it cannot establish world priority.

## Active novelty-gated generations

The v0.22 adapter has an **active generation mode** using the v0.20 isolated worker,
atomic checkpoint and mathematical evaluator, but replacing its chooser with a
prior-art-aware exploration policy. `--state` is a **new independent checkpoint**;
it refuses to convert an existing plain v0.20 state in place. The old v0.20
`NEW_TO_INTERNAL_LEDGER` counter is retained as legacy metadata, not used as the
new selector's reward.

```bash
python3 igor_recursive_novelty_v22.py --explore-rounds 8 \
  --state research_future.json --reset --output future_gen1.json
python3 igor_recursive_novelty_v22.py --explore-rounds 8 \
  --state research_future.json --output future_gen2.json
```

The shipped `igor_v22_future_state.json`, `igor_v22_generation1.json`, and
`igor_v22_generation2.json` are genuine completed 8+8-round runs. They select
falsifiable/under-researched families first, independent of merely-new parameter
IDs. This particular bounded run exhausted five ant-mask parameter choices and
moved into counterexample hunts; it did not demonstrate a world-first finding.
