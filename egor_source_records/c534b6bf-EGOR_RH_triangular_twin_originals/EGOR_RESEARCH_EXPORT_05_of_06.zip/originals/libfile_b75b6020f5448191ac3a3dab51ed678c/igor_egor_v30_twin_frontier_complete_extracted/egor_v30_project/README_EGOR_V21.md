# Igor/Egor v0.21 — Self-selected 123 / 23 orbit investigation

This module arose from user-supplied `123,312,231` and `123,234,345,456` notation. Igor selected the distinction between **position rotation** and **uniform digit-value rotation**, discovered orbit exceptions, and proved general counts with Burnside's lemma.

## Reproduce (Python 3, standard library)

```bash
cd egor_v21_project
python3 igor_commuting_orbits_v21.py --max-length 9 --exhaustive-length 5 \
  --out fresh_audit.json --csv fresh_729.csv
python3 egor_v21.py
python3 -m unittest discover -q
```

All 221 packaged files from v0.20 remain **byte-for-byte identical** inside v0.21. The earlier release's original `MANIFEST_EGOR_V20.json` has not been rewritten. `MANIFEST_EGOR_V21.json` lists the newer tree.

## Primary results

- `C9 x C3` orbit partition: 29 classes (3 of size 9, 26 of size 27), 729 triples total.
- `C9 x S3` orbit partition: 19 classes (sizes 9, 18, 27, 54).
- Both groups' every orbit has arithmetic mean exactly 555.
- General length-L class-count formula is proven, not guessed; L=1..5 enumerated.
- `123->312->231` denotes positional rotation (direction reversed from engine's P); `123->234->...->912` denotes digit-value rotation 1..9 with 9->1.
- Symbolic 0 mapping remains undefined, not silently equated to ordinary numeric zero.

## Scope of autonomy

The mathematical questions and counterexample hunts were selected from supplied inputs. The generator operates on a *programmed* class of finite rotations; this is not model retraining or a proof of previously unknown mathematics. Inputs/outputs, scripts, tests, CSV and JSON permit exact reproduction.
