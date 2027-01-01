#!/usr/bin/env python3
"""Egor v28: independent geometry, rational-family rank, eigenpair and certificate checks.

All ZEOM operator results here use a clearly labeled SYNTHETIC 36x36 matrix,
not any private/unprovided ZEOM 36x36 dataset. No FoSeRL method is reproduced.
"""
from __future__ import annotations
import argparse
import csv
import json
import math
import random
from pathlib import Path
import numpy as np

SOURCE_IDS=['2610.08676','2610.11866','2610.04754']

def wheel_geometry(n:int)->dict:
    if n<3: raise ValueError('n >= 3')
    s=math.sin(math.pi/n)
    polygon=n*s
    outer_polygon=polygon/(1+s)
    # Exact convex-hull perimeter of tangent disks centered at vertices of N-gon:
    # 2*N*r+2*pi*r, divided by diameter of bounding outer circle 2*(rho+r).
    hull=(n+math.pi)*s/(1+s)
    # Total boundary length of union of tangent disks, including inner arcs.
    raw_disks=n*math.pi*s/(1+s)
    return {'N':n, 'center_polygon_ratio':polygon,
            'center_error':math.pi-polygon,
            'polygon_over_outer_diameter':outer_polygon,
            'outer_reference_error':math.pi-outer_polygon,
            'convex_hull_over_outer_diameter':hull,
            'convex_hull_error':math.pi-hull,
            'exposed_disk_boundary_over_outer_diameter':raw_disks,
            'center_polygon_circumference_relative_error':(math.pi-polygon)/math.pi,
            'remark':'Synthetic ideal tangent planar disks; sphere rolling mechanics not modeled.'}

def q_matrix()->np.ndarray:
    q=np.eye(36)
    q[2,2]=3/5; q[2,3]=-4/5; q[3,2]=4/5; q[3,3]=3/5
    q[10,10]=3/5; q[10,11]=-4/5; q[11,10]=4/5; q[11,11]=3/5
    return q

def diagonal(t:float)->np.ndarray:
    return np.asarray([0.,0.,float(t),*range(1,34)],dtype=float)

def family(t:float):
    q=q_matrix(); d=diagonal(t)
    return (q*d)@q.T

def exact_stratum_rank(t:float)->int:
    return 33 if t==0 else 34

def analytic_pseudoinverse(t:float)->np.ndarray:
    q=q_matrix();d=diagonal(t)
    dd=np.asarray([0 if k==0 else 1/k for k in d])
    return (q*dd)@q.T

def penrose_checks(t:float)->dict:
    a=family(t);p=analytic_pseudoinverse(t)
    residuals=[np.linalg.norm(a@p@a-a,ord='fro'),
        np.linalg.norm(p@a@p-p,ord='fro'),
        np.linalg.norm(a@p-(a@p).T,ord='fro'),
        np.linalg.norm(p@a-(p@a).T,ord='fro')]
    relatives=[residuals[0]/max(1,np.linalg.norm(a,'fro')), residuals[1]/max(1,np.linalg.norm(p,'fro')), residuals[2]/max(1,np.linalg.norm(a@p,'fro')),residuals[3]/max(1,np.linalg.norm(p@a,'fro'))]
    return {'t':t, 'symbolic_rank':exact_stratum_rank(t),
            'numeric_rank_threshold_1e_minus_8':int(np.linalg.matrix_rank(a,tol=1e-8)),
            'penrose_residuals':residuals,
            'max_penrose_residual':float(max(residuals)),
            'max_relative_penrose_residual':float(max(relatives)),
            'numerical_fidelity':'PRECISION_LIMIT' if max(relatives)>1e-8 else 'PASS',
            'pseudoinverse_exists':True,
            'generic_formula_at_t_zero':'undefined_due_to_pole' if t==0 else 'applicable'}

def normalized_eigenpair_residual(a,lam,v)->float:
    v=np.asarray(v,dtype=float)
    return float(np.linalg.norm(a@v-lam*v)/((np.linalg.norm(a,2)+abs(lam))*np.linalg.norm(v)))

def eigenpair_checks():
    a=family(.125)
    clean=np.zeros(36);clean[4]=1
    corrupt=clean.copy();corrupt[5]=.25
    q=q_matrix()
    return {'matrix_dimension':36,'orthogonality_error':float(np.linalg.norm(q.T@q-np.eye(36))),
            'valid_eigenpair':{'lambda':2.,'residual':normalized_eigenpair_residual(a,2,clean)},
            'corrupted_eigenpair':{'lambda':2.,'residual':normalized_eigenpair_residual(a,2,corrupt)},
            'acceptance_threshold':1e-6,
            'valid_accepted':normalized_eigenpair_residual(a,2,clean)<1e-6,
            'corrupt_rejected':normalized_eigenpair_residual(a,2,corrupt)>1e-6}

def gate(quantifier:str, evidence:str, *, proof:dict|None=None,
         observations:list[int]|None=None, confidence:float=0.95)->dict:
    """Minimal scope gate, NOT a FoSeRL barrier proof or an RL certification."""
    if quantifier not in ('all_admissible','iid_distribution'):
        raise ValueError('quantifier invalid')
    if evidence not in ('uniform_analytic_bound','finite_iid_episodes'):
        raise ValueError('evidence invalid')
    result={'quantifier':quantifier,'evidence':evidence,'scope_valid':False,
            'label':'INDETERMINATE'}
    if evidence=='uniform_analytic_bound':
        # Interpret proof only for fully specified synthetic scalar loss model.
        verified=bool(proof and proof.get('model')=='square_loss'
                      and isinstance(proof.get('max_attack_abs'),(int,float))
                      and isinstance(proof.get('claimed_loss_bound'),(int,float))
                      and proof['max_attack_abs']>=0
                      and proof['claimed_loss_bound']+1e-14>=proof['max_attack_abs']**2)
        result.update({'proof_checked':verified,'proof':proof})
        result['scope_valid']=verified and quantifier=='all_admissible'
    if evidence=='finite_iid_episodes':
        usable=(observations is not None and len(observations)>0
                and 0<confidence<1 and all(x in (0,1) for x in observations))
        n=len(observations) if usable else 0
        fails=sum(observations) if usable else 0
        result.update({'sample_n':n,'failures':fails,'confidence':confidence,
                    'assumptions':'iid Bernoulli samples from specified distribution; fixed sample size',
                    'distribution':'SYNTHETIC Bernoulli(0.005)'})
        if usable and fails==0:
            result['one_sided_failure_upper_bound']=1-(1-confidence)**(1/n)
        else:
            result['one_sided_failure_upper_bound']=None
        result['scope_valid']=usable and quantifier=='iid_distribution'
    result['label']='VERIFIED_SCOPE' if result['scope_valid'] else 'REJECTED_SCOPE_PROMOTION_OR_MISSING_EVIDENCE'
    return result

def run()->dict:
    ns=[3,4,6,12,24,48,96,100,192,384,768,1000]
    geom=[wheel_geometry(n) for n in ns]
    strata=[penrose_checks(t) for t in [0,1e-10,1e-6,.125,1.0]]
    z=eigenpair_checks()
    rng=random.Random(20261009)
    synthetic_episodes=[int(rng.random()<.005) for _ in range(100)]
    proof={'model':'square_loss','max_attack_abs':.1,'claimed_loss_bound':.01}
    certificates={'valid_worst_case_synthetic':gate('all_admissible','uniform_analytic_bound',proof=proof),
                  'valid_finite_synthetic':gate('iid_distribution','finite_iid_episodes',observations=synthetic_episodes),
                  'invalid_promotion':gate('all_admissible','finite_iid_episodes',observations=synthetic_episodes),
                  'missing_uniform_proof':gate('all_admissible','uniform_analytic_bound')}
    assert all(x['max_relative_penrose_residual']<1e-12 for x in strata if x['t']>=.125 or x['t']==0)
    assert any(x['numerical_fidelity']=='PRECISION_LIMIT' for x in strata if x['t']==1e-10)
    assert all(x['symbolic_rank']==(33 if x['t']==0 else 34) for x in strata)
    assert z['valid_accepted'] and z['corrupt_rejected']
    assert not certificates['invalid_promotion']['scope_valid']
    assert abs(geom[0]['center_polygon_ratio']-3*math.sqrt(3)/2)<1e-12
    assert abs(geom[-1]['exposed_disk_boundary_over_outer_diameter']-math.pi**2)<0.04
    return {'schema':'egor.wheel_zeom.v28','scope':'SYNTHETIC demonstration, not measured actual ZEOM 36x36 operator',
        'provenance':{'seed':20261009,'arxiv_sources':SOURCE_IDS,
          'input_image':'user supplied circle vs atomic wheel infographic'},
        'wheel':geom,'rank_strata':strata,'spectrum':z,'certificates':certificates,
        'summary':{'all_assertions_passed':True, 'existing_ZEOM_operator_tested':False,
          'FoSeRL_barriers_implemented':False, 'world_first_discovery_established':False,
          'technical_novelty':'Comparison of multiple perimeter/diameter observables in one verification gate'}}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--out',default='igor_wheel_zeom_v28_audit.json')
    p.add_argument('--csv',default='igor_wheel_zeom_v28_geometry.csv')
    args=p.parse_args()
    audit=run()
    Path(args.out).write_text(json.dumps(audit,indent=2,sort_keys=True)+'\n',encoding='utf8')
    with open(args.csv,'w',newline='',encoding='utf8') as f:
        keys=[k for k in audit['wheel'][0] if k!='remark'];w=csv.DictWriter(f,fieldnames=keys);w.writeheader()
        for item in audit['wheel']:w.writerow({k:item[k] for k in keys})
    print(json.dumps({'status':'PASS','geometry_cases':len(audit['wheel']),
          'rank_strata':[(x['t'],x['symbolic_rank'],x['numeric_rank_threshold_1e_minus_8']) for x in audit['rank_strata']],
          'max_penrose_residual':max(x['max_penrose_residual'] for x in audit['rank_strata']),
          'precision_limited_strata':[x['t'] for x in audit['rank_strata'] if x['numerical_fidelity']=='PRECISION_LIMIT'],
          'spectral_residuals':audit['spectrum'], 'upper_bound_0_of_100':audit['certificates']['valid_finite_synthetic']['one_sided_failure_upper_bound'],
          'all_from_synthetic_data':True},indent=2))
if __name__=='__main__':main()
