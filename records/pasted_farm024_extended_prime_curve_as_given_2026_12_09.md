<!-- AS GIVEN (owner's message, 2026-12-09): the report "FARM 024 -- Extending the bounded prime curve" exactly as pasted. The paste lost its inline formulas (symbols between the words), so some
sentences have gaps; they are read in the audit from the report's own text. The files it names ("FARM 024 -- Adaptive rational certificate", "Computed results ledger") were not pasted.
Audit: math/theorems/pasted_farm024_prime_curve_extension_audit_2026_12_09.py; rebuilt certificate: tools/prime_curve_certificate.py. -->
### FARM 024 — Extending the bounded prime curve

The previous certificate covered . I have now extended the exact rational computation to , using adaptive Simpson integration.

### 1\. Three generations of the envelope

Define, as before,

D(x)=\\int_5^x\\frac{dt}{\\log t}-(\\pi(x)-3).

The following bounds were computed and certified using rational arithmetic.

| Domain    | Primes excluding 2, 3, 5 | Supremum of , approximately | Extremal prime | Least integer bound |
| 5–1,000   | 165                      | 10.186254                   | 967            | 11                  |
| 5–10,000  | 1,226                    | 22.941889                   | 8,597          | 23                  |
| 5–100,000 | 9,589                    | 54.436443                   | 88,789         | 55                  |

The new finite-domain theorem is

\\boxed{0\\leq D(x)<55,\\qquad 5\\leq x\\leq100000.}

The minimum remains at , with . Among post-jump prime observations, the minimum remains at .

### 2\. Locate the first failure of constant 11

The original bound survives considerably beyond 1,000.

The first crossing occurs between consecutive primes

1259\\quad\\text{and}\\quad1277.

The unique point in that interval satisfying has the certified bracket

\\boxed{1274.471013784<x_\*<1274.471014858.}

Immediately before the prime 1277,

11.353641074
\\leq D(1277^-)
\\leq11.353641152.

This isolates the first failure of the old envelope rather than merely finding a later counterexample.

### 3\. Plant the prime-gap evolution theorem

For consecutive primes , let

g=q-p.

The deficit evolves according to the exact recurrence

\\boxed{D(q)=D(p)+\\int_p^q\\frac{dt}{\\log t}-1.}

Because is strictly decreasing,

\\boxed{
\\frac{g}{\\log q}-1
<D(q)-D(p)
<\\frac{g}{\\log p}-1.
}

This produces two sufficient classification rules:

| Condition | Deficit evolution           |
|           | Increasing                  |
|           | Decreasing                  |
|           | Requires further evaluation |

### 4\. Harvest the evolution of all 9,588 gaps

### Deficit evolution through 100,000

Increasing 3,820
Decreasing 5,768
Unclassified 0

Every consecutive prime gap in the tested domain was classified by the logarithmic inequalities alone.

### 5\. Cultivate the even-gap threshold

Since every prime gap after 2 is even, consider a logarithmic band

e^{2k}<p<q<e^{2k+2}.

Then the classification simplifies to

\\boxed{
\\begin{cases}
g\\leq2k &\\implies D(q)<D(p),\\\\
g\\geq2k+2 &\\implies D(q)>D(p).
\\end{cases}
}

There is no possible even integer gap between these two thresholds.

| Logarithmic band | Decreasing gaps | Increasing gaps |
| to               | ≤ 2             | ≥ 4             |
| to               | ≤ 4             | ≥ 6             |
| to               | ≤ 6             | ≥ 8             |
| to               | ≤ 8             | ≥ 10            |
| to               | ≤ 10            | ≥ 12            |

This theorem applies whenever both primes occupy the same logarithmic band, without an upper restriction on their size.

### 6\. Research preservation

* FARM 024 — Adaptive rational certificate

* FARM 024 — Computed results ledger

The extremal values and first crossing were also checked independently using 45-digit mpmath arithmetic.

I selected 100,000 as the new experimental boundary and adaptive quadrature to reduce computational cost. The resulting brackets are slightly wider than HARVEST 023 but sufficient to isolate the extrema. No new mutation suite or Lean CI execution was performed.

Seed for the next harvest:

\\boxed{
\\text{Even prime gaps}
\\longrightarrow
\\text{logarithmic thresholds}
\\longrightarrow
\\text{signed deficit evolution}.
}

The finite envelope has expanded one hundredfold. The recurrence and even-gap threshold theorem extend indefinitely, although a global RH-strength bound remains unproved.
