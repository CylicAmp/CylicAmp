#!/usr/bin/env python3
"""Igor v0.17: reproducible Fibonacci geometry hypothesis search.

Source stimulus: user-provided animation titled "Fibonacci: From curves to cubes
and back to curves." Geometry claims are MATHEMATICAL hypotheses, not numerical
measurements of pixels or evidence that the video encodes exact proportions.
"""
from __future__ import annotations
import argparse,csv,hashlib,json
from pathlib import Path

SCHEMA='igor.fibonacci.geometry.v1'


def fibs(n):
    if n<3: raise ValueError('require n>=3')
    fs=[0,1]
    for _ in range(2,n+1):fs.append(fs[-1]+fs[-2])
    return fs


def cyclic_average(a,b,c):
    """Exact mean of three decimal block rotations, preserving leading zero padding."""
    if min(a,b,c)<0:raise ValueError('nonnegative blocks only')
    width=max(1,len(str(max(a,b,c))))
    base=10**width
    orbits=[a*base**2+b*base+c,b*base**2+c*base+a,c*base**2+a*base+b]
    total=sum(orbits)
    assert total%3==0
    return {'width':width,'base':base,'numbers':orbits,'sum':total,'mean':total//3,
            'factor':(base*base+base+1)//3}


def dimension_defect(a,b,dimension):
    if dimension<1:raise ValueError('dimension>=1')
    return (a+b)**dimension-a**dimension-b**dimension


def row(n, fs):
    a,b,c=fs[n:n+3]
    assert a+b==c
    t=cyclic_average(a,b,c)
    c3=dimension_defect(a,b,3)
    return {'index_n':n,'a':a,'b':b,'c':c,'two_slot_fold':[c,c],
        'total':a+b+c,'three_slot_exact':((a+b+c)%3==0),
        'three_slot_condition':((n+2)%4==0),
        'linear_defect':dimension_defect(a,b,1),
        'square_defect':dimension_defect(a,b,2),
        'cube_defect':c3,
        'cube_defect_mod24':c3%24,
        'cube_mod24_rule':{1:6,2:18,3:18,4:0,5:0,0:0}[n%6],
        'cyclic_mean':t['mean'],'cyclic_width':t['width'],
        'cyclic_factor':t['factor']}


def build_report(max_index=200,video=None):
    if max_index<12:raise ValueError('require >=12 indices for modular pattern')
    fs=fibs(max_index+3)
    rows=[row(n,fs) for n in range(1,max_index+1)]
    for r in rows:
        a,b,c=r['a'],r['b'],r['c']
        assert r['two_slot_fold']==[c,c]
        assert r['linear_defect']==0
        assert r['square_defect']==2*a*b
        assert r['cube_defect']==3*a*b*c
        assert r['cube_defect_mod24']==r['cube_mod24_rule']
        assert r['three_slot_exact']==r['three_slot_condition']
        assert r['cyclic_mean']==r['cyclic_factor']*2*c
    sqsum=0
    for n in range(1,max_index+1):
        sqsum+=fs[n]**2
        assert sqsum==fs[n]*fs[n+1]
    # Independent finite check of the mod-3 / mod-8 Fibonacci periods.
    assert [x%3 for x in fs[:9]]==[0,1,1,2,0,2,2,1,0]
    assert [x%8 for x in fs[:13]]==[0,1,1,2,3,5,0,5,5,2,7,1,0]
    status=[
      {'hypothesis':'Fibonacci triple folds into two equal integer slots',
       'grade':'PROVED_BY_RECURRENCE','finite_checks':max_index,'survived':True},
      {'hypothesis':'Every Fibonacci triple balances to three equal integer slots',
       'grade':'REJECTED','counterexample':'(1,1,2): total 4 not divisible by 3','survived':False},
      {'hypothesis':'Three-slot equality exactly when n+2 is divisible by 4',
       'grade':'PROVED_MODULAR_PERIOD','finite_checks':max_index,'survived':True},
      {'hypothesis':'Fibonacci squares tile exact area Fn*F(n+1)',
       'grade':'PROVED_BY_TELESCOPING','finite_checks':max_index,'survived':True},
      {'hypothesis':'Fibonacci cubes are additive under linear folding',
       'grade':'REJECTED','counterexample':'1^3+1^3=2 != 2^3=8','survived':False},
      {'hypothesis':'Cubic defect is 3abc and follows 6 classes modulo 24',
       'grade':'PROVED_BINOMIAL_AND_MOD8','finite_checks':max_index,'survived':True},
      {'hypothesis':'Decimal three-block cyclic mean is exact even for multi-digit Fibonacci slots',
       'grade':'PROVED_BASE_10_BLOCK_IDENTITY','finite_checks':max_index,'survived':True},
      {'hypothesis':'Video pixels prove exact Fibonacci side lengths or volume conservation',
       'grade':'UNDETERMINED_FROM_VIDEO','survived':None},
    ]
    source={'user_uploaded_clip_title':'Fibonacci: From curves to cubes and back to curves',
            'visual_observation':'Colored squares, 3D blocks, and spiral arcs; no numeric dimension labels verified',
            'file_included_in_zip':False}
    if video:
        f=Path(video)
        if not f.is_file():raise FileNotFoundError(str(f))
        source.update({'video_file':f.name,'bytes':f.stat().st_size,
                       'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
    return {'schema':SCHEMA,'status':'PASS','n_tested':len(rows),
       'two_slot_successes':sum(r['two_slot_fold']==[r['c'],r['c']] for r in rows),
       'three_slot_equal_count':sum(r['three_slot_exact'] for r in rows),
       'mod24_residue_sequence_n1_to_12':[r['cube_defect_mod24'] for r in rows[:12]],
       'square_identity_verified_through_n':max_index,
       'sample_n':[r for r in rows if r['index_n'] in [1,2,3,4,5,6,10,20,37]],
       'hypotheses':status,'source':source,
       'logic':{'two_slot':'(a,b,a+b) -> (a+b,a+b)',
                'three_slot':'3 | 2F_(n+2) iff 4 | (n+2)',
                'square':'sum_(k=1)^n F_k^2=F_n F_(n+1)',
                'cube':'(a+b)^3-a^3-b^3=3ab(a+b)',
                'mod24':'for n mod 6 = 1,2,3,4,5,0: 6,18,18,0,0,0',
                'base10':'cyclic mean=((10^(2w)+10^w+1)/3)(a+b+c)'}} ,rows


def write_report(data,rows,output,csv_path):
    Path(output).write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
    with Path(csv_path).open('w',newline='') as f:
        cols=['index_n','a','b','c','total','two_slot_fold','three_slot_exact',
              'square_defect','cube_defect','cube_defect_mod24','cyclic_width','cyclic_factor','cyclic_mean']
        wr=csv.DictWriter(f,fieldnames=cols);wr.writeheader()
        for r in rows:wr.writerow({k:r[k] for k in cols})


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--max-index',type=int,default=200)
    ap.add_argument('--video')
    ap.add_argument('--output',default='igor_fibonacci_v17_audit.json')
    ap.add_argument('--csv',default='igor_fibonacci_v17_rows.csv')
    args=ap.parse_args()
    data,rows=build_report(args.max_index,args.video)
    write_report(data,rows,args.output,args.csv)
    print(json.dumps({k:data[k] for k in ['status','n_tested','two_slot_successes','three_slot_equal_count','mod24_residue_sequence_n1_to_12']},indent=2))

if __name__=='__main__':main()
