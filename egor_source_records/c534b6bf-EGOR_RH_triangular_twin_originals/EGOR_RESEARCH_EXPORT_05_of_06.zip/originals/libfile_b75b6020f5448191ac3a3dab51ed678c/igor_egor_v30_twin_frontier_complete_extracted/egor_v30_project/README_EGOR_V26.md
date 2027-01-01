# Egor v26 — S8 Recursive Evidence Inquiry

Egor explores claims about privacy notices as a finite, reproducible question graph. It separates cited experimental measurements, derived arithmetic, unsupported causal inference, and future testing. This is evidence recursion, **not** automatic novelty certification or an LLM silently searching forever.

```bash
python3 igor_s8_recursive_inquiry_v26.py --rounds 10 --seed 20261009 \
  --checkpoint local_chain.json --state local_state.json --output round1.json
python3 igor_s8_recursive_inquiry_v26.py --rounds 50 --seed 20261009 \
  --checkpoint local_chain.json --state local_state.json --output round2.json
python3 egor_v26.py
python3 -m unittest discover -q
```

The second invocation replays and verifies the previous deterministic decision prefix, then completes additional questions. A third invocation performs **no duplicate work** if the agenda is exhausted. If the state and hash-chained checkpoint counts disagree, the engine fails closed. `--rounds` is the *cumulative* ceiling, not additional rounds per invocation.

The source catalog in `igor_s8_v26_audit.json` contains the primary-source URLs used in this audit. The built-in facts are manually transcribed from those sources, not live retrieved every execution. Changing the facts requires a separate source check.

`EGOR_V26_S8_RECURSIVE_EVIDENCE_AUDIT.md` explains all findings and caveats.
