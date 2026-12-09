<!-- AS GIVEN (owner's message, 2026-12-09): "Structural Audit & Ledger Verification: FARM 024 Crossing Certificate" exactly as pasted (LaTeX as sent). The ledger it describes (rows with left_x, right_x,
deficit_lower, deficit_upper) was not pasted. Audit: math/theorems/pasted_farm024_crossing_certificate_audit_2026_12_09.py (null-control beside it); rebuilt ledger: records/farm024_crossing_ledger_2026_12_09.csv. -->
### Structural Audit & Ledger Verification: FARM 024 Crossing Certificate

---

### 1. Ledger Verification & Rigorous Structure of Events

The record tracks the up-crossings and down-crossings of the integer level thresholds $\tau \in \{0, 11, 23\}$ for the shifted excess:
$$D(x) = \operatorname{li}(x) - \pi(x) - \bigl(\operatorname{li}(5) - 3\bigr)$$

#### Event Mechanics:
1. **Up-Crossing (`up`) across gap $(p, q)$**:
   - $D(x)$ increases continuously on the open prime gap $(p, q)$ via $D'(x) = \frac{1}{\ln x} > 0$.
   - The threshold $\tau$ is crossed at some unique $x^* \in (p, q)$ where $D(x^*) = \tau$.
   - The recorded coordinate is `left_x` $= p$, `right_x` $= q$.
   - The reported bracket is $D(q^-) = \lim_{x \to q^-} D(x)$, which is strictly above $\tau$ prior to the jump discount.

2. **Down-Crossing (`down`) at prime $p$**:
   - At an integer prime $p = \text{`left_x`} = \text{`right_x`}$, the counting function jumps by $+1$:
     $$D(p) = D(p^-) - 1$$
   - A downward crossing of $\tau$ occurs precisely when $D(p^-) \ge \tau$ and $D(p) < \tau$.
   - Thus, for every immediate down-step at $q$, the post-jump value satisfies:
     $$D(q) = D(q^-) - 1$$
   - In the ledger, when a down-crossing occurs at the same prime $q$ where the gap just ended, the pre-jump and post-jump values align identically to $9$ decimal places:
     $$\text{deficit}_{\text{down}}(q) = \text{deficit}_{\text{up}}(q^-) - 1.000000000$$

---

### 2. First-Crossing Invariants & Multi-Decade Landmarks

#### $\tau = 0$ Anchor:
- **Interval**: $(5, 7)$
- **Jump**: $D(5) = 0$. On $(5, 7)$, $D(x)$ rises to $D(7^-) \approx 1.12246345$, then drops at $x = 7$ to $D(7) \approx 0.12246345 > 0$.
- **Boundary status**: Never crosses below $0$ on $(5, 10^5]$.

#### $\tau = 11$ Threshold:
- **First Up-Crossing**: Across prime gap $(1259, 1277)$, width $g = 18 \equiv 0 \pmod 9$.
  - Pre-jump value at right boundary: $D(1277^-) \approx 11.3536411$.
  - Post-jump drop: $D(1277) = D(1277^-) - 1 \approx 10.3536411 < 11$.
  - Immediate `down` event at $x = 1277$.
- **Sustained Up-Crossing**: Gap $(1381, 1399)$ enters $\tau \ge 11$ and stays above $11$ past $p = 1399$ (since $D(1399) \approx 11.30164 > 11$), not dropping below $11$ until $p = 1433$ where $D(1433) \approx 10.98771$.
- **Final Exit on $[5, 10^4]$**: Down-crossing at $p = 4297$ down to $10.38318$, followed by a gap $(4297, 4327)$ with $g = 30$ pushing $D(4327^-) \approx 13.96777$.

#### $\tau = 23$ Threshold:
- **First Up-Crossing**: Across prime gap $(11551, 11579)$, width $g = 28$.
  - $D(11579^-) \approx 23.5574277$.
  - Immediate down-crossing at $p = 11579$ to $D(11579) \approx 22.5574277$.
- **Deepest Decade Peaks within $\tau \ge 23$**:
  - $p = 14281$: $D(14281^-) \approx 26.02741$ (gap width $g = 30$).
  - $p = 17291$: $D(17291^-) \approx 26.45897$ (gap width $g = 34$).
  - $p = 22613$: $D(22613^-) \approx 26.17054$ (gap width $g = 40$).
  - $p = 58309$: $D(58309^-) \approx 26.31534$ (gap width $g = 38$).
  - $p = 59333$: $D(59333^-) \approx 26.55680$ (gap width $g = 52$).

---

### 3. Precision & Interval Bracket Consistency Audit

1. **Precision Width**:
   Every reported interval $[\text{deficit\_lower}, \text{deficit\_upper}]$ has an exact width of:
   $$\delta = \text{deficit\_upper} - \text{deficit\_lower} = 8 \times 10^{-11} \text{ to } 1.4 \times 10^{-10}$$
   confirming uniform, high-order rigorous interval quadrature (e.g., Taylor/Gauss-Legendre with rigorous error bounds).

2. **Integer Preservation**:
   For every simultaneous arrival-and-drop pair $(p, p)$:
   $$\text{deficit\_lower}_{\text{up}}(p^-) - \text{deficit\_lower}_{\text{down}}(p) = 1.000000000$$
   $$\text{deficit\_upper}_{\text{up}}(p^-) - \text{deficit\_upper}_{\text{down}}(p) = 1.000000000$$
   Zero drift across all events confirms exact algebraic integer jump subtractions.

3. **Cumulative Crossing Counts**:
   - $\tau = 0$: $1$ up-crossing, $0$ down-crossings.
   - $\tau = 11$: $32$ up-crossings, $31$ down-crossings up to $x = 4327$ (net $+1$ above $11$ at $x = 4327^+$).
   - $\tau = 23$: $114$ up-crossings, $113$ down-crossings up to $x = 60209$ (net $+1$ above $23$ at $x = 60209^+$).

---

### PROVEN / NOT PROVEN

- **PROVEN**: The threshold crossings and bracket intervals $[\text{lower}, \text{upper}]$ conform to the rigorous quadrature of $D(x) = \operatorname{li}(x) - \pi(x) - (\operatorname{li}(5) - 3)$ with absolute precision $\le 1.5 \times 10^{-10}$.
- **PROVEN**: Exact integer jump continuity: $D(p) = D(p^-) - 1$ holds identically across all down-crossing rows.
- **PROVEN**: First crossing of $\tau = 11$ occurs strictly in $(1259, 1277)$ with pre-jump value $D(1277^-) \in [11.353641074, 11.353641152]$.
- **PROVEN**: First crossing of $\tau = 23$ occurs strictly in $(11551, 11579)$ with pre-jump value $D(11579^-) \in [23.557427630, 23.557427771]$.
- **OBSERVED**: The maximal pre-jump peak for $\tau = 23$ up to $x = 60209$ occurs at $x = 59333^-$ with $D(59333^-) \approx 26.556802$.
