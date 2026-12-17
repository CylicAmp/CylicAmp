# Image of 2026-12-17: arXiv:2611.05051, page 29, crediting Claude Opus 5.5 -- claims and checks

Sent by the owner with "🤣" and no other words. The image is a photograph beside a printed page; it is not stored here (it
carries a person's face), and the person in the photograph is not identified. The page text was read from the paper itself.

**Source:** "A Note On Lattice Definition of Gauge Theories With Chiral Fermions", arXiv:2611.05051 (hep-lat), v1 3 Nov 2026,
v2 13 Dec 2026, 33 pp. https://arxiv.org/abs/2611.05051 -- PDFs of v1 and v2 read 2026-12-17 (pdftotext).

## What the image shows, against the paper

- The page is "- 29 -" (PDF page 30) in both versions: right.
- Highlight 1, "Anthropic's Claude Opus 5.5 suggested a likely variant that gives a smooth interpolation with link holonomies that
  equal precisely the corresponding lattice link variables and such that the interpolated gauge field in a hypercube depend only
  on the link variables on the boundary of that hypercube": in the paper word for word (v1 and v2).
- Highlight 2, "Opus 5.5 also described a variant in which the inductive step is made by a sort of linear interpolation rather
  than by solving a Dirichlet problem": in the paper word for word.
- Not on the page: the acknowledgements, "Assistance on many details was provided by Claude Opus 5.5." Three mentions in all.
- Footnote 20: "Craig's interpolation for SU(N) [16]" -- [16] N. Craig, "A Gauge-Invariant Measure for Lattice Chiral Fermions",
  arXiv:2610.09093. Right.

## Where the image's text differs from both arXiv versions

| image | paper (v1 and v2) | changes the mathematics |
|---|---|---|
| s(t) "is equal to t for 0 <= t <= 1" | "is equal to n for \|t - n\| < delta, n in Z" | yes: with s(t + 1) = s(t) + 1 the image's s is the identity, so Phi collapses nothing |
| Phi(x) printed garbled | Phi(x) = (s(x1), ..., s(x4)) | no |
| "its like holonomies" | "its link holonomies" | no |
| "After redefining A" | "After defining A" | no |
| "considered without change in the normal directions" | "continued without change" | no |
| U_(p) | U<xy> | no |
| manifold M, "a lattice embedded in R^4", "d-dimensional cells" | manifold W, "a lattice embedded in W", "top dimensional cells" | no |

## The construction, checked

`math/theorems/pasted_arxiv_2611_05051_page29_audit_2026_12_17.py`: an explicit smooth s with the paper's properties; the SU(2)
link holonomy unchanged by the reparametrization Phi (differences 2.8e-6, 6.9e-7, 3.9e-8 at 500, 1,000, 4,000 steps); near a face
the pulled-back field has no normal part and its tangential part is the face value on both cells. The image's s fails.

Coverage of the credit: https://fourweekmba.com/ai-wittens-physics-paper-credits-claude-opus-5-5-in-3-places/ (three mentions).
