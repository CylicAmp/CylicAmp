#!/usr/bin/env python3
"""Egor v0.11: bounded, deterministic, three-process scale/learn/discover run."""
from __future__ import annotations
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import hashlib
import json
import multiprocessing as mp
from pathlib import Path
from time import monotonic
from datetime import datetime,timezone


def scale_task(run_dir:str,limit:int) -> dict:
    from skill_orchestrator import SkillOrchestrator,canonical
    orch=SkillOrchestrator()
    base={'type':'twin_prime_midpoints','limit':limit}
    reference=orch.solve(base,'baseline')
    results=[]
    for wheel in ([],[5],[5,7],[5,7,11],[5,7,11,13]):
        input_={**base,'wheel':wheel}
        start=monotonic()
        output=orch.solve(input_,'fast')
        elapsed=monotonic()-start
        good=canonical(reference)==canonical(output)
        results.append({'wheel':wheel,'matches_reference':good,
                        'excluded':output['excluded_by_wheel'],
                        'twin_pairs':output['count'],'seconds':elapsed})
    outcome={'task':'scale','status':'PASS' if all(r['matches_reference'] for r in results) else 'FAIL',
             'limit':limit,'reference_count':reference['count'],'wheel_benchmarks':results}
    p=Path(run_dir)/'scale_audit.json'
    p.write_text(json.dumps(outcome,indent=2)+'\n',encoding='utf-8')
    outcome['file']=p.name
    return outcome


def learn_task(run_dir:str,iterations:int) -> dict:
    from self_learning_loop import RecursiveSelfLearner
    out=RecursiveSelfLearner(run_dir).recursive_learn(
        iterations,output=Path(run_dir)/'learning_audit.json')
    outcome={'task':'learn','status':'PASS' if all(t['exact_output_validated'] for t in out['trials']) else 'FAIL',
             'iterations':iterations,'approved':out['approved_count'],
             'candidate_decisions':[t['status'] for t in out['trials']],
             'file':'learning_audit.json'}
    return outcome


def discover_task(run_dir:str,duration:float,max_candidates:int) -> dict:
    from discovery_process import DiscoveryProcess
    records=DiscoveryProcess(seed=37).discover_patterns(duration=duration,
        max_candidates=max_candidates,output=Path(run_dir)/'discovery_audit.json')
    proven=sum(r['evidence']['classification']=='EXACT_MODULAR_THEOREM' for r in records)
    rejected=sum(r['evidence']['classification']=='REJECTED' for r in records)
    return {'task':'discover','status':'PASS','tested':len(records),
            'proved_modular_obstructions':proven,'rejected':rejected,
            'file':'discovery_audit.json'}


def run_parallel(run_dir:str|Path,*,limit=2500,iterations=3,duration=2.0,max_candidates=55) -> dict:
    run_dir=Path(run_dir)
    run_dir.mkdir(parents=True,exist_ok=True)
    # Spawn: top-level picklable functions, each process owns independent data.
    tasks={scale_task:(str(run_dir),limit),
           learn_task:(str(run_dir),iterations),
           discover_task:(str(run_dir),duration,max_candidates)}
    reports={}
    with ProcessPoolExecutor(max_workers=3,mp_context=mp.get_context('spawn')) as executor:
        futures={executor.submit(fn,*params):fn.__name__ for fn,params in tasks.items()}
        for future in as_completed(futures):
            name=futures[future]
            try:
                reports[name]=future.result()
            except Exception as exc:
                reports[name]={'task':name,'status':'FAIL','error':repr(exc)}
    success=len(reports)==3 and all(r.get('status')=='PASS' for r in reports.values())
    report={'schema':'egor.parallel.v0.11','project':'Egor / Egregore',
            'utc':datetime.now(timezone.utc).isoformat(),
            'status':'PASS' if success else 'FAIL',
            'tasks':reports,
            'limits':{'scale_limit':limit,'learning_iterations':iterations,
                      'discovery_duration_s':duration,'candidate_limit':max_candidates},
            'safety':{'arbitrary_shell_execution':False,'runtime_code_patching':False,
                      'mathematical_pruning_requires_proof':True,
                      'results_claim_universal_prime_theorem':False}}
    blob=json.dumps(report,sort_keys=True,separators=(',',':')).encode()
    wrapper={'sha256':hashlib.sha256(blob).hexdigest(),'payload':report}
    p=run_dir/'parallel_audit.json'
    p.write_text(json.dumps(wrapper,indent=2)+'\n',encoding='utf-8')
    return report


def verify(path:str|Path):
    path=Path(path)
    wrapper=json.loads(path.read_text(encoding='utf-8'))
    assert wrapper['sha256']==hashlib.sha256(json.dumps(wrapper['payload'],sort_keys=True,separators=(',',':')).encode()).hexdigest()
    payload=wrapper['payload']
    assert payload['status']=='PASS'
    assert all(v['status']=='PASS' for v in payload['tasks'].values())
    base=path.parent
    expected_names={'scale_task':'scale_audit.json',
                    'learn_task':'learning_audit.json',
                    'discover_task':'discovery_audit.json'}
    assert set(payload['tasks'])==set(expected_names)
    for task_name,row in payload['tasks'].items():
        # Never trust an absolute or traversal path from a stored audit.
        assert row['file']==expected_names[task_name]
        local=base/row['file']
        assert local.is_file()
        saved=json.loads(local.read_text(encoding='utf-8'))
        if task_name=='scale_task':
            assert saved['status']=='PASS'
            assert len(saved['wheel_benchmarks'])==5
            assert all(w['matches_reference'] and w['twin_pairs']==saved['reference_count']
                       for w in saved['wheel_benchmarks'])
        elif task_name=='learn_task':
            assert saved['schema']=='egor.learning.v0.11'
            assert saved['iterations']==row['iterations']
            assert all(t['exact_output_validated'] for t in saved['trials'])
        elif task_name=='discover_task':
            assert saved['schema']=='egor.discovery.v0.11'
            assert len(saved['records'])==row['tested']
            for record in saved['records']:
                candidate=record['candidate']; ev=record['evidence']
                q,r=candidate['q'],candidate['residue']
                proof=((6*r-1)%q==0 or (6*r+1)%q==0)
                assert proof==ev['proven']
    return payload


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('command',nargs='?',choices=['run','verify'],default='run')
    ap.add_argument('--run-dir',default=str(Path(__file__).resolve().parent/'egor_run_v11'))
    ap.add_argument('--limit',type=int,default=2500)
    ap.add_argument('--iterations',type=int,default=3)
    ap.add_argument('--duration',type=float,default=2.)
    ap.add_argument('--max-candidates',type=int,default=55)
    args=ap.parse_args()
    if args.command=='run':
        outcome=run_parallel(args.run_dir,limit=args.limit,iterations=args.iterations,
                             duration=args.duration,max_candidates=args.max_candidates)
    else: outcome=verify(Path(args.run_dir)/'parallel_audit.json')
    print(json.dumps({'status':outcome['status'],'tasks':outcome['tasks']},indent=2))
    if outcome['status']!='PASS':raise SystemExit(1)

if __name__=='__main__':main()
