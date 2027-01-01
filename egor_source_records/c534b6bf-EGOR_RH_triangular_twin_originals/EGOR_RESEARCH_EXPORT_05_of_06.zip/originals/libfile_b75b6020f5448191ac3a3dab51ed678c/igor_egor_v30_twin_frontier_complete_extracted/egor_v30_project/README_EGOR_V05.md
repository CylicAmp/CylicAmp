# Egor (Egregore) v0.5: equilibrium orbit module

The project extends v0.4 without changing upstream mathematical records. It formalizes the 3-state cycle of **slot permutations**
`123→312→231→123` and one-unit transfers to `222`.

## Run

```bash
python3 egor_equilibrium_orbit.py run
python3 egor_equilibrium_orbit.py verify
python3 egor_v05.py run
python3 egor_v05.py verify
python3 -m unittest discover -p 'test_*.py' -q
```

## Direct use

```python
from egor_equilibrium_orbit import cyclic_orbit, inward_transfer, record
assert cyclic_orbit((1,2,3)) == [(1,2,3),(3,1,2),(2,3,1)]
assert inward_transfer((1,2,3)) == ((1,0,-1),(2,2,2))
assert record(81,2969,2971)['core'] == [2970,2970,2970]
```

## Data and provenance

- `egor_equilibrium_v05_audit.json`: all 99 listed pairs, both 3-state orientation cycles, all transfer vectors, digital roots and geometry.
- `egor_unified_v05_audit.json`: prior v0.4 verified audit plus 1,188 typed v0.5 edges (594 transfer; 594 positional rotation).
- `EGOR_V05_EQUILIBRIUM_SPEC.md`: mathematical proofs, caveats and operator distinctions.
- `twin_midpoints_user_99.csv`: original 99-pair numeric source list; primality verified by upstream v0.3, not by the equilibrium operator.
- `test_egor_equilibrium_orbit.py`: direct and adversarial tests.

**Important:** modulo-9 digit advancement `123→234` is *not* positional permutation `123→312`. Both operators exist and are labeled separately.

**Evidence:** the balancing mechanism is exact for any three successive integers; not evidence of primality or a model of actual hydraulic flow.
