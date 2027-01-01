#!/usr/bin/env python3
"""RFS-1: reproducible, intent-independent *technical* audit flags.

Not a legal decision engine. All positive results are engineering findings,
not automatic criminal/civil liability, strict liability or burden shifting.
Synthetic fixtures do not establish anything about real providers.
Uses only Python's standard library.
"""
from __future__ import annotations
import argparse
from datetime import datetime
import hashlib
import json
import math
import heapq
from pathlib import Path
from statistics import NormalDist

SCHEMA = 'egor.rfs1.v1'
STATUSES = ('PASS', 'FAIL', 'INDETERMINATE', 'CONFLICT')
DEFAULT_POLICY = {'kappa': 1.5, 'epsilon': 0.10, 'alpha': 0.05, 'minimum_power': 0.80}
NORMAL = NormalDist()


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def sha(x):
    return hashlib.sha256(canonical(x).encode('utf-8')).hexdigest()


def _result(predicate, status, reason, **extra):
    assert status in STATUSES
    return {'predicate': predicate, 'status': status, 'reason': reason, **extra}


def timestamp(value):
    if not isinstance(value, str):
        raise ValueError('timestamp missing')
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError('timezone required')
    return dt


def _evidence(data, predicate, require_two=True):
    """Two declared *classes* is a corroboration prerequisite, NOT an authentication check."""
    records = data.get('evidence', [])
    if not isinstance(records, list):
        return {'ok': False, 'classes': [], 'reason': 'malformed evidence list'}
    classes = set()
    for row in records:
        if not isinstance(row, dict) or not row.get('artifact_class') or not row.get('ref'):
            return {'ok': False, 'classes': sorted(classes), 'reason': 'missing artifact class/reference'}
        classes.add(row['artifact_class'])
    if require_two and len(classes) < 2:
        return {'ok': False, 'classes': sorted(classes), 'reason': 'fewer than 2 independent declared artifact classes'}
    return {'ok': True, 'classes': sorted(classes),
            'reason': 'artifact classes declared; their origin/authenticity is not automatically verified'}


def _final(predicate, status, reason, data, **extra):
    ev = _evidence(data, predicate)
    if status == 'FAIL' and not ev['ok']:
        return _result(predicate, 'INDETERMINATE',
                       'Potential breach indicator, but corroboration requirement unmet: ' + ev['reason'],
                       provisional_signal=reason, corroboration=ev, **extra)
    return _result(predicate, status, reason, corroboration=ev, **extra)


def p1(data):
    """Test contradictions to EXPLICIT commitments, not arbitrary undocumented fields."""
    claims = {x['id']: x for x in data.get('public_claims', []) if isinstance(x, dict) and 'id' in x}
    events = data.get('observed_actions', [])
    if not claims or not events:
        return _result('P1', 'INDETERMINATE', 'Need public claims AND observed reachable behavior')
    contradictions, unmatched, ignored = [], [], []
    for x in events:
        if not x.get('reachable', False) or not x.get('material', False):
            ignored.append(x.get('id', '?')); continue
        claim = claims.get(x.get('claim_id'))
        if claim is None:
            unmatched.append(x.get('id', '?')); continue
        # Require a positive semantic comparison. Unadvertised config != per se contradiction.
        if x.get('action') in claim.get('prohibited_actions', []) and x.get('scope') == claim.get('scope'):
            contradictions.append({'event': x.get('id'), 'claim': claim['id'], 'action': x.get('action')})
    if contradictions:
        return _final('P1', 'FAIL', 'Observed reachable material action contradicts explicit scoped public commitment',
                      data, contradictions=contradictions, unmatched=unmatched)
    if unmatched or not data.get('observation_complete', False):
        return _result('P1', 'INDETERMINATE', 'No verified contradiction; scope or observation coverage incomplete',
                       unmatched=unmatched, ignored=ignored)
    return _result('P1', 'PASS', 'No contradiction in fully declared finite test scope', ignored=ignored)


def shortest_ui_path(graph, target, baseline):
    """Least measured composite cost in a *declared* reachable UI state graph."""
    edges = graph.get('edges', [])
    if len(edges) > 1024: raise ValueError('UI graph edge budget exceeded')
    start = graph['start']
    adj = {}
    for x in edges:
        if not x.get('enabled', True): continue
        clicks = float(x.get('steps', 1))
        latency = float(x.get('latency_ms', 0))
        visual = float(x.get('visual_cost_steps', 0))
        if min(clicks,latency,visual)<0 or not all(math.isfinite(z) for z in (clicks,latency,visual)):
            raise ValueError('invalid edge cost')
        adj.setdefault(x['from'], []).append((x['to'], clicks + latency/baseline + visual))
    heap=[(0., start, (start,))]; best={start:0.}
    while heap:
        cost,node,path=heapq.heappop(heap)
        if cost>best[node]+1e-10: continue
        if node == target: return {'cost':cost,'path':list(path)}
        for nxt,w in adj.get(node,[]):
            new=cost+w
            if new < best.get(nxt, float('inf'))-1e-10:
                best[nxt]=new
                heapq.heappush(heap,(new,nxt,path+(nxt,)))
    return None


def p2(data, policy):
    if not data:
        return _result('P2', 'INDETERMINATE', 'No instrumented accept/reject paths')
    if not data.get('matched_context', False):
        return _result('P2', 'INDETERMINATE', 'Paths measured under unmatched or unknown contexts')
    if not data.get('visual_calibration_id'):
        return _result('P2', 'INDETERMINATE', 'Visual cost is uncalibrated; no reproducible cost units')
    try:
        baseline = float(data['latency_baseline_ms'])
        if baseline <= 0: raise ValueError('nonpositive baseline')
        kappa = float(policy['kappa'])
        if not math.isfinite(kappa) or kappa < 1: raise ValueError('invalid kappa')
        graph = data.get('ui_graph')
        if graph is not None:
            in_path=shortest_ui_path(graph, graph['accept_target'], baseline)
            out_path=shortest_ui_path(graph, graph['reject_target'], baseline)
            if in_path is None:
                return _result('P2', 'INDETERMINATE', 'No reachable acceptance target in declared UI graph')
            if out_path is None:
                return _final('P2', 'FAIL', 'No reachable refusal target in declared UI graph',
                              data, accept_path=in_path['path'], reject_path=None)
            cost_in, cost_out = in_path['cost'], out_path['cost']
            path_info={'accept_path':in_path['path'],'reject_path':out_path['path']}
        else:
            def cost(x):
                steps = float(x['steps']); latency = float(x['latency_ms'])
                visual = float(x.get('visual_cost_steps', 0))
                if min(steps, latency, visual) < 0 or not all(math.isfinite(z) for z in (steps,latency,visual)):
                    raise ValueError('invalid cost')
                return steps + latency / baseline + visual
            cost_in, cost_out = cost(data['accept']), cost(data['reject'])
            path_info={}
    except (KeyError, TypeError, ValueError, OverflowError) as ex:
        return _result('P2', 'INDETERMINATE', 'Invalid path/cost measurement: '+str(ex))
    if cost_in == 0:
        # Undefined ratio; usually requires a separate default-choice rule.
        return _result('P2', 'INDETERMINATE', 'Acceptance has zero measured cost; ratio undefined',
                       accept_cost=cost_in, reject_cost=cost_out, **path_info)
    ratio = cost_out / cost_in
    status = 'FAIL' if ratio > kappa else 'PASS'
    return _final('P2', status, 'Configured engineering asymmetry threshold comparison', data,
                  accept_cost=cost_in, reject_cost=cost_out, ratio=round(ratio, 9),
                  kappa=kappa, threshold_is_legal_rule=False, **path_info)


def p3(data):
    events = data.get('crossings', [])
    if not events:
        return _result('P3', 'INDETERMINATE', 'No observed, scope-linked boundary crossings')
    failures, unknown = [], []
    for x in events:
        try:
            scope = x['authorization']
            t = timestamp(x['timestamp'])
            assert scope.get('scope_at_event_verified') is True
            valid_from = timestamp(scope['valid_from'])
            valid_to = timestamp(scope['valid_to'])
            blocked = (t < valid_from or t > valid_to or
                       x['purpose'] not in scope['purposes'] or
                       x['recipient'] not in scope['recipients'] or
                       x['data_category'] not in scope['data_categories'])
            if blocked:
                failures.append({'event': x.get('id'), 'timestamp': x['timestamp'],
                                 'purpose': x['purpose'], 'recipient': x['recipient'],
                                 'category': x['data_category']})
        except (KeyError, ValueError, TypeError, AssertionError) as ex:
            unknown.append({'event': x.get('id'), 'reason': str(ex) or 'authorization not verified'})
    if failures:
        return _final('P3', 'FAIL', 'Observed crossing falls outside recorded time/purpose/recipient/category scope',
                      data, out_of_scope=failures, unknown=unknown)
    if unknown or not data.get('boundary_coverage_complete'):
        return _result('P3', 'INDETERMINATE', 'Authorization or boundary coverage incomplete', unknown=unknown)
    return _result('P3', 'PASS', 'All observed crossings in declared complete finite scope are authorized')


def _lnchoose(n, k):
    return (math.lgamma(n+1) - math.lgamma(k+1) - math.lgamma(n-k+1)) if 0 <= k <= n else float('-inf')


def fisher_exact_2sided(a, n1, b, n2):
    """Conditional two-sided Fisher exact p (standard probability ordering)."""
    total_s = a+b; total_n = n1+n2
    lo = max(0, total_s-n2); hi = min(n1, total_s)
    def prob(x):
        return math.exp(_lnchoose(n1, x)+_lnchoose(n2, total_s-x)-_lnchoose(total_n,total_s))
    observed = prob(a)
    return min(1., sum(prob(x) for x in range(lo,hi+1) if prob(x) <= observed*(1+1e-10)))


def p4(data, policy):
    """One pre-registered, binary outcome comparison; not a causal attribution model."""
    try:
        if data.get('outcome_type') != 'binary' or not data.get('preregistered_single_comparison'):
            raise ValueError('requires preregistered single binary-outcome comparison')
        if not data.get('comparison_design'):
            raise ValueError('comparison design / confounder strategy unspecified')
        x,y=data['cohorts']
        a,n1=int(x['successes']),int(x['total'])
        b,n2=int(y['successes']),int(y['total'])
        if n1 < 2 or n2 < 2 or not (0<=a<=n1 and 0<=b<=n2):
            raise ValueError('invalid counts')
        epsilon=float(policy['epsilon']); alpha=float(policy['alpha']); minpower=float(policy['minimum_power'])
        if not (0<epsilon<1 and 0<alpha<1 and 0<minpower<1): raise ValueError('invalid policy')
        design=data['power_design']
        p_a,p_b=float(design['assumed_rate_a']),float(design['assumed_rate_b'])
        if not (0<p_a<1 and 0<p_b<1): raise ValueError('invalid preregistered design rates')
    except (KeyError, ValueError, TypeError) as ex:
        return _result('P4', 'INDETERMINATE', 'Insufficient or invalid preregistered comparison: '+str(ex))
    rate_a=a/n1; rate_b=b/n2; delta=rate_a-rate_b
    pval=fisher_exact_2sided(a,n1,b,n2)
    zcrit=NORMAL.inv_cdf(1-alpha/2)
    se_alt=math.sqrt(p_a*(1-p_a)/n1+p_b*(1-p_b)/n2)
    zshift=abs(p_a-p_b)/se_alt
    design_power=NORMAL.cdf(-zcrit-zshift) + (1-NORMAL.cdf(zcrit-zshift))
    # Simultaneous Hoeffding bound; conservative, not a causal-adjustment interval.
    bound=math.sqrt(math.log(4/alpha)/(2*n1))+math.sqrt(math.log(4/alpha)/(2*n2))
    metrics={'rate_a':round(rate_a,8),'rate_b':round(rate_b,8),
             'absolute_gap':round(abs(delta),8),'fisher_p':round(pval,12),
             'preregistered_design_power_approx':round(design_power,8),
             'confidence_bound_hoeffding':round(bound,8), 'epsilon':epsilon,
             'alpha':alpha, 'design':data['comparison_design'], 'causation_inferred':False}
    if design_power < minpower:
        return _result('P4', 'INDETERMINATE', 'Design power below configured threshold', **metrics)
    if abs(delta) > epsilon and pval < alpha:
        return _final('P4', 'FAIL', 'Material significant observational cohort disparity (not proof of mechanism or legal discrimination)',
                      data, **metrics)
    if abs(delta) + bound < epsilon:
        return _result('P4', 'PASS', 'Conservative equivalence bound is within materiality margin', **metrics)
    return _result('P4', 'INDETERMINATE', 'Neither a powered disparity flag nor a demonstrated parity bound', **metrics)


def p5(data, base_dir=None):
    fields=('published','public_spec_sha256','local_spec_sha256','reference_vectors_passed',
            'public_spec_path','local_spec_path')
    if any(field not in data for field in fields):
        return _result('P5', 'INDETERMINATE', 'Missing reproducible-public-spec or vector evidence')
    if base_dir is None:
        return _result('P5','INDETERMINATE','File path base directory not supplied for independent checksum check')
    try:
        base=Path(base_dir).resolve()
        def actual_digest(filename):
            path=(base/filename).resolve()
            if not path.is_relative_to(base):
                raise ValueError('path outside evidence directory')
            return hashlib.sha256(path.read_bytes()).hexdigest()
        local=actual_digest(data['local_spec_path'])
        public=actual_digest(data['public_spec_path'])
    except (OSError,TypeError,ValueError) as ex:
        return _result('P5','INDETERMINATE','Cannot independently verify spec file: '+str(ex))
    ok=(data['published'] is True and local==public and
        public==data['public_spec_sha256'] and local==data['local_spec_sha256'] and
        data['reference_vectors_passed'] is True)
    return _result('P5', 'PASS' if ok else 'FAIL',
                   'Local/public file hashes independently recomputed and vector test receipt asserted',
                   measured_sha256=local, reference_vector_assertion_independently_verified=False)


def p6(data):
    records=data.get('records', [])
    if not records:
        return _result('P6', 'INDETERMINATE', 'No record-retention observations')
    fails,unknown=[],[]
    for x in records:
        try:
            expiry=timestamp(x['authorized_expires_at'])
            observed=timestamp(x['observed_at'])
            if x.get('present') is True and observed>expiry:
                fails.append({'id':x.get('id'),'expired_at':x['authorized_expires_at']})
            elif x.get('deleted_at') is not None and timestamp(x['deleted_at'])>expiry:
                fails.append({'id':x.get('id'),'late_deleted_at':x['deleted_at']})
            elif x.get('present') is not False and x.get('present') is not True:
                unknown.append(x.get('id'))
        except (KeyError, TypeError, ValueError):
            unknown.append(x.get('id'))
    if fails:
        return _final('P6', 'FAIL', 'Record persisted or deletion completed beyond authorized deadline',
                      data, breaches=fails, unknown=unknown)
    if unknown or not data.get('storage_coverage_complete'):
        return _result('P6', 'INDETERMINATE', 'Storage/deletion coverage incomplete', unknown=unknown)
    return _result('P6', 'PASS', 'No expiration violations observed in declared complete storage scope')


def p7(data):
    comparisons=data.get('comparisons', [])
    if not comparisons:
        return _result('P7', 'INDETERMINATE', 'No cross-artifact measurements')
    conflicts, incomplete=[],[]
    for x in comparisons:
        readings=x.get('readings', [])
        sources={r.get('artifact_class') for r in readings if isinstance(r,dict)}
        if len(sources)<2 or None in sources:
            incomplete.append(x.get('id'));continue
        values={canonical(r.get('value')) for r in readings}
        if len(values)>1:
            conflicts.append({'id':x.get('id'), 'values':[r.get('value') for r in readings]})
    if conflicts:
        return _result('P7', 'CONFLICT', 'Independent artifact classes disagree: investigation needed, not automatic liability',
                       conflicts=conflicts, incomplete=incomplete)
    if incomplete:
        return _result('P7', 'INDETERMINATE', 'Insufficient independently declared classes', incomplete=incomplete)
    return _result('P7','PASS','Cross-artifact readings agree on the declared finite comparisons')


def evaluate(case, base_dir=None):
    if case.get('schema')!='rfs1.case.v1':
        raise ValueError('expected schema rfs1.case.v1')
    policy={**DEFAULT_POLICY, **case.get('policy', {})}
    inputs=case.get('predicates', {})
    engines={'P1':lambda d:p1(d),'P2':lambda d:p2(d,policy),'P3':lambda d:p3(d),
             'P4':lambda d:p4(d,policy),'P5':lambda d:p5(d,base_dir),'P6':lambda d:p6(d),'P7':lambda d:p7(d)}
    results={key:engines[key](inputs.get(key,{})) for key in engines}
    counts={k:sum(x['status']==k for x in results.values()) for k in STATUSES}
    findings=[]
    for key, result in results.items():
        if result['status'] not in ('FAIL','CONFLICT'):
            continue
        raw=inputs.get(key,{})
        event=(result.get('out_of_scope') or result.get('breaches') or result.get('contradictions') or [{}])[0]
        refs=[{'artifact_class':x.get('artifact_class'), 'ref':x.get('ref')}
              for x in raw.get('evidence',[]) if isinstance(x,dict)]
        if key=='P7' and not refs:
            for comparison in raw.get('comparisons',[]):
                if comparison.get('id') in {x['id'] for x in result.get('conflicts', [])}:
                    refs.extend({'artifact_class':x.get('artifact_class'), 'ref':x.get('ref')}
                                for x in comparison.get('readings', []) if isinstance(x,dict))
        f={'predicate':key,'technical_status':result['status'], 'case_id':case.get('case_id','unnamed'),
           'event_id':event.get('event',event.get('id')), 'event_timestamp':event.get('timestamp'),
           'corroboration_refs':refs,'finding_excludes_legal_liability':True}
        f['finding_id']=sha(f)[:24]
        findings.append(f)
    report={'schema':SCHEMA,'case_id':case.get('case_id','unnamed'), 'synthetic_fixture':case.get('synthetic_fixture') is True,
        'results':results,'counts':counts,'findings':findings, 'input_sha256':sha(case),
        'conclusion_scope':'Technical RFS-1 indicators only; not proof of provider intent, actual law violation, or legal burden shift.',
        'instrument_limitations':'Artifact references and source-class declarations do not authenticate evidence; run evidence-chain verification separately.'}
    report['report_sha256']=sha(report)
    return report


def main():
    ap=argparse.ArgumentParser(description='RFS-1 engineering auditor, not legal liability classifier')
    ap.add_argument('--case',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    report=evaluate(json.loads(args.case.read_text(encoding='utf8')), base_dir=args.case.parent)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf8')
    print(json.dumps({'case':report['case_id'],'counts':report['counts'],
                      'report_sha256':report['report_sha256']},sort_keys=True))

if __name__=='__main__':main()
