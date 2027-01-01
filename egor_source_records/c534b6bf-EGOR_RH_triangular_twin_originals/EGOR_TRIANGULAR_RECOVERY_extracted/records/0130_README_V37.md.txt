# E-G v0.37 — recursive research and deep learning run

E-G is the program name. Egor, Igor, and Gorse are contextual microphone aliases.

## What actually ran

- Inventory: 160 programmed Python files mapped to eight overlapping topic groups.
- Literature collection: seven primary research sources, with version/date, review scope, links, and executable connections. External paper text informed experiment design; it was not used as neural training data.
- Recursive engine: all 445 configured parameter trials exhausted. 229 algebraic proof-check passes, 199 rejected claims, 17 finite checks; zero execution errors. These are instances of programmed families, not 229 new mathematical discoveries. The extra 11-round receipt is a replay of the same final rounds and is not counted again.
- New parameter experiments: 3,072 initial observations, 384 active-learning queries, 384 random controls, and 256 new prospective test cases = 4,096 unique cases.
- Exact SOS checker: 256 generated rational weighted-square identities accepted, each altered-goal identity rejected. The checker runs in isolated Python without NumPy or SymPy.
- Quadratic recovery: 128 polynomial inputs, with no decomposition supplied to the solver. Exact rational LDL recovered 64 certificates; explicit negative rational evaluations refuted 64 others.
- Neural learning: architecture 16 → 24 → 16 → 8 → 1, three tanh hidden layers, sigmoid output, 953 trainable parameters. First model: 3,750 actual SGD updates. Refined model: 2,760 updates. Gradient updates checked against finite differences. No LLM fine-tuning or GPU claim.

## Learning results

| Evaluation | Earlier selector | Refined selector |
|---|---:|---:|
| Previously reserved validation accuracy (629 cases) | 86.65% | 95.23% |
| Fresh prospective test accuracy (256 cases) | 90.23% | 93.75% |
| Fresh test log loss | 0.45553 | 0.21281 |
| Fresh test false positives | 17 | 10 |
| Fresh test false negatives | 8 | 6 |

The first frozen model separately scored 85.76% on its original 288-case holdout, compared with 65.28% for a constant predictor. Refinement used previous validation to choose deployment; original and prospective test labels were excluded from training and acceptance. The prospective parameters were frozen before training and evaluated afterward. This is within-family, generated-parameter evidence; new-family generalization is unestablished.

Uncertainty sampling selected cases with 114 prediction errors among 384 queries, versus 52 among 384 random controls. Thus it found more difficult cases for its current model. This is not proof that it produces more original discoveries.

The boundary example exposes the difference between a learned guess and an exact/finite check. The earlier model predicted stagnation with score 0.00305 for binary16 2048 + 1. The actual result is 2048; exact arithmetic gives 2049. Domain-specific parameter scaling and additional checked outcomes changed the refined score to 0.99609. Both scores are heuristics: checker outcomes always govern acceptance.

## Precision and storage

Training started with a measured float16/float32 stability comparison and accepted float16. Quantization attempted 4, 6, 8, 10, and 12 bits; only 12 bits met the 0.02 maximum-probability-difference budget on calibration inputs. Refined weight payload: 1,429 bytes; complete self-describing packed file: 3,040 bytes. Metadata overhead is included. Arithmetic remains float16, separate from packed coefficient width. These are measured finite gates, not all-input error bounds.

A direct summation test found that sequential binary16 accumulation of 10,000 ones stalls at 2,048, with 7,952 additions failing to change the accumulator. NumPy reduction returned the exact 10,000 on this input. Algorithm choice can therefore avoid widening for some workloads; neither result is generalized to all summation orders or data.

## Exact worked mathematics

Let T(n)=n(n+1)/2 and F(n)=3T(n). A candidate period P modulo m satisfies

```text
F(n+P)-F(n) = 3Pn + 3P(P+1)/2.
Period criterion: m divides 3P AND m divides 3P(P+1)/2.
m=37, P=5: slope residue=15; intercept residue=8 → rejected at n=0.
m=37, P=37: both residues=0 → exact period certificate.
```

For width-w blocks in base b, B=b^w:

```text
abc + bca + cab = (B^2+B+1)(a+b+c).
b=2,w=2: B=4; coefficient=21; coefficient/3=7 → integral mean for every block triple.
b=2,w=3: B=8; coefficient=73; blocks (1,0,0) give 73/3 → universal integrality rejected.
```

For twin endpoints 6k±1 modulo 37:

```text
6^(-1) mod 37 = 31.
Forbidden residues: k=31 (6k-1 divisible by 37), k=6 (6k+1 divisible by 37).
Endpoint-equals-37 is a primality exception; no twin-prime infinitude claim.
```

The quadratic SOS solver reconstructs exact rational Gram data from polynomial coefficients. For example,

```text
x^2 - 2xy + 2y^2 + 1 = (x-y)^2 + y^2 + 1 >= 0.
```

Every recovered decomposition is independently expanded with rational sparse arithmetic. A non-PSD candidate is only called refuted when an explicit negative evaluation is supplied.

## Execute

```sh
python -m pip install -r requirements-verification-v37.txt
python eg.py summary
python eg.py score --domain summation_stagnation --a 11 --b 0
python eg.py score --domain triangular_period --a 37 --b 5
python eg.py research
python eg.py validate
python native_poly_v36/build.py
python -m pytest theorem_tests -q
python verify_v37.py
```

`research` executes the available recursive pool, initial deep training and feedback, quadratic recovery, replay, then refinement. Exhausted recursive checkpoints return without rerunning completed trials. To start a distinct recursive run explicitly: `python -m research_v37.run_recursive --reset`. Source retrieval in this session used browser/search tools; the portable CLI replays the saved source catalog rather than pretending to crawl independently. New source refreshes require a fresh retrieval pass.

## Regression validation

633 legacy unittest tests passed. The full theorem suite passed 95 tests, with 3 absent-compiler skips; 41 new research tests passed. The optional native extension was built for testing; portable C/Cython sources are included.

## Files and provenance

- `research_v37/sources.json`: collected source metadata, scope, EG links, and actions.
- `research_v37/programmed_inventory.json`: programmed modules and SHA-256 hashes.
- `research_v37/results/`: all experimental inputs, oracle labels, evidence, model snapshots, packing, calibration failures, holdouts, and reports.
- `research_v37/recursive_first_120.json` + `recursive_report.json`: original 445 event classifications; final checkpoint and replay receipt retained separately.
- `eg.py`: integrated E-G entry point; historical source names remain unchanged.
- `theorem_tests/test_research_v37.py`: new mathematical, checker-isolation, neural-gradient, and model tests.

No external Lean/Coq/Isabelle kernel verification was performed because the binaries are absent. Mathematical checking uses the available exact modules and ordinary Python trusted runtime. Original ZEOM operator entries were not supplied; no synthetic fixture is relabeled as the user's actual operator.

## Collected sources

- [Robustness Verification of Polynomial Neural Networks](https://arxiv.org/abs/2602.06105v2) (2026-04-17). Studies decision-boundary distance using metric algebraic geometry, elimination, and homotopy continuation. EG action: TEST. Review scope: abstract reviewed.
- [From LLM-Generated Conjectures to Lean Formalizations: Automated Polynomial Inequality Proving via Sum-of-Squares Certificates](https://arxiv.org/html/2605.15445v1) (2026-05-14). Combines neural SOS suggestions, exact symbolic recovery, and Lean proof generation. EG action: TEST. Review scope: abstract and methodology inspected.
- [Analysis and Detection of Stagnation in Floating-Point Summation](https://arxiv.org/html/2610.10819v1) (2026-10-07). Studies positive additions that cease changing an accumulator and methods to detect accuracy loss. EG action: TEST. Review scope: abstract and full-text structure inspected.
- [Verified eigenvalue and eigenvector computations using complex moments and the Rayleigh–Ritz procedure for generalized Hermitian eigenvalue problems](https://arxiv.org/abs/2110.01822v3) (2022-10-25). Separates contour-quadrature truncation and rounding errors when verifying eigencomponents. EG action: READ. Review scope: abstract reviewed.
- [Linear Systems and Eigenvalue Problems: Open Questions from a Simons Workshop](https://arxiv.org/abs/2602.05394v3) (2026-08-21). Collects open questions on solvers, eigenvalues, low-rank approximation, and sketching. EG action: READ. Review scope: abstract reviewed.
- [Formal Reasoning About Confidence and Automated Verification of Neural Networks](https://arxiv.org/abs/2511.07293v2) (2026-02-14). Expresses confidence-sensitive robustness properties through a grammar and transformed networks. EG action: TEST. Review scope: abstract reviewed.
- [CERTIFY-ED: A Multi-Layer Verification Framework for Exact Diagonalization of Quantum Many-Body Systems](https://arxiv.org/abs/2605.11787v2) (2026-06-02). Combines independent eigensolver paths, validation layers, certificates, and injected errors. EG action: TEST. Review scope: abstract reviewed.
