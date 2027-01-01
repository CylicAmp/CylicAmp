#!/usr/bin/env python3
"""EGOR 167/176 rotation alignment with the 23/232/323 zeta carrier."""
import json, hashlib, math
from pathlib import Path
import mpmath as mp

mp.mp.dps = 50
ROOT = Path(__file__).resolve().parent
p=37
U=set(range(1,p))
H={1,10,26}
Q={a*a%p for a in U}
V=U-Q
def orbit(a): return [a%p, a*26%p, a*26**2%p]
def cplx(z): return [mp.nstr(z.real,48),mp.nstr(z.imag,48)]
def scalar(x): return mp.nstr(x,48)
checks=0
def check(x):
    global checks
    assert x
    checks+=1

A=[167,716,671]
B=[176,617,761]
check([a%p for a in A]==orbit(167)==[19,13,5])
check([a%p for a in B]==orbit(176)==[28,25,21])
check(sum(A)==sum(B)==1554)
check(26**3%p==1 and 26!=1)
check(set(orbit(167))<=V and set(orbit(176))<=Q)
check([9*167%p,3*176%p,-3*176%p]==[23%p,232%p,323%p])
check(pow(9,-1,p)*23%p==19)
check(pow(3,-1,p)*10%p==28)
check(pow(3,-1,p)*27%p==9)
check(9==(-28)%p)
G=[[orbit(a*pow(3,j,p)) for j in range(6)] for a in [167,176]]
for family, target in zip(G,[V,Q]):
    flat=sum(family,[])
    check(len(flat)==len(set(flat))==18)
    check(set(flat)==target)
check(set(sum(G[0]+G[1],[]))==U)
check(sum([12,3,56,7,89])==167)
check(sum([98,7,65,3,21])==194)
check(167+194==19**2)
check(194-167==27)
check(12*73-21*37==99)
check(12+21+31+2*23==110)
check(12+21+31+2*12==88)
check(110+88==198)
check(198//2==99)
check(167%73==21)
primes=[n for n in range(2,168) if all(n%d for d in range(2,math.isqrt(n)+1))]
check(len(primes)==39 and primes[-1]==167)

def channel(s):
    R={a:mp.power(p,-s)*mp.zeta(s,mp.mpf(a)/p) for a in U}
    X=mp.fsum(R[a] for a in Q)
    Y=mp.fsum(R[a] for a in V)
    Z=(1-mp.power(p,-s))*mp.zeta(s)
    chi=[0]+[1 if a in Q else -1 for a in range(1,p)]
    L=mp.dirichlet(s,chi)
    triplets=[[mp.fsum(R[a] for a in triple) for triple in family] for family in G]
    completed=mp.fsum(sum(triplets,[]))
    F=(Y+2*X)/18
    # Historical CRT-333 channel identities, independently evaluated.
    def d(j,a):
        b=next(b for b in range(1,334) if b%9==j and b%37==a)
        return mp.power(333,-s)*mp.zeta(s,mp.mpf(b)/333)
    D023=d(0,23)
    D10=mp.fsum(d(j,10) for j in (3,6,0))
    D27=mp.fsum(d(j,27) for j in (3,6,0))
    u=mp.power(3,-s)
    res={
       "quadratic_sum":abs(X+Y-Z),
       "quadratic_difference":abs(X-Y-L),
       "orbit_completion":abs(completed-Z),
       "old_23_channel":abs(36*F-L-3*Z),
       "167_CRT":abs(D023-u*u*R[19]),
       "176_CRT":abs(D10-u*R[28]),
       "negative_176_CRT":abs(D27-u*R[9]),
    }
    for v in res.values(): check(v<mp.mpf('1e-43'))
    return {"s":cplx(s),"abs_zeta":scalar(abs(mp.zeta(s))),
            "X":cplx(X),"Y":cplx(Y),"L":cplx(L),
            "F":cplx(F),"raw_seed_orbit_167":cplx(triplets[0][0]),
            "raw_seed_orbit_176":cplx(triplets[1][0]),
            "raw_two_orbit_sum":cplx(triplets[0][0]+triplets[1][0]),
            "all_12_orbit_sums":[[cplx(z) for z in family] for family in triplets],
            "completed_sum":cplx(completed),
            "abs_completed_sum":scalar(abs(completed)),
            "residuals":{k:scalar(v) for k,v in res.items()}}

zeros=[]
for n in range(1,10):
    rho=mp.zetazero(n)
    row=channel(rho)
    check(abs(mp.zeta(rho))<mp.mpf('1e-43'))
    check(mp.mpf(row["abs_completed_sum"])<mp.mpf('1e-43'))
    row["index"]=n
    zeros.append(row)
    print(f"zero {n}: t={mp.nstr(rho.imag,22)} completed={mp.nstr(mp.mpf(row['abs_completed_sum']),8)} raw={row['raw_two_orbit_sum']}",flush=True)
controls=[]
for sigma in ['0.4','0.6']:
    s=mp.mpc(sigma,mp.zetazero(1).imag)
    row=channel(s)
    check(mp.mpf(row["abs_completed_sum"])>mp.mpf('1e-4'))
    controls.append(row)
    print(f"control {sigma}: completed={row['abs_completed_sum']}",flush=True)

data={"status":"EXECUTED","input_specific":True,"precision":mp.mp.dps,
      "source_register":{"original":[12,3,56,7,89],"mirror":[98,7,65,3,21]},
      "sources":[
          {"name":"EGOR_37_73_probability_output.txt","library_id":"libfile_9db0757512dc8191a46000dad8a2426a","read_lines":[28,37],"date":"2026-12-22"},
          {"name":"EGOR_23_RH_FIRST9_2026-12-25.zip","library_id":"libfile_cfc5f6bac8c881918ff444e493e7f11b","sha256":"a81619da83f796758a300374494afc5325e7eea505f5cc35b9320df36e837195","date":"2026-12-25"},
          {"name":"Current conversation","input":"User's 167/716/671 and 176/617/761 rotations; anchor labels 12,21,31; gap registers 23 and 12."}
      ],
      "group_orbits_167_NQR_and_176_QR":G,
      "zero_tests":zeros,"control_tests":controls,"checks_passed":checks}
(ROOT/'results.json').write_text(json.dumps(data,indent=2)+'\n')
print(f"PASS {checks} checks")
