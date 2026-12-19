from collections import Counter
from fractions import Fraction as F
from math import log2
import json
from pathlib import Path

def T(n,s):return (3*n+s)//2 if n&1 else n//2

def orbit(n,s,L):
    for _ in range(L):n=T(n,s)
    return n

def canonical(c):return min(tuple(c[i:]+c[:i]) for i in range(len(c)))

def cycles(s,Lmax):
    found=set();tested=0; integral=0
    def rec(L,A,B,D):
        nonlocal tested,integral
        if L:
            tested+=1
            den=D-A; num=s*B
            if num%den==0 and num//den>0:
                integral+=1;n=num//den; x=n;c=[]
                while x not in c and len(c)<L:
                    c.append(x);x=T(x,s)
                assert x==n and L%len(c)==0
                found.add(canonical(c))
        if L<Lmax:
            rec(L+1,A,B,D*2);rec(L+1,A*3,3*B+D,D*2)
    rec(0,1,0,1)
    return dict(words=tested,positive_integral_words=integral,cycles=sorted(found))

def first_descent(s,N,H):
    remaining=[]; counts=Counter(); max_t=0
    for n in range(2,N+1):
        x=n
        for j in range(1,H+1):
            x=T(x,s)
            if x<n:counts[j]+=1;max_t=max(max_t,j);break
        else:remaining.append(n)
    return dict(starts=N-1,horizon=H,remaining=remaining,max_first_descent=max_t,counts=dict(sorted(counts.items())))

def basin(s,N,H):
    cache={};stats=Counter();unresolved=[]
    for n in range(1,N+1):
        x=n;path=[];seen={}
        for _ in range(H):
            if x in cache:label=cache[x];break
            if x in seen:label=canonical(path[seen[x]:]);break
            seen[x]=len(path);path.append(x);x=T(x,s)
        else:unresolved.append(n);continue
        for z in path:cache[z]=label
        stats[label]+=1
    return dict(counts=[dict(cycle=k,starts=v) for k,v in sorted(stats.items())],unresolved=unresolved)

def parity_prefix(s,Lmax,N):
    # Exact residue and inequality check across all words and starts.
    checked=0; densities={};finite={}; dp={0:1}
    states=[(0,1,0,1,2,None)] # r,A,B,D,lo,hi
    for L in range(1,Lmax+1):
        nxt=[]
        for r,A,B,D,lo,hi in states:
            for bit in (0,1):
                rr=r if ((A*r+s*B)//D)%2==bit else r+D
                AA=A*3**bit;BB=3**bit*B+bit*D;DD=2*D
                low,high=lo,hi
                # (AA-DD)n >= -s*BB
                q=AA-DD;v=-s*BB
                if q>0:low=max(low,-((-v)//q))
                else:
                    u=v//q
                    high=u if high is None else min(high,u)
                nxt.append((rr,AA,BB,DD,low,high))
        states=nxt; cnt=0
        for r,A,B,D,lo,hi in states:
            first=lo+(r-lo)%D;last=min(N,hi) if hi is not None else N
            cnt+=max(0,(last-first)//D+1)
            # compare at representative positive start
            n=r if r>0 else D
            assert orbit(n,s,L)==(A*n+s*B)//D
            checked+=1
        direct=sum(all(orbit(n,s,j)>=n for j in range(1,L+1)) for n in range(2,N+1))
        assert cnt==direct,(s,L,cnt,direct)
        finite[L]=cnt
        densities[L]=sum(hi is None for _,_,_,_,_,hi in states)
    return dict(affine_words=checked,finite_survivors=finite,asymptotic_surviving_words=densities)

def model(k,s):
    m=3**k;p=2*3**(k-1);den=2**p-1
    # Geom(2): P(a=r mod p)=2^(p-r)/(2^p-1), r=1..p.
    weights=[(pow(pow(2,a,m),-1,m),F(2**(p-a),den)) for a in range(1,p+1)]
    def step(dist):
        out=Counter()
        for x,px in dist.items():
            for inv,pa in weights:out[((3*x+s)*inv)%m]+=px*pa
        return dict(out)
    x={0:F(1)};y={1:F(1)}
    for _ in range(k):x=step(x);y=step(y)
    assert x==y and sum(x.values())==1 and step(x)==x
    tv=sum(abs(x.get(i,0)-(F(1,2*3**(k-1)) if i%3 else 0)) for i in range(m))/2
    return x,dict(modulus=m,support=len(x),tv_uniform_units=float(tv),mod3={r:float(sum(p for i,p in x.items() if i%3==r)) for r in range(3)})

if __name__=='__main__':
    data={}
    for s in (1,-1):
        data[str(s)]={'cycle_search':cycles(s,18),'descent':first_descent(s,100000,2000),'basin':basin(s,100000,2000),'prefix':parity_prefix(s,12,5000)}
    assert data['1']['prefix']['asymptotic_surviving_words']==data['-1']['prefix']['asymptotic_surviving_words']
    data['3adic_model']=[]
    for k in range(1,5):
        x,a=model(k,1);y,b=model(k,-1);assert y=={(-i)%(3**k):p for i,p in x.items()};data['3adic_model'].append({'plus':a,'minus':b})
    Path('/mnt/data/EGOR_Tao_Pettis_Audit_Results.json').write_text(json.dumps(data,indent=2))
    for s in ('1','-1'):
        d=data[s];print(s,d['cycle_search'],d['basin'],{k:v for k,v in d['descent'].items() if k!='counts'},d['prefix'])
    print(data['3adic_model'])
