# EGOR V7.3 -- Mirror-pair RSL (as given, 2026-12-14)

Pasted by the owner on 2026-12-14: output of the owner's tool EGOR, version 7.3. Kept as given. Re-run:
`math/theorems/pasted_egor_v7_3_mirror_pair_rsl_audit_2026_12_14.py`.

```
EGOR V7.3 — Mirror-pair RSL
Source: user supplied 365 ordered-pair audit, Lemmas 23–24. Original order 36,35,63,65,53,56; first four sum 199, last two sum 109, difference 90; sum 308, coordinate sum 14, quotient 22. Fold of first four digital roots and appended 3,6,5: [9,8,8,1,4,1,6]. For nonnegative integers dr(0)=0 and dr(x)=1+(x-1) mod 9 for positive x. dr(dr(x)+dr(y))=dr(x+y), since both preserve residues and are zero exactly when x=y=0.
Proofs
L23: summing 10d_i+d_j over distinct ordered positions counts each digit n-1 times in each place. The sum is 11(n-1) times the digit sum; divide only for nonzero sum.
L24: the original split difference is 90, a multiple of 9, and both partial sums are positive, hence equal digital roots. The fold is exact as above.
L25: replace 10 by base B>=2. Mirror sum is (B+1)(a+b), mirror difference is (B-1)(a-b). The ordered pair quotient is (B+1)(n-1). Digit values may repeat; position indices are distinct.
L26: with n positions and 1<=k<=n, each digit appears P(n-1,k-1) times in each column of the ordered length-k arrangements. Therefore the sum equals P(n-1,k-1)(B^k-1)/(B-1) times the coordinate sum. Leading zeros are allowed as fixed-width arrangements. Quotient requires nonzero digit sum. Example: all six permutations of 365 sum to 3108=22214.
L27: A=ab+ac+ba+bc=21(a+b)+2c; C=ca+cb=a+b+20c. Both positive for a positive coordinate sum. A-C=20(a+b)-18c, congruent to 2(a+b) mod 9. Since 2 is invertible mod 9, the digital roots agree iff a+b=0 mod 9. For distinct decimal digits, a+b=9 only; ten ordered pairs times eight choices of c gives 80 of 720. For all nonzero triples, a+b=0,9,18 gives (1+10+1)*10-1=119 of 999.
Executed checks
All 1000 decimal triples (including the zero control) checked using repeated digit sums as independent reference; 648 enumerated permutation tests over bases 2,3,9,10,36,37,72,73, lengths 1..n, n=2..7, three digit vectors per combination. Seed 73; 385512 arrangements directly summed. All checks passed under python -O. 5 rule rows + 1000 triple rows + 648 permutation rows = 1653 added records. No quotient taken for zero digit sum.
Preservation
V7.2 archive pinned to its observed digest during this run and its internal manifest verified. No external trust anchor or full V6.9 adversarial suite used. Frozen parent database copied and compared: all inherited SQL schema objects, table metadata, typed rows, accessible rowids or WITHOUT ROWID primary keys. 279 tables, 1241599 rows, 360 objects retained. New totals 282 tables, 1243252 rows. Original archive unchanged. Package publication uses no-overwrite hard link. Test ledger records finite enumerations, distinct from theorem proofs.
Replay: python -O farm_mirror.py /path/to/EGOR_statistics_v7_2.zip --out /path/to/new_output_directory (create directory first).
```

Not in the repo: `farm_mirror.py` and `EGOR_statistics_v7_2.zip`. Every number above was re-run without them except the
inherited count itself (279 tables, 1,241,599 rows, 360 objects), which is read off the V7.2 database.
