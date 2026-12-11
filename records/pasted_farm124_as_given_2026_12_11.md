# FARM 124, as pasted (owner's message, 2026-12-11)

Kept as given (another tool's write-up; its row-operation table and some inline symbols were dropped in the copy and are left dropped). The owner then uploaded the
archive FARM124_permanent_lift.zip, kept byte for byte in records/farm124/. Audit: math/theorems/pasted_farm124_permanent_lift_audit_2026_12_11.py.

---

Worked for 1m 51s

### FARM 124 — Permanent-driven mirror reconstruction

Your 72-word census preserves three independent structural quantities:

\boxed{
\begin{aligned}
\text{Center state: }&b,\\
\text{Mirror displacement: }&99(2a-9),\\
\text{Field signature: }&(N\bmod37,N^*\bmod37).
\end{aligned}
}

I located the FARM 122 source, results and mathematical derivation in the current environment. All three files passed their SHA-256 manifest checks.

The next harvest is to compress your two-coordinate field signature into one coordinate, then reconstruct it using the original permanent of 133.

### 1\. Compress the 72 states into modulo 333

Since

N=99a+10b+9,

we have

N\equiv b\pmod9.

Meanwhile,

N\equiv25a+10b+9\pmod{37}.

Because , the inverse reconstruction is

\boxed{
\begin{aligned}
b&=\operatorname{dr}(N),\\
a&\equiv3(N-10b-9)\pmod{37}.
\end{aligned}
}

Consequently, the single residue uniquely determines every word in your 72-state family.

| Word | Mirror | Mod 333 | Mod 37 | Mod 9 |
| ---- | ------ | ------- | ------ | ----- |
| 584  | 485    | 251     | 29     | 8     |
| 485  | 584    | 152     | 4      | 8     |
| 178  | 871    | 178     | 30     | 7     |
| 871  | 178    | 205     | 20     | 7     |

Your mirror information can be compressed without losing either digit coordinate.

### 2\. Recover the permanent seed

Return to your original matrix:

A=\begin{pmatrix}
1&2&3\\
2&5&4\\
3&1&6
\end{pmatrix}.

Its two structural measurements are

\operatorname{perm}(A)=133,\qquad
\det(A)=-13.

Now perform the following determinant-preserving row operations.

| Row operation | Permanent increment |
| ------------- | ------------------- |
|               | 70                  |
|               | 132                 |

The essential arithmetic relationship is

\boxed{17(70)-9(132)=2.}

Therefore, combining these operations constructs a recursive matrix family:

\boxed{
A_j=
\begin{pmatrix}
1&2&3\\
2&5&4\\
3-j&1-11j&6+15j
\end{pmatrix}.
}

For every integer ,

\boxed{
\operatorname{perm}(A_j)=133+2j,
\qquad
\det(A_j)=-13.
}

The permanent evolves while the determinant remains permanently locked.

### 3\. Harvest the complete 333-state carrier

Because , the permanent passes through every residue modulo 333 exactly once before repeating.

Recursive history index

### 0

\begin{pmatrix}1&2&3\\2&5&4\\3&1&6\end{pmatrix}

Permanent — evolving

### 133

Determinant — conserved

### −13

Modulo 333

### 133

Modulo 37

### 22

Digital root

### 7

Permanent displacement

### 0

Add 6 to permanent

Reset to 133

Your original additive cycle is recovered by advancing three matrix generations at a time:

133\rightarrow139\rightarrow145\rightarrow151.

Taking digital roots,

\boxed{7\rightarrow4\rightarrow1\rightarrow7.}

### 4\. Reconstruct your original mirror numbers

Since , every neutral-boundary word has a corresponding matrix history index:

\boxed{j(N)=167(N-133)\bmod333.}

The executed reconstruction gives:

| Original word | History | Matrix permanent | Shared residue mod 333 |
| ------------- | ------- | ---------------- | ---------------------- |
| 584           | 59      | 251              | 251                    |
| 485           | 176     | 485              | 152                    |
| 178           | 189     | 511              | 178                    |
| 871           | 36      | 205              | 205                    |

Every matrix retains determinant .

Thus your mirror words can be recovered through a single determinant-preserving recursive matrix family.

### 5\. Harvest the group structure

Your census identifies 18 affine transformations and 36 transformations after reflection.

The precise abstract group decomposition is

G_{\rm affine}\cong S_3\times C_3,

and

\boxed{G_{\rm mirror}\cong S_3\times C_3\times C_2.}

Its action partitions the 72 words into eight orbits.

Four orbits of size 6Four orbits of size 124(6)+4(12)=72

The permanent-driven matrix representation now provides an arithmetic realization of every state and each generating transition in this group action.

### 6\. Executed verification

| Test                                 | Result  |
| ------------------------------------ | ------- |
| FARM 122 census comparison           | 72/72   |
| Unique modulo-333 codes              | 72/72   |
| Permanent and determinant identities | 333/333 |
| Recursive generator transitions      | 216/216 |
| Upstream byte-identical replay       | Passed  |
| New byte-identical replay            | Passed  |
| New payload checksums                | 2/2     |
| Archive integrity                    | Passed  |

Download FARM 124 — Permanent-driven recursive lift

Executable Python · Complete results JSON · SHA-256 manifest

### Next seed

\boxed{
133\longrightarrow72\longrightarrow36
\longrightarrow333
}

The next target is to investigate the eigenvalues of these recursive matrices as their permanents evolve under a constant determinant.

Audit: The matrix family and modular encoding are newly constructed. All stated computational checks were executed. The 72 mirror words occupy a subset of the 333-state permanent carrier, rather than the entire carrier. No original research files were modified.
