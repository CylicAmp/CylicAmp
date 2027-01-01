# Igor v0.20 — Productive Recursion, Termination, and Evidence

## A. Stack-safe recursion

A research generation is a state transition

\[
S_{n+1}=U(S_n,E_n),\qquad E_n=\operatorname{Evaluate}(h_n,p_n).
\]

The driver is an iterative (`while`) loop. The parent never invokes an unbounded
recursive call, hence parent **call-stack depth** does not grow with generations.
Individual evaluator processes can still recurse internally, but are bounded by time,
address-space cap (POSIX), and process termination.

The limit is local to each worker. It is **not** a claim of infinite physical memory.

## B. Bounded-state invariant

For user-chosen integer capacities \(R\in[1,256]\), \(C\in[1,512]\):

\[
|\mathrm{recent\_events}|\le R,
\qquad |\mathrm{claim\_registry}|\le C.
\]

This holds initially (empty collections), and after each step: append one event,
truncate to the most recent R; admit at most one new claim, evict until at most C.
The domain count is constant (six). Parameter-pool sizes are bounded under the CLI's
maximum modulus/base values. Thus the actual saved checkpoint size is bounded for
these finite programmed domains and permitted argument ranges.

**Tradeoff:** evicted detailed evidence is unrecoverable from the short digest alone.

## C. Finite productivity and honest exhaustion

Let \(P_d\) be a finite candidate list for research domain \(d\), and \(c_d\) its
monotone integer cursor. The quantity

\[
V=\sum_d (|P_d|-c_d)
\]

is nonnegative and decreases by exactly 1 for every attempted experiment, including
an experiment that crashes or finds a counterexample. Therefore in the default model
\(V\) reaches zero after finitely many evaluations; `--forever` stops rather than
busy-looping. An actual unbounded productive stream would require an inexhaustible
supplier of bounded-cost, nonduplicate candidate questions and cannot guarantee
unending novel mathematical results.

## D. Reproducible checkpoint semantics

Each completed result updates the adaptive policy and then atomically replaces the
saved checkpoint. A process terminated mid-worker may repeat **one** uncheckpointed
experiment on restart, but a completed checkpoint never rolls back. A SHA-256
content digest catches accidental checkpoint edits; it is **not** an adversarial
signature. The rolling history digest excludes wall-time measurements so equivalent
resumed and uninterrupted executions have identical chains.

## E. Rejected hypotheses and resource failures are distinct

The 36-round executed experiment rejected:

- The statement that all cyclic three-block averages are integral in base 33,
  using the triple (1,0,0), for which the orbit sum is 1123 \(\equiv 1\pmod 3\).
- The claim that Fibonacci's cubic correction has a universal six-step period
  modulo 34: direct comparison at n=1 gives 0 versus 24.

An independent Langton holdout initially produced `MemoryError` with a 384 MiB
virtual-address-space cap. This is **not** a mathematical falsification. Its direct
retry under a 768 MiB cap succeeded (`FINITE_VERIFIED`, independent oracle=true).
That failure stays in the versioned history rather than being silently discarded.

`PROVED` labels reflect the **implemented evaluator's certificate discipline**, not
peer review, a new result in the literature, or a proof that every `--forever`
execution is productive.

## F. Scope of autonomy

The search policy selects its own domain and parameters, accumulates verified
hypotheses and failures, adapts selection scores, and resumes from bounded state.
It does not modify its source code, rewrite the project's earlier mathematical
operators, access external systems, or train neural-network weights.
