<!-- AS GIVEN (owner's message, 2026-12-11): "Structural Audit & Invariant Ledger: HARVEST 056 (Independent Structural Audit)" exactly as pasted (LaTeX as sent).
Audit: math/theorems/pasted_harvest056_gl2_z9_kernel_audit_2026_12_11.py. G_45 in the last line is read as the group of HARVEST 045, <S, J, B> mod 9, whose generators are in
records/pasted_even_metric_lattice_2x2_as_given_2026_12_10.md. -->
document:
### Structural Audit & Invariant Ledger: HARVEST 056 (Independent Structural Audit)

---

### 1. Group Structure & Orders

Let:
$$G = \{X \in \mathrm{GL}_2(\mathbb{Z}/9\mathbb{Z}) : \det(X) \equiv \pm 1 \pmod 9\}$$
The reduction homomorphism modulo $3$ is:
$$\pi : G \longrightarrow \mathrm{GL}_2(\mathbb{F}_3)$$
with $\mathrm{GL}_2(\mathbb{F}_3)$ having order:
$$|\mathrm{GL}_2(\mathbb{F}_3)| = (3^2 - 1)(3^2 - 3) = 8 \times 6 = \mathbf{48}$$

#### A. Congruence Kernel $K$:
$$K = \ker(\pi) = \{I + 3Y : Y \in \mathfrak{gl}_2(\mathbb{F}_3), \; \det(I + 3Y) \equiv \pm 1 \pmod 9\}$$
For $Y = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $\det(I + 3Y) \equiv 1 + 3(a+d) \pmod 9$.
Thus $\det(I+3Y) \equiv \pm 1 \pmod 9 \iff a+d \equiv 0 \pmod 3 \iff Y \in \mathfrak{sl}_2(\mathbb{F}_3)$.
$$|K| = 3^{\dim \mathfrak{sl}_2(\mathbb{F}_3)} = 3^3 = \mathbf{27}$$
$$(I + 3Y_1)(I + 3Y_2) \equiv I + 3(Y_1 + Y_2) \pmod 9 \implies K \cong (\mathbb{Z}/3\mathbb{Z})^3 \quad (\text{elementary abelian}).$$

#### B. Ambient Group Order:
$$|G| = |K| \times |\mathrm{GL}_2(\mathbb{F}_3)| = 27 \times 48 = \mathbf{1296} = 36^2$$

---

### 2. Matrix Generator Orders & Discrepancies

All operations evaluated in $\mathrm{GL}_2(\mathbb{Z}/9\mathbb{Z})$:

#### A. Ambient Generator $M$:
$$M = \begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}, \quad M^2 = \begin{pmatrix} 1 & 4 \\ 6 & 7 \end{pmatrix}, \quad M^3 = \begin{pmatrix} 8 & 0 \\ 0 & 8 \end{pmatrix} = -I \pmod 9$$
$$M^6 = (-I)^2 = I \implies \mathbf{\operatorname{ord}(M) = 6} \quad (\text{not } 18)$$

#### B. Complement Generator $T$:
$$T = \begin{pmatrix} 2 & 7 \\ 6 & 8 \end{pmatrix}, \quad T^2 = \begin{pmatrix} 1 & 7 \\ 6 & 7 \end{pmatrix}, \quad T^3 = -I \implies \mathbf{\operatorname{ord}(T) = 6}$$

#### C. Correction Element $MT^{-1}$:
$$T^{-1} = \det(T)^{-1} \begin{pmatrix} 8 & -7 \\ -6 & 2 \end{pmatrix} = 8^{-1} \begin{pmatrix} 8 & 2 \\ 3 & 2 \end{pmatrix} = 8 \begin{pmatrix} 8 & 2 \\ 3 & 2 \end{pmatrix} = \begin{pmatrix} 1 & 7 \\ 6 & 7 \end{pmatrix} \pmod 9$$
$$M T^{-1} = \begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix} \begin{pmatrix} 1 & 7 \\ 6 & 7 \end{pmatrix} = \begin{pmatrix} 26 & 42 \\ 54 & 98 \end{pmatrix} \equiv \begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix} = \operatorname{lift}(0, 1, 0) \in K$$
$MT^{-1}$ represents a non-trivial translation in the kernel $K$, confirming that $M$ and $T$ are distinct lifts of the same element in $\mathrm{GL}_2(\mathbb{F}_3)$.

---

### 3. Quaternion Subgroup & Complement Structure

#### A. Product $D = AB$:
With $A = \begin{pmatrix} 3 & 1 \\ 8 & 6 \end{pmatrix}$ and $B = \begin{pmatrix} 2 & 8 \\ 5 & 7 \end{pmatrix}$:
$$D = AB = \begin{pmatrix} 3\cdot 2 + 1\cdot 5 & 3\cdot 8 + 1\cdot 7 \\ 8\cdot 2 + 6\cdot 5 & 8\cdot 8 + 6\cdot 7 \end{pmatrix} = \begin{pmatrix} 11 & 31 \\ 46 & 106 \end{pmatrix} \equiv \mathbf{\begin{pmatrix} 2 & 4 \\ 1 & 7 \end{pmatrix} \pmod 9}$$
$$BA = \begin{pmatrix} 2\cdot 3 + 8\cdot 8 & 2\cdot 1 + 8\cdot 6 \\ 5\cdot 3 + 7\cdot 8 & 5\cdot 1 + 7\cdot 6 \end{pmatrix} = \begin{pmatrix} 70 & 50 \\ 71 & 47 \end{pmatrix} \equiv \begin{pmatrix} 7 & 5 \\ 8 & 2 \end{pmatrix} \equiv -D \pmod 9$$
$$A^2 = B^2 = D^2 = -I \pmod 9$$
The quaternion relations hold, generating $Q_8 = \{\pm I, \pm A, \pm B, \pm D\}$ of order $8$.

#### B. Complement Structure $C \cong Q_8 \rtimes S_3$:
- The Sylow $2$-subgroups of $C$ have order $16$ ($|C| = 48 = 2^4 \times 3$). $Q_8$ is a normal subgroup of order $8$, not a Sylow $2$-subgroup.
- $C$ contains exactly **$13$ nonidentity involutions** (elements of order $2$), whereas the binary octahedral group $2O$ contains exactly **$1$ involution** (the unique central element $-I$).
- With $U = \begin{pmatrix} 8 & 8 \\ 1 & 0 \end{pmatrix}$ and $S = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$:
  $$U^3 = I, \quad S^2 = I, \quad SUS = U^{-1} \implies \langle U, S \rangle \cong S_3, \quad |\langle U, S \rangle \cap Q_8| = 1$$
  $$\implies \mathbf{C \cong Q_8 \rtimes S_3}$$

---

### 4. Adjoint Orbit Decomposition of $\mathfrak{sl}_2(\mathbb{F}_3)$

Under the adjoint action of $\mathrm{GL}_2(\mathbb{F}_3)$ on $\mathfrak{sl}_2(\mathbb{F}_3)$ with determinant quadratic form $Q(a,b,c) = a^2 + bc \pmod 3$:

| Orbit Type | Representative $X$ | Invariant $Q$ | Orbit Size | Stabilizer Order |
| :---: | :---: | :---: | :---: | :---: |
| **Zero** | $\begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$ | $0$ | **$1$** | $48$ |
| **Nilpotent** | $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ | $0$ | **$8$** | $6$ |
| **Split Semisimple** | $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ | $1$ | **$12$** | $4$ |
| **Nonsplit Semisimple**| $\begin{pmatrix} 0 & 1 \\ 2 & 0 \end{pmatrix}$ | $2$ | **$6$** | $8$ |
| **Total** | — | — | **$27$** | — |

The orbit sizes follow directly from the orbit-stabilizer theorem:
$$\frac{48}{48} = 1, \quad \frac{48}{6} = 8, \quad \frac{48}{4} = 12, \quad \frac{48}{8} = 6 \implies 1 + 8 + 12 + 6 = \mathbf{27}$$

---

### 5. Vanishing First Cohomology & Exactly $27$ Complements

Because $\gcd(|K|, |F|) = \gcd(27, 48) = 3 \ne 1$, the standard Schur–Zassenhaus theorem does not apply directly.
1. In $Q_8 \triangleleft F$, the order is $|Q_8| = 8$. Since $\gcd(8, 27) = 1$, $H^1(Q_8, V) = 0$.
2. The fixed point subspace under $Q_8$ is $V^{Q_8} = \{0\}$, because any matrix in $\mathfrak{sl}_2(\mathbb{F}_3)$ commuting with both $A$ and $B$ must be a scalar matrix with trace zero, forcing it to be the zero matrix.
3. In the Lyndon–Hochschild–Serre inflation-restriction sequence:
   $$0 \longrightarrow H^1(F/Q_8, V^{Q_8}) \longrightarrow H^1(F, V) \longrightarrow H^1(Q_8, V)$$
   The left and right terms vanish, establishing:
   $$\mathbf{H^1(F, V) = 0}$$
4. Since $V^F = \{0\}$, all complements are conjugate under $K$, yielding exactly:
   $$|\mathrm{Compl}(G)| = \frac{|V|}{|V^F|} = \frac{27}{1} = \mathbf{27}$$

---

### 6. Chinese Remainder Theorem Bijection: Base-60 Fixed States $\longleftrightarrow$ Kernel $K$

Define $\Psi : (\mathbb{Z}/3\mathbb{Z}) \times (\mathbb{Z}/3\mathbb{Z}) \times (\mathbb{Z}/3\mathbb{Z}) \longrightarrow \mathbb{Z}/60\mathbb{Z}$ by:
$$\Psi(a, b, c) = 40a + 45b + 36c \pmod{60}, \qquad a, b, c \in \{0, 1, -1\}$$
Since:
- $40 \equiv 1 \pmod 3, \; 40 \equiv 0 \pmod 4, \; 40 \equiv 0 \pmod 5$
- $45 \equiv 0 \pmod 3, \; 45 \equiv 1 \pmod 4, \; 45 \equiv 0 \pmod 5$
- $36 \equiv 0 \pmod 3, \; 36 \equiv 0 \pmod 4, \; 36 \equiv 1 \pmod 5$

Evaluating $\Psi$ on the coordinate tuple of the original seed $64 \equiv 4 \pmod{60}$:
$$\Psi(1, 0, -1) = 40(1) + 45(0) + 36(-1) = 40 - 36 = 4 \pmod{60}$$
The corresponding kernel matrix via $\operatorname{lift}(a, b, c) = \begin{pmatrix} 1+3a & 3b \\ 3c & 1-3a \end{pmatrix} \pmod 9$ is:
$$\operatorname{lift}(1, 0, -1) = \begin{pmatrix} 1+3(1) & 0 \\ 3(-1) & 1-3(1) \end{pmatrix} \equiv \mathbf{\begin{pmatrix} 4 & 0 \\ 6 & 7 \end{pmatrix} \pmod 9}$$
Properties:
$$\det\begin{pmatrix} 4 & 0 \\ 6 & 7 \end{pmatrix} = 28 \equiv 1 \pmod 9, \quad \begin{pmatrix} 4 & 0 \\ 6 & 7 \end{pmatrix}^3 \equiv I \pmod 9$$

---

### PROVEN / NOT PROVEN / OPEN CLASSIFICATION

- **PROVEN (Algebraic & Executed)**: $|G| = 1296$, $|K| = 27$, $|F| = 48$, $|C| = 48$, $|Q_8| = 8$, with $G \cong (\mathbb{Z}/3\mathbb{Z})^3 \rtimes \mathrm{GL}_2(\mathbb{F}_3)$ and $C \cap K = \{I\}$.
- **PROVEN (Algebraic & Executed)**: $\operatorname{ord}(M) = 6$ and $\operatorname{ord}(T) = 6$; earlier assignment $\operatorname{ord}(M) = 18$ was in error.
- **PROVEN (Algebraic & Executed)**: $D = AB = \begin{pmatrix} 2 & 4 \\ 1 & 7 \end{pmatrix}$ and $BA = -D \pmod 9$.
- **PROVEN (Algebraic & Executed)**: $C \cong Q_8 \rtimes S_3$ with $13$ nonidentity involutions (not isomorphic to $2O$).
- **PROVEN (Algebraic & Executed)**: $\mathfrak{sl}_2(\mathbb{F}_3)$ decomposes into $4$ adjoint orbits under $\mathrm{GL}_2(\mathbb{F}_3)$ of sizes $1$ (zero), $8$ (nilpotent), $12$ (split semisimple), and $6$ (nonsplit semisimple), summing to $27$.
- **PROVEN (Algebraic & Cohomological)**: $H^1(F, V) = 0$ via the Lyndon–Hochschild–Serre sequence, proving the existence of exactly $27$ conjugate complements.
- **PROVEN (Exact Arithmetic)**: The CRT map $\Psi(a,b,c) = 40a + 45b + 36c \pmod{60}$ provides an explicit coordinate bijection between $\mathcal{B}_{60} = \{n \in \mathbb{Z}/60\mathbb{Z} : n^3 \equiv n\}$ and the congruence kernel $K$, mapping $4 \longleftrightarrow (1, 0, -1) \longleftrightarrow \begin{pmatrix} 4 & 0 \\ 6 & 7 \end{pmatrix}$.
- **OPEN / UNVERIFIED**: Historical claim regarding $|G_{45} \cap K| = 3$ (generators of $G_{45}$ not provided in the script).
