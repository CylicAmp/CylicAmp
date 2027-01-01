# Egor v0.9 — 37-digit alternating growth, reflection, and folding

## 0. Reproducible original sequence

```
11 -> 12 -> 212 -> 1212 -> 21212 -> ...
11 -> 21 -> 121 -> 2121 -> 12121 -> ...
1  -> 21 -> 121 -> 2121 -> ...
1  -> 12 -> 212 -> 1212 -> ...
2  -> 12 -> 212 -> 1212 -> ...
2  -> 21 -> 121 -> 2121 -> ...
```

These paths demonstrate **two distinct terminal-digit families** (not six
independent growing sequences). The first `11->12` / `11->21` changes a
single digit while keeping width=2. Similarly, `1->12` and `2->21` append
rather than prepend the complementary digit for their first step only.
All later growth prepends the complement of the current leading digit.

## 1. Formal operator

Let F exchange 1 and 2. The prefix-growth operator is
`P(w) = F(first(w)) || w`, where `||` means word concatenation. Let
`W_{d,1} = d`, `W_{d,n+1} = P(W_{d,n})` for d=1,2.

At width 37,
`A = W_{1,37} = '12'*18 + '1'` and
`B = W_{2,37} = '21'*18 + '2'`.
Both words are palindromes; F(A)=B, and F(B)=A.

## 2. Proofs for any width n

Every corresponding digit in A_n and B_n sums to 3, without carry.
Therefore, for the integer interpretation,

`A_n + B_n = 3*(10**n - 1)//9 = (10**n - 1)//3`.

The signed difference is:

`B_n - A_n = (-1)**(n+1) * (10**n - (-1)**n)//11`.

For odd n: `digit_sum(A_n)=(3n-1)/2`,
`digit_sum(B_n)=(3n+1)/2`.
For even n, both equal `3n/2`.

Under reversal, centered alternating word vectors have reflection eigenvalue
`(-1)**(n-1)`. Thus odd lengths yield palindromes; even lengths exchange A_n
and B_n by reversal. Complement is an independent involution for all n.

## 3. The particular significance of width 37

At 37 digits: A sum=55, B sum=56, digital roots=1 and 2.
Each fold from 37 slots to one slot by one adjacent merge needs **36 operations**.
The final number is 55 or 56, followed by digit-root folding 5+5=10->1
or 5+6=11->2.

The 36 trailing digits of each word split into twelve 3-digit blocks,
six `121` and six `212`. Since `10**3-1=999`, decimal positional weights
of these blocks are all congruent to 1 (mod 999). Their sum is
`6*(121+212)=1998=2*999`. The leading digit is therefore the residue:

`A % 999 == 1`, `B % 999 == 2`.

As `999=27*37`, the same yields residues 1 and 2 (mod 37), and (mod 9).
This is an exact modular property **not a primality certificate**.

The prior 1..9 coordinatewise rotation is a *third*, distinct operation:
for a 37-digit input its nine successive folded digital roots are
1..9 (A), and 2..9,1 (B), by the rule n≡1 mod9.

## 4. Coverage and limitations

New audits record four entry paths, 37 rows for each canonical family,
left and right 36-step sum-preserving folds, nine digit-rotation results
per family, and typed links to preserved Egor v0.8 audits.

Neither reversing nor complementing words equals digit rotation in general.
No statement about Collatz universal convergence, the Riemann hypothesis,
or infinitude of twin primes is inferred.
