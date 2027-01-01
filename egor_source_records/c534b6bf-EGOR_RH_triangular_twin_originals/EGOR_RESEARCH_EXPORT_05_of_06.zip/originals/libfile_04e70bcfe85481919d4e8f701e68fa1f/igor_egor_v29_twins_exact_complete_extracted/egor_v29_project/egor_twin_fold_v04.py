#!/usr/bin/env python3
"""Egor v0.4 -- exact, separately typed folds for the first 99 twin primes.

Source: the first-99 annotated CSV from Egor v0.3. This module independently
checks primes and row order. It does not infer primality from digital roots.
Usage: python egor_twin_fold_v04.py run [--source file.csv] [--out file.json]
       python egor_twin_fold_v04.py verify [--source file.csv] [--out file.json]
"""
from __future__ import annotations
import argparse, csv, json, hashlib
from collections import Counter
from datetime import datetime, timezone
from math import isqrt
from pathlib import Path

SCHEMA = 'egor.twin_fold.v0.4'
DEFAULT_SOURCE=Path(__file__).with_name('twin_midpoints_99_annotated.csv')
DEFAULT_OUT=Path(__file__).with_name('egor_twin_fold_v04_audit.json')

def is_prime(n:int)->bool:
    if n<2:return False
    if n%2==0:return n==2
    return all(n%d!=0 for d in range(3,isqrt(n)+1,2))

def digit_sum(n:int)->int:
    if n<0: raise ValueError('nonnegative integer required')
    return sum(map(int,str(n)))

def dr(n:int)->int:
    if n<1: raise ValueError('positive integer required')
    while n>9:
        n=digit_sum(n)
    return n

def audit(source:Path)->dict:
    with source.open(newline='',encoding='utf-8') as fh:
        orig=list(csv.DictReader(fh))
    if not orig:
        raise ValueError('no inputs')
    rows=[]
    for expected_index,row in enumerate(orig,1):
        i=int(row['index']);p=int(row['left_prime']);m=int(row['middle']);q=int(row['right_prime'])
        if i!=expected_index or q!=p+2 or m!=p+1 or not(is_prime(p) and is_prime(q)):
            raise ValueError(f'invalid twin pair at row {expected_index}')
        if i!=1 and m%6!=0:raise ValueError('non-exceptional midpoint not multiple of 6')
        left_digit_sum=digit_sum(p)
        right_digit_sum=digit_sum(q)
        left_root=dr(p)
        right_root=dr(q)
        s=p+q
        prod=p*q
        sum_root=dr(s)
        fold_root=dr(left_root+right_root)
        raw_digit_sum_fold=left_digit_sum+right_digit_sum
        if sum_root!=fold_root or fold_root!=dr(raw_digit_sum_fold):
            raise AssertionError('sum/digitfold congruence broken')
        if i!=1 and dr(prod)!=8:raise AssertionError('product root not 8')
        if s!=2*m or prod!=m*m-1:raise AssertionError('sum/product identity broken')
        rows.append({
            'index':i,'left_prime':p,'middle':m,'right_prime':q,
            'source_number':str(p)+'|'+str(q),
            'additive':{'exact_sum':s,'digital_root':sum_root},
            'multiplicative':{'exact_product':prod,'digital_root':dr(prod)},
            'digit_fold':{'left_digit_sum':left_digit_sum,'left_root':left_root,
                         'right_digit_sum':right_digit_sum,'right_root':right_root,
                         'pair_of_roots':[left_root,right_root],
                         'unreduced_sum_of_digit_sums':raw_digit_sum_fold,
                         'sum_of_roots':left_root+right_root,
                         'folded_root':fold_root},
            'center_by_threes':{'quotient':m//3,'remainder':m%3},
            'center_by_sixes': m//6 if m%6==0 else None,
            'k_mod_3':(m//6)%3 if m%6==0 else None,
            'classification':'exceptional_(3,5)' if i==1 else '6k_pm_1'
        })
    ordinary=rows[1:]
    return {'schema':SCHEMA,'source':source.name,'row_count':len(rows),
            'interpretations':{
              'primary':'digitwise_endpoint_sums_then_digital_roots_then_pair_sum',
              'secondary':['exact_additive_fold','exact_multiplicative_fold'],
              'information_loss':'digital roots are not injective and do not establish primality'},
            'theorems':{
              'sum_identity':'(m-1)+(m+1)=2m',
              'product_identity':'(m-1)(m+1)=m*m-1',
              'digit_additivity':'DR(a+b)=DR(DR(a)+DR(b)) for positive a,b',
              'ordinary_sum_root':'DR(12k)=DR(3k), varies with k modulo 3',
              'ordinary_product_root':'DR(36k*k-1)=8',
              'ordinary_digit_pairs_by_k_mod_3':{'0':[8,1],'1':[5,7],'2':[2,4]}},
            'statistics':{
              'digit_fold_root_counts':dict(sorted(Counter(str(r['digit_fold']['folded_root']) for r in rows).items())),
              'ordinary_digit_pair_counts':dict(sorted(Counter(f"{r['digit_fold']['left_root']},{r['digit_fold']['right_root']}" for r in ordinary).items())),
              'ordinary_product_root8_count':sum(r['multiplicative']['digital_root']==8 for r in ordinary),
              'additive_equals_digitfold_count':sum(r['additive']['digital_root']==r['digit_fold']['folded_root'] for r in rows)},
            'records':rows}

def canonical(obj)->bytes:
    return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode('utf-8')

def report(data:dict)->dict:
    return {'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),
            'sha256':hashlib.sha256(canonical(data)).hexdigest(),'payload':data}

def verify(filepath:Path,source:Path)->dict:
    saved=json.loads(filepath.read_text(encoding='utf-8'))
    recomputed=audit(source)
    if saved['schema']!=SCHEMA or saved['sha256']!=hashlib.sha256(canonical(saved['payload'])).hexdigest() or saved['payload']!=recomputed:
        raise AssertionError('audit or input mismatch')
    return {'status':'PASS','rows':len(recomputed['records']),'row81':recomputed['records'][80],
            'statistics':recomputed['statistics']}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=('run','verify'))
    ap.add_argument('--source',type=Path,default=DEFAULT_SOURCE)
    ap.add_argument('--out',type=Path,default=DEFAULT_OUT)
    args=ap.parse_args()
    if args.command=='run':
        args.out.write_text(json.dumps(report(audit(args.source)),indent=2)+'\n',encoding='utf-8')
    print(json.dumps(verify(args.out,args.source),indent=2))

if __name__=='__main__':main()
