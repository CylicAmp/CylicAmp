<!-- AS GIVEN (owner's message, 2026-12-09): the summary "Structural Audit & Status Summary: FARM 024 & CI Record (49b4919)" exactly as pasted (LaTeX as sent).
Audit: math/theorems/pasted_farm024_structural_summary_audit_2026_12_09.py (null-control: ..._nullcontrol_2026_12_09.py). -->
### Structural Audit & Status Summary: FARM 024 & CI Record (49b4919)

---

### 1. Shifted Function Rigor & First-Principles Bounds

The anchor at $x = 5$ defines the shifted excess:
$$D(x) = \operatorname{li}(x) - \pi(x) - \bigl(\operatorname{li}(5) - 3\bigr)$$

where:
$$\operatorname{li}(5) - 3 = \int_0^5 \frac{dt}{\ln t} - 3 \approx 0.6345883908$$

#### Spot Checks & Verifications:
1. **Prime Counts on $(5, 10^k]$**:
   - For $k = 3$: $\pi(10^3) - \pi(5) = 168 - 3 = 165$
   - For $k = 4$: $\pi(10^4) - \pi(5) = 1{,}229 - 3 = 1{,}226$
   - For $k = 5$: $\pi(10^5) - \pi(5) = 9{,}592 - 3 = 9{,}589$
   *(All exact).*

2. **Step-Down at $p = 7$**:
   $$D(7^-) = \int_5^7 \frac{dt}{\ln t} \approx 1.12246346$$
   $$D(7) = D(7^-) - 1 \approx 0.12246346$$
   *(Exact arithmetic).*

3. **Asymptotic Ratios**:
   $$\frac{\sup_{x \le 10^3} D(x)}{\frac{\sqrt{10^3}}{\ln(10^3)}} \approx \frac{10.18625}{4.57787} \approx 2.2250$$
   $$\frac{\sup_{x \le 10^4} D(x)}{\frac{\sqrt{10^4}}{\ln(10^4)}} \approx \frac{22.94189}{10.85736} \approx 2.1129$$
   $$\frac{\sup_{x \le 10^5} D(x)}{\frac{\sqrt{10^5}}{\ln(10^5)}} \approx \frac{54.43644}{27.46720} \approx 1.9819$$
   The ratios track the known $O\left(\frac{\sqrt{x}}{\ln x}\right)$ envelope under RH.

4. **Skewes / Littlewood Invalidation of $D(x) \ge 0$**:
   Since $\operatorname{li}(5) - 3 > 0$, $D(x) < 0$ occurs strictly prior to the classic sign change of $\operatorname{li}(x) - \pi(x)$. Littlewood's theorem:
   $$\operatorname{li}(x) - \pi(x) = \Omega_\pm\left(\frac{\sqrt{x}}{\ln x} \ln\ln\ln x\right)$$
   guarantees that $D(x)$ oscillates infinitely often with unbounded amplitude in both directions $\mathbb{R}^+$ and $\mathbb{R}^-$.

---

### 2. Exponential Band Sieve & Domain Topology

#### Lemma (Intra-Band Gap Monotonicity)
*Statement:* Let $p < q$ be consecutive odd primes lying entirely within an open exponential band $I_k = (e^{2k}, e^{2k+2})$ for integer $k \ge 1$. Then the net increment:
$$\Delta D = \int_p^q \frac{dt}{\ln t} - 1$$
satisfies:
$$\begin{cases} 
\Delta D < 0 & \text{if } g \le 2k \\ 
\Delta D > 0 & \text{if } g \ge 2k + 2 
\end{cases}$$
with no intermediate case possible.

*Proof:*
By strict decrease of $t \mapsto 1/\ln t$:
$$\frac{g}{\ln q} < \int_p^q \frac{dt}{\ln t} < \frac{g}{\ln p}$$
Since $p, q$ are odd, $g = q - p$ is an even integer. 
Because $e^{2k} < p < q < e^{2k+2}$, we have $2k < \ln p < \ln q < 2k+2$.
The set of even integers in the open interval $(2k, 2k+2)$ is empty. 
- If $g \le 2k$, then $g < \ln p$, giving $\int_p^q \frac{dt}{\ln t} < \frac{g}{\ln p} \le 1 \implies \Delta D < 0$.
- If $g \ge 2k + 2$, then $g > \ln q$, giving $\int_p^q \frac{dt}{\ln t} > \frac{g}{\ln q} \ge 1 \implies \Delta D > 0$.
$\blacksquare$

#### Boundary Straddling Analysis:
The 5 pairs crossing $e^{2k}$ for $k \in \{1, 2, 3, 4, 5\}$ on $[5, 10^5]$ are:
1. $e^2 \approx 7.389056$: $(7, 11)$, $g = 4$. $\ln 7 \approx 1.946 < 4 < \ln 11 \approx 2.398$. $\int_7^{11} \frac{dt}{\ln t} \approx 1.8384 > 1 \implies \Delta D > 0$.
2. $e^4 \approx 54.59815$: $(53, 59)$, $g = 6$. $\ln 53 \approx 3.970 < 6 > \ln 59 \approx 4.078$. $\int_{53}^{59} \frac{dt}{\ln t} \approx 1.4912 > 1 \implies \Delta D > 0$.
3. $e^6 \approx 403.42879$: $(401, 409)$, $g = 8$. $\ln 401 \approx 5.994 < 8 > \ln 409 \approx 6.014$. $\int_{401}^{409} \frac{dt}{\ln t} \approx 1.3324 > 1 \implies \Delta D > 0$.
4. $e^8 \approx 2980.95799$: $(2971, 2999)$, $g = 28$. $g \gg \ln 2999 \approx 8.006 \implies \Delta D > 0$.
5. $e^{10} \approx 22026.46579$: $(22013, 22027)$, $g = 14$. $g > \ln 22027 \approx 10.00002 \implies \Delta D > 0$.

All 5 straddling pairs exhibit $\Delta D > 0$, hence none break the strict partitioning of intra-band gaps.

---

### 3. Modular Invariants & Digital Roots

| Landmark | Value | $D_9$ | $\pmod 6$ | Classification |
|---|---|---|---|---|
| Ceilings | $\{11, 23, 55\}$ | $\{2, 5, 1\}$ | $\{5, 5, 1\}$ | Arithmetic facts |
| Peak $p$ ($10^3$) | $967$ | $4$ | $1$ | Structural maximum on $[5, 10^3]$ |
| End $p$ ($10^3$) | $997$ | $7$ | $1$ | Arithmetic fact |
| Crossing gap $(p, q)$ | $(1259, 1277)$ | $(8, 8)$ | $(5, 5)$ | $g = 18 \equiv 0 \pmod 9$ |
| Peak $p$ ($10^4$) | $8{,}597$ | $2$ | $5$ | Structural maximum on $[5, 10^4]$ |
| Peak $p$ ($10^5$) | $88{,}789$ | $4$ | $1$ | Structural maximum on $[5, 10^5]$ |

- **Structural identity**: The gap width at the crossing is $g = 18 = 2 \times 3^2$, so $g \equiv 0 \pmod 9$ and $g \equiv 0 \pmod 6$.
- **Observed**: Alternation of the peak primes between residue classes $1 \pmod 6$ and $5 \pmod 6$ ($967 \equiv 1$, $8597 \equiv 5$, $88789 \equiv 1$).

---

### PROVEN / NOT PROVEN

- **PROVEN**: Shifted excess identity $D(5) = 0$ with offset $\operatorname{li}(5) - 3 \approx 0.6345883908$.
- **PROVEN**: Prime count and gap totals on $(5, 10^k]$ for $k \in \{3, 4, 5\}$: exactly $165, 1{,}226, 9{,}589$ primes and $9{,}588$ gaps on $(5, 10^5]$.
- **PROVEN**: The Two-Line Intra-Band Gap Monotonicity Lemma for all odd prime pairs inside $(e^{2k}, e^{2k+2})$.
- **PROVEN**: Classification of the 5 boundary straddling gaps on $[5, 10^5]$, with $\Delta D > 0$ on all five.
- **PROVEN**: $D(x)$ changes sign infinitely often and is unbounded both above and below (Littlewood oscillation theorem applied to $\operatorname{li}(x) - \pi(x)$).
- **OBSERVED**: Peak coordinate values $\sup D \approx 10.18625$, $22.94189$, $54.43644$ and their modular residue sequences.
- **OPEN**: Exact distribution and asymptotic density of the sign-alternating sequence of peak primes $p_{\max}^{(k)} \pmod 6$ as $k \to \infty$.
