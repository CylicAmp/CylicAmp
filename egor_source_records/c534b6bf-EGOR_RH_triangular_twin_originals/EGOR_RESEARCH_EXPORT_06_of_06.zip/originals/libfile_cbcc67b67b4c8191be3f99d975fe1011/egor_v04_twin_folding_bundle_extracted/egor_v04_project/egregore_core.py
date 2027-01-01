#!/usr/bin/env python3
"""Egregore 0.1: deterministic, auditable, HUMAN-GOVERNED research coordinator.

No network access, self-editing, persistent background processes or unsupervised actions.
Finite arithmetic evidence never implies an all-integers proof.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path
from typing import Any

N36 = '104332181960013890838637940265423511'
N37 = '1043321819600133890838637940265423511'
STARTS = {'27':'27', '704':'704', 'number_36':N36, 'number_37':N37}
SCHEMA='egregore.research.v0.1'


def canon(obj: Any) -> bytes:
    return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode('utf8')


def sha(obj: Any) -> str:
    return hashlib.sha256(canon(obj)).hexdigest()


def validate_n(x: str | int) -> int:
    if isinstance(x, bool):raise ValueError('boolean is not an integer here')
    text=str(x)
    if not text or not text.isascii() or any(c not in '0123456789' for c in text) or text[0]=='0':
        raise ValueError('expected positive canonical decimal integer')
    n=int(text)
    if n<1:raise ValueError('positive only')
    return n


def dr(n: int) -> int:
    if n<0:raise ValueError('negative input')
    return 0 if n==0 else (n-1)%9+1


def c_step(n: int) -> int:
    return n//2 if n%2==0 else 3*n+1


def c_trace(n: int, max_steps:int=10000, max_bits:int=4096)->dict:
    if n<1 or max_steps<0 or max_bits<16:raise ValueError('invalid parameter')
    if n.bit_length()>max_bits:raise ValueError('input exceeds limit')
    values=[n]; seen={n}; peak=n; peak_step=0
    status='BLOCKED_STEP_LIMIT'
    if n==1:status='FINITE_REACHED_ONE'
    for _ in range(max_steps):
        if values[-1]==1:
            status='FINITE_REACHED_ONE';break
        x=c_step(values[-1]);
        if x.bit_length()>max_bits:
            status='BLOCKED_BIT_LIMIT';break
        if x in seen:
            status='REPEAT_DETECTED';values.append(x);break
        values.append(x);seen.add(x)
        if x>peak:peak=x;peak_step=len(values)-1
    else:
        if values[-1]==1:status='FINITE_REACHED_ONE'
    return {'input':str(n),'status':status,'steps':len(values)-1,'peak':str(peak),
            'peak_step':peak_step,'steps_to_2':values.index(2) if 2 in seen else None,
            'digit_sum':sum(map(int,str(n))), 'digit_root':dr(n),
            'values':[str(v) for v in values]}


def grouped_fold(n: int)->dict:
    """f(n)=n//10+n%10, preserving n mod 9; not Collatz."""
    if n<0:raise ValueError('nonnegative only')
    rows=[n]
    while n>=10:
        n,tail=divmod(n,10)
        n+=tail
        rows.append(n)
    return {'input':str(rows[0]),'rows':[str(v) for v in rows],
            'digit_root':n,'mod9_verified':all((x-y)%9==0 for x,y in zip(rows,rows[1:]))}


def common_suffix(a:dict,b:dict)->dict:
    av=list(map(int,a['values']));bv=list(map(int,b['values']))
    ib={v:i for i,v in enumerate(bv)}
    for ia,v in enumerate(av):
        if v in ib:
            j=ib[v]
            return {'first_shared_state':str(v),'first_input_step':ia,'second_input_step':j,
                    'common_suffix_length':min(len(av)-ia,len(bv)-j),
                    'suffix_equal':av[ia:]==bv[j:]}
    return {'first_shared_state':None,'suffix_equal':False}


def build(inputs:dict[str,str]|None=None,max_steps:int=10000,max_bits:int=4096)->dict:
    starts=STARTS.copy() if inputs is None else dict(inputs)
    if not starts or not set(STARTS).issubset(starts):
        raise ValueError('Egregore v0.1 requires the four reference inputs; --extra adds candidates')
    starts={str(label):str(validate_n(value)) for label,value in starts.items()}
    trajectories={label:c_trace(int(num),max_steps,max_bits) for label,num in sorted(starts.items())}
    folds={label:grouped_fold(int(num)) for label,num in sorted(starts.items())}
    # Explicit typed graph. Each edge retains provenance of the transformation and its input.
    edges=[]
    for label,t in trajectories.items():
        for a,b in zip(t['values'],t['values'][1:]):
            ai=int(a); operation='collatz_even_half' if ai%2==0 else 'collatz_odd_3n_plus_1'
            edges.append({'from':a,'to':b,'operator':operation,'source':label,'status':'FINITE_VERIFIED'})
    for label,f in folds.items():
        for a,b in zip(f['rows'],f['rows'][1:]):
            edges.append({'from':a,'to':b,'operator':'decimal_group_fold','source':label,'status':'EXACT'})
    # Explicit user-provided arithmetic pathways, independent of Collatz.
    edges.extend([
      {'from':'10','to':'20','operator':'ordinary_add_10','source':'macro_micro_example','status':'EXACT'},
      {'from':'20','to':'30','operator':'ordinary_add_10','source':'macro_micro_example','status':'EXACT'},
      {'from':'30','to':'31','operator':'ordinary_add_1','source':'macro_micro_example','status':'EXACT'},
      {'from':'123','to':'222','operator':'unit_transfer_3_to_1','source':'triple_fold_example','status':'EXACT'},
      {'from':'123','to':'213','operator':'unit_transfer_2_to_1','source':'triple_fold_example','status':'EXACT'},
      {'from':'222','to':'24','operator':'aggregate_last_two','source':'triple_fold_example','status':'EXACT'},
      {'from':'24','to':'6','operator':'aggregate_two','source':'triple_fold_example','status':'EXACT'}
    ])
    labels=sorted(trajectories)
    shared={f'{x}|{y}':common_suffix(trajectories[x],trajectories[y]) for x,y in combinations(labels,2)}
    suffixes={label:{'step_5_last_3':t['values'][5][-3:] if len(t['values'])>5 else None,
                      'exact_704_node': '704' in t['values']} for label,t in trajectories.items()}
    # Auto-proposed claims with falsification state, not an unbounded agent.
    claims=[
      {'id':'E001','status':'EXACT','claim':'decimal_group_fold preserves congruence modulo 9','witness':'n-(n//10+n%10)=9*(n//10)'},
      {'id':'E002','status':'FINITE_VERIFIED','claim':'37-digit input eventually reaches 1','witness':trajectories.get('number_37',{}).get('steps')},
      {'id':'E003','status':'REFUTED','claim':'Step 5 ending in 704 means that 704 is a Collatz state in the 37-digit trajectory',
       'counterexample':{'step5':trajectories.get('number_37',{}).get('values',[None]*6)[5] if len(trajectories.get('number_37',{}).get('values',[]))>5 else None,
                        'actual_704_node':suffixes.get('number_37',{}).get('exact_704_node')}},
      {'id':'E004','status':'REFUTED','claim':'decimal fold equals Collatz step for input 704',
       'counterexample':{'digit_fold':'74','collatz':'352'}},
      {'id':'E005','status':'UNPROVED','claim':'Every positive integer reaches 1 under Collatz'},
      {'id':'E006','status':'UNDEFINED','claim':'1..9 digit rotation on a 37-digit input containing 0','reason':'Zero rotation rule not supplied'},
      {'id':'E007','status':'FINITE_VERIFIED','claim':'27 and 704 eventually share a Collatz tail','witness':shared.get('27|704')}
    ]
    evidence={'schema':SCHEMA,'operator_registry':{
      'collatz_even_half':{'definition':'n/2 for even positive n','domain':'positive even integers'},
      'collatz_odd_3n_plus_1':{'definition':'3*n+1 for odd positive n','domain':'positive odd integers'},
      'decimal_group_fold':{'definition':'floor(n/10)+n%10','domain':'nonnegative integers','invariant':'mod9'},
      'ordinary_add_10':{'definition':'n+10','domain':'nonnegative integers'},
      'ordinary_add_1':{'definition':'n+1','domain':'nonnegative integers'},
      'unit_transfer_3_to_1':{'definition':'(a,b,c)->(a+1,b,c-1)','domain':'triples with digit bounds'},
      'unit_transfer_2_to_1':{'definition':'(a,b,c)->(a+1,b-1,c)','domain':'triples with digit bounds'},
      'aggregate_last_two':{'definition':'(a,b,c)->(a,b+c)','domain':'triples of nonnegative integers'},
      'aggregate_two':{'definition':'(a,b)->a+b','domain':'pairs of nonnegative integers'}},
      'input_sources':starts,'max_steps':max_steps,'max_bits':max_bits,
      'trajectories':trajectories,'decimal_group_folds':folds,
      'shared_tails':shared,'decimal_suffix_check':suffixes,'typed_edges':edges,
      'claims':claims,'proof_boundary':{'collatz_all_positive':'UNPROVED',
         'finite_trajectories':'VERIFIED_IF_INDEPENDENTLY_REPLAYED',
         'conscious_or_self_willed':'NOT_A_SYSTEM_CAPABILITY'},
      'human_governance':{'autonomous_actions':False,'execute_only_user_requested_tasks':True,
          'review_actions':'append-only, separately recorded; do not modify proofs'} }
    return evidence


def verify(data:dict)->dict:
    if data.get('schema')!=SCHEMA:raise ValueError('unknown schema')
    if sha(data['payload']) != data.get('payload_sha256'):
        raise ValueError('payload hash mismatch')
    p=data['payload'];rebuild=build(p['input_sources'],p['max_steps'],p['max_bits'])
    if p!=rebuild:raise ValueError('independent deterministic rebuild failed')
    for label,t in p['trajectories'].items():
        nums=list(map(int,t['values']))
        if any(c_step(a)!=b for a,b in zip(nums,nums[1:])):
            raise ValueError('Collatz transition invalid')
        if t['status']=='FINITE_REACHED_ONE' and nums[-1]!=1:raise ValueError('bad terminal state')
    return {'status':'VERIFIED_FINITE','schema':SCHEMA,
            'inputs':len(p['input_sources']), 'typed_edges':len(p['typed_edges']),
            'payload_sha256':data['payload_sha256']}


def save_report(payload:dict, output:Path, event_path:Path|None=None):
    record={'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),
            'payload_sha256':sha(payload),'payload':payload}
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(record,indent=2)+'\n')
    if event_path:
        prev='0'*64; lines=[]
        for i,e in enumerate(payload['typed_edges']):
            event={'seq':i,'previous_sha256':prev,'edge':e}
            event['event_sha256']=sha(event)
            lines.append(json.dumps(event,sort_keys=True));prev=event['event_sha256']
        event_path.write_text('\n'.join(lines)+'\n')
    return record


def verify_events(path:Path,payload:dict):
    lines=path.read_text().splitlines();prev='0'*64
    if len(lines)!=len(payload['typed_edges']):raise ValueError('event count differs')
    for i, (line,edge) in enumerate(zip(lines,payload['typed_edges'])):
        ev=json.loads(line);digest=ev.pop('event_sha256',None)
        if ev!={'seq':i,'previous_sha256':prev,'edge':edge} or sha(ev)!=digest:
            raise ValueError(f'event tampering detected at index {i}')
        prev=digest
    return {'events_verified':len(lines),'final_chain_sha256':prev}


def write_edge_csv(payload:dict,path:Path):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['from','to','operator','source','status']);w.writeheader();w.writerows(payload['typed_edges'])


def add_review(artifact:Path, log:Path,claim_id:str,decision:str,note:str)->dict:
    data=json.loads(artifact.read_text());verify(data)
    if claim_id not in {x['id'] for x in data['payload']['claims']}:
        raise ValueError('claim id absent')
    if decision not in {'accept_for_further_testing','reject','needs_evidence'}:
        raise ValueError('unsupported decision')
    last='0'*64; count=0
    if log.exists():
        for line in log.read_text().splitlines():
            obj=json.loads(line); prev=obj.pop('review_sha256')
            if obj['previous_sha256']!=last or sha(obj)!=prev:raise ValueError('review chain corrupt')
            last=prev;count+=1
    ev={'index':count,'created_utc':datetime.now(timezone.utc).isoformat(),
        'artifact_payload_sha256':data['payload_sha256'],'claim_id':claim_id,
        'decision':decision,'note':note,'previous_sha256':last}
    ev['review_sha256']=sha(ev)
    with log.open('a') as f:f.write(json.dumps(ev,sort_keys=True)+'\n')
    return ev


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='command',required=True)
    r=sub.add_parser('run');r.add_argument('--out',default='egregore_audit.json');r.add_argument('--events',default='egregore_events.jsonl');r.add_argument('--edges',default='egregore_edges.csv');r.add_argument('--extra',action='append',default=[],help='extra positive starting integers')
    v=sub.add_parser('verify');v.add_argument('artifact');v.add_argument('--events')
    q=sub.add_parser('review');q.add_argument('artifact');q.add_argument('--log',default='egregore_reviews.jsonl');q.add_argument('--claim',required=True);q.add_argument('--decision',choices=['accept_for_further_testing','reject','needs_evidence'],required=True);q.add_argument('--note',default='')
    a=ap.parse_args()
    if a.command=='run':
        ins=STARTS.copy()
        for i,extra in enumerate(a.extra):ins[f'extra_{i+1}']=str(validate_n(extra))
        payload=build(ins);record=save_report(payload,Path(a.out),Path(a.events));write_edge_csv(payload,Path(a.edges));print(json.dumps(verify(record),indent=2));print('SAVED',a.out,a.events,a.edges)
    elif a.command=='verify':
        data=json.loads(Path(a.artifact).read_text());out=verify(data)
        if a.events:out.update(verify_events(Path(a.events),data['payload']))
        print(json.dumps(out,indent=2))
    else:
        print(json.dumps(add_review(Path(a.artifact),Path(a.log),a.claim,a.decision,a.note),indent=2))
if __name__=='__main__':main()
