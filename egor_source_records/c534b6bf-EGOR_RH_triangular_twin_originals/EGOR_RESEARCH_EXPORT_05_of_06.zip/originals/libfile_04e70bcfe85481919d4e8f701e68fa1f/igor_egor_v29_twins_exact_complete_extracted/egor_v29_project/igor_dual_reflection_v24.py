#!/usr/bin/env python3
"""Igor v0.24: block swap, whole-word reversal, and exact orbit classification.

Mathematical scope: two NONEMPTY contiguous blocks of a word. The vertical
bar is retained as state. A word with exactly one '2' and other digits '1'
forms the one-marker state universe U_L. S and R are commuting involutions.
External originality is not inferred from proof or exhaustive checks.
"""
from __future__ import annotations
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path

USER_ROWS = (
    ('2|111', '111|2', '1112', '2111', 'swap'),
    ('21|11', '11|21', '1121', '1211', 'reverse'),
    ('211|1', '1|112', '1211', '1121', 'swap'),
)


def parse(s):
    if not isinstance(s,str) or s.count('|') != 1:
        raise ValueError('require exactly one two-block delimiter')
    a,b=s.split('|')
    if not a or not b or any(ch not in '123456789' for ch in a+b):
        raise ValueError('both blocks must be nonempty digits 1..9')
    return a,b


def tagged(a):
    return '|'.join(a)


def flat(a):
    return ''.join(a)


def swap(a):
    x,y=a
    return y,x


def reflect(a):
    """Full string reflection, including reversal of each internal block."""
    x,y=a
    return y[::-1],x[::-1]


def swap_reflect(a):
    return swap(reflect(a))


def transformations(a):
    return {'I':a,'S':swap(a),'R':reflect(a),'SR':swap_reflect(a)}


def state_universe(length):
    if length<2:raise ValueError('length >= 2')
    states=set()
    for p in range(length):
        w='1'*p+'2'+'1'*(length-p-1)
        for c in range(1,length):
            states.add((w[:c],w[c:]))
    assert len(states)==length*(length-1)
    return states


def group_orbits(length):
    remaining=state_universe(length)
    result=[]
    while remaining:
        a=min(remaining)
        orbit=frozenset(transformations(a).values())
        if not orbit<=remaining:
            raise AssertionError('group orbit escapes universe or overlaps')
        remaining.difference_update(orbit)
        result.append(tuple(sorted(orbit)))
    return sorted(result, key=lambda o:(len(o), o))


def predicted_counts(length):
    if length < 2:raise ValueError('length >= 2')
    total=length*(length-1)
    t_fixed=length if length%2==0 else length-1
    two=t_fixed//2
    four=(total-t_fixed)//4
    return {'length':length,'states':total,'fixed_S':0,'fixed_R':0,
            'fixed_SR':t_fixed,'two_state_orbits':two,
            'four_state_orbits':four,'total_orbits':length*length//4}


def check_user_rows():
    result=[]
    for idx,(source,other,expected_first,expected_second,action) in enumerate(USER_ROWS,1):
        left,right=parse(source),parse(other)
        first=flat(swap(left))
        observed_right=flat(swap(right) if action=='swap' else reflect(right))
        mirror=flat(swap_reflect(left))
        assert first==expected_first
        assert observed_right==expected_second
        assert mirror==expected_second
        assert mirror==first[::-1]
        assert sum(map(int,first))==sum(map(int,observed_right))==5
        result.append({'row':idx,'left_input':source,'right_input':other,
                       'left_operator':'S','right_operator':action.upper(),
                       'output_left':first,'output_right':observed_right,
                       'right_relation_to_left':
                       [name for name,output in transformations(left).items() if output==right],
                       'digit_sum':5,'right_is_mirror':True})
    return result


def check_all_labels(max_length=11):
    summary=[]
    for L in range(2,max_length+1):
        states=state_universe(L)
        for a in states:
            assert swap(swap(a))==a
            assert reflect(reflect(a))==a
            assert swap(reflect(a))==reflect(swap(a))
            assert sum(int(x) for x in flat(a))==L+1
        orbits=group_orbits(L)
        counts=Counter(map(len,orbits))
        expected=predicted_counts(L)
        assert counts[2]==expected['two_state_orbits']
        assert counts[4]==expected['four_state_orbits']
        assert sum(map(len,orbits))==L*(L-1)
        assert len(orbits)==expected['total_orbits']
        assert sum(1 for a in states if swap_reflect(a)==a)==expected['fixed_SR']
        assert all(swap(a)!=a and reflect(a)!=a for a in states)
        summary.append(dict(expected,exhaustively_verified=True))
    return summary


def run_audit(max_length=11):
    rows=check_user_rows()
    sizes=check_all_labels(max_length)
    example=[{'members':[tagged(s) for s in orbit], 'size':len(orbit)}
             for orbit in group_orbits(4)]
    assert sorted(x['size'] for x in example)==[2,2,4,4]
    user_and_output_seen={parse(s) for row in USER_ROWS for s in row[:2]}
    for row in USER_ROWS:
        a=parse(row[0]);user_and_output_seen.update(transformations(a).values())
    missing=sorted(state_universe(4)-user_and_output_seen)
    assert {tagged(s) for s in missing}=={'1|121','121|1'}
    return {
      'schema':'igor.dual_reflection.v24','status':'PASS',
      'source':'user supplied three paired block expressions',
      'row_checks':rows,'four_slot_orbits':example,
      'four_slot_total_annotated_states':12,'four_slot_orbits_count':4,
      'two_missing_from_three_source_orbits':sorted(tagged(s) for s in missing),
      'sizes':sizes,'general_formula':'floor(length*length / 4)',
      'size_two_formula':'floor(length / 2)',
      'group_relations':['S^2=I','R^2=I','S R=R S'],
      'established_group_theory_not_world_first':True,
      'novelty':{'internal':'NEW_TO_EGOR','external':'NOT_ESTABLISHED',
                 'mathematical_method':'BURNSIDE_LEMMA / KLEIN_FOUR_ACTION'},
      'incomplete_user_transform':'No one uniform operation on all right-hand supplied strings: S,R,S are needed',
      'tested_max_length':max_length}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--max-length',type=int,default=11)
    p.add_argument('--output',type=Path,default=Path('igor_dual_reflection_v24_audit.json'))
    p.add_argument('--csv',type=Path,default=Path('igor_dual_reflection_v24_orbits.csv'))
    args=p.parse_args()
    if not 2<=args.max_length<=30:p.error('--max-length must be 2..30')
    audit=run_audit(args.max_length)
    audit['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(audit,sort_keys=True,indent=2)+'\n')
    with args.csv.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=[*audit['sizes'][0].keys()])
        writer.writeheader();writer.writerows(audit['sizes'])
    print(json.dumps({'status':audit['status'],'max_length':args.max_length,
                      '4slot_orbits':audit['four_slot_orbits_count'],
                      'formula':audit['general_formula']}))

if __name__=='__main__':main()
