#!/usr/bin/env python3
"""Genesis three-slot row advancement / rolling-window audit.

Evidence: user-supplied 123 -> 234 -> 345 -> 456, diagonal paths in video.
The illustrated sequence has TWO agreeing possible generators:
 * simultaneous increment of all three slots;
 * rolling length-3 windows of the stream 123456.
They are equivalent on consecutive arithmetic progressions but not generally.
No wraparound operation is inferred from the video.
"""
from __future__ import annotations
import argparse
import json
from fractions import Fraction
from pathlib import Path


def as_triple(x):
    if isinstance(x, str):
        if len(x) != 3 or not x.isascii() or not x.isdigit():
            raise ValueError('expected exactly 3 ASCII decimal digits')
        x = tuple(map(int,x))
    else:
        x = tuple(x)
    if len(x) != 3 or any(type(v) is not int for v in x):
        raise ValueError('expected 3 integers')
    return x


def advance(state, *, increment=1, mode='integer'):
    """Parallel slot translation. Modes: integer (no wrap), base10, positive9."""
    state = as_triple(state)
    if type(increment) is not int:
        raise ValueError('increment must be an integer')
    if mode == 'integer':
        return tuple(x+increment for x in state)
    if mode == 'base10':
        if any(not 0 <= x <= 9 for x in state):
            raise ValueError('base10 input requires digits 0..9')
        return tuple((x+increment)%10 for x in state)
    if mode == 'positive9':
        if any(not 1 <= x <= 9 for x in state):
            raise ValueError('positive9 input requires digits 1..9')
        return tuple(1+(x-1+increment)%9 for x in state)
    raise ValueError('unknown mode')


def grid(state, rows=4, *, increment=1, mode='integer'):
    if type(rows) is not int or rows < 1:
        raise ValueError('rows must be a positive integer')
    curr=as_triple(state)
    out=[]
    for _ in range(rows):
        out.append(list(curr))
        curr=advance(curr,increment=increment,mode=mode)
    return out


def sliding_windows(stream, width=3):
    """No digits invented: use supplied stream to produce rolling windows."""
    if not stream or not stream.isascii() or not stream.isdigit():
        raise ValueError('stream requires ASCII decimal digits')
    if type(width) is not int or width < 1 or width > len(stream):
        raise ValueError('bad width')
    return [[int(c) for c in stream[i:i+width]] for i in range(len(stream)-width+1)]


def roll_with_known_next(state, next_digit):
    a,b,c=as_triple(state)
    if type(next_digit) is not int or not 0 <= next_digit <= 9:
        raise ValueError('next_digit must be an explicitly supplied base-10 digit')
    return (b,c,next_digit)


def difference_diagonals(rows):
    """Record NE-SW diagonals (same r+c) with coordinates and values."""
    if not rows or len(set(map(len,rows))) != 1:
        raise ValueError('rectangular nonempty grid required')
    return [{'index':s,'cells':[[r,c,rows[r][c]] for r in range(len(rows)) for c in range(len(rows[0])) if r+c==s]}
        for s in range(len(rows)+len(rows[0])-1)]


def rank_q(matrix):
    """Exact Gaussian elimination over the rationals."""
    a=[[Fraction(x) for x in row] for row in matrix]
    if not a or len(set(map(len,a))) != 1:
        raise ValueError('nonempty rectangular matrix required')
    m,n=len(a),len(a[0]); rank=0
    for j in range(n):
        pivot=next((i for i in range(rank,m) if a[i][j]!=0),None)
        if pivot is None:
            continue
        a[rank],a[pivot]=a[pivot],a[rank]
        scale=a[rank][j]
        a[rank]=[v/scale for v in a[rank]]
        for i in range(m):
            if i!=rank and a[i][j]!=0:
                mult=a[i][j]
                a[i]=[v-mult*w for v,w in zip(a[i],a[rank])]
        rank+=1
        if rank==m:break
    return rank


def gram_columns(matrix):
    return [[sum(row[i]*row[j] for row in matrix) for j in range(len(matrix[0]))]
            for i in range(len(matrix[0]))]


def audit(state='123', rows=4, increment=1):
    data=grid(state,rows,increment=increment)
    adjacent=sum(1 for r in range(len(data)-1) for c in range(3)
                 if data[r+1][c]-data[r][c]==increment)
    diagonals=difference_diagonals(data)
    diagonal_invariants={d['index']:len({v for _,_,v in d['cells']})==1 for d in diagonals}
    result={
        'schema_version':1,
        'name':'Genesis Three-Number Parallel Rotation and Diagonal Trace',
        'status':'FINITE_ARITHMETIC_VERIFIED; WRAP_UNDEFINED',
        'input':{'triple':list(as_triple(state)),'rows':rows,'increment':increment},
        'parallel_grid':data,
        'row_sums':[sum(r) for r in data],
        'column_sums':[sum(r[c] for r in data) for c in range(3)],
        'whole_sum':sum(map(sum,data)),
        'rowwise_parallel_differences_verified':adjacent==3*(rows-1),
        'diagonals':diagonals,
        'all_ne_sw_diagonals_constant':all(diagonal_invariants.values()),
        'exact_matrix_rank':rank_q(data),
        'column_gram':gram_columns(data),
        'rotation_distinction':{
            'parallel_advancement':'Every position gets same integer offset; sum rises by 3 times increment each row.',
            'rolling_window':'Leftmost digit discarded, next stream digit supplied; no rule invents the future digit.',
            'equivalent_for_consecutive_start_123':'123 -> 234 -> 345 -> 456 coincides for supplied stream 123456.',
            'discriminator':'For arbitrary 735, parallel +1 -> 846; rolling -> 35? unless next digit is specified.',
            'wrap_options':['integer (no wrap)','base10 (9 -> 0)','positive9 (9 -> 1)'],
            'wrap_selected_from_user_evidence':'not defined',
        }
    }
    # Attach the exact arithmetic from the existing unit-transfer engine.
    if all(0 <= digit <= 9 for row in data for digit in row):
        from genesis_three_number_engine import target_balanced, transfer
        balanced = [list(target_balanced(tuple(row))) for row in data]
        result['balance_track'] = balanced
        result['balance_commutes_with_parallel_increment'] = all(
            tuple(balanced[i+1]) == advance(tuple(balanced[i]),increment=increment)
            for i in range(rows-1))
        if all(row[2] > 0 and row[0] < 9 for row in data):
            result['right_to_left_one_unit_transfer'] = [
                list(transfer(tuple(row),2,0)) for row in data]
            result['one_unit_transfer_hits_balance'] = (
                result['right_to_left_one_unit_transfer'] == balanced)
    if state=='123' and rows==4 and increment==1:
        assert data == [[1,2,3],[2,3,4],[3,4,5],[4,5,6]]
        assert result['row_sums']==[6,9,12,15]
        assert result['column_sums']==[10,14,18]
        assert result['whole_sum']==42
        assert result['all_ne_sw_diagonals_constant']
        assert result['exact_matrix_rank']==2
        assert result['column_gram']==[[30,40,50],[40,54,68],[50,68,86]]
        assert sliding_windows('123456')==data
        assert result['balance_track']==[[2,2,2],[3,3,3],[4,4,4],[5,5,5]]
        assert result['balance_commutes_with_parallel_increment']
        assert result['one_unit_transfer_hits_balance']
    return result


def main():
    p=argparse.ArgumentParser()
    p.add_argument('triple',nargs='?',default='123')
    p.add_argument('--rows',type=int,default=4)
    p.add_argument('--increment',type=int,default=1)
    p.add_argument('--json',default='genesis_three_number_rotation.json')
    args=p.parse_args()
    out=audit(args.triple,args.rows,args.increment)
    Path(args.json).write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print(json.dumps({k:out[k] for k in ['parallel_grid','row_sums','column_sums','whole_sum','exact_matrix_rank','all_ne_sw_diagonals_constant']},indent=2))

if __name__=='__main__': main()
