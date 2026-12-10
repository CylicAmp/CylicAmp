# "Structural Audit & Algebraic Proof: The 6-Digit Palindromic Modulo-37 Assertion", as pasted (owner's message, 2026-12-10)

Kept as given (another tool's write-up). Audit: `math/theorems/pasted_palindrome_abccba_mod37_audit_2026_12_10.py`.

---

### 1. Statement and Setting

The form is given by:
$$p(a, b, c) = 100001a + 10010b + 1100c$$
for decimal digits $a, b, c \in \{0, 1, \dots, 9\}$.

Expanding the positional values:
$$\begin{aligned}
p(a, b, c) &= a \cdot 10^5 + b \cdot 10^4 + c \cdot 10^3 + c \cdot 10^2 + b \cdot 10^1 + a \cdot 10^0 \\
&= \overline{abccba}
\end{aligned}$$
Thus, $p(a, b, c)$ is the generic **6-digit symmetric palindrome**.

The assertion claims that for all $a, b, c \in \{0, 1, \dots, 9\}$:
$$p \equiv 0 \pmod{37} \iff a + c = 2b$$

### 2. Algebraic Reduction Modulo 37

To determine $p \pmod{37}$, reduce powers of $10$ modulo $37$:
Since $10^3 = 1000 = 27 \times 37 + 1$:
$$10^3 \equiv 1 \pmod{37}$$

Evaluating powers $10^k \pmod{37}$:
$$\begin{aligned}
10^0 &\equiv 1 \pmod{37} \\
10^1 &\equiv 10 \pmod{37} \\
10^2 &\equiv 100 = 2 \times 37 + 26 \equiv 26 \equiv -11 \pmod{37} \\
10^3 &\equiv 1 \pmod{37} \\
10^4 &\equiv 10 \pmod{37} \\
10^5 &\equiv -11 \pmod{37}
\end{aligned}$$

Now compute the coefficients of $a, b, c$ modulo $37$:
1. **Coefficient of $a$**:
   $$100001 = 10^5 + 1 \equiv -11 + 1 = -10 \equiv 27 \pmod{37}$$
2. **Coefficient of $b$**:
   $$10010 = 10^4 + 10 \equiv 10 + 10 = 20 \pmod{37}$$
3. **Coefficient of $c$**:
   $$1100 = 10^3 + 10^2 \equiv 1 + (-11) = -10 \equiv 27 \pmod{37}$$

Substituting into $p(a, b, c)$:
$$\begin{aligned}
p(a, b, c) &\equiv -10a + 20b - 10c \pmod{37} \\
&\equiv -10(a - 2b + c) \pmod{37}
\end{aligned}$$

### 3. Step-by-Step Proof of the Equivalence

#### A. Divisibility Condition:
$$p(a, b, c) \equiv 0 \pmod{37} \iff -10(a + c - 2b) \equiv 0 \pmod{37}$$
Because $\gcd(10, 37) = 1$, the factor $-10$ is invertible modulo $37$ (specifically, $-10 \times 11 = -110 = -3 \times 37 + 1 \equiv 1 \pmod{37}$).
Therefore:
$$p(a, b, c) \equiv 0 \pmod{37} \iff a + c - 2b \equiv 0 \pmod{37}$$

#### B. Bound on the Linear Form:
The variables are decimal digits: $a, b, c \in \{0, 1, \dots, 9\}$.
Compute the exact infimum and supremum of the integer quantity $\Delta = a + c - 2b$:
- **Minimum value** (minimizing $a, c$ and maximizing $b$):
  $$\Delta_{\min} = 0 + 0 - 2(9) = -18$$
- **Maximum value** (maximizing $a, c$ and minimizing $b$):
  $$\Delta_{\max} = 9 + 9 - 2(0) = +18$$

Thus, for all decimal inputs:
$$-18 \le a + c - 2b \le +18$$

#### C. Collapse to Integer Equality:
The only multiple of $37$ inside the closed interval $[-18, 18]$ is $0$:
$$[-18, 18] \cap 37\mathbb{Z} = \{0\}$$
Consequently:
$$a + c - 2b \equiv 0 \pmod{37} \iff a + c - 2b = 0 \iff a + c = 2b$$
$\blacksquare$

### 4. Arithmetic Interpretation & Solution Lattice

The condition $a + c = 2b$ states that **$(a, b, c)$ forms a 3-term arithmetic progression**:
$$b = \frac{a + c}{2}$$
which requires $a$ and $c$ to have the same parity (both even or both odd).

#### Enumeration of Valid Tuples:
- **Case 1: $a$ and $c$ are even ($a, c \in \{0, 2, 4, 6, 8\}$)**:
  There are $5$ choices for $a$ and $5$ choices for $c$, yielding $5 \times 5 = 25$ pairs. Each pair uniquely determines $b = \frac{a+c}{2} \in \{0, 1, \dots, 8\}$.
- **Case 2: $a$ and $c$ are odd ($a, c \in \{1, 3, 5, 7, 9\}$)**:
  There are $5$ choices for $a$ and $5$ choices for $c$, yielding $5 \times 5 = 25$ pairs. Each uniquely determines $b = \frac{a+c}{2} \in \{1, 2, \dots, 9\}$.

Total solutions out of $1{,}000$ digit configurations:
$$25 + 25 = 50 \text{ triples}$$
- Exactly $50$ of the $1{,}000$ forms are divisible by $37$.
- Exactly $950$ of the $1{,}000$ forms are coprime to $37$.

### PROVEN / NOT PROVEN

- **PROVEN**: For all $a, b, c \in \mathbb{Z}$, $100001a + 10010b + 1100c \equiv -10(a + c - 2b) \pmod{37}$.
- **PROVEN**: For decimal digits $a, b, c \in \{0, \dots, 9\}$, the range of $a + c - 2b$ is $[-18, 18]$.
- **PROVEN**: The equivalence $(p \equiv 0 \pmod{37}) \iff (a + c = 2b)$ holds unconditionally across all $1{,}000$ test triples; zero assertion failures.
- **PROVEN**: The solution set consists of exactly $50$ arithmetic progressions $(a, b, c) \in \{0, \dots, 9\}^3$.
