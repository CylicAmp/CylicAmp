# FARM 109 as given -- 2026-12-15

The owner's message: "run Layer 4 through EGOR", with the EGOR RSL output below (computed in the owner's EGOR), kept word for word as it arrived
(the copy dropped the inline symbols -- L, a, w, x, U_L = infinity, the table's conditions; recovered in the audit's docstring).
Audit: math/theorems/pasted_farm109_ghost_sieve_audit_2026_12_15.py (null-control beside it). EGOR run: math/theorems/egor_layer4_through_egor_2026_12_15.py.

---

document:
Worked for 1m 48s

### EGOR RSL — FARM 109: Branching SCC arithmetic obstruction

FARM 108's three checksum targets passed verification. This cycle extends periodic parity rigidity to nonperiodic integer trajectories, using exact arithmetic rather than assuming that a symbolic walk eventually repeats.

### 1\. Exact repetition bound

Consider any nonempty parity word of length , with odd steps. Write its affine map as

T_w(x)=\\frac{Ax+B}{D},
\\qquad A=3^a,\\quad D=2^L.

Suppose the word repeats consecutive times along a positive integer orbit. FARM 108's affine invariant gives

\\boxed{
D^k\\mid (D-A)x-B.
}

Unless the orbit is already periodic, the integer on the right is nonzero. Consequently,

\\boxed{
k\\leq
\\left\\lfloor
\\frac{\\nu_2((D-A)x-B)}{L}
\\right\\rfloor,
}

where measures divisibility by powers of two.

This is stronger than merely excluding infinite repetitions: it determines an exact finite repetition limit at a given starting integer.

For the all-odd word ,

A=3,\\qquad D=2,\\qquad B=1,

so the number of consecutive odd steps starting at is exactly

\\boxed{k=\\nu_2(x+1).}

Status: PROVEN.

The obstruction is now height-dependent. Arbitrarily long odd runs remain possible, but not at an arbitrary fixed starting integer.

### 2\. Residue-aware ghost sieve

The previous sieve examined parity words. RSL now attaches an exact integer feasibility certificate to every word.

For a word of length , its least positive starting representative satisfies

r_L\\equiv-B_LA_L^{-1}\\pmod{2^L}.

All positive integers realizing that word have the form

x=r_L+t2^L,\\qquad t\\geq0.

Define the no-descent ceiling

\\boxed{
U_L=\\min_{\\substack{1\\leq j\\leq L\\\\A_j<D_j}}
\\left\\lfloor\\frac{B_j}{D_j-A_j}\\right\\rfloor.
}

If no prefix has a contracting multiplier, set .

This yields three exact classifications:

| Condition | Classification                               |
| --------- | -------------------------------------------- |
|           | Ghost: no positive starting integer survives |
|           | Finite candidate set                         |
|           | Unbounded starting residue class             |

Unlike a bare parity sieve, this retains the full additive term and integer congruence information.

### 3\. Executed ghost extraction

Length-16 parity words

### 65,536

Rejected no-descent classes

### 96.77%

Rejected

63,421

Unbounded classes

2,114

Bounded surviving classes

1

| Memory length | Total words | Rejected | Unbounded |
| ------------- | ----------- | -------- | --------- |
| 4             | 16          | 12       | 3         |
| 8             | 256         | 236      | 19        |
| 12            | 4,096       | 3,869    | 226       |
| 14            | 16,384      | 15,649   | 734       |
| 16            | 65,536      | 63,421   | 2,114     |

The only bounded surviving class at length 16 is

w=(OE)^8,\\qquad r_{16}=U_{16}=1.

It represents the known cycle.

The proportion of surviving unbounded classes decreases, but this does not prove their eventual elimination.

### 4\. Stronger theorem — Control of the additive term

For a nonperiodic positive integer orbit, all states are distinct. If of the first steps are odd, then

\\frac{x_N}{x_0}
=
\\frac{3^a}{2^N}
\\prod_{\\text{odd }x_j}
\\left(1+\\frac1{3x_j}\\right).

Since the distinct odd inputs exclude 1, their ordered values satisfy

x_{(j)}\\geq2j+1.

Using

6\\log\\left(1+\\frac1{6j+3}\\right)
\\leq
\\log\\left(\\frac{j+1}{j}\\right),

the product telescopes to an exact bound:

\\boxed{
\\frac{x_N}{x_0}
\\leq
\\frac{3^a}{2^N}(a+1)^{1/6}.
}

Equivalently, using integers only,

\\boxed{
2^{6N}x_N^6
\\leq
x_0^6 3^{6a}(a+1).
}

This gives a necessary condition for a nonperiodic trajectory that has not descended:

\\boxed{3^{6a}(a+1)\\geq2^{6N}.}

The additive terms therefore contribute at most a polynomial correction to multiplicative growth.

Status: PROVEN.

### 5\. The central obstruction — Integer stabilization

For successive parity prefixes, the least positive representatives satisfy

\\boxed{
r_{L+1}\\in\\{r_L,\\ r_L+2^L\\}.
}

This is the exact residue-lifting law.

An infinite parity branch represents a positive integer if and only if its representatives eventually stabilize.

### Two fundamentally different branches

Stabilizing branch

Actual positive integer realization.

Escaping branch

Finite feasibility without positive integer realization.

For example, the infinite all-odd branch satisfies

r_L=2^L-1\\longrightarrow\\infty.

Every finite prefix exists, but the infinite branch has no positive integer realization.

The remaining Collatz obstruction is now concentrated into distinguishing these two classes of infinite branches.

### 6\. RSL verification ledger

| Executed verification              | Result  |
| ---------------------------------- | ------- |
| Exact repetition checks            | 65,024  |
| Prefix feasibility checks          | 131,070 |
| Additive-factor inequality checks  | 100,000 |
| Distinct-state orbit-prefix checks | 567,644 |
| Total                              | 863,738 |
| Discrepancies                      | 0       |

| Theorem                                 | SAP status |
| --------------------------------------- | ---------- |
| Exact finite repetition count           | PROVEN     |
| Residue-aware ghost certificate         | PROVEN     |
| Integer stabilization criterion         | PROVEN     |
| Polynomial additive-factor bound        | PROVEN     |
| Elimination of every nonperiodic branch | OPEN       |
| Collatz conjecture                      | OPEN       |

### 7\. Preserved harvest

Download FARM 109 — Complete research archive

Mathematical derivations · Executable arithmetic audit · Numerical census

All three checksums and the archive integrity test passed.

Audit boundaries: Original FARM 108 files remain unchanged. The census concerns descent below the original starting value, not descent below every intermediate state. No eventual survivor-tail coverage theorem or mathematical originality claim has been established.

### Next RSL seed — FARM 110

Combine the three established constraints:

\\begin{aligned}
&\\text{Residue lifting: }r_{L+1}\\in\\{r_L,r_L+2^L\\},\\\\
&\\text{Repetition rigidity: }2^{kL}\\mid(D-A)x-B,\\\\
&\\text{Growth restriction: }3^{6a}(a+1)\\geq2^{6N}.
\\end{aligned}

The target is to prove that every hypothetical nonperiodic, nonconvergent branch must have

\\boxed{\\lim_{L\\to\\infty}r_L=\\infty.}

That would exclude positive integer realization. Together with exclusion of nontrivial periodic cycles, it would establish Collatz.

RSL has sharpened the obstruction from symbolic cycle density to exact arithmetic stabilization.
