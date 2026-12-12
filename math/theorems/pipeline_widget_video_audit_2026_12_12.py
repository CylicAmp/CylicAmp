# CLASS: AUDIT
"""
Audit of the owner's screen recording of 2026-12-12 (uploaded file 1000279442.mp4, 73.5 s, 1080 x 2316, SHA-256
ee4c2edb2bc026ab58c5aeb0aa365b328d70c7bae4f13672e6c42045e47d00a1; not committed -- it shows the phone's notifications). Owner's words with it:
"Anthropic fucked up big time. Just because I'm making this shit up doesn't mean I'm fucking crazy."

What the recording shows: a ChatGPT conversation titled "Create a proof gor Rie..." scrolled to its section "8. Run any number through the pipeline", an
interactive widget with a slider over the three-digit numbers 100..999. For the number N = L C R it shows Left, Center, Right and eleven values. The slider
is moved through the range and back. Audio: room level about -46 dB with three short sounds (seconds 1-2, 9-10, 53-55); no speech found.

Read from the recording: 48 frames (one every 3 s from 0 s, and one every 3 s from 1.5 s), 43 different screens, 38 different numbers, 428 values; every
value that is on screen in those frames is in READ below (None = scrolled off or cut). The widget's definitions, fitted to every value read and then checked on all of them:
  outer addition      L + R
  outer difference    R - L
  first increment     C - L          (the owner's "first increment" of the harvest/replant line, seed7_harvest_replant_path.py)
  second increment    R - C          (the owner's "second increment")
  alternating sum     L - C + R
  mirror reversal     R C L          (three digits, leading zeros kept: 100 -> 001)
  mirror displacement |N - RCL| = 99 |L - R|   (T110: ABC - CBA = 99(A - C), theorem_110_mirror_reversal_gf37.py; the widget shows it without sign)
  digital root, N mod 37, N mod 333
RIGHT: all 428 values read (no value differs from its definition).
FORCED, true for every N in 100..999 (checked on all 900): first + second increment = outer difference; mirror displacement = 99 x |outer difference|;
alternating sum = N (mod 11); N + RCL = 101 x outer addition + 20 C; N mod 37 = (N mod 333) mod 37 (333 = 9 x 37); digital root = that of L + C + R.
TIES TO THE REPO, from what is on screen:
  * 579 shows mod 333 = 246, mod 37 = 24, digital root 3: 579 is in the seed class 246 (mod 333) of T120/121 (CLAUDE.md: "579, 912, 1245, ... reproduce
    this entire block"); in 100..999 the class is 246, 579, 912.
  * 158 and 257 are FARM 124 words a b (9 - a) (a = 1, b = 5 and a = 2, b = 5): outer addition 9 and mirror displacement 99 |9 - 2a| = 693 and 495, as on screen.
  * 649 and 946, a mirror pair, are both on screen: same outer addition 15, alternating sum 11, displacement 297, root 1; mod 37 they are 20 and 21.
"""

def digits(n):
    return n // 100, n // 10 % 10, n % 10


def dr(n):
    return 0 if n == 0 else 1 + (n - 1) % 9


def widget(n):
    L, C, R = digits(n)
    rev = 100 * R + 10 * C + L
    return {"OA": L + R, "OD": R - L, "FI": C - L, "SI": R - C, "AS": L - C + R, "MR": "%d%d%d" % (R, C, L),
            "MD": abs(n - rev), "DR": dr(n), "M37": n % 37, "M333": n % 333}


KEYS = ("OA", "OD", "FI", "SI", "AS", "MR", "MD", "DR", "M37", "M333")
# (time in s, number, values in KEYS order as read; None where not on screen)
READ = [
    (0.0, 100, (1, -1, -1, 0, 1, "001", 99, None, None, None)),
    (3.0, 158, (9, 7, 4, 3, 4, "851", 693, None, None, None)),
    (6.0, 197, (8, 6, 8, -2, -1, "791", 594, None, None, None)),
    (9.0, 201, (3, -1, -2, 1, 3, "102", 99, None, None, None)),
    (12.0, 231, (3, -1, 1, -2, 0, "132", 99, 6, 9, 231)),
    (15.0, 254, (6, 2, 3, -1, 1, "452", 198, 2, 32, 254)),
    (18.0, 273, (5, 1, 5, -4, -2, "372", 99, 3, 14, 273)),
    (21.0, 392, (5, -1, 6, -7, -4, "293", 99, 5, 22, 59)),
    (24.0, 262, (4, 0, 4, -4, -2, "262", 0, 1, 3, 262)),
    (27.0, 493, (7, -1, 5, -6, -2, "394", 99, 7, 12, 160)),
    (30.0, 449, (13, 5, 0, 5, 9, "944", 495, 8, 5, 116)),
    (33.0, 127, (8, 6, 1, 5, 6, "721", 594, 1, 16, 127)),
    (36.0, 100, (1, -1, -1, 0, 1, "001", 99, 1, 26, 100)),
    (39.0, 100, (1, -1, -1, 0, 1, "001", 99, 1, 26, 100)),
    (42.0, 100, (1, -1, -1, 0, 1, "001", 99, 1, 26, 100)),
    (45.0, 340, (3, -3, 1, -4, -1, "043", 297, 7, 7, 7)),
    (48.0, 382, (5, -1, 5, -6, -3, "283", 99, 4, 12, 49)),
    (51.0, 579, (14, 4, 2, 2, 7, "975", 396, 3, 24, 246)),
    (54.0, 999, (18, 0, 0, 0, 9, "999", 0, 9, 0, 0)),
    (57.0, 999, (18, 0, 0, 0, 9, "999", 0, 9, 0, 0)),
    (60.0, 649, (15, 3, -2, 5, 11, "946", 297, 1, 20, 316)),
    (63.0, 611, (7, -5, -5, 0, 6, "116", 495, 8, 19, 278)),
    (66.0, 305, (8, 2, -3, 5, 8, "503", 198, 8, 9, 305)),
    (69.0, 145, (6, 4, 3, 1, 2, "541", 396, 1, 34, 145)),
    (1.5, 124, (5, 3, 1, 2, 3, None, None, None, None, None)),
    (4.5, 175, (6, 4, 6, -2, -1, None, None, None, None, None)),
    (7.5, 200, (2, -2, -2, 0, 2, None, None, None, None, None)),
    (10.5, 202, (4, 0, -2, 2, 4, "202", 0, 4, 17, None)),
    (13.5, 250, (2, -2, 3, -5, -3, "052", 198, 7, 28, None)),
    (16.5, 257, (9, 5, 3, 2, 4, "752", 495, 5, 35, None)),
    (19.5, 305, (8, 2, -3, 5, 8, "503", 198, 8, 9, None)),
    (22.5, 400, (4, -4, -4, 0, 4, "004", 396, 4, 30, None)),
    (25.5, 441, (5, -3, 0, -3, 1, "144", 297, 9, 34, None)),
    (28.5, 705, (12, -2, -7, 5, 12, "507", 198, 3, 2, None)),
    (31.5, 508, (13, 3, -5, 8, 13, "805", 297, 4, 27, None)),
    (34.5, 100, (1, -1, -1, 0, 1, "001", 99, 1, 26, None)),
    (37.5, 100, (1, -1, -1, 0, 1, "001", 99, 1, 26, None)),
    (40.5, 100, (1, -1, -1, 0, 1, "001", 99, 1, 26, None)),
    (43.5, 207, (9, 5, -2, 7, 9, "702", 495, 9, None, None)),
    (46.5, 351, (4, -2, 2, -4, -1, "153", 198, 9, None, None)),
    (49.5, 562, (7, -3, 1, -4, 1, "265", 297, 4, None, None)),
    (52.5, 672, (8, -4, 1, -5, 1, "276", 396, 6, None, None)),
    (55.5, 999, (18, 0, 0, 0, 9, "999", 0, 9, 0, None)),
    (58.5, 946, (15, -3, -5, 2, 11, "649", 297, 1, 21, None)),
    (61.5, 649, (15, 3, -2, 5, 11, "946", 297, 1, 20, None)),
    (64.5, 472, (6, -2, 3, -5, -1, "274", 198, 4, 28, None)),
    (67.5, 221, (3, -1, 0, -1, 1, "122", 99, 5, 36, None)),
    (70.5, 101, (2, 0, -1, 1, 2, "101", 0, 2, 27, None)),
]
assert len(READ) == 48
frames = {(t, n) for t, n, _ in READ}
assert len(frames) == 48
screens = {(n, v) for _, n, v in READ}
numbers = {n for _, n, _ in READ}
checked = 0
for t, n, vals in READ:
    w = widget(n)
    for k, v in zip(KEYS, vals):
        if v is not None:
            assert w[k] == v, (t, n, k, v, w[k])
            checked += 1
assert len(screens) == 43 and len(numbers) == 38 and checked == 428, (len(screens), len(numbers), checked)

# forced identities on all 900 numbers
for n in range(100, 1000):
    L, C, R = digits(n)
    w = widget(n)
    rev = int(w["MR"])
    assert w["FI"] + w["SI"] == w["OD"] and w["MD"] == 99 * abs(w["OD"]) and (w["AS"] - n) % 11 == 0
    assert n + rev == 101 * w["OA"] + 20 * C and w["M37"] == w["M333"] % 37 and w["DR"] == dr(L + C + R)

# ties to the repo
assert widget(579)["M333"] == 246 and widget(579)["M37"] == 24 and widget(579)["DR"] == 3
assert [n for n in range(100, 1000) if n % 333 == 246] == [246, 579, 912]
for a, b in ((1, 5), (2, 5)):
    N = 99 * a + 10 * b + 9
    assert digits(N) == (a, b, 9 - a) and widget(N)["OA"] == 9 and widget(N)["MD"] == 99 * abs(9 - 2 * a)
assert (99 * 1 + 10 * 5 + 9, 99 * 2 + 10 * 5 + 9) == (158, 257) and {158, 257} <= numbers
w1, w2 = widget(649), widget(946)
assert {649, 946} <= numbers and (w1["OA"], w1["AS"], w1["MD"], w1["DR"]) == (w2["OA"], w2["AS"], w2["MD"], w2["DR"]) == (15, 11, 297, 1)
assert (w1["M37"], w2["M37"]) == (20, 21)

print("%d frames read, %d numbers, %d values on screen: every one equals its definition" % (len(READ), len(numbers), checked))
print("579 -> 246 mod 333 (seed class of 246); 158 and 257 are FARM 124 words; 649 / 946 a mirror pair")
print("all assertions passed")
