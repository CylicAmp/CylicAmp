#!/usr/bin/env python3
"""Egor v0.8 digit-pair reversal / exact rational arithmetic.

Arithmetic values are exact. Percentage and remainder have distinct operators.
Digital roots are defined on nonnegative integers (zero maps to zero).
Repeated digits (AA, BB), reversed numbers (AB, BA) and all permitted
pairwise operations are typed so numerical identities are never confused
with modular equivalences.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from itertools import product

SCHEMA='egor.digit_pairs.v0.8'
ROOT=Path(__file__).resolve().parent


def dr(n:int)->int:
    if type(n) is not int or n < 0: raise ValueError('Digital root requires a nonnegative integer')
    return 0 if n==0 else (n-1)%9+1


def rational(f:Fraction)->dict:
    with localcontext() as ctx:
        ctx.prec=40
        d=Decimal(f.numerator)/Decimal(f.denominator)
        preview=format(d,'.15g')
    return {'numerator':f.numerator,'denominator':f.denominator,
            'exact':str(f.numerator) if f.denominator==1 else f'{f.numerator}/{f.denominator}',
            'decimal_preview':preview}


def percent(p: int, of: int) -> Fraction:
    return Fraction(p*of,100)


def analyze(a: int,b: int)->dict:
    if any(type(d) is not int or d<1 or d>9 for d in (a,b)):
        raise ValueError('Digits must be in 1..9; zero behavior is separate from 1..9 rotation')
    ab=10*a+b;ba=10*b+a;aa=11*a;bb=11*b
    additions={'AB_plus_B':ab+b,'BA_plus_A':ba+a,
               'AB_plus_A':ab+a,'BA_plus_B':ba+b}
    divs={'AB_div_B':(ab,b),'B_div_AB':(b,ab),
          'AB_div_A':(ab,a),'A_div_AB':(a,ab),
          'A_div_B':(a,b),'B_div_A':(b,a),
          'BA_div_A':(ba,a),'A_div_BA':(a,ba),
          'BA_div_B':(ba,b),'B_div_BA':(b,ba),
          'AB_div_BA':(ab,ba),'BA_div_AB':(ba,ab),
          'AA_div_BB':(aa,bb),'BB_div_AA':(bb,aa)}
    pcts={'A_percent_of_BA':percent(a,ba),
          'B_percent_of_AB':percent(b,ab),
          'A_percent_of_AB':percent(a,ab),
          'B_percent_of_BA':percent(b,ba),
          'AB_percent_of_BA':percent(ab,ba),
          'BA_percent_of_AB':percent(ba,ab),
          'AA_percent_of_BB':percent(aa,bb),
          'BB_percent_of_AA':percent(bb,aa)}
    return {'a':a,'b':b,
            'labels':{'AB':f'{a}{b}','BA':f'{b}{a}','AA':f'{a}{a}','BB':f'{b}{b}'},
            'numbers':{'A':a,'B':b,'AB':ab,'BA':ba,'AA':aa,'BB':bb},
            'addition':additions,
            'division_exact':{k:rational(Fraction(x,y)) for k,(x,y) in divs.items()},
            'percentage_of_exact':{k:rational(v) for k,v in pcts.items()},
            'subtraction':{'AB_minus_BA':ab-ba,'BA_minus_AB':ba-ab},
            'digital_roots':{'A':dr(a),'B':dr(b),'AB':dr(ab),'BA':dr(ba),
                             'AB_plus_BA':dr(ab+ba),'AB_times_BA':dr(ab*ba),
                             'all_direct_additions':{k:dr(v) for k,v in additions.items()}},
            'invariants':{'sum':ab+ba,'expected_sum':11*(a+b),
                          'difference':ab-ba,'expected_difference':9*(a-b),
                          'sum_of_digits':a+b,
                          'sum_is_99':ab+ba==99,
                          'reverse_sum_multiple_11':(ab+ba)%11==0,
                          'reverse_diff_multiple_9':(ab-ba)%9==0,
                          'repeated_digit_ratio_same_as_single':Fraction(aa,bb)==Fraction(a,b),
                          'root_same_ab_and_ba':dr(ab)==dr(ba)}}


def rotations_cycle()->list[dict]:
    """Exactly the six outputs from the previous v0.7 mixing module."""
    return [{'n':n,'reverse':int(str(n)[::-1]),'root':dr(n),
             'complement':99-n} for n in (27,36,45,54,63,72)]


def examples()->dict:
    return {'running_sums_7_7_11_11':[7,14,25,36],
            'running_sums_5_2_2':[5,7,9],
            'input_2_plus_27':{'value':29,'digital_root':dr(29)},
            'input_6_plus_36':{'value':42,'digital_root':dr(42)},
            'input_10_plus_45':{'value':55,'digital_root':dr(55)},
            'input_63_plus_6':{'value':69,'digital_root':dr(69)},
            'input_72_plus_2':74,
            'input_27_plus_2':29,
            'input_72_div_2':rational(Fraction(72,2)),
            'input_2_div_72':rational(Fraction(2,72)),
            'input_2_div_7':rational(Fraction(2,7)),
            'two_percent_of_72':rational(percent(2,72)),
            'two_modulo_72':2%72,
            'input_75_minus_25':50,
            'input_25_minus_75':-50,
            'input_minus_50_plus_45':-5,
            'input_45_minus_50':-5,
            'input_50_minus_45':5,
            'input_half_div_9':rational(Fraction(1,18)),
            'input_55_div_44':rational(Fraction(55,44)),
            'input_44_div_55':rational(Fraction(44,55)),
            'input_4_div_5':rational(Fraction(4,5)),
            'signed_negative_five_mod9':(-5)%9,
            'absolute_digit_root_of_minus_five':dr(abs(-5))}


def all_states()->list[dict]:
    out=[analyze(a,b) for a,b in product(range(1,10),repeat=2)]
    assert len(out)==81
    assert all(r['invariants']['reverse_sum_multiple_11'] and r['invariants']['reverse_diff_multiple_9'] for r in out)
    assert sum(r['invariants']['sum_is_99'] for r in out)==8
    return out


def build_audit()->dict:
    states=all_states()
    six=rotations_cycle()
    assert [r['n'] for r in six]==list(range(27,73,9))
    assert all(r['root']==9 and r['complement']==r['reverse'] for r in six)
    return {'schema':SCHEMA,'scope':'two digit positions, digits 1..9, exact rational arithmetic',
            'pair_27':analyze(2,7),'pair_45':analyze(4,5),
            'all_81_ordered_digit_pairs':states,
            'six_output_fold_cycle':six,'quoted_calculations_corrected':examples(),
            'theorems':{
             'reverse_sum':'AB+BA=11(a+b)',
             'reverse_difference':'AB-BA=9(a-b)',
             'equal_nine_digits':'a+b=9 ==> AB+BA=99, DR(AB)=DR(BA)=9',
             'percent_symmetry':'x% of y = y% of x = xy/100',
             'repeated_ratio':'AA/BB=(11a)/(11b)=a/b for b!=0',
             'digital_root_addition':'DR(m+n) = DR(DR(m)+DR(n)) for m,n>=0 except zero convention handled by DR(0)=0',
             'percentage_vs_remainder':'2% of 72=1.44 but 2 modulo 72=2',
             'negative_sign':'DR(-5) not defined; residue (-5)%9=4, DR(abs(-5))=5'},
            'counts':{'pairs':81,'ordered_nine_sum_pairs':8,'v07_fold_outputs':6,
                       'direct_additions_per_pair':4,'division_options_per_pair':14,
                       'percentage_options_per_pair':8}}


def digest(payload:dict)->str:
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def save(root=ROOT):
    payload=build_audit()
    envelope={'schema':SCHEMA,'sha256':digest(payload),'payload':payload}
    (root/'egor_digit_pairs_v08_audit.json').write_text(json.dumps(envelope,indent=2)+'\n')
    with (root/'egor_digit_pairs_v08_81.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['a','b','AB','BA','AA','BB','AB_plus_BA','AB_minus_BA',
                  'BA_minus_AB','digital_root','pair_sum','sum_is_99',
                  'a_percent_of_ba','b_percent_of_ab','ab_percent_of_ba'])
        writer.writeheader()
        for r in payload['all_81_ordered_digit_pairs']:
            num=r['numbers'];p=r['percentage_of_exact'];iv=r['invariants']
            writer.writerow({'a':r['a'],'b':r['b'],**{k:num[k] for k in ('AB','BA','AA','BB')},
                'AB_plus_BA':iv['sum'],'AB_minus_BA':iv['difference'],
                'BA_minus_AB':-iv['difference'],'digital_root':r['digital_roots']['AB'],
                'pair_sum':iv['sum_of_digits'],'sum_is_99':iv['sum_is_99'],
                'a_percent_of_ba':p['A_percent_of_BA']['exact'],
                'b_percent_of_ab':p['B_percent_of_AB']['exact'],
                'ab_percent_of_ba':p['AB_percent_of_BA']['exact']})
    return envelope


def verify(path=ROOT/'egor_digit_pairs_v08_audit.json'):
    obj=json.loads(Path(path).read_text())
    expected=build_audit()
    assert obj['schema']==SCHEMA and obj['payload']==expected and obj['sha256']==digest(expected)
    return {'status':'PASS','ordered_pairs':81,'six_outputs':6,'digit_sum_nine_pairs':8}


def cli():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='cmd',required=True)
    p=sub.add_parser('pair');p.add_argument('a',type=int);p.add_argument('b',type=int)
    sub.add_parser('audit');sub.add_parser('verify')
    args=ap.parse_args()
    if args.cmd=='pair':print(json.dumps(analyze(args.a,args.b),indent=2))
    elif args.cmd=='audit':
        save();print(json.dumps(verify(),indent=2))
    else:print(json.dumps(verify(),indent=2))

if __name__=='__main__':cli()
