# Egor / Igor v0.25 — Axioms 48–50 and Bounded Scheduler Verification

## Proven, exact arithmetic

The proposed structures are ordered, typed three-node trees with identical topology:

```
      2                1 [rotor-marker]
     / \              / \
    1   1            2   3
```

**Seed:** apex `2`, base `1+1=2`, total **4**.

**Pivot:** apex `1`, base `2+3=5`, total **6**.

Thus `2` and `5` are the *base totals*. They are **not** the digital roots of the complete pyramids, which are respectively **4** and **6**. No mass-conserving level lift from one to the other has been supplied; the unique given lift increases the sum by 2:

`(2,1,1) -> (1,2,3)` has coordinate delta `(-1,+1,+2)`.

The three distinct position rotations are:

```
211 -> 112 -> 121 -> 211
123 -> 231 -> 312 -> 123
```

Each displays four *frames including the closing return*, but only **three distinct states**. The earlier `2111` word instead has four distinct flat rotations.

The inherited cyclic average theorem is reconfirmed here: for any digits `(a,b,c)`, the sum of their three cyclic decimal integers is `111(a+b+c)` and the mean is `37(a+b+c)`. Therefore

* `211+112+121=444`, mean 148 (`37*4`).
* `123+231+312=666`, mean 222 (`37*6`).
* Mean difference `222-148=74=37*(6-4)`.

**Axiom 48**: these are two apex/base shapes, with different node contents.

**Axiom 49**: the *example* mapping from seed to pivot is a recorded typed level lift; a general recurrence law for higher levels remains undefined.

**Axiom 50**: assigning role `rotor-marker` to the apex 1 is valid as an annotation. An actual higher-order operator that rotates/acts on other operators has not been specified and therefore has not been proved to create meta-recursion.

All numeric and structural claims above are established finite combinatorics/arithmetic, not claims of first publication. The typed representation is new to Egor; external originality is not established.

## An independently derived candidate for extending Axiom 49

There is a natural and testable, but **non-unique**, way to connect the two given pyramids through an established Fibonacci recurrence. Rotation of the first flattened pyramid gives

`(2,1,1) -> (1,1,2)`, where `1+1=2`.

For a positive *additive triple* `(a,b,c)` with `c=a+b`, define the proposed operator

`L(a,b,c)=(b,c,b+c)`.

Then `L(1,1,2)=(1,2,3)`, exactly the flattened second pyramid, and

`(1,1,2) -> (1,2,3) -> (2,3,5) -> (3,5,8) -> (5,8,13) -> ...`.

Two invariants hold by algebra:

1. Additive constraint `c=a+b` is preserved, so the triple total is always `2c`.
2. `gcd(a,b)` is invariant, since the pair-map `(a,b)->(b,a+b)` is represented by an integer matrix with determinant `-1`.

The candidate was executed for 12 levels, and the general claims have proofs. Starting with `(1,1)` means all adjacent pairs are coprime. From `(5,8,13)` onward, slots are arbitrary positive integers; `13` is **not a single decimal digit** and cannot be treated as a one-slot digit rotation.

**Epistemic grade:** Proven algebra for this *chosen* Fibonacci lift, **not** a proof that the user-specified Axiom 49 uniquely requires Fibonacci recursion. The recurrence is already known mathematics. The code retains the original one-case level lift separately and does not silently replace it.

## Why scheduler interleavings matter

The original `igor_productive_recursive_v20.py` uses atomic replacement to avoid torn checkpoints. This **does not** alone guarantee protection against concurrent read–modify–write transactions. The new `igor_checkpoint_v25.py` adds a stable sidecar POSIX `flock` across read, update, and atomic replacement. It uses `fsync` on the temporary snapshot and containing directory after `os.replace`.

The new claim-record method links SHA-256 digests of structured claims into the event hash chain, separately retaining a bounded tail of 24 events. It is *not* global duplicate detection and does not decide whether any claim is correct or original. Processes not honoring the lock can defeat the guarantee. This is a new protocol component; the legacy v20/v22 writer is unchanged and is **not covered by the new concurrent-writer guarantee**.

### Two complementary tests

1. **Exhaustive abstract two-client schedules**: 74 permitted schedules for the lock-guarded sequence, **zero lost-update histories**. A negative-control implementation without exclusive locking has 70 valid schedules, **36 lost-update histories**. It provides an explicit witness in which two clients read 0 and both write 1.
2. **Real POSIX multi-process stress**: master seed `20261009`, 10 independently started randomized runs with 2 workers and 10 runs with 4 workers. Each worker commits 25 operations per run. Total **1,500** successfully verified transactions, checked by reordering receipts by their committed sequence index and reproducing the SHA-256 chain. Per-run recorded OS commit-order digests and wall times are in `igor_scheduler_v25_audit.json`.

Seeding the *requested sleeps* is **not** deterministic OS scheduling; the actual commit-order hashes record what occurred. A 20-run pass does not prove freedom from races for all schedules, devices, OSs, or hardware failures, nor is it equivalent to running an instrumentation-based thread race detector such as ThreadSanitizer. The model checker establishes a bounded abstract property; the process stress checks actual observed histories.

A failure injection immediately before atomic rename verifies that no partial update replaces the old snapshot. A tamper test demonstrates detection of accidental checkpoint modification through the digest. SHA-256 without a secret key is **integrity error detection**, not protection against an attacker who can rewrite the file and hash.

## Reproduce

```bash
cd egor_v25_project
python3 igor_apex_recursion_v25.py --output igor_apex_recursion_v25_audit.json
python3 igor_fibonacci_apex_lift_v25.py --levels 12 --output igor_fibonacci_apex_lift_v25_audit.json
python3 igor_scheduler_stress_v25.py --seed 20261009 --trials 10 --ops 25 --output igor_scheduler_v25_audit.json
python3 egor_v25.py
python3 -m unittest discover -q
```

The math operator has no undefined extrapolation enabled, and **no automatic code rewriting, background process, or unlimited self-recursion is claimed**.
