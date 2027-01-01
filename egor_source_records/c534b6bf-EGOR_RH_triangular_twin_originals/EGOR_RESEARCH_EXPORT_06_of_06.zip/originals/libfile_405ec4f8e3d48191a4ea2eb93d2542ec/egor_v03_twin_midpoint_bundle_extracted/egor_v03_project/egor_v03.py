#!/usr/bin/env python3
"""Egor 0.3 integration: verify preserved Egor 0.2 + audit 99 midpoint records."""
from __future__ import annotations
import argparse, hashlib, json
from datetime import datetime,timezone
from pathlib import Path
import egor_v02
import egor_twin_midpoints as midpoint

SCHEMA='egor.unified.v0.3'

def digest(obj:dict)->str:
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def build(basedir:Path)->dict:
    load=lambda fn:json.loads((basedir/fn).read_text(encoding='utf-8'))
    base=load('egregore_audit.json')
    extension=load('egor_capacity_twin_audit.json')
    old=load('egor_unified_v02_audit.json')
    old_check=egor_v02.verify(old,base,extension)
    audit=load('egor_twin_midpoint_audit.json')
    new_check=midpoint.verify(basedir/'egor_twin_midpoint_audit.json', basedir/'twin_midpoints_user_99.csv')
    records=audit['payload']['records']
    graph=[]
    for row in records:
        i,m,p,q=row['index'],row['middle'],*row['primes']
        k=row['groups_of_6']
        links=[
            (f'pair:{i}',f'center:{m}','pair_midpoint'),
            (f'center:{m}',f'integer:{p}','minus_one'),
            (f'center:{m}',f'integer:{q}','plus_one'),
            (f'center:{m}',f'groups3:{m//3}','group_3_quotient'),
            (f'center:{m}',f'remainder3:{m%3}','group_3_remainder')]
        if k is not None:
            links.append((f'center:{m}',f'groups6:{k}','group_6_quotient'))
        for a,b,op in links: graph.append({'source':a,'target':b,'operation':op,'status':'EXACT'})
    return {'schema':SCHEMA,'name':'Egor (Egregore)', 'upstream':{
          'v0.2_sha256':old['sha256'], 'v0.2_verification':old_check,
          'midpoint_sha256':audit['sha256'],'midpoint_verification':new_check},
          'new_typed_edges':graph,'new_edge_count':len(graph),
          'midpoint_statistics':audit['payload']['counts'],
          'wheel_counts':[{'primes':r['filter_primes'], 'period':r['k_period'],
                          'allowed':r['allowed_residues_count']}
                         for r in audit['payload']['wheel_stages']],
          'proof_dispositions':audit['payload']['dispositions']}

def record(payload:dict)->dict:
    return {'schema':SCHEMA,'timestamp_utc':datetime.now(timezone.utc).isoformat(),
            'sha256':digest(payload),'payload':payload}

def verify(report:Path,workdir:Path)->dict:
    r=json.loads(report.read_text(encoding='utf-8'))
    expected=build(workdir)
    if r['schema']!=SCHEMA or r['sha256']!=digest(r['payload']) or r['payload']!=expected:
        raise AssertionError('unified v0.3 report mismatch')
    return {'status':'PASS','new_edge_count':expected['new_edge_count'],
            'preserved_v0_2_edge_count':expected['upstream']['v0.2_verification']['foundation_edges']+expected['upstream']['v0.2_verification']['new_edges'],
            'pairs':expected['midpoint_statistics']['rows'],
            'sha256':r['sha256']}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=('run','verify'))
    parser.add_argument('--workdir',type=Path,default=Path('.'))
    parser.add_argument('--out',type=Path,default=Path('egor_unified_v03_audit.json'))
    args=parser.parse_args()
    out=args.out if args.out.is_absolute() else args.workdir/args.out
    if args.command=='run':
        out.write_text(json.dumps(record(build(args.workdir)),indent=2)+'\n',encoding='utf-8')
    print(json.dumps(verify(out,args.workdir),indent=2))
if __name__=='__main__': main()
