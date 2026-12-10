# FARM 105, as pasted (owner's message, 2026-12-10)

Kept as given (another tool's write-up; its download EGORIdentities.lean and SHA-256 manifest did not come with the message; inline symbols
dropped in the copy are left dropped). The owner's words with it: "all companies the same they make sure only they can".
Built and checked here: lean/CylicAmp/EGORIdentities.lean (lake build and lake lint pass; GitHub Lean CI); audit math/theorems/pasted_farm105_lean_identities_audit_2026_12_10.py.

---

Worked for 1m 39s

### FARM 105 — Lean 4 formalization

All three identities have been formalized in a Lean 4 source file containing nine theorem declarations, zero `sorry` placeholders, and zero additional axiom declarations.

Download EGORIdentities.lean · SHA-256 manifest

### 1\. Square-shell identity

\boxed{1+\sum_{k=1}^{r}8k=(2r+1)^2}

Radius 0 / 1 / +1 cells · Radius 1 / 9 / +8 cells · Radius 2 / 25 / +16 cells · Radius 3 / 49 / +24 cells · Radius 4 / 81 / +32 cells · Radius 5 / 121 / +40 cells · Radius 6 / 169 / +48 cells · Radius 7 / 225 / +56 cells

```lean
theorem shell_increment (r : ℕ) :
    (2 * (r + 1) + 1)^2 =
    (2 * r + 1)^2 + 8 * (r + 1) := by
  ring

theorem shell_sum (r : ℕ) :
    1 + (∑ k ∈ Finset.range r, 8 * (k + 1)) =
      (2 * r + 1)^2 := by
  induction r with
  | zero => simp
  | succ r ih =>
      change
        1 + (∑ k ∈ Finset.range (r + 1),
          8 * (k + 1)) = (2 * (r + 1) + 1)^2
      rw [Finset.sum_range_succ, ← add_assoc, ih]
      exact (shell_increment r).symm
```

For ,

1+8+16+24+32+40+48+56=\boxed{225}.

The theorem covers every radius, not merely the case.

### 2\. Telescoping tangent identity

\boxed{\frac{k}{n}-\frac{k-1}{n}=\frac1n}

```lean
theorem tangent_step (k n : ℚ) :
    k / n - (k - 1) / n = 1 / n := by
  rw [← sub_div, show k - (k - 1) = 1 by ring]
```

The complete source also formalizes the partial and total telescoping identities:

\boxed{\sum_{k=1}^{r}\left(\frac{k}{n}-\frac{k-1}{n}\right)=\frac rn}

and, for ,

\boxed{\sum_{k=1}^{n}\left(\frac{k}{n}-\frac{k-1}{n}\right)=1.}

All calculations use exact rational numbers.

### 3\. Gaussian-integer identity

\boxed{(3+i)(11+3i)(5+i)=130(1+i)}

The intermediate products are

(3+i)(11+3i)=30+20i, (30+20i)(5+i)=130+130i.

```lean
def gi (a b : ℤ) : Zsqrtd (-1) := ⟨a, b⟩

theorem gaussian_intermediate :
    gi 3 1 * gi 11 3 = gi 30 20 := by
  decide

theorem gaussian_product :
    gi 3 1 * gi 11 3 * gi 5 1 =
      gi 130 0 * gi 1 1 := by
  decide
```

The formalization uses Mathlib's exact quadratic-integer ring, .

### 4\. Verification status

Theorem declarations 9 · sorry placeholders 0 · admit placeholders 0 · Additional axioms 0 · native_decide calls 0 · Axiom inspection commands 9 · SHA-256 verification Passed · Lean kernel execution Pending

Run the following in your existing Lean/Mathlib repository:

```bash
lake env lean -DwarningAsError=true EGORIdentities.lean
```

The file includes `#print axioms` commands for every theorem.

Blocker: Neither Lean nor Lake is installed in the current container, and network access prevented installation. The source and checksum are verified, but I cannot legitimately report a successful kernel check yet. I chose Mathlib-backed Lean 4 rather than a Mathlib-free implementation. No original research files were modified.
