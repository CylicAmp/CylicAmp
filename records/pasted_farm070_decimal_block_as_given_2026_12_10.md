# FARM 070, as pasted (owner's message, 2026-12-10)

Kept as given (another tool's write-up of the owner's sequence; the inline symbols were dropped in the copy and are left dropped).
Audit: `math/theorems/pasted_farm070_decimal_block_audit_2026_12_10.py`.

---

### FARM 070 — Decimal block conservation

Your sequence connects two consecutive decimal blocks through a constant triangular sum.

### 1\. The 45 carrier

\boxed{45=\sum_{k=1}^{9}k=14+15+16=1+44}

The same number appears through three constructions: triangular accumulation, consecutive integers and the cut.

### 2\. The 10–19 table

| Number | Digit sum | Running digit sum | Running number sum |
| ------ | --------- | ----------------- | ------------------ |
| 10     | 1         | 1                 | 10                 |
| 11     | 2         | 3                 | 21                 |
| 12     | 3         | 6                 | 33                 |
| 13     | 4         | 10                | 46                 |
| 14     | 5         | 15                | 60                 |
| 15     | 6         | 21                | 75                 |
| 16     | 7         | 28                | 91                 |
| 17     | 8         | 36                | 108                |
| 18     | 9         | 45                | 126                |
| 19     | 10        | 55                | 145                |

This produces the additional connection

\boxed{145=144+1=100+45.}

### 3\. The transition from 55 to 65

Your closing operation is

10+45+9+1=65.

But . Therefore,

\boxed{65=20+45.}

This is precisely the sum of the unreduced digit sums of the next decimal block, –.

Decimal blocks → constant carrier 45 → accumulated digit sums → digital roots.

### 4\. General EGOR law

Let denote the unreduced decimal digit sum. For ,

s(10t+k)=t+k.

Summing over a complete decimal block,

\begin{aligned}
F(t)&=\sum_{k=0}^{9}s(10t+k)\\
&=10t+\sum_{k=0}^{9}k.
\end{aligned}

Hence

\boxed{F(t)=10t+45.}

| Block | Accumulated digit sum | Digital root |
| ----- | --------------------- | ------------ |
| 00–09 | 45                    | 9            |
| 10–19 | 55                    | 1            |
| 20–29 | 65                    | 2            |
| 30–39 | 75                    | 3            |
| 40–49 | 85                    | 4            |
| 50–59 | 95                    | 5            |
| 60–69 | 105                   | 6            |
| 70–79 | 115                   | 7            |
| 80–89 | 125                   | 8            |
| 90–99 | 135                   | 9            |

The invariant is

\boxed{F(t+1)-F(t)=10.}

Since , every decimal-block transition advances the digital root by one modulo nine.

### 5\. Audit the 14–41 reflection

14+41=15+40=\cdots=27+28=55.

There are 28 integers and 14 complementary pairs, giving

\boxed{\sum_{n=14}^{41}n=14(55)=770.}

One discrepancy requires preservation in the audit:

5+6+9+11+20=51\ne55.

The residual is exactly . I have not assigned that residual to a particular operation without a defined rule.

Central harvest:

\boxed{
45\xrightarrow{+10}55\xrightarrow{+10}65
}\boxed{
9\xrightarrow{+1}1\xrightarrow{+1}2
\pmod9
}

The transition from to is therefore an exact decimal-block accumulation law, not merely a coincidence of digital roots.
