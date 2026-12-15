# "Layer 4 audit: graph theorem PROVEN; global coverage OPEN" -- as given, 2026-12-15

Arrived in the owner's message of 2026-12-15 after the owner's line "run FARM 106-S through EGOR". Pasted text, not the owner's words; it refers to
"the earlier T429 audit" by a link to a chat (the link is not stored here; the chat is not in the message). The repository's T429 is a different
file (theorem_429_transversal_triple_partitions_gf37.py). Kept word for word below, apart from the link. Audit:
`math/theorems/pasted_layer4_collatz_tail_graph_audit_2026_12_15.py`.

---

Layer 4 audit: graph theorem PROVEN; global coverage OPEN.

The maximum cycle mean is the exact maximum limsup odd density in the allowed graph. An infinite walk need not become periodic: deleting its cycles leaves at most (|V|-1) edges, and repeating a maximizing cycle attains the bound. The filtered graph need not be strongly connected. Run Karp in each reachable strongly connected component that contains a cycle, then take the maximum. If the result is (p/q), test (3^p<2^q) with integers.

The obstruction survives “no descent yet.” Under (T(x)=x/2) for even (x) and ((3x+1)/2) for odd (x),
[
T^j(2^L-1)=3^j2^{L-j}-1,\qquad 0\le j\le L.
]
These are (L) consecutive increasing odd steps. So even a finite graph required to cover only prefixes not yet certified to descend must allow arbitrarily long all-(O) paths. A repeated state gives an all-(O) cycle, forcing (\lambda^*=1). Adding more bounded residue memory does not remove this obstruction. This sharpens the earlier T429 audit (link to a chat -- not stored here).

Exact descent certificate for a restricted tail. If Layer 3 proves that every orbit not already settled eventually enters a tail graph with (\lambda^*=p/q) below threshold, choose (L) long enough that every length-(L) path has (3^a<2^L). The cycle bound (a\le (p/q)L+|V|-1) guarantees such an (L). For each path keep the full affine map:
[
T^L(x)=\frac{3^a x+B}{2^L},\qquad B_0=0,\quad B_{j+1}=3^sB_j+s2^j,\quad s=\mathbf 1_{{O}}.
]
The exact uniform cutoff is
[
M=\max_{\text{length-}L\text{ paths}}\left\lfloor\frac{B}{2^L-3^a}\right\rfloor.
]
Every represented block starting above (M) strictly descends; iterating reaches ([1,M]), which still needs finite verification. Compute (M) by keeping only the largest (B) per endpoint and odd count at each length. No floating-point cutoff or discarded (+1) terms.

EXECUTED: 1,830 odd-step checks for (L=1,\ldots,60). On the two-state alternating control, (\lambda^*=1/2), and the length-8 certificate gives (M=2). This is a control, not a result for the Layer 3 survivors. The missing theorem is eventual coverage of a restricted tail, not a longer list of bare parity blocks.
