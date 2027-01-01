from itertools import combinations, permutations
from math import gcd, log, comb
from decimal import Decimal, localcontext
from collections import Counter
from pathlib import Path
import json

# Coordinate order (i,j,k), original vertices f,c,a.
SEEDS={(0,0,1):8,(0,1,0):13,(1,0,0):24}
LABELS={'a':(0,0,2),'b':(0,1,1),'c':(0,2,0),'d':(1,0,1),'e':(1,1,0),'f':(2,0,0)}

def radical(n):
    r=1; p=2
    while p*p<=n:
        if n%p==0:
            r*=p
            while n%p==0:n//=p
        p+=1
    return r*n

def abc(a,b):
    g=gcd(a,b); a//=g; b//=g; c=a+b
    r=radical(a*b*c)
    return {'triple':[a,b,c],'radical':r,'quality':log(c)/log(r),'hit':c>r}

def eml(x,y):return x.exp()-y.ln()
def refine(values,triangles):
    v={tuple(2*t for t in p):x for p,x in values.items()}
    edges=set(); children=[]
    for a,b,c in triangles:
        for p,q in combinations((a,b,c),2):edges.add(tuple(sorted((p,q))))
        A,B,C=[tuple(2*t for t in p) for p in (a,b,c)]
        ab,ac,bc=[tuple(x+y for x,y in zip(p,q)) for p,q in ((a,b),(a,c),(b,c))]
        children.extend([(A,ab,ac),(ab,B,bc),(ac,bc,C),(ab,ac,bc)])
    rows=[]
    for p,q in sorted(edges):
        mid=tuple(x+y for x,y in zip(p,q)); a,b=values[p],values[q]
        if mid in v:raise AssertionError('midpoint collision')
        v[mid]=a+b
        rows.append({'point':mid,'parents':[p,q],'values':[a,b],'value':a+b,**abc(a,b)})
    return v,children,rows

def run(seeds=SEEDS,depth=5,verify=True):
    v=dict(seeds); t=[tuple(v)]; levels=[]; hits=[]; counts=Counter(); first=None
    def check(key, condition):
        if not condition:raise AssertionError(key)
        counts[key]+=1
    for d in range(1,depth+1):
        v,t,rows=refine(v,t); n=2**d
        check('lattice_size',len(v)==comb(n+2,2))
        check('triangle_count',len(t)==n*n)
        check('coordinate_population',set(v)=={(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)})
        check('edge_count',len(rows)==3*(n//2)*(n//2+1)//2)
        for r in rows:
            a,b=r['values']; A,B,C=r['triple']
            check('abc_normalization',A+B==C and gcd(A,B)==gcd(A,C)==gcd(B,C)==1)
            check('midpoint_rule',v[tuple(r['point'])]==a+b)
            check('abc_hit_equivalence',r['hit']==(r['quality']>1))
            if verify:
                with localcontext() as ctx:
                    ctx.prec=50
                    x,y=Decimal(a),Decimal(b)
                    # Stable positive-domain encoding: exp(log a)-log(exp(-b)).
                    z=eml(x.ln(),(-y).exp())
                    check('eml_addition',abs(z-(x+y))<Decimal('1e-40'))
                    # E(log a,b) - E(log b,a) = (a+log a)-(b+log b).
                    delta=eml(x.ln(),y)-eml(y.ln(),x)
                    check('eml_order', (delta>0)-(delta<0)==(a>b)-(a<b))
            if r['hit']:hits.append({'level':d,**r})
        if d==1:first={k:v[p] for k,p in LABELS.items()}
        levels.append({'level':d,'resolution':n,'positions':len(v),'new_interfaces':len(rows),'triangles':len(t),'abc_hits':sum(r['hit'] for r in rows),'max_quality':max(r['quality'] for r in rows),'max_value':max(v.values())})
    if verify:
        for perm in permutations(range(3)):
            def p(x):return tuple(x[i] for i in perm)
            vp,_,_,_,_=run({p(k):a for k,a in seeds.items()},depth,False)
            for k,a in v.items():check('S3_equivariance',vp[p(k)]==a)
    return v,levels,hits,dict(counts),first

if __name__=='__main__':
    reports=[]
    for seed in ((8,13,24),(81,15,24)):
        v,levels,hits,counts,first=run(dict(zip(SEEDS,seed)),6)
        reports.append({'seed':dict(zip(('a','c','f'),seed)), 'first_layer':first,'levels':levels,'checks':counts,'checks_passed':sum(counts.values()),'failures':0,'abc_hits':hits})
    central=[]; x=(8,13,24); S=sum(x); checks=0
    for n in range(13):
        assert sum(x)==2**n*S;checks+=1
        assert all(3*x[i]==2**n*S+(-1)**n*(3*seed_i-S) for i,seed_i in enumerate((8,13,24)));checks+=3
        central.append({'level':n,'opposite_midpoint_values':x,'sum':sum(x)})
        x=tuple(sum(x)-a for a in x)
    report={'schema':'egor.triangle.abc.eml.v1','models':reports,'central_recursion':central,'central_checks':checks,'total_checks':sum(r['checks_passed'] for r in reports)+checks,'failures':0}
    Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
    for r in reports:
        print('seed',r['seed'],'checks',r['checks_passed'],'hits',len(r['abc_hits']))
        for h in r['abc_hits']:print('level',h['level'],'point',h['point'],'values',h['values'],'triple',h['triple'],'radical',h['radical'],'quality',h['quality'])
    print('central checks',checks,'total',report['total_checks'],'failures',report['failures'])
