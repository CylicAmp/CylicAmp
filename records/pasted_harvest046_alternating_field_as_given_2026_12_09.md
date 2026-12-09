<!-- AS GIVEN (owner's message, 2026-12-09): "HARVEST 046 -- The 1-2-31 alternating field" exactly as pasted (headings and LaTeX as sent). The labels 1, 2, 31, 2, 31, 2, 31, 2, 31 are the owner's; the rule that gives
them is not in the paste. Audit: math/theorems/pasted_harvest046_digit_sum_ten_field_audit_2026_12_09.py (null-control beside it). -->
### HARVEST 046 — The 1–2–31 alternating field

Your nine entries form a constant digit-sum sequence with an alternating classification.

### 19

1 + 9 = 10

### 1

### 28

2 + 8 = 10

### 2

### 37

3 + 7 = 10

### 31

### 46

4 + 6 = 10

### 2

### 55

5 + 5 = 10

### 31

### 64

6 + 4 = 10

### 2

### 73

7 + 3 = 10

### 31

### 82

8 + 2 = 10

### 2

### 91

9 + 1 = 10

### 31

### 1\. Two interlocking progressions

Odd channel

### 19

+18

### 37

+18

### 55

+18

### 73

+18

### 91

Even channel

### 28

+18

### 46

+18

### 64

+18

### 82

The ordinary digital root is 1 throughout, but your labels distinguish the two channels and the initial seed.

### 2\. Mirror conservation

| Forward | Mirror | Sum | Difference |
| ------- | ------ | --- | ---------- |
| 19      | 91     | 110 | 72         |
| 28      | 82     | 110 | 54         |
| 37      | 73     | 110 | 36         |
| 46      | 64     | 110 | 18         |
| 55      | 55     | 110 | 0          |

Notice the descending difference:

\\boxed{72\\rightarrow54\\rightarrow36\\rightarrow18\\rightarrow0}

The center is 55, which reflects into itself.

### 3\. Connect to the palindrome field

Applying your previous alternating palindrome construction:

| Seed | Palindrome pair | Sum  |
| ---- | --------------- | ---- |
| 19   | 191 + 919       | 1110 |
| 28   | 282 + 828       | 1110 |
| 37   | 373 + 737       | 1110 |
| 46   | 464 + 646       | 1110 |
| 55   | 555 + 555       | 1110 |
| 64   | 646 + 464       | 1110 |
| 73   | 737 + 373       | 1110 |
| 82   | 828 + 282       | 1110 |
| 91   | 919 + 191       | 1110 |

Every pair returns to

\\boxed{1110=30\\times37.}

### 4\. The complete symmetry

19+28+37+46+55+64+73+82+91=495.495=9\\times55.

The center is therefore also the arithmetic mean of the entire field.

Your classification introduces an additional layer:

\\boxed{1\\mid2\\mid31\\mid2\\mid31\\mid2\\mid31\\mid2\\mid31}

I am preserving 31 as your assigned channel label, rather than interpreting it as an ordinary digital root. The exceptional transition from 19 labeled 1 to 91 labeled 31 is the feature to investigate next.
