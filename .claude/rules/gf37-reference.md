---
paths:
  - "math/**"
  - "cylicamp/**"
  - "SYNTHESIS.md"
  - "METHOD.md"
  - ".claude/skills/gf37-audit/**"
---

<!-- Moved here from CLAUDE.md on 2026-12-12, unchanged, to bring CLAUDE.md under the 200-line target of the Claude Code
memory docs. Loads when Claude opens a file listed under paths:, and is read directly whenever its subject comes up.
CLAUDE.md points here; tests/test_memory_setup.py checks the pointer and the content. -->

## Key Files

### Core
- `SYNTHESIS.md` — complete mathematical synthesis; read this first
- `INSTRUCTIONS.md` — a short summary of CLAUDE.md's rules; CLAUDE.md is right where they differ
- `pipeline_output.json` — last pipeline run, full JSON, user's verification copy

### Cylicamp modules (`cylicamp/`)
- `engine_integration.py` — pipeline spine, 14 steps
- `trajectory.py` — PHI/PSI spiral trajectory
- `insights.py` — InsightEngine with modular filter
- `duality.py` — DualityVerifier
- `provenance.py` — Claim/Derivation/Evidence tracking
- `magnitude_tiers.py` — Magnitude tiers 1–21, resonance signatures

### Math primes (`math/primes/`)
- `ulam_spiral.py` — Ulam spiral mapped through GF(37)
- `meta_engine.py` — MetaEngine with evolving multiplier
- `field_simulation.py` — Field/Packet simulation
- `dr_algebra.py` — digital root algebra

### Theorems (`math/theorems/`)
- `cascade_8_13_24.py` — {8,13,24} cascade generating 37 elements
- `medusa_v3_sovereign.py` — Anchor/Target architecture, LOCKED/GATED/PURGE
- `abcabc_mod37_orbit.py` — ABCABC ≡ 2·ABC (mod 37); primitive root orbit
- `heartbeat_3cycle.py` — 3-cycle under the 137-map
- `sovereign_qr_closure.py` — Legendre symbols, QR closure
- `lucas_abbc_chain.py` — Lucas sequence L(3)..L(10)
- `primitive_root_test.py` — g is primitive root mod p test
- `cipher_123_1234.py` — Z/9Z partition: trinity {3,6,9} / doubling {1,2,4,5,7,8}; 1234 mod 37 = 13

---

## Mathematical Constants

| Symbol | Value | Role |
|--------|-------|------|
| The prime | 37 | modulus of the GF(37) modules |
| 137 mod 37 | 26 | the 137-map multiplier |
| ord₃₇(26) | 3 | all orbits are 3-cycles |
| ord₃₇(2) | 36 | 2 is a primitive root mod 37 |
| Sovereign anchors | {4, 9, 25, 30} | LOCKED nodes in GF(37) |
| Sovereign targets | {3, 12, 21, 30} | DR=3 residues |
| Cascade base | {8, 13, 24} | generates exactly 37 elements |
| Seed orbit | {18, 24, 32} | 137-map orbit of seed 246 |
