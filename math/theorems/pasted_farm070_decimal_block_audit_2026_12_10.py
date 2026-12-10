# CLASS: AUDIT
"""
Audit of the pasted "FARM 070 -- Decimal block conservation" (owner's message, 2026-12-10; another tool's write-up of the owner's sequence, kept as given in
records/pasted_farm070_decimal_block_as_given_2026_12_10.md). The owner's own lines it quotes: "10+45+9+1=65" and "5+6+9+11+20=51". The rest of the owner's sequence
is not in the message or in owner_work/.

PRIOR ART: the digit sums of 10..19 are 1..10, adding to 55 = 14 + 41, in reversal_spans_supplied_audit_2026_10_04.py (2026-10-04) and two_line_loop_23_24.py
(55 = 14 + 41 = 1 + ... + 10); ab + ba = 11(a + b) in digit_rule_2a_plus_b_1413.py. New here: the block law F(t) = 10t + 45 and its range.

RIGHT (every line re-run):
  * 45 = 1 + ... + 9 = 14 + 15 + 16 = 1 + 44.
  * the 10..19 table: digit sums 1..10, running digit sums 1 3 6 10 15 21 28 36 45 55, running number sums 10 21 33 46 60 75 91 108 126 145; 145 = 144 + 1 = 100 + 45.
  * 10 + 45 + 9 + 1 = 65 = 20 + 45 (9 + 1 = 10) = the digit sums of 20..29 added.
  * F(t) = digit sums of 10t .. 10t + 9 added = 10t + 45 for t = 0..9: 45 55 65 75 85 95 105 115 125 135, digital roots 9 1 2 3 4 5 6 7 8 9; F(t + 1) - F(t) = 10 and
    10 = 1 (mod 9), so each step moves the digital root up by 1.
  * 14 + 41 = 15 + 40 = ... = 27 + 28 = 55; 28 numbers, 14 pairs, 14 x 55 = 770 = the sum 14..41.
  * 5 + 6 + 9 + 11 + 20 = 51, and 55 - 51 = 4.
RANGE (the condition after "For ," was dropped in the copy): s(10t + k) = t + k needs t <= 9. For every t the law is F(t) = 10 s(t) + 45, so the step of 10 breaks after
  every t ending in 9 -- first from 90..99 (135) to 100..109 (55), a step of -80. The digital-root step of +1 holds for every t, since 10 s(t) + 45 = s(t) = t (mod 9)
  (-80 = 1 mod 9). FORCED by base 10: in base b the block sum is b t + b(b - 1)/2 and the root (mod b - 1) moves by 1, because b = 1 (mod b - 1).
NOT GIVEN: the rule behind 5 + 6 + 9 + 11 + 20, so the residual 4 is not placed (the paste leaves it unplaced too).

FALSIFICATION: any assertion failing.
"""
s = lambda n: sum(map(int, str(n)))
dr = lambda n: 0 if n == 0 else 1 + (n - 1) % 9

assert sum(range(1, 10)) == 45 == 14 + 15 + 16 == 1 + 44
assert [s(n) for n in range(10, 20)] == list(range(1, 11))
run_ds, run_n, a, b = [], [], 0, 0
for n in range(10, 20):
    a += s(n)
    b += n
    run_ds.append(a)
    run_n.append(b)
assert run_ds == [1, 3, 6, 10, 15, 21, 28, 36, 45, 55] and run_n == [10, 21, 33, 46, 60, 75, 91, 108, 126, 145]
assert 145 == 144 + 1 == 100 + 45 == sum(range(10, 20)) and 144 == 12 ** 2
assert 10 + 45 + 9 + 1 == 65 == 20 + 45 == sum(s(n) for n in range(20, 30)) and 9 + 1 == 10

F = lambda t: sum(s(10 * t + k) for k in range(10))
assert [F(t) for t in range(10)] == [45, 55, 65, 75, 85, 95, 105, 115, 125, 135] == [10 * t + 45 for t in range(10)]
assert [dr(F(t)) for t in range(10)] == [9, 1, 2, 3, 4, 5, 6, 7, 8, 9]
assert all(F(t + 1) - F(t) == 10 for t in range(9)) and 10 % 9 == 1

# the range of the law
assert all(F(t) == 10 * s(t) + 45 for t in range(10000))
breaks = [t for t in range(1000) if F(t + 1) - F(t) != 10]
assert breaks[:4] == [9, 19, 29, 39] and all(t % 10 == 9 for t in breaks) and len(breaks) == 100
assert F(9) == 135 and F(10) == 55 and F(10) - F(9) == -80 and -80 % 9 == 1
assert all(dr(F(t + 1)) == dr(F(t)) % 9 + 1 for t in range(10000))
for base in range(3, 17):                                                   # forced: any base
    sb = lambda n, b=base: n if n < b else sb(n // b, b) + n % b
    Fb = lambda t, b=base: sum(sb(b * t + k) for k in range(b))
    assert all(Fb(t) == base * t + base * (base - 1) // 2 for t in range(base))
    assert all((Fb(t + 1) - Fb(t)) % (base - 1) == 1 % (base - 1) for t in range(base * base))

# the 14..41 reflection
pairs = [(14 + i, 41 - i) for i in range(14)]
assert pairs[-1] == (27, 28) and all(x + y == 55 for x, y in pairs) and len(range(14, 42)) == 28
assert sum(range(14, 42)) == 14 * 55 == 770
assert 5 + 6 + 9 + 11 + 20 == 51 and 55 - 51 == 4
print("FARM 070: every line right; F(t) = 10t + 45 for t <= 9, F(t) = 10 s(t) + 45 in general (step -80 after each t ending in 9), root step +1 always")
print("all assertions passed")
