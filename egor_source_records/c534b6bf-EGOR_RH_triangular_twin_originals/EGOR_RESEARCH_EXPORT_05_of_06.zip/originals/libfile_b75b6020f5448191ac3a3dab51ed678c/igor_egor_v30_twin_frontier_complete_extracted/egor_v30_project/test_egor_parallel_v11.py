#!/usr/bin/env python3
"""Unit tests for Egor v0.11 learn/discover/orchestrate modules."""
import tempfile
import unittest
from pathlib import Path
from skill_orchestrator import (SkillOrchestrator,prime_reference,prime_fast,first_divisors_reference,
    first_divisors_fast,forbidden_residues,locally_excluded,canonical)
from discovery_process import DiscoveryProcess
from self_learning_loop import RecursiveSelfLearner
from parallel_orchestrator import run_parallel,verify

class EgorV11Tests(unittest.TestCase):
    def test_prime_methods(self):
        for n in range(2,500):
            self.assertEqual(prime_reference(n),prime_fast(n),n)

    def test_divisors_reference(self):
        for n in range(2,600):
            for k in range(2,9):
                self.assertEqual(first_divisors_reference(n,k),first_divisors_fast(n,k),(n,k))

    def test_divisor_sum_oracles(self):
        orch=SkillOrchestrator()
        for k in (2,3,4,5,6,7,8):
            p={'type':'divisor_sum','limit':160,'k':k}
            self.assertEqual(canonical(orch.solve(p,'baseline')),
                             canonical(orch.solve(p,'fast')))

    def test_twin_reference(self):
        orch=SkillOrchestrator()
        for wheel in ([],[5],[5,7],[5,7,11],[5,7,11,13]):
            p={'type':'twin_prime_midpoints','limit':150,'wheel':wheel}
            self.assertEqual(canonical(orch.solve(p,'baseline')),canonical(orch.solve(p,'fast')))

    def test_exception_endpoint_is_not_pruned(self):
        self.assertFalse(locally_excluded(1,5))
        self.assertFalse(locally_excluded(1,7))
        self.assertFalse(locally_excluded(2,11))
        self.assertFalse(locally_excluded(2,13))
        self.assertTrue(locally_excluded(6,5)) # 35 and 37

    def test_modular_proof(self):
        for q in (5,7,11,13,17):
            prohibited=forbidden_residues(q)
            self.assertEqual(len(prohibited),2)
            for r in range(q):
                ev=DiscoveryProcess()._test_candidate({'q':q,'residue':r})
                self.assertEqual(ev['proven'],r in prohibited)
                self.assertEqual(ev['counterexample_count']==0,ev['proven'])

    def test_discovery_has_rejections(self):
        d=DiscoveryProcess(seed=37)
        with tempfile.TemporaryDirectory() as tmp:
            records=d.discover_patterns(duration=3,max_candidates=48,output=Path(tmp)/'audit.json')
            self.assertGreater(len(records),10)
            self.assertGreater(sum(r['evidence']['proven'] for r in records),1)
            self.assertGreater(sum(not r['evidence']['proven'] for r in records),1)

    def test_learning_log_and_no_patch(self):
        with tempfile.TemporaryDirectory() as tmp:
            learner=RecursiveSelfLearner(tmp)
            report=learner.recursive_learn(2)
            self.assertTrue(all(t['exact_output_validated'] for t in report['trials']))
            self.assertEqual(len((Path(tmp)/'egor_learning_log.jsonl').read_text().splitlines()),2)
            self.assertTrue(learner.accepted_config.exists())

    def test_failure_rejected(self):
        with self.assertRaises(ValueError):
            SkillOrchestrator().solve({'type':'unknown'})
        with self.assertRaises(ValueError):
            SkillOrchestrator().solve({'type':'twin_prime_midpoints','limit':20,'wheel':[4]},'fast')

    def test_parallel_spawn_and_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            report=run_parallel(tmp,limit=175,iterations=1,duration=1,max_candidates=25)
            self.assertEqual(report['status'],'PASS')
            self.assertEqual(verify(Path(tmp)/'parallel_audit.json')['status'],'PASS')

if __name__=='__main__':unittest.main()
