#!/usr/bin/env python3
"""Egor v0.6: exact integer 3-slot equilibria, external additions, and pair mergers.

Arithmetic is over nonnegative integers; inputs need not be decimal digits.
Unit transfers preserve S and the number of slots. Addition changes S;
merging preserves S but reduces dimension. Prime properties are not inferred.
"""
from __future__ import annotations
import argparse, csv, hashlib, itertools, json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA = 'egor.integer_equilibrium.v0.6'


def valid_triple(values):
    values=tuple(values)
    if len(values)!=3 or any(type(x)!=int or x<0 for x in values):
        raise ValueError('expected exactly three nonnegative integers')
    return values


def digital_root(n):
    if n<0: raise ValueError('nonnegative required')
    return 0 if n==0 else 1+(n-1)%9


def transfer_plan(start, end):
    """An exact, finite sequence of bulk transfers: (from,to,amount).

    Each transfer of amount t represents t sequential one-unit transfers.
    """
    start=valid_triple(start); end=valid_triple(end)
    if sum(start)!=sum(end):raise ValueError('transfer cannot alter total')
    state=list(start); moves=[]
    for i in range(3):
        for j in range(3):
            if i==j:continue
            if state[i]>end[i] and state[j]<end[j]:
                amt=min(state[i]-end[i], end[j]-state[j])
                state[i]-=amt; state[j]+=amt
                moves.append({'from_slot':i,'to_slot':j,'units':amt,'state_after':state.copy()})
    if tuple(state)!=end:raise AssertionError('incomplete unit transfers')
    count=sum(step['units'] for step in moves)
    if count!=sum(max(0,x-y) for x,y in zip(start,end)):
        raise AssertionError('non-minimal transfer plan')
    return moves, count


def closest_integer_equilibrium(start):
    """Minimizes sum(x_i - S/3)^2 among integer, fixed-sum triples.

    For ties, minimizes transfers from start and then lexicographic target.
    """
    start=valid_triple(start)
    S=sum(start);q,r=divmod(S,3)
    candidates=sorted(set(itertools.permutations([q]*(3-r)+[q+1]*r)))
    target=min(candidates,key=lambda y:(sum(abs(x-z) for x,z in zip(start,y))//2,y))
    moves,units=transfer_plan(start,target)
    return {
        'target':list(target), 'transfers':moves,'total_unit_transfers':units,
        'squared_deviation_numerator_over_3':r*(3-r),
        'fully_equal':r==0,
    }


def external_addition(start):
    """The minimum added mass 0/1/2 to make a 3-slot integer equalization.

    First adds to low entries, then transfers surplus internally.
    """
    start=valid_triple(start)
    S=sum(start);delta=(-S)%3;level=(S+delta)//3
    curr=list(start); additions=[]
    for _ in range(delta):
        i=min((i for i in range(3) if curr[i]<level),key=lambda j:(curr[j],j))
        curr[i]+=1
        additions.append({'slot':i,'units':1,'state_after':curr.copy()})
    moves,count=transfer_plan(curr,(level,)*3)
    return {'added_units':delta,'additions':additions,
            'internal_transfers':moves,'total_unit_transfers':count,
            'target':[level]*3}


def direct_pair_merges(start):
    """All three ways to merge a pair without changing S; may be unequal."""
    a,b,c=valid_triple(start)
    return [
      {'merge_slots':[1,2],'singleton_slot':0,'result':[a,b+c],'equal':a==b+c},
      {'merge_slots':[0,2],'singleton_slot':1,'result':[b,a+c],'equal':b==a+c},
      {'merge_slots':[0,1],'singleton_slot':2,'result':[c,a+b],'equal':c==a+b},
    ]


def equal_pair_after_transfers(start):
    """Possible iff total S even. Allow transfers before a single merge.

    Choose the singleton needing fewest moves to reach S/2. Then merge
    the other two positions. Intermediate slot values may exceed 9.
    """
    start=valid_triple(start);S=sum(start)
    if S%2:return None
    half=S//2
    i=min(range(3),key=lambda j:(abs(start[j]-half),j))
    slots=[j for j in range(3) if j!=i]
    target=list(start)
    amount=half-target[i]
    if amount>0:
        for j in slots:
            taken=min(amount,target[j]);target[i]+=taken;target[j]-=taken;amount-=taken
            if not amount:break
        assert amount==0
    elif amount<0:
        target[i]=half;target[slots[0]]-=amount
    moves,units=transfer_plan(start,target)
    assert target[i]==target[slots[0]]+target[slots[1]]==half
    assert units==min(abs(x-half) for x in start)
    return {'singleton_slot':i,'pair_slots':slots,
            'premerge_state':target,'transfers':moves,
            'total_unit_transfers':units,'target_pair':[half,half]}


def classify(start):
    start=valid_triple(start)
    S=sum(start); q,r=divmod(S,3)
    closest=closest_integer_equilibrium(start)
    ext=external_addition(start)
    merges=direct_pair_merges(start)
    post=equal_pair_after_transfers(start)
    return {'input':list(start),'sum':S,'digital_root':digital_root(S),
        'division_by_three':{'quotient':q,'remainder':r},
        'three_equal_via_internal_transfers':r==0,
        'closed_nearest_integer_balance':closest,
        'minimum_external_addition':ext,
        'direct_pair_merges':merges,
        'direct_equal_pair_possible':any(t['equal'] for t in merges),
        'direct_equal_tail_fold':merges[0]['equal'],
        'equal_pair_after_transfers':post,
        'equal_pair_after_transfers_possible':S%2==0,
        'one_slot_full_fold':S,
    }


def sandwich(n):
    if type(n)!=int or not 1<=n<=9:raise ValueError('sandwich row n must be in 1..9')
    item=classify((n,n-1,1))
    assert item['direct_pair_merges'][0]['result']==[n,n]
    assert item['sum']==2*n
    item['n']=n
    item['decimal_label']=100*n+10*(n-1)+1
    return item


def decimal_records():
    return [classify((a,b,c)) for a in range(1,10) for b in range(10) for c in range(10)]


def summary(rows):
    cnt=Counter()
    for row in rows:
        r=row['division_by_three']['remainder']
        cnt[f'remainder_{r}']+=1
        cnt[f'external_add_{row["minimum_external_addition"]["added_units"]}']+=1
        cnt['direct_equal_pair']+=row['direct_equal_pair_possible']
        cnt['direct_equal_tail']+=row['direct_equal_tail_fold']
        cnt['even_total']+=row['equal_pair_after_transfers_possible']
        cnt['both_three_equal_and_direct_tail']+=(r==0 and row['direct_equal_tail_fold'])
    cnt['total']=len(rows)
    return dict(sorted(cnt.items()))


def check_record_independent(row):
    a,b,c=row['input'];S=a+b+c
    assert row['sum']==S and row['digital_root']==digital_root(S)
    assert row['division_by_three']=={'quotient':S//3,'remainder':S%3}
    best=row['closed_nearest_integer_balance']
    t=best['target']; assert sum(t)==S and max(t)-min(t)<=1
    assert best['total_unit_transfers']==sum(abs(x-y) for x,y in zip((a,b,c),t))//2
    ext=row['minimum_external_addition'];added=(-S)%3
    assert ext['added_units']==added
    assert ext['target']==[(S+added)//3]*3
    assert row['three_equal_via_internal_transfers']==(S%3==0)
    ms=row['direct_pair_merges']
    assert all(sum(m['result'])==S for m in ms)
    assert ms[0]['result']==[a,b+c]
    assert row['direct_equal_pair_possible']==any(x==S-x for x in (a,b,c))
    assert row['direct_equal_tail_fold']==(a==b+c)
    assert row['equal_pair_after_transfers_possible']==(S%2==0)
    if S%2==0:
        pp=row['equal_pair_after_transfers']
        assert pp['target_pair']==[S//2]*2
        assert sum(pp['premerge_state'])==S
        assert pp['total_unit_transfers']==min(abs(x-S//2) for x in (a,b,c))
    else:assert row['equal_pair_after_transfers'] is None
    return True


def create_audit():
    rows=decimal_records();sands=[sandwich(n) for n in range(1,10)]
    assert len(rows)==900 and all(check_record_independent(row) for row in rows)
    expected={'total':900,'remainder_0':300,'remainder_1':300,'remainder_2':300,
              'external_add_0':300,'external_add_1':300,'external_add_2':300,
              'direct_equal_pair':126,'direct_equal_tail':54,'even_total':450,
              'both_three_equal_and_direct_tail':21}
    got=summary(rows)
    if got!=dict(sorted(expected.items())): raise AssertionError((got,expected))
    assert [x['digital_root'] for x in sands]==[2,4,6,8,1,3,5,7,9]
    assert all(x['direct_equal_tail_fold'] for x in sands)
    assert sum(x['three_equal_via_internal_transfers'] for x in sands)==3
    return {'schema':SCHEMA,
      'description':'Exhaustive exact arithmetic for three-digit integers 100..999, including 0-containing inputs',
      'operator_labels':{
        'INTERNAL_TRANSFER':'preserves sum and 3 slots',
        'NEAREST_CLOSED_INTEGER_BALANCE':'preserves sum and 3 slots, may remain unequal',
        'EXTERNAL_ADDITION':'increases total by minimum nonnegative amount',
        'MERGE_TWO_SLOTS':'preserves sum, reduces 3 slots to 2',
        'PREMERGE_INTERNAL_TRANSFER':'preserves sum before an equal pair merge',
      }, 'counts':got, 'sandwiches':sands, 'records':rows,
      'claims':{
       'three_exact_iff':'sum % 3 == 0 (with integer states and sum conservation)',
       'minimum_external_addition':'(-sum) % 3',
       'two_exact_direct_merge_iff':'a=b+c or b=a+c or c=a+b',
       'two_exact_transfer_and_merge_iff':'sum % 2 == 0',
       'nearest_closed_balance':'entries are floor(sum/3) or ceil(sum/3)',
       'sandwich_identity':'(n,n-1,1) -> (n,n), sum=2*n',
       'sandwich_three_equal_iff':'n % 3 == 0',
       'sandwich_root_cycle':'digital_root(2*n) gives 2,4,6,8,1,3,5,7,9 for n=1..9',
      },
      'corrections':['431 has S=8, hence requires +1 not +2',
                     'odd S cannot become two equal integer slots by folding alone',
                     'non-divisible by 3 does not imply external addition is mandatory',
                     'folded slot values are integer quantities and need not remain decimal digits']}


def digest(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def save(path, csvpath=None):
    payload=create_audit()
    obj={'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),
         'sha256':digest(payload),'payload':payload}
    Path(path).write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
    if csvpath is not None:
        with Path(csvpath).open('w',encoding='utf-8',newline='') as fh:
            writer=csv.writer(fh)
            writer.writerow(['number','a','b','c','sum','remainder_mod3','minimum_external_add',
                             'nearest_closed_balance','direct_tail_fold','direct_tail_equal',
                             'any_direct_equal_pair','can_equal_pair_after_transfers'])
            for r in payload['records']:
                a,b,c=r['input']
                writer.writerow([100*a+10*b+c,a,b,c,r['sum'],r['division_by_three']['remainder'],
                   r['minimum_external_addition']['added_units'],
                   ','.join(map(str,r['closed_nearest_integer_balance']['target'])),
                   ','.join(map(str,r['direct_pair_merges'][0]['result'])),int(r['direct_equal_tail_fold']),
                   int(r['direct_equal_pair_possible']),int(r['equal_pair_after_transfers_possible'])])
    return payload


def verify(path):
    obj=json.loads(Path(path).read_text(encoding='utf-8'))
    if obj['schema']!=SCHEMA or obj['sha256']!=digest(obj['payload']) or obj['payload']!=create_audit():
        raise AssertionError('v0.6 arithmetic audit tampered or mismatched')
    return {'status':'PASS','cases':900,'sandwiches':9,'counts':obj['payload']['counts']}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['run','verify','triple'])
    ap.add_argument('--out',type=Path,default=ROOT/'egor_integer_v06_audit.json')
    ap.add_argument('--csv',type=Path,default=ROOT/'egor_integer_v06_900.csv')
    ap.add_argument('--values',nargs=3,type=int)
    args=ap.parse_args()
    if args.command=='run':save(args.out,args.csv)
    if args.command=='triple':
        if args.values is None:ap.error('triple requires --values A B C')
        print(json.dumps(classify(args.values),indent=2))
    else:print(json.dumps(verify(args.out),indent=2))

if __name__=='__main__':main()
