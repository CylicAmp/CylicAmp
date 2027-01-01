#!/usr/bin/env python3
"""Novelty-aware research loop adapter for earlier Igor learning checkpoints.

Do not mutate earlier releases' evidence. Model known methods, external priority
checks, and novel-to-codebase separately. A search miss NEVER means world novelty.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import time
import random
from collections import Counter, defaultdict
from pathlib import Path
from igor_novelty_gate_v22 import classify, discover
import igor_productive_recursive_v20 as v20

FAMILY_PRIOR_ART={
  'fibonacci_cubic':('ESTABLISHED_ALGEBRA','binomial theorem/Fibonacci recurrence'),
  'triangular_modular':('ESTABLISHED_GENERAL_METHOD','integer-valued polynomial modular periodicity'),
  'cyclic_blocks':('ESTABLISHED_GENERAL_METHOD','place-value algebra and cyclic permutation'),
  'balancing_complements':('ESTABLISHED_GENERAL_METHOD','conservation and greedy balancing'),
  'ant_parity_mask':('RELATED_PRIOR_ART_EXACT_CLAIM_UNCHECKED','2026 finite-support highway preprint'),
  'counterexample_hunt':('NOT_A_NOVELTY_CLAIM','falsifications are evidence, not theorems'),
}

def event_reclassification(event):
    grade=event['grade']
    family=event['domain']
    rel,reason=FAMILY_PRIOR_ART[family]
    literature_status=rel
    if grade in ('REJECTED','EXECUTION_FAILURE'):
        research_value='COUNTEREXAMPLE_OR_ERROR'
    elif literature_status in ('ESTABLISHED_ALGEBRA','ESTABLISHED_GENERAL_METHOD'):
        research_value='REPRODUCTION_OR_PARAMETER_CASE'
    elif literature_status=='RELATED_PRIOR_ART_EXACT_CLAIM_UNCHECKED':
        research_value='PRIORITY_CHECK_CANDIDATE'
    else:
        research_value='NOT_NOVELTY_ELIGIBLE'
    return {'round':event['round'],'key':event['key'],'mathematical_grade':grade,
            'was_marked_new_to_ledger':event['novelty']=='NEW_TO_INTERNAL_LEDGER',
            'source_domain':family,'prior_art_category':literature_status,
            'reason':reason,'research_value':research_value,
            'public_originality':'UNDETERMINED','first_discovery_claim_allowed':False}

def replay_previous(path):
    state=json.loads(Path(path).read_text(encoding='utf8'))
    if state.get('schema')!='igor.productive-recursion.v20':
        raise ValueError('requires v20-compatible checkpoint')
    events=[event_reclassification(x) for x in state['recent_events']]
    # v20 history is deliberately bounded; do not claim all rounds if events evicted.
    if len(events)<state['rounds_total']:
        coverage='RECENT_WINDOW_ONLY'
    else:coverage='ALL_RETAINED_ROUNDS'
    return {'source_checkpoint':Path(path).name,'source_rounds':state['rounds_total'],
            'events_available':len(events),'coverage':coverage,
            'old_internal_new':sum(e['was_marked_new_to_ledger'] for e in events),
            'known_method_case_count':sum(e['research_value']=='REPRODUCTION_OR_PARAMETER_CASE' for e in events),
            'open_prior_art_review_count':sum(e['research_value']=='PRIORITY_CHECK_CANDIDATE' for e in events),
            'first_discovery_claims':sum(e['first_discovery_claim_allowed'] for e in events),
            'results':events}

def novelty_rewards(replay):
    old_scores={};new_scores={}
    domain_events=defaultdict(list)
    for e in replay['results']:domain_events[e['source_domain']].append(e)
    for domain,evs in domain_events.items():
        old=sum((1.25 if e['was_marked_new_to_ledger'] else 0)+
                 (.4 if e['mathematical_grade']=='PROVED' else 0)+
                 (.2 if e['mathematical_grade']=='FINITE_VERIFIED' else 0)+
                 (.5 if e['mathematical_grade']=='REJECTED' else 0)-
                 (1 if e['mathematical_grade']=='EXECUTION_FAILURE' else 0)
                for e in evs)/len(evs)
        new=sum((.1 if e['research_value']=='REPRODUCTION_OR_PARAMETER_CASE' else 0)+
                 (.6 if e['research_value']=='PRIORITY_CHECK_CANDIDATE' and e['mathematical_grade'] in ('PROVED','FINITE_VERIFIED') else 0)+
                 (.5 if e['mathematical_grade']=='REJECTED' else 0)-
                 (1 if e['mathematical_grade']=='EXECUTION_FAILURE' else 0)
                 for e in evs)/len(evs)
        old_scores[domain]=round(old,6);new_scores[domain]=round(new,6)
    return {'old_average_rewards':old_scores,'novelty_adjusted_rewards':new_scores,
            'priority_order':sorted(new_scores,key=lambda d:(-new_scores[d],d))}

# This agenda measures search priority, NOT a statistical probability of mathematical novelty.
EXPLORATION_PRIOR={'fibonacci_cubic':0.06,'triangular_modular':0.08,
                   'cyclic_blocks':0.08,'balancing_complements':0.10,
                   'ant_parity_mask':0.95,'counterexample_hunt':0.75}

def select_novelty_domain(state,pools):
    available=[d for d in v20.DOMAINS if state['cursors'][d]<len(pools[d])]
    if not available:return None
    total=max(1,sum(x['attempts'] for x in state['policy'].values()))
    def score(domain):
        p=state['policy'][domain]
        n=p['attempts']
        # Underexplored + mathematically falsifiable questions get priority.
        exploration=0.55*math.sqrt(2*math.log(total+2)/(n+1))
        rejection_credit=0.35*p['refuted']/max(n,1)
        failure_cost=0.35*p['errors']/max(n,1)
        return EXPLORATION_PRIOR[domain]+exploration+rejection_credit-failure_cost
    return max(available,key=lambda d:(score(d),-v20.DOMAINS.index(d)))

def run_novelty_generation(*,rounds,state_path,seed=20261009,max_modulus=35,
                           max_base=12,timeout_s=8,max_mib=768,reset=False):
    """Actually run research with novelty-based selection, isolated processes, and checkpoints.

    Preserves original v20 module. Never promotes an external originality claim.
    Existing v20 new-to-ledger scores still exist as historical metrics but are
    NOT used by this selection function.
    """
    if rounds<1:raise ValueError('rounds must be positive')
    if not 128<=max_mib<=4096:raise ValueError('worker MiB must be 128..4096')
    if not .25<=timeout_s<=180:raise ValueError('timeout must be .25..180 seconds')
    path=Path(state_path)
    if reset or not path.exists():
        state=v20.new_state(seed,max_modulus,max_base)
        state['v22_novelty_events']=[]
        state['v22_selection_protocol']='novelty_priority_plus_exploration; not probability of originality'
    else:
        state=v20.verify_state(json.loads(path.read_text()))
        if (state['master_seed'],state['max_modulus'],state['max_base'])!=(seed,max_modulus,max_base):
            raise ValueError('resume parameters mismatch; explicit --reset required')
        if state.get('v22_selection_protocol') is None:
            raise ValueError('refusing to switch a plain v20 state to v22 in place')
    pools=v20.parameter_pools(seed,max_modulus,max_base)
    before=state['rounds_total']; events=[]
    state['generation_runs']+=1
    v20.atomic_json(path,state)
    for _ in range(rounds):
        d=select_novelty_domain(state,pools)
        if d is None:break
        cursor=state['cursors'][d]
        params=pools[d][cursor]
        trial_seed=v20.seed_for(seed,f'evaluate/{d}/{cursor}')
        t0=time.perf_counter()
        evaluation=v20.isolated_evaluate(d,params,trial_seed,timeout_s=timeout_s,max_mib=max_mib)
        elapsed=(time.perf_counter()-t0)*1000
        evt, result, internal_new=v20.classify(evaluation,d,params,state,elapsed)
        state['cursors'][d]+=1
        v20.apply_event(state,evt,result,internal_new,max_events=40,max_claims=64)
        verdict=event_reclassification(evt)
        state['v22_novelty_events'].append(verdict)
        del state['v22_novelty_events'][:-40]
        events.append(verdict)
        v20.atomic_json(path,state)
    return {'schema':'igor.novelty_generation.v22','new_rounds':len(events),
            'previous_rounds':before,'total_rounds':state['rounds_total'],
            'state_file':path.name,'event_grades':dict(Counter(e['mathematical_grade'] for e in events)),
            'literature_categories':dict(Counter(e['prior_art_category'] for e in events)),
            'world_first_claims':0,'events':events,
            'remaining':sum(len(pools[d])-state['cursors'][d] for d in v20.DOMAINS),
            'checkpoint_sha256':state['content_sha256']}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--state',default=str(Path(__file__).with_name('igor_v20_state.json')))
    ap.add_argument('--output',default='igor_v22_regraded_v20.json')
    ap.add_argument('--explore-rounds',type=int,default=0,help='run next novelty-aware generation')
    ap.add_argument('--seed',type=int,default=20261009)
    ap.add_argument('--worker-mib',type=int,default=768)
    ap.add_argument('--reset',action='store_true')
    args=ap.parse_args()
    if args.explore_rounds:
        x=run_novelty_generation(rounds=args.explore_rounds,state_path=args.state,seed=args.seed,
                                max_mib=args.worker_mib,reset=args.reset)
        Path(args.output).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
        print('Novelty-aware rounds:',x['new_rounds'],'grades',x['event_grades'],
              'originality claims',x['world_first_claims'])
        return
    x= replay_previous(args.state)
    x['policy_comparison']=novelty_rewards(x)
    Path(args.output).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
    print('Regraded:',x['events_available'],'events; original internal-new',x['old_internal_new'],
          'world-originality claims allowed',x['first_discovery_claims'])
    print('Policy priorities:',x['policy_comparison']['priority_order'])
if __name__=='__main__':main()
