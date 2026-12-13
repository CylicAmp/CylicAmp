from pathlib import Path
import sqlite3, csv, json, hashlib, zipfile, shutil
from collections import Counter
from math import gcd
OUT=Path(__file__).resolve().parent
PARENT=OUT.parent/'EGOR_path_audit_v4_4'/'egor_v4_4.sqlite'
DB=OUT/'egor_v4_5.sqlite'
MODS=(9,37,73,333,657,2701,24309)
def dr(x): return 0 if x==0 else 1+(x-1)%9
def A(m): return 11*m*m+m
def B(m): return 11*m*m+10*m
def pop(m): return m*(2*m+1)
def concat(a,b): return int(str(a)+str(b))
def run():
    assert PARENT.exists()
    shutil.copyfile(PARENT,DB)
    c=sqlite3.connect(DB)
    old_names=[r[0] for r in c.execute("select name from sqlite_master where type='table' order by name")]
    old_count=sum(c.execute(f'SELECT count(*) FROM "{n}"').fetchone()[0] for n in old_names)
    def ledger(name, fields, rows):
        rows=list(rows)
        c.execute('CREATE TABLE '+name+' ('+','.join(f'{k} {t}' for k,t in fields)+')')
        c.executemany('INSERT INTO '+name+' VALUES ('+','.join('?' for _ in fields)+')',rows)
        with (OUT/(name+'.csv')).open('w',newline='') as f:
            w=csv.writer(f);w.writerow([k for k,t in fields]);w.writerows(rows)
    checks=0
    rows=[]
    for n in range(1,9):
        p=concat(n,n+1); s=n+n+1
        assert p==11*n+1 and sum(map(int,str(p)))==s and dr(p)==dr(s)
        if n>1: assert p-rows[-1][1]==11 and s-rows[-1][2]==2
        checks+=1
        rows.append((n,p,s,dr(p)))
    ledger('v45_progression',[(x,'INTEGER') for x in ['n','pair','population','root']],rows)
    rows=[]
    for m in range(1,5):
        a=sum(concat(2*j-1,2*j) for j in range(1,m+1)); b=sum(concat(2*j,2*j-1) for j in range(1,m+1)); s=sum(range(1,2*m+1))
        assert (a,b,s)==(A(m),B(m),pop(m)) and a-s==9*m*m and b-a==9*m and a+b==11*s and dr(a)==dr(b)==dr(s)
        checks+=1; rows.append((m,a,b,s,b-a,a-s,dr(a)))
    ledger('v45_accumulation',[(x,'INTEGER') for x in ['m','original','mirror','population','mirror_difference','population_difference','root']],rows)
    f=[0,1]
    for _ in range(22): f.append(sum(f[-2:]))
    rows=[]
    for k in range(2,22):
        a,b=f[k],f[k+1]; delta=b-a-1
        assert delta==f[k-1]-1
        # Two separate definitions: fixed coefficient vs actual variable-width concatenation.
        lin=10*a+b; control=11*a+1; x=concat(a,b); y=concat(a,a+1)
        assert lin-control==delta
        if b<10 and a+1<10: assert x-y==delta
        checks+=1; rows.append((k-1,k,a,b,a+1,delta,lin,control,x,y,x-y))
    ledger('v45_bifurcation',[(x,'INTEGER') for x in ['step','k','F_k','F_next','consecutive_next','endpoint_delta','linear_fib','linear_control','decimal_fib','decimal_control','decimal_delta']],rows)
    rows=[]; fibers=[]
    for q in MODS:
        aa=[A(m)%q for m in range(q)]; bb=[B(m)%q for m in range(q)]
        cc=Counter(zip(aa,bb)); hist=Counter(cc.values())
        for m in range(q):
            assert (bb[m]-aa[m])%q==9*m%q and (1+44*aa[m])%q==(22*m+1)**2%q and A(m+q)%q==aa[m] and B(m+q)%q==bb[m]
            checks+=1
        # 22 is invertible for every chosen modulus, so the polynomial's least period is q.
        assert gcd(22,q)==1
        # Complete square maps are bijective affine changes of input and output.
        assert gcd(44,q)==1 and len(set(aa))==len(set(bb))==len({m*m%q for m in range(q)})
        rows.append((q,q,len(set(aa)),len(set(bb)),len(cc)))
        for size,number in sorted(hist.items()): fibers.append((q,size,number))
    ledger('v45_modular_census',[(x,'INTEGER') for x in ['modulus','period','original_image','mirror_image','joint_image']],rows)
    ledger('v45_joint_fibers',[(x,'INTEGER') for x in ['modulus','fiber_size','fiber_count']],fibers)
    assert rows[-1]==(24309,24309,2812,2812,10804)
    ops=[('v45_alternating_accumulation','m=1..4 decimal pairs; all integer m polynomial extension','A=11*m*m+m; S=m*(2*m+1)','A-S=9*m*m','User alternating accumulation; V4.5 extension'),('v45_mirror_accumulation','m=1..4 decimal pairs; all integer m polynomial extension','B=11*m*m+10*m','B-A=9*m; A+B=11*S','V4.5 mirror extension'),('v45_fibonacci_bifurcation','F0=0,F1=1; k>=2','F[k+1]-(F[k]+1)=F[k-1]-1','First nonzero at k=4; variable-width concatenation separate','User lemma; V4.5 explicit representation'),('v45_quadratic_crt','moduli 9,37,73,333,657,2701,24309','1+44*A=(22*m+1)^2','image equals square census; joint image 10804 mod24309','V4.5 derived extension')]
    c.executemany('INSERT INTO recursive_operators VALUES (?,?,?,?,?)',ops)
    c.commit()
    # Compare every inherited row in both directions via ordered streaming, except the intentionally extended operator registry.
    c.execute('ATTACH DATABASE ? AS parent',(str(PARENT),))
    for n in old_names:
        if n=='recursive_operators':
            assert c.execute(f'SELECT count(*) FROM (SELECT * FROM parent."{n}" EXCEPT SELECT * FROM main."{n}")').fetchone()[0]==0
            continue
        assert c.execute(f'SELECT count(*) FROM main."{n}"').fetchone()==c.execute(f'SELECT count(*) FROM parent."{n}"').fetchone()
        for a,b in zip(c.execute(f'SELECT * FROM main."{n}" ORDER BY rowid'),c.execute(f'SELECT * FROM parent."{n}" ORDER BY rowid')): assert a==b
    names=[r[0] for r in c.execute("select name from main.sqlite_master where type='table'")]
    count=sum(c.execute(f'SELECT count(*) FROM main."{n}"').fetchone()[0] for n in names)
    assert c.execute('PRAGMA main.integrity_check').fetchone()==('ok',)
    c.close()
    result={'parent_tables':len(old_names),'tables':len(names),'parent_rows':old_count,'rows':count,'new_rows':count-old_count,'checks':checks,'new_operators':len(ops),'parent_rows_verified':True,'integrity':'ok','crt_census':rows,'scope':'Four actual decimal pair accumulations; polynomial extension beyond four; twenty Fibonacci edges; seven complete modular periods.'}
    (OUT/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    (OUT/'README.md').write_text('# EGOR V4.5 — Fibonacci–consecutive recursive harvest\n\nUser source: Fibonacci–Consecutive Path Bifurcation & Population Invariants, supplied in conversation. New tables retain progression, alternating pair sums, bifurcation and separate fixed-coefficient and variable-width decimal encodings, modular census and fibers. Original parent tables preserved; four new recursive operators appended. Run farm_fibonacci.py beside the V4.4 parent directory.\n')
    files=[p for p in OUT.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt']
    (OUT/'SHA256SUMS.txt').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in sorted(files)))
    z=OUT.parent/(OUT.name+'.zip')
    with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f:
        for p in sorted(OUT.iterdir()):
            if p.is_file(): f.write(p,OUT.name+'/'+p.name)
    with zipfile.ZipFile(z) as f: assert f.testzip() is None
    print(json.dumps(result,indent=2))
if __name__=='__main__':run()
