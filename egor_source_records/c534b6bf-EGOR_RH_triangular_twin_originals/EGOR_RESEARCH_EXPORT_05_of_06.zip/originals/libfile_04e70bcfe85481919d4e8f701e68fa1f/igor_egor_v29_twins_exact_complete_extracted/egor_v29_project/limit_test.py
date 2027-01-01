#!/usr/bin/env python3
"""Egor bounded local limit benchmark: worker scaling, throughput, memory, math skills.

Does NOT find absolute hardware limits. Does not spawn unbounded processes, OOM the
host, execute unknown shell scripts, or edit skill source files.
"""
from __future__ import annotations

import argparse
import gc
import json
import math
import multiprocessing as mp
import os
from pathlib import Path
import statistics
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone


def read_int(path: str):
    try:
        raw = Path(path).read_text().strip()
        return None if raw == 'max' else int(raw)
    except (OSError, ValueError):
        return None


def resources() -> dict:
    affinity = len(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else os.cpu_count() or 1
    cpu_max = Path('/sys/fs/cgroup/cpu.max')
    quota = None
    try:
        q, period = cpu_max.read_text().split()[:2]
        if q != 'max':
            quota = int(q) / int(period)
    except (OSError, ValueError, ZeroDivisionError):
        pass
    return {
        'reported_logical_cpus': os.cpu_count(),
        'affinity_cpus': affinity,
        'cgroup_cpu_quota_equivalent': quota,
        'cgroup_memory_limit_bytes': read_int('/sys/fs/cgroup/memory.max'),
        'cgroup_memory_current_bytes': read_int('/sys/fs/cgroup/memory.current'),
        'process_rss_baseline_bytes': rss_bytes(),
    }


def rss_bytes() -> int | None:
    try:
        for line in Path('/proc/self/status').read_text().splitlines():
            if line.startswith('VmRSS:'):
                return int(line.split()[1]) * 1024
    except (OSError, ValueError, IndexError):
        pass
    return None


def _work(arg: tuple[int, int]) -> int:
    """Top-level and picklable under spawn; worker output is checked."""
    n, loops = arg
    s = 0
    for i in range(loops):
        s += (i * (n + 1)) % 7
    return s


def worker_scaling(max_workers: int, tasks: int, loops: int, repeats: int) -> dict:
    choices = sorted({w for w in [1, 2, 4, 8, max_workers] if 1 <= w <= max_workers})
    print('\n=== TEST 1: WORKER SCALING (spawn, CPU-bound) ===', flush=True)
    settings = []
    reference = [_work((n, loops)) for n in range(tasks)]
    for workers in choices:
        trials = []
        for _ in range(repeats):
            t0 = time.perf_counter()
            with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context('spawn')) as pool:
                answers = list(pool.map(_work, ((n, loops) for n in range(tasks)), chunksize=max(1, tasks // (workers * 4))))
            elapsed = time.perf_counter() - t0
            if answers != reference:
                raise AssertionError(f'worker {workers}: incorrect results')
            trials.append(elapsed)
        median = statistics.median(trials)
        settings.append({'workers': workers, 'trial_seconds': trials,
                         'median_seconds': median,
                         'tasks_per_second': tasks / median,
                         'output_equal_to_reference': True})
        print(f'  {workers:2d} workers: {median:.3f}s median ({tasks/median:.1f} tasks/s)', flush=True)
    fastest = min(settings, key=lambda x: x['median_seconds'])
    print(f"  Best measured setting: {fastest['workers']} workers (not an absolute ceiling)", flush=True)
    return {'settings': settings, 'best_measured_workers': fastest['workers'],
            'reference_checksum': sum(reference), 'repeats': repeats,
            'limitations': 'Pool start/stop is included; trial ordering, heat, and CPU quotas influence results.'}


def bound_scaling(max_bound: int) -> dict:
    print('\n=== TEST 2: FINITE BOUND SCALING ===', flush=True)
    bounds = [n for n in [10_000, 100_000, 1_000_000, 5_000_000, 10_000_000] if n <= max_bound]
    if not bounds or bounds[-1] != max_bound:
        bounds.append(max_bound)
    measurements = []
    for bound in bounds:
        t0 = time.perf_counter()
        hits = sum(n % 1_000_003 == 0 for n in range(1, bound))
        elapsed = time.perf_counter() - t0
        expected = (bound - 1) // 1_000_003
        assert hits == expected
        rate = (bound - 1) / elapsed if elapsed else None
        print(f'  bound {bound:,}: {elapsed:.3f}s, {rate:,.0f} checks/s, hits={hits}', flush=True)
        measurements.append({'bound_exclusive': bound, 'hits': hits,
                             'expected_hits': expected, 'elapsed_seconds': elapsed,
                             'checks_per_second': rate})
    return {'measurements': measurements, 'predicate': 'n % 1000003 == 0',
            'limitations': 'Trivial modular predicate throughput is not prime-search throughput.'}


def memory_pressure(requested_mb: int, resource: dict) -> dict:
    print('\n=== TEST 3: BOUNDED MEMORY ALLOCATION ===', flush=True)
    baseline = rss_bytes()
    limit = resource['cgroup_memory_limit_bytes']
    current = resource['cgroup_memory_current_bytes']
    free = max(0, limit - current) if limit is not None and current is not None else None
    # Reserve at least 75% of the current cgroup headroom to prevent OOM during this probe.
    guarded_mb = int(free * 0.20 / 2**20) if free is not None else 128
    target_mb = max(0, min(requested_mb, guarded_mb, 128))
    blocks = []
    series = []
    try:
        for i in range(target_mb):
            b = bytearray(1024 * 1024)
            b[::4096] = b'\x01' * 256  # Touch every page; allocate real resident memory.
            blocks.append(b)
            if (i + 1) % 16 == 0 or i + 1 == target_mb:
                series.append({'allocated_mib': i + 1, 'rss_bytes': rss_bytes()})
                print(f'  allocated {i+1} MiB; RSS {series[-1]["rss_bytes"] / 2**20:.1f} MiB', flush=True)
    finally:
        blocks.clear()
        gc.collect()
    return {'baseline_rss_bytes': baseline, 'allocation_mebibytes': target_mb,
            'measurements': series, 'post_gc_rss_bytes': rss_bytes(),
            'limitations': 'A bounded allocation test is not a measurement of maximum allocatable RAM.'}


def skill_suite(limit: int) -> dict:
    print('\n=== TEST 4: EGOR MATHEMATICAL SKILLS ===', flush=True)
    from skill_orchestrator import SkillOrchestrator, canonical
    orch = SkillOrchestrator()
    tasks = [{'type': 'divisor_sum', 'k': k, 'limit': limit} for k in (2, 3, 4, 6)]
    tasks.append({'type': 'twin_prime_midpoints', 'limit': min(2500, limit)})
    records = []
    for case in tasks:
        row = {'problem': case}
        for strategy in ('baseline', 'fast'):
            t0 = time.perf_counter()
            r = orch.solve(case, strategy=strategy)
            row[strategy + '_seconds'] = time.perf_counter() - t0
            row[strategy + '_result'] = r
        row['canonical_equal'] = canonical(row['baseline_result']) == canonical(row['fast_result'])
        row['status'] = 'PASS' if row['canonical_equal'] else 'FAIL'
        print(f'  {case["type"]} k={case.get("k", "—")}, bound={case["limit"]}: '
              f'{row["status"]} baseline={row["baseline_seconds"]:.3f}s fast={row["fast_seconds"]:.3f}s', flush=True)
        if not row['canonical_equal']:
            raise AssertionError(f'Skill mismatch: {case}')
        records.append(row)
    return {'tasks': records, 'passed': len(records), 'total': len(tasks)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=Path(__file__).with_name('egor_limit_audit.json'))
    parser.add_argument('--max-workers', type=int, default=8)
    parser.add_argument('--worker-tasks', type=int, default=96)
    parser.add_argument('--worker-loops', type=int, default=40_000)
    parser.add_argument('--repeats', type=int, default=2)
    parser.add_argument('--max-bound', type=int, default=1_000_000)
    parser.add_argument('--memory-mib', type=int, default=64)
    parser.add_argument('--skill-limit', type=int, default=1000)
    args = parser.parse_args()
    if not 1 <= args.max_workers <= 8 or not 1 <= args.worker_tasks <= 2000 or not 1 <= args.worker_loops <= 100_000:
        parser.error('worker parameter exceeds safety limit')
    if not 1 <= args.repeats <= 3 or not 10_000 <= args.max_bound <= 10_000_000:
        parser.error('repeats or bound exceeds safety limit')
    if not 0 <= args.memory_mib <= 128 or not 2 <= args.skill_limit <= 12_000:
        parser.error('memory or skill bound exceeds safety limit')
    resource = resources()
    print('=== EGOR LIMIT TEST HARNESS ===', flush=True)
    print('Resources:', json.dumps(resource, sort_keys=True), flush=True)
    report = {'schema': 'egor.limit.v1', 'timestamp_utc': datetime.now(timezone.utc).isoformat(),
              'resources': resource, 'config': vars(args).copy()}
    report['config']['out'] = str(args.out)
    report['worker_scaling'] = worker_scaling(args.max_workers, args.worker_tasks, args.worker_loops, args.repeats)
    report['bound_scaling'] = bound_scaling(args.max_bound)
    report['memory_pressure'] = memory_pressure(args.memory_mib, resource)
    report['skill_suite'] = skill_suite(args.skill_limit)
    report['status'] = 'PASS'
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + '\n')
    print(f'\n=== PASS: audit written to {args.out} ===', flush=True)


if __name__ == '__main__':
    main()
