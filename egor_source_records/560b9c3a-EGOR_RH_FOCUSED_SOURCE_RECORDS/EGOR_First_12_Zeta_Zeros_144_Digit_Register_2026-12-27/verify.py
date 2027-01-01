from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
import csv,json
from pathlib import Path
data=json.loads(Path('source_digits.json').read_text())
def ds(s): return sum(map(int,s))
def energy(s): return sum(int(x)**2 for x in s)
def dr(n): return 0 if not n else 1+(n-1)%9
checks=0
def ck(c,msg=''):
    global checks
    if not c:raise ArithmeticError(msg)
    checks+=1
def windows(d,stride=8):
    for i in range(0,len(d)-11,stride):
        a=[d[i+j:i+j+4] for j in (0,4,8)];L=i+12
        r=list(map(ds,a));E=list(map(energy,a));last=int(a[-1][-1])
        f=dr(12+r[-1]);g=dr(L+r[-1]);prefix=ds(a[-1][:-1])
        ck((f==(last or 9))==(prefix%9==6),'fixed recovery criterion')
        ck((g==(last or 9))==((L+prefix)%9==0),'running recovery criterion')
        ck(sum(r)==ds(d[i:i+12]) and sum(E)==energy(d[i:i+12]),'conservation')
        yield dict(start=i+1,end=L,blocks=a,digit_sums=r,energies=E,middle_minus_start=r[1]-r[0],energy_balance=E[0]+E[2]-E[1],prefix_sum=prefix,actual_last=last,fixed_code=f,position_code=g,fixed_match=f==last,fixed_folded=f==(last or 9),position_match=g==last,position_folded=g==(last or 9))
def summary(w):
    return dict(windows=len(w),plus9=sum(x['middle_minus_start']==9 for x in w),same_dr=sum(dr(x['digit_sums'][0])==dr(x['digit_sums'][1]) for x in w),middle94=sum(x['energies'][1]==94 for x in w),energy_balance=sum(x['energy_balance']==0 for x in w),**{k:sum(x[k] for x in w) for k in ('fixed_match','fixed_folded','position_match','position_folded')})
def matrix(A):
    T=list(zip(*A))
    return [[sum(x*y for x,y in zip(r,s)) for s in A] for r in A],[[sum(x*y for x,y in zip(r,s)) for s in T] for r in T]
all_results=[];all_w=[];opening=[]
for z in data:
    n=z['n'];d=z['digits'];ck(len(d)==1025 and d.isdigit(),'source')
    w=list(windows(d));u=list(windows(d,12))
    ck(len(w)==127 and len(u)==85)
    ck(all(x['blocks'][2]==y['blocks'][0] for x,y in zip(w,w[1:])), 'seam')
    all_w.extend(w)
    opening.append(dict(zero=n,**w[0]))
    all_results.append(dict(zero=n,opening=w[0],overlap_summary=summary(w),nonoverlap_summary=summary(u),windows=w))
A=[list(map(int,z['digits'][:12])) for z in data]
K,M=matrix(A)
row_sums=list(map(sum,A));column_sums=list(map(sum,zip(*A)))
B=[z['digit_sums'] for z in opening];E=[z['energies'] for z in opening]
digitcols=list(map(sum,zip(*B)));energycols=list(map(sum,zip(*E)))
ck(row_sums==[40,43,42,50,56,67,43,48,41,67,54,60])
ck(column_sums==[40,47,51,40,50,45,52,58,43,70,53,62])
ck(sum(row_sums)==sum(digitcols)==611)
ck(energycols==[1008,1261,1514])
ck(energycols[0]+energycols[2]==2*energycols[1])
ck(sum(energycols)==sum(K[i][i] for i in range(12))==sum(M[i][i] for i in range(12))==3783)
ck([z['zero'] for z in opening if z['middle_minus_start']==9]==[1,2])
ck([z['zero'] for z in opening if z['energies'][1]==94]==[1,2])
ck([z['zero'] for z in opening if z['energy_balance']==0]==[1])
ck([z['zero'] for z in opening if z['fixed_match']]==[1])
totals=summary(all_w)
ck(totals==dict(windows=1524,plus9=45,same_dr=172,middle94=20,energy_balance=3,fixed_match=131,fixed_folded=148,position_match=142,position_folded=152))
# Offset control, all 1014 common starting positions. No altered digits.
phase=[]
for offset in range(min(len(z['digits']) for z in data)-11):
    e=[sum(energy(z['digits'][offset+j:offset+j+4]) for z in data) for j in (0,4,8)]
    phase.append(dict(offset=offset,energies=e,second_difference=e[0]+e[2]-2*e[1],AP=e[0]+e[2]==2*e[1]))
# A transparent uniform digit control; not an assertion that the zero digits are iid.
prefix_count=0;middle94=0;fixed_match=0
for a in product(range(10),repeat=4):
    p=sum(a[:3]);f=dr(12+sum(a))
    ck((f==(a[-1] or 9))==(p%9==6))
    prefix_count+=p%9==6;fixed_match+=f==a[-1]
    middle94+=sum(k*k for k in a)==94
ck((prefix_count,fixed_match,middle94)==(1110,999,96))
counts=Counter(sum(a) for a in product(range(10),repeat=4))
uniform_plus9=sum(c*counts[v+9] for v,c in counts.items())
control=dict(folded_match=prefix_count,literal_match=fixed_match,middle94=middle94,block_opportunities=10000,plus9=uniform_plus9,plus9_opportunities=100000000)
# All arithmetic and matrix operations also preserved.
def factor(n):
    out=[]
    for p in range(2,int(n**.5)+1):
        while n%p==0:out.append(p);n//=p
        if n==1:break
    if n>1:out.append(n)
    return out
result=dict(source='Andrew M. Odlyzko, digit table https://www.plouffe.fr/simon/constants/zeta100.html',digits_per_zero=1025,opening=opening,first_144_grid=A,row_sums=row_sums,column_sums=column_sums,diagonal_sums=[sum(A[i][i] for i in range(12)),sum(A[i][11-i] for i in range(12))],digit_sum=sum(row_sums),digit_block_totals=digitcols,energy_block_totals=energycols,energy_total=sum(energycols),energy_factors=[factor(x) for x in energycols],GGt=K,GtG=M,summary=totals,per_zero=all_results,phase_control=phase,AP_phase_offsets=[x['offset'] for x in phase if x['AP']],uniform_control=control,checks=checks)
with open('all_windows.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['zero','start','end','start_block','middle_block','end_block','start_sum','middle_sum','end_sum','start_energy','middle_energy','end_energy','middle_minus_start','energy_balance','fixed_code','position_code','actual_last','fixed_match','fixed_folded','position_match','position_folded'])
    for z in all_results:
        for x in z['windows']:
            w.writerow([z['zero'],x['start'],x['end'],*x['blocks'],*x['digit_sums'],*x['energies'],x['middle_minus_start'],x['energy_balance'],x['fixed_code'],x['position_code'],x['actual_last'],*[x[k] for k in ('fixed_match','fixed_folded','position_match','position_folded')]])
with open('phase_control.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['offset','start_energy','middle_energy','end_energy','second_difference','AP'])
    for x in phase:w.writerow([x['offset'],*x['energies'],x['second_difference'],x['AP']])
print(json.dumps(result,indent=2))
