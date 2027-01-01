#!/usr/bin/env python3
"""Egor learning loop: compare output-equivalent strategies, then propose config.

A proposal is accepted only when mathematical equality holds on training and holdouts,
regression checks pass, and wall-clock median reduction exceeds threshold.
No source edits or automatic mathematical theorem promotion.
"""
from __future__ import annotations
import argparse
import json
import statistics
import time
from datetime import datetime,timezone
from pathlib import Path
from skill_orchestrator import SkillOrchestrator, canonical


class RecursiveSelfLearner:
    def __init__(self, skills_dir=None, *, improvement_threshold=0.10):
        self.skills_dir=Path(skills_dir or Path(__file__).resolve().parent)
        self.improvement_threshold=float(improvement_threshold)
        self.learning_log=self.skills_dir/'egor_learning_log.jsonl'
        self.accepted_config=self.skills_dir/'egor_approved_strategies.json'

    def learn_from_execution(self, skill_name, problem, result, execution_time):
        lesson={
            'timestamp_utc':datetime.now(timezone.utc).isoformat(),
            'skill':skill_name,'problem_type':self._classify_problem(problem),
            'execution_time_seconds':float(execution_time),
            'execution_success':bool(result.get('success',False)),
            'hypothesis_status':result.get('hypothesis_status','UNDEFINED'),
            'bottleneck':self._identify_bottleneck(result,execution_time),
            'error':result.get('error'),
        }
        self.skills_dir.mkdir(parents=True,exist_ok=True)
        with self.learning_log.open('a',encoding='utf-8') as stream:
            stream.write(json.dumps(lesson,sort_keys=True)+'\n')
        return lesson

    def _classify_problem(self,problem):
        if isinstance(problem,dict):
            return problem.get('type','general')
        return 'general'

    def _identify_bottleneck(self,result,elapsed):
        if not result.get('success',False): return 'execution_failure'
        if result.get('counterexamples'): return 'candidate_disproved'
        if elapsed>1: return 'slow_execution'
        return 'not_identified'

    def _measure_improvement(self,baseline,fast):
        if baseline<=0: return None
        return (baseline-fast)/baseline

    @staticmethod
    def _time_strategy(orch, problem, strategy, *, repeats=3):
        timings=[]
        out=None
        for _ in range(repeats):
            t=time.perf_counter()
            out=orch.solve(problem,strategy=strategy)
            timings.append(time.perf_counter()-t)
        return statistics.median(timings),out

    def evaluate(self,problem:dict, *,holdouts:list[dict]|None=None) -> dict:
        orch=SkillOrchestrator()
        train_base=orch.solve(problem,strategy='baseline')
        train_fast=orch.solve(problem,strategy='fast')
        train_equal=canonical(train_base)==canonical(train_fast)
        checks=[]
        for task in holdouts or []:
            a=orch.solve(task,strategy='baseline')
            b=orch.solve(task,strategy='fast')
            checks.append({'problem':task,'equal':canonical(a)==canonical(b)})
        # Verify equivalence prior to benchmarking. No improvement can override failure.
        correct=train_equal and all(x['equal'] for x in checks)
        if correct:
            slow_time,_=self._time_strategy(orch,problem,'baseline',repeats=3)
            fast_time,_=self._time_strategy(orch,problem,'fast',repeats=3)
            delta=self._measure_improvement(slow_time,fast_time)
        else:
            slow_time=fast_time=delta=None
        approved=correct and delta is not None and delta>self.improvement_threshold
        rec={'problem':problem,'baseline_matches_fast':train_equal,
             'holdout_checks':checks,'exact_output_validated':correct,
             'baseline_median_seconds':slow_time,'fast_median_seconds':fast_time,
             'observed_speed_gain':delta,'threshold':self.improvement_threshold,
             'proposal':{'strategy':'fast','wheel':problem.get('wheel',[5,7,11])},
             'approved_for_this_workload':approved,
             'status':'BENCHMARK_APPROVED' if approved else ('REJECTED_MATH_MISMATCH' if not correct else 'VALIDATED_NOT_FASTER_ENOUGH')}
        self.learn_from_execution('strategy_evaluation',problem,
                                 {'success':correct,'hypothesis_status':rec['status']},
                                 slow_time if slow_time is not None else 0.)
        return rec

    def recursive_learn(self,iterations=3,*,output=None):
        if not 1<=iterations<=10:
            raise ValueError('iterations must be between 1 and 10')
        patterns=[
            ({'type':'twin_prime_midpoints','limit':3500,'wheel':[5,7,11,13]},
             [{'type':'twin_prime_midpoints','limit':50,'wheel':[5,7,11,13]},
              {'type':'twin_prime_midpoints','limit':2100,'wheel':[5,7,11,13]}]),
            ({'type':'divisor_sum','limit':950,'k':4},
             [{'type':'divisor_sum','limit':160,'k':4},{'type':'divisor_sum','limit':330,'k':6}]),
            ({'type':'twin_prime_midpoints','limit':2400,'wheel':[5,7,11]},
             [{'type':'twin_prime_midpoints','limit':100,'wheel':[5,7,11]}]),
        ]
        trials=[]
        for i in range(iterations):
            problem,holdouts=patterns[i%len(patterns)]
            rec=self.evaluate(problem,holdouts=holdouts)
            rec['iteration']=i+1
            trials.append(rec)
        # Persist decisions as *separate configuration*; never patch mathematical modules.
        # Approval attaches to exact workload & params, not all possible inputs.
        approved=[{'problem':row['problem'],'proposal':row['proposal']}
                  for row in trials if row['approved_for_this_workload']]
        config={'schema':'egor.learning.config.v0.11', 'approved_for_specific_workloads':approved,
                'all_proposed_optimizations_require_oracle_equivalence':True,
                'unchecked_problems_fall_back_to_baseline':True,
                'source_code_mutated':False}
        self.accepted_config.write_text(json.dumps(config,indent=2)+'\n',encoding='utf-8')
        report={'schema':'egor.learning.v0.11','iterations':len(trials),
                'approved_count':len(approved),'trials':trials,
                'approved_config_file':self.accepted_config.name}
        out=Path(output or self.skills_dir/'egor_learning_audit.json')
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
        return report


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--iterations',type=int,default=3)
    ap.add_argument('--out',default=None)
    args=ap.parse_args()
    obj=RecursiveSelfLearner().recursive_learn(args.iterations,output=args.out)
    print(json.dumps({'iterations':obj['iterations'],'approved':obj['approved_count'],
        'statuses':[x['status'] for x in obj['trials']]},indent=2))
if __name__=='__main__':main()
