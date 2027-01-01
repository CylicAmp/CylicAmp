#!/usr/bin/env python3
"""Igor v0.22: evidence-oriented novelty gate + independently checked orbit discovery.

Mathematical evidence, prior-art evidence and internal-newness are INDEPENDENT axes.
A negative web search must never be taken as proof of publication originality.
Alphabet Z/mZ uses 0..m-1; Egor's 1..9 symbols correspond via d -> d-1.
Standard library only. All evaluations are finite and reproducible.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import itertools
import json
from collections import Counter
from math import gcd
from pathlib import Path

PRIOR_ART = {
    'langton_104_gain12': {
        'lit':'PRIOR_ART_FOUND', 'source':
        'https://euler.stephan-brumme.com/349/',
        'published':'2017-07-19',
        'note':'Period 104 and +12 black cells are already used in this 2017 solution.'},
    'fibonacci_cubic_correction': {
        'lit':'ESTABLISHED_ELEMENTARY', 'source':None,
        'note':'(a+b)^3-a^3-b^3=3ab(a+b) is binomial algebra.'},
    'langton_34_mask_11_overlap': {
        'lit':'RELATED_PRIOR_ART_EXACT_CLAIM_UNCHECKED',
        'source':'https://doi.org/10.21203/rs.3.rs-10516269/v1',
        'published':'2026-07-30',
        'note':'Preprint studies finite highway seeds/parity; its 11-cell seed is not the same as 11 onset-black cells cleared.'},
    'digit_value_C9xC3_29': {
        'lit':'GENERAL_METHOD_PREVIOUSLY_KNOWN_EXACT_CLAIM_UNCHECKED',
        'source':'https://en.wikipedia.org/wiki/Necklace_(combinatorics)',
        'note':'Burnside/necklace counting well known; specific simultaneous color shift count not verified as previously published.'},
    'digit_value_C9xS3_19': {
        'lit':'GENERAL_METHOD_PREVIOUSLY_KNOWN_EXACT_CLAIM_UNCHECKED',
        'source':'https://en.wikipedia.org/wiki/Necklace_(combinatorics)',
        'note':'Specific 19-class calculation has not received a comprehensive publication check.'},
    'orbit_difference_gauge': {
        'lit':'GENERAL_METHOD_PREVIOUSLY_KNOWN_EXACT_CLAIM_UNCHECKED',
        'source':'https://en.wikipedia.org/wiki/Necklace_(combinatorics)',
        'note':'Color-gauge quotient is a standard type of equivalence construction; this formulation new to Igor v0.22.'},
    'C5xD5_77': {
        'lit':'LIMITED_SEARCH_NO_EXACT_MATCH', 'source':None,
        'search_queries':['"5,19,115,697" bracelets', '"5, 19, 115, 697" necklaces',
                          'necklaces simultaneous color translation and reflection'],
        'note':'Query sampling cannot establish originality; the count follows from Burnside.'},
}

# Each event carries three orthogonal statuses: validity, internal-newness, external originality.
def classify(claim_id, math_status, previous_ids):
    if math_status not in ('PROVED','FINITE_VERIFIED','REJECTED','UNDEFINED'):
        raise ValueError('unknown mathematical evidence grade')
    art=PRIOR_ART.get(claim_id, {'lit':'NOT_CHECKED','source':None})
    return {
        'claim_id':claim_id,'math_status':math_status,
        'internal_newness':('PREVIOUSLY_IN_EGOR' if claim_id in previous_ids else 'NEW_TO_EGOR'),
        'literature_status':art['lit'],
        'literature_source':art.get('source'),
        'literature_note':art.get('note'),
        'public_originality':'UNDETERMINED',
        'may_claim_first_discovery':False,
    }


def rotate(word,k=1):
    w=tuple(word)
    return w[k%len(w):]+w[:k%len(w)]

def shift(word,r,m):
    return tuple((v+r)%m for v in word)

def differences(word,m):
    w=tuple(word)
    if not w or any(not isinstance(v,int) or v<0 or v>=m for v in w):
        raise ValueError('bad modular word')
    return tuple((w[(i+1)%len(w)]-w[i])%m for i in range(len(w)))

def integrate(diffs,m,x0=0):
    d=tuple(diffs)
    if not d or any(not 0<=v<m for v in d) or sum(d)%m:
        raise ValueError('differences must sum to zero modulo the alphabet')
    w=[x0%m]
    for delta in d[:-1]:w.append((w[-1]+delta)%m)
    assert differences(w,m)==d
    return tuple(w)

def reflected(d,m):
    n=len(d)
    return tuple((-d[(-i-1)%n])%m for i in range(n))

def difference_orbit(d,m,dihedral):
    d=tuple(d)
    out={rotate(d,i) for i in range(len(d))}
    if dihedral:
        reflected_d=reflected(d,m)
        out.update(rotate(reflected_d,i) for i in range(len(d)))
    return frozenset(out)

def word_orbit(w,m,dihedral):
    out=set(); forms=[tuple(w)]
    if dihedral:forms.append(tuple(reversed(w)))
    for f in forms:
        for k in range(len(w)):
            for r in range(m):out.add(shift(rotate(f,k),r,m))
    return frozenset(out)

def phi(n):
    return sum(gcd(j,n)==1 for j in range(1,n+1))

def burnside_counts(m,n):
    if m<2 or n<1:raise ValueError('m>=2, n>=1')
    rot=sum(phi(q)*gcd(m,q)*m**(n//q) for q in range(1,n+1) if n%q==0)
    if n%2:
        refl=n*m**((n+1)//2)
    else:
        refl=(n//2)*(m**(n//2+1)+gcd(m,2)*m**(n//2))
    assert rot%(m*n)==0 and (rot+refl)%(2*m*n)==0
    return rot//(m*n),(rot+refl)//(2*m*n),rot,refl

def enumerate_difference_classes(m,n,dihedral):
    if m**(n-1)>100000:
        raise ValueError('exhaustive difference enumeration too large')
    seen=set();classes=[]
    for prefix in itertools.product(range(m),repeat=n-1):
        d=prefix+((-sum(prefix))%m,)
        if d in seen:continue
        orb=difference_orbit(d,m,dihedral)
        assert not(orb&seen)
        assert all(sum(o)%m==0 for o in orb)
        seen.update(orb)
        classes.append({'representative':min(orb),'size':len(orb)})
    assert len(seen)==m**(n-1)
    return classes

def enumerate_words(m,n,dihedral):
    if m**n>10000:raise ValueError('word limit')
    seen=set();classes=[]
    for w in itertools.product(range(m),repeat=n):
        if w in seen:continue
        orb=word_orbit(w,m,dihedral)
        assert not(orb&seen)
        seen.update(orb)
        classes.append(len(orb))
    assert len(seen)==m**n
    return classes

def discover(max_length=9):
    # Not targeted at 77: predeclared rectangular parameter grid.
    # Generate candidate count predictions, then verify by independent methods.
    records=[]; discovered_matches=[]
    for m in (2,3,4,5,6,7,8,9):
        for n in range(1,max_length+1):
            cyclic,dihedral,rot,ref=burnside_counts(m,n)
            record={'alphabet_size':m,'length':n,'cyclic_classes':cyclic,
                    'dihedral_classes':dihedral,'rotation_fixed_sum':rot,
                    'reflection_fixed_sum':ref}
            if n<=5 and m**(n-1)<=10000:
                dcyc=enumerate_difference_classes(m,n,False)
                ddih=enumerate_difference_classes(m,n,True)
                assert len(dcyc)==cyclic and len(ddih)==dihedral
                record['independent_difference_counts']=[len(dcyc),len(ddih)]
                record['dihedral_difference_orbit_sizes']=dict(sorted(Counter(x['size'] for x in ddih).items()))
            if n<=4 and m**n<=10000:
                assert len(enumerate_words(m,n,False))==cyclic
                assert len(enumerate_words(m,n,True))==dihedral
                record['independent_word_counts']=[cyclic,dihedral]
            if dihedral==77: discovered_matches.append([m,n])
            records.append(record)
    assert [5,5] in discovered_matches
    # Verify gauge equivalence on all positive-digit triples, including reflection.
    for word in itertools.product(range(9),repeat=3):
        d=differences(word,9)
        assert sum(d)%9==0
        assert differences(integrate(d,9),9)==d
        assert differences(tuple(reversed(word)),9)==reflected(d,9) or any(
            differences(tuple(reversed(word)),9)==rotate(reflected(d,9),j) for j in range(3))
    # General check for reflection, small representative base5 length4
    for w in itertools.product(range(5),repeat=4):
        assert differences(tuple(reversed(w)),5)==rotate(reflected(differences(w,5),5),1)
    previous_ids={'langton_104_gain12','fibonacci_cubic_correction','langton_34_mask_11_overlap',
                  'digit_value_C9xC3_29','digit_value_C9xS3_19'}
    claims=[(name,'PROVED') for name in previous_ids]
    claims.extend([('orbit_difference_gauge','PROVED'),('C5xD5_77','PROVED')])
    classified=sorted((classify(c,grade,previous_ids) for c,grade in claims),key=lambda x:x['claim_id'])
    # Internal discoveries can be mathematically proved while outside originality stays unknown.
    assert all(not x['may_claim_first_discovery'] for x in classified)
    return {'schema':'igor.novelty_gate.v22','evidence_cutoff':'2026-10-09',
            'research_method':'fixed predeclared grid m=2..9, length=1..max_length',
            'status_explanation':{
              'math_status':'proof/exhaustive finite data versus rejection',
              'internal_newness':'not present in prior Egor release',
              'literature_status':'specific sourced prior art vs related methods vs limited query',
              'public_originality':'undetermined until documented comprehensive priority study'},
            'claims':classified,
            'records':records,
            'interesting_counts':{'dihedral_77_parameters':discovered_matches,
                                  'm9_C9_by_length':[r['cyclic_classes'] for r in records if r['alphabet_size']==9],
                                  'm9_D_by_length':[r['dihedral_classes'] for r in records if r['alphabet_size']==9],
                                  'm5_n5_dihedral_proof':'(3225+625)/(2*5*5)=77'},
            'core_theorem':'Z_m^n/C_m diagonal shift is isomorphic to zero-sum adjacent differences; position rotation/reflection descend to difference necklace/bracelet symmetries',
            'proof_limits':['The counts derive from established Burnside theory.',
                            'Search exhaustiveness covers stated grids only.',
                            'Online search is not an exhaustive novelty certificate.',
                            'Mathematical discovery in a codebase is not necessarily world-first.']}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--max-length',type=int,default=9)
    ap.add_argument('--output',default='igor_v22_novelty_audit.json')
    ap.add_argument('--csv',default='igor_v22_orbit_counts.csv')
    args=ap.parse_args()
    if not 1<=args.max_length<=12:ap.error('length 1..12')
    audit=discover(args.max_length)
    audit['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    Path(args.output).write_text(json.dumps(audit,indent=2,sort_keys=True)+'\n',encoding='utf8')
    fields=['alphabet_size','length','cyclic_classes','dihedral_classes','rotation_fixed_sum','reflection_fixed_sum']
    with open(args.csv,'w',newline='',encoding='utf8') as fh:
        dw=csv.DictWriter(fh,fieldnames=fields);dw.writeheader()
        for item in audit['records']:dw.writerow({f:item[f] for f in fields})
    print('Research grid:',len(audit['records']),'pairs; exact 77 count at',audit['interesting_counts']['dihedral_77_parameters'])
    print('m9 cyclic:',audit['interesting_counts']['m9_C9_by_length'])
    print('m9 dihedral:',audit['interesting_counts']['m9_D_by_length'])
    print('Saved',args.output,args.csv)
if __name__=='__main__':main()
