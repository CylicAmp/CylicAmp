#!/usr/bin/env python3
"""Egor v0.4 unified coordinator: preserved v0.3 audit + twin-fold operators."""
from __future__ import annotations
import argparse, json, hashlib
from datetime import datetime,timezone
from pathlib import Path
import egor_v03
import egor_twin_fold_v04 as fold

SCHEMA='egor.unified.v0.4'

def digest(obj):return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def build(root:Path):
    v03=egor_v03.verify(root/'egor_unified_v03_audit.json',root)
    folds=fold.verify(root/'egor_twin_fold_v04_audit.json',root/'twin_midpoints_99_annotated.csv')
    records=folds['rows']
    source=json.loads((root/'egor_twin_fold_v04_audit.json').read_text())['payload']['records']
    graph=[]
    for r in source:
        i,p,q=r['index'],r['left_prime'],r['right_prime']
        lr,rr=r['digit_fold']['pair_of_roots']
        s=r['additive']['exact_sum'];prod=r['multiplicative']['exact_product']
        sr=r['digit_fold']['folded_root'];pr=r['multiplicative']['digital_root']
        raw=r['digit_fold']['unreduced_sum_of_digit_sums']
        graph.extend([
            {'source':f'integer:{p}','target':f'root:{lr}','operation':'DIGITAL_ROOT','status':'EXACT'},
            {'source':f'integer:{q}','target':f'root:{rr}','operation':'DIGITAL_ROOT','status':'EXACT'},
            {'source':f'pair:{i}','target':f'integer:{s}','operation':'TWIN_PAIR_ADDITION','status':'EXACT'},
            {'source':f'pair:{i}','target':f'integer:{prod}','operation':'TWIN_PAIR_MULTIPLICATION','status':'EXACT'},
            {'source':f'pair:{i}','target':f'root:{sr}','operation':'ENDPOINT_DIGIT_FOLD','status':'EXACT'},
            {'source':f'pair:{i}','target':f'root:{pr}','operation':'PRODUCT_DIGITAL_ROOT','status':'EXACT'},
            {'source':f'pair:{i}','target':f'integer:{raw}','operation':'UNREDUCED_DIGIT_SUM_FOLD','status':'EXACT'}])
    return {'schema':SCHEMA,'name':'Egor (Egregore)','upstream_v03':v03,
            'fold_audit_sha256':hashlib.sha256((root/'egor_twin_fold_v04_audit.json').read_bytes()).hexdigest(),
            'fold_records':records,'fold_statistics':folds['statistics'],
            'new_typed_edges':graph,'new_edge_count':len(graph),
            'qualification':'Digit-folding primary by project choice, not a unique inference; additive and multiplicative folds preserved separately. No twin-prime infinitude claim.'}

def save(root:Path,out:Path):
    p=build(root)
    content={'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),'sha256':digest(p),'payload':p}
    out.write_text(json.dumps(content,indent=2)+'\n',encoding='utf-8')

def verify(root:Path,path:Path):
    saved=json.loads(path.read_text(encoding='utf-8'))
    expected=build(root)
    if saved['schema']!=SCHEMA or saved['sha256']!=digest(saved['payload']) or saved['payload']!=expected:
        raise AssertionError('Egor v0.4 integrated audit mismatch')
    return {'status':'PASS','new_edges':expected['new_edge_count'],'fold_records':expected['fold_records'],
            'upstream_verified':expected['upstream_v03']['status'],'fold_statistics':expected['fold_statistics']}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['run','verify'])
    ap.add_argument('--workdir',type=Path,default=Path(__file__).parent)
    ap.add_argument('--out',type=Path,default=Path('egor_unified_v04_audit.json'))
    args=ap.parse_args()
    out=args.out if args.out.is_absolute() else args.workdir/args.out
    if args.command=='run':save(args.workdir,out)
    print(json.dumps(verify(args.workdir,out),indent=2))

if __name__=='__main__':main()
