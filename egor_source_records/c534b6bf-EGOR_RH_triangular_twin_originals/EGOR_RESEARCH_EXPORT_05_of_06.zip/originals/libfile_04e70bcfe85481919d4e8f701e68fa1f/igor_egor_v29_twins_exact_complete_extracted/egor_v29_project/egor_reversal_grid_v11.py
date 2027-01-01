#!/usr/bin/env python3
"""Exact reversal and percentage-product root grid for digit pairs 0..9.

The 'root' belongs to the integer product N*rev(N) expressed in hundredths,
not to an unspecified decimal-digit digital-root convention.
"""
from __future__ import annotations
import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def digital_root(n:int)->int:
    if n < 0: raise ValueError('nonnegative integer expected')
    return 0 if n == 0 else 1+(n-1)%9


def pair(a:int,b:int)->dict:
    if not(0<=a<=9 and 0<=b<=9):
        raise ValueError('digits must be 0..9')
    n,rev=10*a+b,10*b+a
    prod=n*rev
    residue=(a+b)**2 % 9
    result={'a':a,'b':b,'forward':n,'reverse':rev,
            'percentage_product_as_cents':prod,
            'percentage_product_exact':f'{prod//100}.{prod%100:02d}',
            'product_root':digital_root(prod),
            'digit_sum':a+b, 'predicted_residue_mod_9':residue,
            'reversal_sum':n+rev,'reversal_difference':n-rev}
    assert prod%9==residue
    assert result['product_root']==(0 if prod==0 else (residue if residue else 9))
    assert n+rev==11*(a+b) and (n-rev)==9*(a-b)
    return result


def audit()->dict:
    nonzero=[pair(a,b) for a in range(1,10) for b in range(a+1,10)]
    distinct=[pair(a,b) for a in range(0,10) for b in range(a+1,10)]
    with_repeats=distinct+[pair(d,d) for d in range(1,10)]
    zero_pair=pair(0,0)
    def dist(rows):return {str(x):sum(y['product_root']==x for y in rows) for x in (1,4,7,9)}
    assert len(nonzero)==36 and dist(nonzero)=={'1':8,'4':8,'7':8,'9':12}
    assert len(distinct)==45 and dist(distinct)=={'1':10,'4':10,'7':10,'9':15}
    assert len(with_repeats)==54 and dist(with_repeats)=={'1':12,'4':12,'7':12,'9':18}
    assert zero_pair['product_root']==0
    return {'schema':'egor.reversal_grid.v0.11',
            'definitions':{'percentage_product':'N*reversed(N)/100',
                           'root':'digital root of exact integer product N*reversed(N)',
                           'no_trailing_zero_strip_assumed':True},
            'unordered_distinct_nonzero':{'count':36,'distribution':dist(nonzero)},
            'unordered_distinct_including_zero':{'count':45,'distribution':dist(distinct),'records':distinct},
            'unordered_including_nonzero_repeated_digits':{
                'count':54,'distribution':dist(with_repeats)},
            'zero_zero_excluded':{'pair':[0,0],'root':0},
            'all_10_by_10_roots':[[pair(a,b)['product_root'] for b in range(10)] for a in range(10)],
            'formula':{'sum':'11(a+b)','difference':'9(a-b)',
                       'percentage_product_root':'DR((a+b)^2) with DR(0)=0 only if product=0'},
            'claims':{'finite_counts':'EXACT_ENUMERATION',
                      'reversal_mod9_invariance':'EXACT_THEOREM',
                      'percent_is_integer_digit_root_without_scaling':'UNDEFINED'}}


def write(out_dir):
    root=Path(out_dir)
    root.mkdir(parents=True,exist_ok=True)
    obj=audit()
    path=root/'egor_reversal_grid_v11_audit.json'
    path.write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
    csvfile=root/'egor_reversal_grid_v11_45.csv'
    with csvfile.open('w',newline='',encoding='utf-8') as fh:
        rows=obj['unordered_distinct_including_zero']['records']
        writer=csv.DictWriter(fh,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return path,csvfile

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--out-dir',default=str(Path(__file__).resolve().parent))
    args=ap.parse_args()
    j,c=write(args.out_dir)
    print(json.dumps({'file':str(j),'csv':str(c),'counts':audit()['unordered_distinct_including_zero']['distribution']},indent=2))
