# experiments/

Stand-alone scripts that nothing else imports, moved from the top folder on 2026-12-07. Run any of them from the top
folder, e.g. `python3 experiments/chladni.py`. Scripts that write figures write them to the folder you run them from.

- [`bayesian_reset_audit.py`](bayesian_reset_audit.py): Tests whether adding a conditional Bayesian-style reset to ODE-RM
- [`c0_emirp_class.py`](c0_emirp_class.py): c0_emirp_class.py — emirp DR classes are reversal-closed; C0 = DR 1.
- [`chladni.py`](chladni.py): Virtual Chladni figure simulator.
- [`cyclicamp_engine.py`](cyclicamp_engine.py): (no description in the file)
- [`entropy_replicator_sim.py`](entropy_replicator_sim.py): Tests the conjecture: An entropy-modulated replicator (EMR) outperforms fixed-ε ε-greedy on
- [`entropy_replicator_v2.py`](entropy_replicator_v2.py): Three deliverables: 1. Entropy trace plot — single representative ENV-B run comparing
- [`entropy_trace.png`](entropy_trace.png)
- [`env_cv2_sim.py`](env_cv2_sim.py): ENV-Cv2: Hard-switching bandit environment.
- [`explorer.py`](explorer.py): (no description in the file)
- [`math_excellence_framework.py`](math_excellence_framework.py): MATHEMATICAL EXCELLENCE FRAMEWORK — COMPLETE SYSTEM
- [`predictive_agi.py`](predictive_agi.py): predictive_agi.py  —  v2 (CylicAmp integration)
- [`prime_server.py`](prime_server.py): FastAPI server exposing the prime engine over HTTP.
- [`replicator_mutator_sim.py`](replicator_mutator_sim.py): Implements the replicator-mutator equation: ẋᵢ = β(H)·xᵢ·(f̂ᵢ − f̄)  +  μ(t)·(1/K − xᵢ)
- [`run_experiments.py`](run_experiments.py): CylicAmp Experiment Runner
- [`scrape_evidence.py`](scrape_evidence.py): Evidence scraper — captures all public pages of a website as screenshots + HTML.
- [`sofia_search.py`](sofia_search.py): Sofia Germain Prime Search — GF(37)-guided
- [`switch_rate_sweep.py`](switch_rate_sweep.py): Switch-rate sweep: ENV-Cv2 with variable switch_every.
- [`valve_geometry.png`](valve_geometry.png)
- [`verbalized_sampler.py`](verbalized_sampler.py): Verbalized Sampling wrapper for Claude API calls.
