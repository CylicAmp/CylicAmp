#!/usr/bin/env python3
"""Igor v0.23: typed level/capture formalization and exhaustive checks.

The annotation 1,111(2)@p is DEFINED here as:
    level_label = 1 (metadata, NOT a digit of the payload)
    payload_ones = '111' (three numeric ones)
    captured = 2 (an ORIGINAL digit, removed from the payload)
    p = original zero-based position of the captured digit.

No claim is made that this is the sole intended interpretation of the user's
unindexed notation.  Notation without @p loses position information.
"""
from __future__ import annotations
import argparse, csv, hashlib, itertools, json, re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Tuple

@dataclass(frozen=True)
class Capture:
    level: int
    ones: str
    digit: int
    original_position: int

    def encode(self):
        return f'{self.level},{self.ones}({self.digit})@{self.original_position}'

    def unpack(self):
        if self.level < 1 or not self.ones or any(ch != '1' for ch in self.ones) or self.digit != 2:
            raise ValueError('incompatible hierarchy or capture payload')
        if not 0 <= self.original_position <= len(self.ones):
            raise ValueError('invalid zero-based capture position')
        digits=[1]*len(self.ones)
        digits.insert(self.original_position,self.digit)
        return tuple(digits)

def dr(n: int) -> int:
    if n < 0: raise ValueError('nonnegative digit mass required')
    return 0 if n == 0 else 1+(n-1)%9

def word(s):
    out=tuple(int(x) for x in s)
    if not out or any(x not in range(1,10) for x in out):
        raise ValueError('digits must be 1..9, at least one digit')
    return out

def rotate(w,k=1):
    w=word(w)
    k%=len(w)
    return w[k:]+w[:k]

def all_flat_rotations(w):
    w=word(w)
    return {rotate(w,k) for k in range(len(w))}

def split_at(w,cut):
    w=word(w)
    if not 0<cut<len(w):raise ValueError('cut must be strictly inside word')
    return (w[:cut],w[cut:])

def swap_levels(blocks):
    a,b=blocks
    return (b,a)

def flatten(blocks):
    return tuple(x for block in blocks for x in block)

def partition_by_mask(w, mask):
    """Every one-bit denotes a level boundary AFTER that slot.

    There are exactly 2^(L-1) such contiguous hierarchies for L slots.
    """
    w=word(w)
    if not isinstance(mask,int) or not 0<=mask<1<<(len(w)-1):
        raise ValueError('boundary mask outside 0..2^(L-1)-1')
    starts=[0]+[i+1 for i in range(len(w)-1) if mask&(1<<i)]
    ends=starts[1:]+[len(w)]
    return tuple(w[i:j] for i,j in zip(starts,ends))


def hierarchical_state_count(length):
    if length<1:raise ValueError('length must be >=1')
    return length*(1<<(length-1))

def capture(w, level=1):
    w=word(w)
    if w.count(2)!=1 or any(x not in (1,2) for x in w):
        raise ValueError('capture currently defined for one 2 and remaining ones')
    return Capture(level,'1'*(len(w)-1),2,w.index(2))

def parse_capture(s):
    m=re.fullmatch(r'([1-9][0-9]*),(1+)\(2\)@([0-9]+)',s)
    if m is None:raise ValueError('require explicit level,payload,capture@position')
    c=Capture(int(m[1]),m[2],2,int(m[3]))
    c.unpack()
    return c

def flat_break_rule(w,threshold=5):
    """Explicit user-chosen level trigger, not a theorem forced by rotation."""
    w=word(w)
    if sum(w)==threshold and len(w)==4 and w.count(2)==1 and w.count(1)==3:
        return capture(w)
    return None

def prove_cut_equivalence(alphabet=range(1,10),max_length=5):
    checks=0
    for length in range(2,max_length+1):
        for w in itertools.product(alphabet, repeat=length):
            for cut in range(1,length):
                blocks=split_at(w,cut)
                after=flatten(swap_levels(blocks))
                assert after==rotate(w,cut)
                assert sum(after)==sum(w)
                assert dr(sum(after))==dr(sum(w))
                checks+=1
    return checks

def run_audit(max_length=5):
    orbit_4=sorted(''.join(map(str,w)) for w in all_flat_rotations((2,1,1,1)))
    assert orbit_4==['1112','1121','1211','2111']
    traces=[]
    for cut in (1,2,3):
        b=split_at((2,1,1,1),cut)
        traces.append({'cut':cut,'before':'|'.join(''.join(map(str,x)) for x in b),
                       'after':'|'.join(''.join(map(str,x)) for x in swap_levels(b)),
                       'after_flat':''.join(map(str,flatten(swap_levels(b))))})
    assert {r['after_flat'] for r in traces}==set(orbit_4)-{'2111'}
    captures=[]
    for w in sorted(all_flat_rotations((2,1,1,1))):
        c=capture(w)
        assert parse_capture(c.encode()).unpack()==w
        captures.append({'source':''.join(map(str,w)), 'capture':c.encode(), 'sum':sum(w),'root':dr(sum(w))})
    assert len({c['capture'] for c in captures})==4
    assert len({c['capture'].split('@')[0] for c in captures})==1
    checks=prove_cut_equivalence(max_length=max_length)
    # Exactly 3 nonempty consecutive 2-level cuts per 4-digit word, and four flat states.
    hierarchical_states=len(all_flat_rotations((2,1,1,1)))*3
    all_partitions={(w,mask) for w in all_flat_rotations((2,1,1,1)) for mask in range(8)}
    assert len(all_partitions)==hierarchical_state_count(4)==32
    assert all(flatten(partition_by_mask(w,mask))==w for w,mask in all_partitions)
    assert hierarchical_states==12
    # Counts of level swap pairs: 12 tagged states paired by the fixed-point-free involution.
    group_states={(w,cut) for w in all_flat_rotations((2,1,1,1)) for cut in (1,2,3)}
    def move(state):
        w,cut=state
        swapped=flatten(swap_levels(split_at(w,cut)))
        return swapped,len(w)-cut
    assert all(move(move(a))==a for a in group_states)
    assert all(move(a)!=a for a in group_states)
    assert {move(a) for a in group_states}==group_states
    assert len({frozenset((a,move(a))) for a in group_states})==6
    return {
      'schema':'igor.hierarchy.v23',
      'status':'PASS',
      'orbit_2111':orbit_4,
      'three_slot_orbit':['211','121','112'],
      'three_slot_sum':4,'four_slot_sum':5,
      'flat_permutation_invariant':True,
      'level_swap_equivalent_to_variable_flat_rotation':True,
      'word_family_4_flat_states':4,
      'word_family_4_with_two_level_cut_tag':hierarchical_states,
      'two_level_swap_orbits':6,
      'all_contiguous_level_states_4':len(all_partitions),
      'all_partition_state_count_formula':'L * 2^(L-1), for one unique 2 and L-1 ones',
      'cut_branches':traces,
      'capture_examples':captures,
      'capture_unindexed_ambiguous':True,
      'level_label_counts_toward_mass':False,
      'user_defined_trigger':{'sum_threshold':5,'digit_shape':'one 2 and three 1s','forced_by_arithmetic':False},
      'full_alphabet_cut_equivalence_checks':checks,
      'max_exhaustive_length':max_length,
      'evidence':[
        {'claim':'AX37','math_grade':'PROVED','internal_novelty':'KNOWN_PROPERTY','public_originality':'ESTABLISHED_PERMUTATION_INVARIANCE'},
        {'claim':'AX38','math_grade':'USER_DEFINED_OPERATOR','internal_novelty':'NEW_TO_EGOR','public_originality':'UNDETERMINED'},
        {'claim':'AX39','math_grade':'FORMALIZED_WITH_DISAMBIGUATION','internal_novelty':'NEW_TO_EGOR','public_originality':'UNDETERMINED'},
        {'claim':'AX40','math_grade':'PROVED_CONDITIONAL_ON_DEFINED_SPLIT','internal_novelty':'NEW_TO_EGOR','public_originality':'STANDARD_CYCLIC_SHIFT_ALGEBRA'},
        {'claim':'literal 1,111(2) numeric unit sum 5','math_grade':'REJECTED','counterexample':'1+1+1+1+2=6'},
        {'claim':'unindexed capture exactly reconstructs source','math_grade':'REJECTED','counterexample':'2111 and 1112 map to same unindexed 1,111(2)'},
        {'claim':'0/9/1 reset dynamics','math_grade':'UNDEFINED','missing':'explicit state transition and its interaction with level tree'}
      ],
      'no_world_first_claims':True
    }

def main():
    p=argparse.ArgumentParser();p.add_argument('--max-length',type=int,default=5);p.add_argument('--output',default='igor_v23_audit.json');p.add_argument('--csv',default='igor_v23_capture_examples.csv')
    args=p.parse_args()
    if not 2<=args.max_length<=6:p.error('max-length must be between 2 and 6')
    report=run_audit(args.max_length)
    report['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    Path(args.output).write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    with open(args.csv,'w',newline='') as f:
        out=csv.DictWriter(f,['source','capture','sum','root']);out.writeheader();out.writerows(report['capture_examples'])
    print(json.dumps({k:report[k] for k in ('status','full_alphabet_cut_equivalence_checks','word_family_4_with_two_level_cut_tag','two_level_swap_orbits','capture_unindexed_ambiguous')},indent=2))

if __name__=='__main__':main()
