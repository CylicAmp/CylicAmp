# Egor v0.11.1 — Bounded worker, bound, memory and skill tests

The user's original `/mnt/agents/output/skills/` path is not present in this container. The tested source is `egor_v11_project/limit_test.py`, next to the actual `skill_orchestrator.py`; no external path or unknown `scale_up.sh` is executed.

Run a finite local audit:

```bash
cd egor_v11_project
python3 limit_test.py --out egor_limit_audit.json
python3 -m unittest test_limit_test -q
```

Default limits: process workers at most 8, CPU tasks 96×40,000 loops, repeated twice per setting; modulo-search bound 1,000,000; additional memory allocation 64 MiB (additionally guarded by cgroup memory headroom); mathematical skill limit 1,000. Maximum accepted settings are capped at 8 workers, 128 MiB test allocation, and bound 10,000,000.

The runner uses top-level picklable worker functions under the `spawn` multiprocessing method, including on platforms that reject nested function pickling. It verifies every result against a serial reference. Memory allocation touches every 4 KiB page and is freed after measurement. The skill runner compares the **canonical result** of every fast algorithm to its independent reference; no `success=True` is inferred from a missing result.

All numbers reported are workload-specific measurements; the script does **not** establish maximum throughput, a system-wide worker saturation threshold, or RAM exhaustion point. CPU load, process startup cost, other container tenants, CPU affinity/quota, input size, and cache state can change the measured optimum. No source rewrite, arbitrary shell invocation, network access, or retraining occurs.

To experiment with a heavier but bounded run:

```bash
python3 limit_test.py --worker-tasks 200 --worker-loops 80000 \
  --max-bound 5000000 --memory-mib 96 --skill-limit 2000 \
  --out egor_limit_audit_heavy.json
```

The v0.11 source and audits remain preserved. The new v0.11.1 manifest lists additions and records prior-file hash comparisons.
