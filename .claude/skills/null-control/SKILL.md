---
name: null-control
description: Run a do-nothing implementation through your own check before believing the check. Use whenever a test, screen, assertion or conformance rule reports a pass, and always before recording that pass as evidence. Generalises forced-check's STANDARD OBJECT mechanism from claims to checks — a numerical check that a null implementation also passes confirms the harness, not the mathematics. It diagnosed a specification whose sensitivity rule included the input's own value hash, so every mutation changed the compared projection and a constant-returning implementation passed every test at 0.0 bits.
---

# null-control

`forced-check` asks whether a CLAIM is forced by the construction.
`miss-test` asks whether a TEST can come back negative.
This asks the sharper version: **does your check pass a program that does
nothing?**

```
python3 .claude/skills/null-control/nullctl.py --demo
```

## The mechanism

    real_passes = check(real_implementation)
    null_passes = check(lambda _: CONSTANT)

    null_passes  ->  FORCED, 0 bits, not evidence
    not null_passes ->  CONTINGENT, the check discriminates

## What it caught

A sensitivity contract defined projection equality to include "input-field
references and value hashes". The mutated input's own hash sits inside the
compared projection, so baseline and mutated projections differ for EVERY
mutation, of every dimension, relevant or not. A constant-returning
implementation passed every sensitivity check.

    equality as written (includes value_hash)  null passes  FORCED      0.0 bits
    hashes moved to provenance comparison      null fails   CONTINGENT  1.0 bits

No reasoning about hashes was required to find it. The null control found it
mechanically.

## Why it beats reading the check

A check is read by the person who wrote it, who knows what it is supposed to
test and supplies that meaning while reading. The null implementation
supplies nothing. It is the only reader with no theory of what the check
means.

## Procedure

1. Write the null: same signature, returns a constant, computes nothing.
2. Run the identical check against it.
3. Null passes -> the check is FORCED. Report 0 bits. Fix the check before
   fixing anything else; every result it produced is uninformative.
4. Null fails -> CONTINGENT. Record the classification alongside the result.
5. Apply to assertions too, not only test harnesses. An assertion that holds
   for any input is a comment.

## Companion failure: the accidental null

A check can also be forced by the ENVIRONMENT rather than by its own logic.
theorem_423 asserted exactly one file defines the four-tier ledger. True,
passing, and empty — three other files defining it were on branches the
check could not see. Run the null control after any change to what the check
can observe, not just after changing the check.

## Undo each fix (added 2026-10-02)

After fixing N defects, revert each fix alone in a scratch copy and rerun the
tests. A fix whose reversal changes nothing is either untested or dead code;
find out which. Example, `forensic/mdh/strict_linker.py`: undoing D2-D5 and
the tie rule each failed tests, but undoing D1's "delete the root's incoming
edges" passed all 163. The cause was not a test gap: the graph is a DAG, so
once every node is reachable from the root the root already has no in-edges.
The line was removed and the reachability check, whose reversal fails 16
tests, was documented as the whole of D1.

## Mutate the rule, not only the constants (added 2026-12-10)

A null-control made only of changed constants tests the numbers, not the logic. Mutate the guards and rules too, one at a time, and every
survivor shows a property the audit never checked. Two survivors from one audit
(`math/theorems/pasted_egor_security_harvest002_audit_2026_12_10.py`):

- replacing the subset guard `rM <= M` with `True` passed: the audit tested stale capabilities but never a live capability asking for more than it
  holds. Fix: assert a live capability is refused beyond its permission set and for the other holder.
- making delegation keep the receiver's old slot (`setdefault`) instead of replacing it passed: the second implementation was compared with the
  engine on COUNTS only (states, accepted, mutant hits), and counts cannot tell two transition relations apart when another action (grant) reaches
  every state anyway. Fix: compare the whole relation -- for every reachable state and action, the same next state and the same answer.

Counts agreeing is a weak check; agreement on every transition is the strong one.

## Never under python -O

`python -O` (or PYTHONOPTIMIZE) strips every `assert`, so an audit file and its null-control both pass without checking anything:
`assert 1 + 1 == 3` exits 0 under -O (2026-12-14, `math/theorems/pasted_egor_release_design_audit_2026_12_14.py`). The CI harness
`tests/test_session_audit_files.py` raises at import under -O and runs each file with PYTHONOPTIMIZE removed. A gate that must
survive -O is an explicit raise (`require()`), never an `assert`.

## A floor on a growing count: mutate it to "below", not "one more" (added 2026-12-16)

When an audit asserts a floor on something the repository keeps adding to (`assert N_SKILLS >= 30`), the mutant must not be
the next value up (`>= 31`): the day the count reaches it, the mutant passes and the null-control fails, though nothing in the
audit changed. Tests #857 (2026-12-16) failed exactly so -- the 31st skill (`github-loss-check`) made the "31 skills" mutant of
`math/theorems/pasted_egor_openai_bookmarks_nullcontrol_2026_12_15.py` survive. Mutate to the complement (`< 30`), which fails
for every count the floor admits.
