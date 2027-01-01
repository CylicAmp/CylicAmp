# Egor v0.8 — Reversal, Percentages, Fractions, Digital-Root Checks

## Reproducible operations

For digits `a,b` in `1..9`, `AB=10a+b`, `BA=10b+a`, `AA=11a`, `BB=11b`. Store source digits and integer values independently. All integer additions, differences, and Fraction divisions/percentages are exact. Decimal previews are not the values of record.

**Theorem 1.** `AB+BA=11(a+b)`, `AB-BA=9(a-b)`. Thus reversal preserves digital roots, reversal difference is divisible by 9, and the reversal sum is divisible by 11.

**Theorem 2.** If `a+b=9`, `AB+BA=99`. For positive digits this gives the unordered pairs `(1,8),(2,7),(3,6),(4,5)`. For the v0.7 folding orbit, the six outputs `27,36,45,54,63,72` are a particular subset of all 9-root two-digit values, and sum to 99 with their reversals.

**Theorem 3.** `(AA)/(BB)=(11a)/(11b)=a/b` and `(BB)/(AA)=b/a`. In particular `55/44=5/4=1.25`, `44/55=4/5=0.8`.

**Theorem 4.** `a% of BA = a*BA/100`. `BA% of AB = AB% of BA = AB*BA/100`. A percent-of calculation is not integer modulo: `2% of 72=1.44`; Python `2 % 72=2`.

**Theorem 5.** `DR(AB)=DR(BA)=DR(a+b)` for positive digits. Because digital roots are modular residues, equivalent roots are **not** equal integers. For negative integers Egor records a signed integer and its modular residue separately; negative digital roots are left undefined by default.

## Examples — all supplied operations

### Digit pair 2,7

- Permutations: `AB=27`, `BA=72`, repeats `AA=22`, `BB=77`.
- Additions (in requested order): `27+7=34`, `72+2=74`, `27+2=29`, `72+7=79`.
- Basic divisions and reciprocals: `27/7`, `7/27`, `27/2`, `2/27`, `2/7`, `7/2`. Exact fractions are stored rather than rounded decimals.
- Percentages: `2% of72=1.44`, `7% of27=1.89`, `2% of27=0.54`, `7% of72=5.04`. Reversal product percents `72% of27 = 27% of72 = 19.44`.
- Differences: `27−72=−45`, `72−27=45`. Both endpoints and differences have digital root 9 in magnitude.

### Digit pair 4,5

- Permutations: `AB=45`, `BA=54`, repeats `AA=44`, `BB=55`.
- Additions: `45+5=50`, `54+4=58`, `45+4=49`, `54+5=59`.
- Divisions and reciprocals: `45/5=9`, `5/45=1/9`, `45/4=11.25`, `4/45`, `4/5=0.8`, `5/4=1.25`.
- Percentages: `4% of54=2.16`, `5% of45=2.25`, `4% of45=1.80`, `5% of54=2.70`. `54% of45 = 45% of54 = 24.30`.
- Differences: `45−54=−9`, `54−45=9`.

### Other exact distinctions from the supplied text

- Running additions: `7→14→25→36` using `+7,+11,+11` and `5→7→9` using `+2,+2`.
- `2+27=29`, digital root 2. `6+36=42`, digital root 6. `10+45=55`, digital root 1. `63+6=69`, digital root 6.
- `72÷2=36`; `2÷72=1/36 =0.027777...`, while `2÷7=0.285714...`; these are different rational period structures.
- `75−25=50`; `25−75=−50`; `−50+45=−5`; `45−50=−5`; `50−45=5`.
- `0.5÷9 = 1/18 = 0.055555...`.
- `DR(abs(−5))=5` is not the signed residue `−5 ≡ 4 mod9`. Egor does not treat these as the same.

## Verification scope

- Enumerate all 81 ordered digit pairs 1..9.
- Confirm exact identities and 8 ordered pairs with digit sum 9.
- Compute 4 direct additions, 14 exact divisions/reciprocals, 8 exact percentages, 2 differences, all root reductions for each pair.
- Retain v0.7 and all upstream modules in the package. Regenerate hashes, audit JSON, CSV and tests.
- No prime-pattern or physical-system inference is claimed from these modular arithmetic identities.

## Commands

```bash
python3 egor_digit_pairs.py pair 2 7
python3 egor_digit_pairs.py pair 4 5
python3 egor_digit_pairs.py audit
python3 egor_digit_pairs.py verify
python3 egor_v08.py run
python3 egor_v08.py verify
python3 -m unittest discover -p 'test_*.py' -q
```
