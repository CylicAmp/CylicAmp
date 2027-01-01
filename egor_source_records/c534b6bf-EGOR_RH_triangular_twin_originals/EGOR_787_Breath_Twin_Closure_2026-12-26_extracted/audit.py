from math import isqrt, log, prod
from collections import Counter
from itertools import permutations
from pathlib import Path
import json, csv

ROOT=Path(__file__).resolve().parent
def sieve(N):
    s=bytearray(b'\1')*(N+1);s[:2]=b'\0\0'
    for p in range(2,isqrt(N)+1):
        if s[p]: s[p*p::p]=b'\0'*((N-p*p)//p+1)
    return s
def segmented(L,U):
    base=sieve(isqrt(U)); s=bytearray(b'\1')*(U-L+1)
    for p in range(2,len(base)):
        if base[p]:
            a=max(p*p,((L+p-1)//p)*p)
            if a<=U:s[a-L::p]=b'\0'*((U-a)//p+1)
    for n in range(L,min(2,U+1)):s[n-L]=0
    return s
def prime(n):
    # Deterministic Miller-Rabin for unsigned 64-bit integers.
    assert n<2**64
    if n<2:return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%n==0:continue
        x=pow(a,d,n)
        if x in (1,n-1):continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True
def dr(n):return 0 if n==0 else 1+(n-1)%9
def factors(n):
    if n==0:return None
    out=[];p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:n//=p;e+=1
            out.append([p,e])
        p+=1 if p==2 else 2
    if n>1:out.append([n,1])
    assert all(prime(p) for p,e in out)
    return out
def orbit(r):return sorted({r%37,26*r%37,26**2*r%37})
def mat(A):
    P=[[sum(x*y for x,y in zip(r,q)) for q in A] for r in A]
    return dict(matrix=A,rows=list(map(sum,A)),cols=list(map(sum,zip(*A))),
        diagonal=sum(A[i][i] for i in range(3)),antidiagonal=sum(A[i][2-i] for i in range(3)),
        total=sum(map(sum,A)),gram=P,energy=sum(P[i][i] for i in range(3)),
        determinant=sum((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))*prod(A[i][p[i]] for i in range(3)) for p in permutations(range(3))))
L,U=10**12,10**12+10**6
S=segmented(L,U)
pairs=[(L+i,L+i+2) for i in range(len(S)-2) if S[i] and S[i+2]]
centers=range(((L+1+5)//6)*6,U,6)
other=[(m-1,m+1) for m in centers if prime(m-1) and prime(m+1)]
assert pairs==other and len(pairs)==1746 and sum(S)==36249
assert pairs[2]==(L+787,L+789)
twinres=Counter((a+1)%37 for a,b in pairs)
assert twinres[1]==twinres[36]==0
assert not prime(785) and prime(787) and not prime(789) and orbit(10)==[1,10,26]
assert 26**2%37==10 and 26**3%37==1
breath=[0,101,919]+list(range(898,9,-111))+[0]
br=[dict(n=n,dr=dr(n),mod37=n%37,mod73=n%73,orbit=orbit(n),factors=factors(n)) for n in breath]
assert max(breath)==919
G=mat([list(range(10+333*r,10+333*r+333,111)) for r in range(3)])
H=mat([[5,5,8],[5,5,2],[4,4,6]])
assert G["total"]==4086 and G["energy"]==2594304 and G["determinant"]==0
assert H["total"]==44 and H["energy"]==236 and H["determinant"]==0
patterns=["7878787878","8787878787","78787878787","87878787878","7887887887","8778778778","78878878878","87787787787"]
pat=[]
for s in patterns:
    n=int(s); f=factors(n);assert prod(p**e for p,e in f)==n
    pat.append(dict(literal=s,dr=dr(n),mod37=n%37,mod73=n%73,orbit=orbit(n),palindrome=s==s[::-1],factors=f))
assert [(p["mod37"],p["dr"]) for p in pat]==[(34,3),(18,3),(14,1),(3,2),(4,4),(11,2),(11,3),(6,9)]
def closure(b,m):
    r=0;k=0;seen=set()
    while True:
        r=(r*10**len(b)+int(b))%m;k+=1
        if r==0:return dict(blocks=k,digits=k*len(b))
        assert r not in seen;seen.add(r)
periods={b:{m:closure(b,m) for m in (37,73,2701,24309)} for b in ("78","87","788","877")}
assert periods["78"][2701]["digits"]==periods["87"][2701]["digits"]==24
assert periods["788"][2701]["digits"]==periods["877"][2701]["digits"]==888
assert periods["788"][24309]["digits"]==periods["877"][24309]["digits"]==7992
shifts=[dict(k=k,n=10**k+787,p=prime(10**k+787),q=prime(10**k+789)) for k in range(1,19)]
assert [r["k"] for r in shifts if r["p"] and r["q"]]==[3,12]
K=100000; N=10+111*K; B=sieve(N)
pc=Counter(dr(n) for k in range(K+1) if B[n:=10+111*k])
assert pc=={1:3369,4:3364,7:3407} and sum(B[:788])==138
assert [(n,factors(n)) for n in range(10,899,111) if prime(n)]==[(787,[[787,1]])]
with (ROOT/"twin_pairs_1746.csv").open("w",newline="") as f:
    w=csv.writer(f);w.writerow(["lower","upper","offset_lower","center_mod37"]);w.writerows((a,b,a-L,(a+1)%37) for a,b in pairs)
R=dict(provenance="Master Builder supplied 787 audit and nine pair additions 2026-12-26. Historical interval recovered from Open A1 In Mathematics.",source_url="https://chatgpt.com/c/6ac774d2-ba88-83e9-af32-723fb74cd834?messageId=bbb2114d-9a36-4eee-8a92-bfc8cc5b87a6",
       source_notation="14.13; 144; 123+4=10=1+1+3=5",
       source_pair_additions=["1+4=5","4+1=5","4+4=8","4+1=5","1+4=5","1+1=2","1+3=4","3+1=4","3+3=6"],
       interval=[L,U],prime_count=sum(S),twin_count=len(pairs),prediction_reported=787,ratio=len(pairs)/787,
       twin_midpoint_mod37=[twinres[r] for r in range(37)],n_centers=len(centers),first_pairs=pairs[:10],last_pairs=pairs[-10:],
       approximate_HL=2*.6601618158468696*(U-L)/log(L)**2,breath=br,source_matrix=H,derived_breath_grid=G,patterns=pat,periods=periods,
       shifted_pairs=shifts,progression={"k_max":K,"last":N,"prime_count":sum(pc.values()),"root_counts":pc,"first_prime":787,"index_787":138})
(ROOT/"results.json").write_text(json.dumps(R,indent=2)+"\n")
print("PASS: segmented sieve and independent deterministic 64-bit Miller-Rabin twins match; 36,249 primes, 1,746 twin pairs.")
print("Third pair:",pairs[2],"candidate centers:",len(centers))
print("Twin ratio:",len(pairs)/787,"Hardy-Littlewood local approximation:",R["approximate_HL"])
print("Pair translation exponents 1–18:",[r["k"] for r in shifts if r["p"] and r["q"]])
print("Breath 100001 progression values: prime count",sum(pc.values()),"root counts",dict(pc))
print("Source matrix",H,"derived breath grid",G)
print("Block closure digits:",{b:{m:v["digits"] for m,v in d.items()} for b,d in periods.items()})
print("PASS: all eight literal sequence remainders, roots and factorizations.")
