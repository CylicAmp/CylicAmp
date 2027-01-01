#!/usr/bin/env python3
"""Egor v0.10: exact 3x3 grid, cyclic three-digit orbit, 37-digit ratios.

No numerical-fitting, no primality inference, no digital-root operation
on decimal fractions without an explicitly stated integer scaling.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
from fractions import Fraction
from decimal import Decimal, localcontext
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA = 'egor.orbit_matrix.v0.10'
GRID = ((1,2,1),(2,1,2),(1,2,1))
ORBIT = (121,112,211)


def dr(n:int)->int:
    if not isinstance(n,int) or n<0:raise ValueError('digital root accepts nonnegative integers only')
    return 0 if n==0 else 1+(n-1)%9


def grid_audit()->dict:
    m=GRID
    det=(m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
         -m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
         +m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
    m2=tuple(tuple(sum(m[i][k]*m[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    trace=sum(m[i][i] for i in range(3))
    trace2=sum(m2[i][i] for i in range(3))
    l2sum=(trace*trace-trace2)//2
    char=[1,-trace,l2sum,-det]
    assert char==[1,-3,-6,0]  # λ³-3λ²-6λ
    assert all(sum(m[i][j]*v[j] for j in range(3))==0 for i in range(3) for v in [(1,0,-1)])
    assert all(m[i][j]==m[j][i]==m[2-i][2-j] for i in range(3) for j in range(3))
    assert all(m[i][j]==m[j][2-i] for i in range(3) for j in range(3))
    return {'matrix':[list(row) for row in m], 'row_sums':[sum(row) for row in m],
            'column_sums':[sum(m[i][j] for i in range(3)) for j in range(3)],
            'diagonal_sums':[sum(m[i][i] for i in range(3)),sum(m[i][2-i] for i in range(3))],
            'total':sum(sum(row) for row in m),'total_digital_root':dr(sum(sum(row) for row in m)),
            'trace':trace,'trace_square':trace2,'determinant':det,'rank':2,
            'null_vector':[1,0,-1], 'characteristic_coefficients':char,
            'eigenvalue_exact':['0','(3+sqrt(33))/2','(3-sqrt(33))/2'],
            'eigenvalues_approx':[0.0,(3+33**0.5)/2,(3-33**0.5)/2],
            'symmetric_under_90_degree_rotations':True,'is_positive_semidefinite':False}


def rotate_right_digits(n:int)->int:
    s=str(n)
    if len(s)!=3 or any(c=='0' for c in s):
        raise ValueError('requires exactly three nonzero decimal digits')
    return int(s[-1]+s[:-1])


def make_cyclic_orbit(n:int)->list[int]:
    seen=[]
    x=n
    while x not in seen:
        seen.append(x)
        x=rotate_right_digits(x)
    assert x==n
    return seen


def long_division(a:int,b:int)->dict:
    if not (isinstance(a,int) and isinstance(b,int) and a>=0 and b>0):
        raise ValueError('nonnegative numerator and positive denominator needed')
    common=gcd(a,b)
    integer,rem=divmod(a,b)
    seen={}
    digits=[]
    while rem and rem not in seen:
        seen[rem]=len(digits)
        q,rem=divmod(rem*10,b)
        digits.append(str(q))
    start=seen[rem] if rem else len(digits)
    return {'numerator':a,'denominator':b,'exact_fraction':str(Fraction(a,b)),
            'integer_part':integer,'nonrepeating':''.join(digits[:start]),
            'repetend':''.join(digits[start:]) if rem else '',
            'repetend_length':len(digits)-start if rem else 0,
            'preperiod_length':start,'terminates':rem==0,'reduced_denominator':b//common}


def orbit_audit()->dict:
    order=make_cyclic_orbit(121)
    assert order==list(ORBIT)
    rows=[]
    for i,a in enumerate(order):
        b=order[(i+1)%len(order)]
        prod=a*b
        percent=Fraction(prod,100)
        rows.append({'left':a,'right':b,'addition':a+b,'sum_digital_root':dr(a+b),
                     'signed_difference':a-b,'abs_difference':abs(a-b),
                     'difference_is_multiple_of_9':(a-b)%9==0,
                     'product':prod,'product_digital_root':dr(prod),
                     'percent_product_fraction':str(percent),
                     'percent_product_two_decimal_places':f'{prod//100}.{prod%100:02d}',
                     'percent_cents_integer':prod,
                     'percent_cents_digital_root':dr(prod),
                     'left_over_right':long_division(a,b),
                     'right_over_left':long_division(b,a)})
    assert all(dr(a)==4 for a in order)
    assert all(r['sum_digital_root']==8 and r['product_digital_root']==7 for r in rows)
    assert sum(order)==444 and 444%37==0
    return {'cycle':order,'digit_sum_each':4,'cycle_total':sum(order),
            'cycle_total_digital_root':dr(sum(order)),'cycle_average':Fraction(sum(order),3).numerator,
            'cycle_total_divided_by_37':sum(order)//37,
            'macro_equilibrium_center':37*4,
            'macro_inward_transfers':[37*4-x for x in order],
            'macro_inward_transfer_total':sum(37*4-x for x in order),
            'general_three_rotation_sum_identity':'ABC+BCA+CAB=111*(A+B+C)=3*37*(A+B+C)',
            'pair_results':rows,
            'separate_from_symmetric_grid_rows':True,
            'decimal_digital_root_convention':'Reduce integer cents (percent x100), not unscaled real decimals'}


def alternating(last_digit:int, length:int)->str:
    if last_digit not in (1,2) or length<1:raise ValueError('requires last digit 1 or 2 and positive length')
    return ''.join(str(last_digit if i%2==0 else 3-last_digit) for i in range(length-1,-1,-1))


def alternating_audit(length:int=37)->dict:
    if length<1:raise ValueError('requires positive length')
    a=int(alternating(2,length)); b=int(alternating(1,length)); N=10**length
    assert a+b==(N-1)//3
    assert a-b==(N-(-1)**length)//11 * (1 if length%2 else -1)
    rows=[]
    for n in range(1,length+1):
        sa=alternating(2,n);sb=alternating(1,n)
        dsa=sum(map(int,sa)); dsb=sum(map(int,sb))
        rows.append({'length':n,'terminal_2':sa,'terminal_1':sb,
                     'digit_sum_2':dsa,'digit_sum_1':dsb,
                     'root_2':dr(dsa),'root_1':dr(dsb),
                     'sum_of_integers':str(int(sa)+int(sb)),
                     'root_of_integer_sum':dr(int(sa)+int(sb)),
                     'palindromes':sa==sa[::-1] and sb==sb[::-1]})
    with localcontext() as context:
        context.prec=length+35
        exact_ratio_decimal=format(Decimal(a)/Decimal(b),f'.{length+8}f')
        exact_reciprocal_decimal=format(Decimal(b)/Decimal(a),f'.{length+8}f')
    r={'length':length,'terminal_2':str(a),'terminal_1':str(b),
       'terminal2_digit_sum':sum(map(int,str(a))), 'terminal1_digit_sum':sum(map(int,str(b))),
       'terminal2_root':dr(sum(map(int,str(a)))), 'terminal1_root':dr(sum(map(int,str(b)))),
       'integer_sum':str(a+b),'integer_difference':str(a-b),
       'ratio_2_over_1':str(Fraction(a,b)), 'ratio_1_over_2':str(Fraction(b,a)),
       'ratio_2_over_1_decimal':exact_ratio_decimal,
       'ratio_1_over_2_decimal':exact_reciprocal_decimal,
       'mod_37':[a%37,b%37],'mod_999':[a%999,b%999],
       'rows':rows,
       'digital_root_cycle_terminal_2':[r['root_2'] for r in rows[:6]],
       'digital_root_cycle_terminal_1':[r['root_1'] for r in rows[:6]],
       'closed_forms_odd_n':{'A':'(7*10^n-4)/33','B':'(4*10^n-7)/33',
                             'A_div_B_minus_7_div_4':'33/(4*(4*10^n-7))',
                             '4_div_7_minus_B_div_A':'33/(7*(7*10^n-4))'},
       'odd_length_subsequence_limit_A_over_B':'7/4',
       'odd_length_subsequence_limit_B_over_A':'4/7',
       'even_length_ratio_A_over_B':'4/7','even_length_ratio_B_over_A':'7/4',
       'whole_length_sequence_ratio_limit_exists':False}
    if length%2:
        assert a==(7*N-4)//33 and b==(4*N-7)//33
        assert Fraction(a,b)-Fraction(7,4)==Fraction(33,4*(4*N-7))
        assert Fraction(4,7)-Fraction(b,a)==Fraction(33,7*(7*N-4))
    else:
        assert Fraction(a,b)==Fraction(4,7) and Fraction(b,a)==Fraction(7,4)
    return r


def make_audit(length:int=37)->dict:
    orbit=orbit_audit()
    return {'schema':SCHEMA,'grid':grid_audit(),'orbit':orbit,'alternating':alternating_audit(length),
            'seed_ratios':{'1_over_21':long_division(1,21),'12_over_21':long_division(12,21),
                           '112_over_211':long_division(112,211), '121_over_211':long_division(121,211)},
            'corrections':{
              'matrix_eigenvalues':['(3+sqrt(33))/2','(3-sqrt(33))/2','0'],
              '112_over_211_repetend_length':30,'121_over_211_repetend_length':30,
              'finite_37_digit_ratio_equals_seven_four':False,
              'grid_rows_are_not_rotational_orbit':True},
            'verified':['Three-digit cyclic orbit sum divisible by 37','Odd-length alternating closed forms',
                        '37-digit alternating branches have modulo-999 residues 2 and 1',
                        'Digit root periods and exact pair arithmetic',
                        'Even-length ratios differ from odd-length ratios; no full-sequence limit'],
            'undefined':['User-specific operator mapping these arithmetic findings to other conjectures']}


def digest(payload:dict)->str:
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def write_audit(path:Path,length:int=37)->dict:
    payload=make_audit(length)
    obj={'schema':SCHEMA,'sha256':digest(payload),'payload':payload}
    Path(path).write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
    return obj


def verify_audit(path:Path,length:int=37)->dict:
    record=json.loads(Path(path).read_text(encoding='utf-8'))
    expected=make_audit(length)
    assert record['schema']==SCHEMA and record['payload']==expected and record['sha256']==digest(expected)
    return {'status':'PASS','length':length,'orbit_states':len(expected['orbit']['cycle']),
            'matrix_determinant':expected['grid']['determinant'],
            'decimal_repetend_211':expected['seed_ratios']['112_over_211']['repetend_length']}


def write_tables(folder:Path,length:int=37)->None:
    folder=Path(folder)
    with (folder/'egor_v10_growth_37.csv').open('w',newline='') as f:
        rows=alternating_audit(length)['rows'];w=csv.DictWriter(f,rows[0].keys());w.writeheader();w.writerows(rows)
    with (folder/'egor_v10_orbit_pairs.csv').open('w',newline='') as f:
        rows=orbit_audit()['pair_results']
        columns=['left','right','addition','sum_digital_root','signed_difference','product','product_digital_root',
                 'percent_product_two_decimal_places','percent_cents_digital_root']
        w=csv.DictWriter(f,columns);w.writeheader();w.writerows({k:r[k] for k in columns} for r in rows)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('operation',choices=['run','verify','pair','matrix','orbit'],nargs='?',default='run')
    ap.add_argument('--length',type=int,default=37)
    ap.add_argument('--json',type=Path,default=ROOT/'egor_orbit_matrix_v10_audit.json')
    ap.add_argument('--a',type=int,default=121)
    ap.add_argument('--b',type=int,default=112)
    args=ap.parse_args()
    if args.operation=='run':
        write_audit(args.json,args.length);write_tables(args.json.parent,args.length)
        print(json.dumps(verify_audit(args.json,args.length),indent=2))
    elif args.operation=='verify':print(json.dumps(verify_audit(args.json,args.length),indent=2))
    elif args.operation=='matrix':print(json.dumps(grid_audit(),indent=2))
    elif args.operation=='orbit':print(json.dumps(orbit_audit(),indent=2))
    else:
        print(json.dumps({'a':args.a,'b':args.b,'a_over_b':long_division(args.a,args.b),
                          'b_over_a':long_division(args.b,args.a), 'percent_product_fraction':str(Fraction(args.a*args.b,100))},indent=2))

if __name__=='__main__':main()
