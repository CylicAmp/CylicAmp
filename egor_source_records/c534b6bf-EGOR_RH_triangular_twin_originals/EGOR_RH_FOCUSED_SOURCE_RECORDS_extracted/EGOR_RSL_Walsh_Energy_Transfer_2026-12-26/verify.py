from fractions import Fraction as F
from itertools import combinations
from math import prod, gcd, isqrt
import csv, json, random
D=[1,7,37,259,73,511,2701,18907]
P=[7,37,73]
H=[[(-1)**((a&b).bit_count()) for b in range(8)] for a in range(8)]
count=0
def ck(cond,msg=''):
    global count
    if not cond: raise ArithmeticError(msg)
    count+=1
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mobius(k):
    s=1
    p=2
    while p*p<=k:
        if k%p==0:
            k//=p;s=-s
            if k%p==0:return 0
        p+=1
    return -s if k>1 else s
def rank_fraction(M):
    A=[[F(x) for x in r] for r in M]; rank=0
    for j in range(len(A[0])):
        pivot=next((i for i in range(rank,len(A)) if A[i][j]),None)
        if pivot is None:continue
        A[rank],A[pivot]=A[pivot],A[rank]
        a=A[rank][j]; A[rank]=[x/a for x in A[rank]]
        for i in range(rank+1,len(A)):
            a=A[i][j]
            A[i]=[x-a*y for x,y in zip(A[i],A[rank])]
        rank+=1
        if rank==len(A):break
    return rank
for a in range(8):
    for b in range(8):ck(dot(H[a],H[b])==8*(a==b),'Hadamard')
with open('mu_reference.csv') as f:
    for r in csv.DictReader(f):ck(int(r['mu'])==mobius(int(r['k'])),'mu reference')
rows=[]
with open('triangular_sectors.csv') as f:
    for r in csv.DictReader(f):
        n,x=int(r['n']),int(r['x'])
        ck(n==len(rows)+1 and x==n*(n+1)//2,'index')
        v=[int(r[f'd{d}']) for d in D]
        s=[int(r[f'scale{d}']) for d in D]
        for a,b in zip(v,s):ck(a==b,'sector')
        ck(int(r['inverse_U'])==v[0],'inverse')
        modes=[dot(h,v) for h in H]
        ck(modes[0]==int(r['R'])==sum(v),'principal')
        ck(sum(k*k for k in modes)==8*sum(k*k for k in v),'Parseval')
        rows.append((n,x,v,modes))
# Independent direct Python oracle at small x for all sectors and inverses.
for n,x,v,modes in rows[:194]:
    expected=[0]*8
    for k in range(1,x+1):
        m=mobius(k)
        if not m:continue
        i=D.index(gcd(k,18907));expected[i]+=(x-k)*m
    for a,b in zip(expected,v):ck(a==b,'direct trial factor oracle')
# Dyadic exact Gram, rank, principal energies, all Walsh mode energies.
blocks=[]
N=1
while 2*N-1<=len(rows):
    block=rows[N-1:2*N-1]
    G=[[sum(v[i]*v[j] for _,_,v,w in block) for j in range(8)] for i in range(8)]
    W=[sum(w[i]**2 for _,_,v,w in block) for i in range(8)]
    tr=sum(G[i][i] for i in range(8))
    E=W[0]
    ck(E==sum(map(sum,G)),'Gram')
    ck(sum(W)==8*tr,'block parseval')
    for i,h in enumerate(H): ck(W[i]==sum(h[a]*h[b]*G[a][b] for a in range(8) for b in range(8)),'Walsh Gram')
    # PSD certificate: G is explicitly a sum of outer products; rank exact.
    b=dict(N=N,end=2*N-1,x_min=block[0][1],x_max=block[-1][1],sector_gram=G,gram_rank=rank_fraction(G),trace=tr,mode_energies=W,principal_energy=E,normalized_E=str(F(E,N**7)),normalized_decimal=float(F(E,N**7)),coherence=str(F(E,8*tr)) if tr else None)
    if blocks:
        old=blocks[-1]['principal_energy']
        b['dyadic_ratio']=str(F(E,old)) if old else None
        b['normalized_grows']=E>128*old
    blocks.append(b);N*=2
# Exact Hilbert norm tests on independently chosen compact step functions.
# norm at sigma=half/2 uses weight x^(-half-3).
def step_norm(terms,half):
    pts=sorted(set([x for a,b,c in terms for x in (a,b)]))
    value=F(0)
    for a,b in zip(pts,pts[1:]):
        v=sum(c for l,r,c in terms if l<=a<r)
        value+=v*v*(F(1,a**(half+2))-F(1,b**(half+2)))/(half+2)
    return value
rng=random.Random(18907)
hilbert=[]
for t in range(64):
    steps=[(i,i+1,rng.randint(-10,10)) for i in range(1,9)]
    for half in (1,2,3):
        u=step_norm(steps,half)
        sector=[]
        for j,d in enumerate(D):
            term=[(a*d,b*d,c*d*((-1)**j.bit_count())) for a,b,c in steps]
            sector.append(term)
            ck(step_norm(term,half)==u/F(d**half),'scale isometry')
        vals=[]
        for h in H:
            term=[(a,b,c*h[j]) for j,s in enumerate(sector) for a,b,c in s]
            vals.append(step_norm(term,half))
        ck(sum(vals)==8*u*prod(1+F(1,p**half) for p in P),'Hilbert Walsh')
        if half==2:
            lo=prod(1-F(1,p) for p in P)
            hi=prod(1+F(1,p) for p in P)
            for v in vals:ck(lo**2*u<=v<=hi**2*u,'two-sided norm')
        if t==0:hilbert.append(dict(sigma=str(F(half,2)),U_norm2=str(u),walsh_sum=str(sum(vals)),sector_factor=str(prod(1+F(1,p**half) for p in P))))
# Negative control: explicit arithmetic failure must survive -O.
try:
    ck(False,'intentional negative control')
except ArithmeticError:
    negative_control=True
else:
    raise RuntimeError('negative control was accepted')
out={'scope':{'q':18907,'divisors':D,'n_max':rows[-1][0],'x_max':rows[-1][1]},'checks':count,'negative_control_rejected':negative_control,'blocks':blocks,'hilbert_exact_step_control_cases':192,'sample_hilbert':hilbert,'strict_normalized_energy_counterexamples':[b['N'] for b in blocks if b.get('normalized_grows') and b.get('dyadic_ratio')]}
print(json.dumps(out,indent=2))
