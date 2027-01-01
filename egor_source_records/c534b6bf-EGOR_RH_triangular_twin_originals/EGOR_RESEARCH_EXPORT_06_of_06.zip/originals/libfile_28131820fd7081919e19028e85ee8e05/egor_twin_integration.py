#!/usr/bin/env python3
"""Egregorian integrated twin-prime structural test; standard library only."""
import json, math
from collections import Counter
from pathlib import Path

def dr(n): return 0 if n==0 else 1+(n-1)%9

def first_twins(count):
    limit=1000
    while True:
        flags=bytearray(b'\x01')*(limit+1);flags[:2]=b'\x00\x00'
        for p in range(2,math.isqrt(limit)+1):
            if flags[p]: flags[p*p:limit+1:p]=b'\x00'*((limit-p*p)//p+1)
        pairs=[(p,p+2) for p in range(3,limit-1) if flags[p] and flags[p+2]]
        if len(pairs)>=count:return pairs[:count]
        limit*=2

def analyze(count):
    pairs=first_twins(count)
    entries=[v for pair in pairs for v in pair]
    rows=[entries[i:i+3] for i in range(0,len(entries),3)]
    roots=[dr(sum(row)) for row in rows]
    running=list(__import__('itertools').accumulate(roots))
    cumulative=[dr(v) for v in running]
    mids=[(a+b)//2 for a,b in pairs]
    midroots=[dr(m) for m in mids]
    assert sum(entries)==2*sum(mids)
    assert all(dr(sum(row))==dr(sum(dr(v) for v in row)) for row in rows)
    assert all(dr(sum(entries[:min((i+1)*3,len(entries))]))==cumulative[i] for i in range(len(rows)))
    both=roots+cumulative
    # Pattern detection in ordered data, never manufacture adjacency by rearranging
    def matches(seq,pat):return [i+1 for i in range(len(seq)-len(pat)+1) if seq[i:i+len(pat)]==pat]
    return {'pair_count':count,'row_count':len(rows),'pairs':pairs if count==25 else None,
            'rows':rows if count==25 else None,'row_roots':roots if count==25 else None,
            'running_sums':running if count==25 else None,'cumulative_roots':cumulative if count==25 else None,
            'midpoints':mids if count==25 else None,'midpoint_roots':midroots if count==25 else None,
            'midpoint_root_counts':dict(sorted(Counter(midroots).items())),
            'combined_root_counts':dict(sorted(Counter(both).items())),
            'adjacent_8_4_in_rows':matches(roots,[8,4]),
            'adjacent_8_4_in_cumulative':matches(cumulative,[8,4]),
            'contiguous_7_8_7_in_rows':matches(roots,[7,8,7]),
            'contiguous_7_8_7_in_cumulative':matches(cumulative,[7,8,7]),
            'final_two_cumulative':cumulative[-2:],
            'row_root_total':sum(roots),'endpoint_sum':sum(entries),'midpoint_sum':sum(mids)}

if __name__=='__main__':
    result={'engine':'Egregorian','method':'recompute from primes, retain ordered entries, exact modular assertions',
            'runs':{str(n):analyze(n) for n in (25,26,27,28,30,40,50,75,100,1000)}}
    out=Path('/mnt/data/egor_twin_integration_results.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    for n,r in result['runs'].items():
        print(n,'mid DR counts',r['midpoint_root_counts'],'both root counts',r['combined_root_counts'],'final',r['final_two_cumulative'],'787',r['contiguous_7_8_7_in_cumulative'])
    print('25 rows:',result['runs']['25']['row_roots'])
    print('25 cumulative:',result['runs']['25']['cumulative_roots'])
    print('25 midpoint sum:',result['runs']['25']['midpoint_sum'])
    print('JSON:',out)
