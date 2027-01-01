#!/usr/bin/env python3
"""Egor v0.6 coordinator: preserved v0.5 + 900-triple integer-equilibrium audit."""
from __future__ import annotations
import argparse, hashlib, json
from datetime import datetime, timezone
from pathlib import Path
import egor_v05
import egor_integer_equilibrium as eq

ROOT=Path(__file__).resolve().parent
SCHEMA='egor.unified.v0.6'


def digest(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def new_graph_edges(rows):
    edges=[]
    def add(src,tgt,operator,r):
        edges.append({'source':src,'target':tgt,'operator':operator,'sum_before':r['sum'],
                      'sum_after':r['sum']+r['minimum_external_addition']['added_units'] if operator=='EXTERNAL_ADDITION_AND_TRANSFER' else r['sum'],
                      'evidence':'EXACT_ARITHMETIC','input':r['input']})
    def tri(x):return 'triple:'+','.join(map(str,x))
    def pair(x):return 'pair:'+','.join(map(str,x))
    for r in rows:
        src=tri(r['input'])
        add(src,tri(r['closed_nearest_integer_balance']['target']), 'NEAREST_INTEGER_TRANSFER',r)
        if r['minimum_external_addition']['added_units']:
            add(src,tri(r['minimum_external_addition']['target']),'EXTERNAL_ADDITION_AND_TRANSFER',r)
        add(src,pair(r['direct_pair_merges'][0]['result']),'MERGE_TAIL',r)
        if r['direct_equal_pair_possible']:
            direct=next(m for m in r['direct_pair_merges'] if m['equal'])
            add(src,pair(direct['result']),'DIRECT_EQUAL_PAIR_MERGE',r)
        if r['equal_pair_after_transfers_possible']:
            add(src,pair(r['equal_pair_after_transfers']['target_pair']),'TRANSFER_THEN_EQUAL_PAIR_MERGE',r)
    return edges


def build(root=ROOT):
    upstream=egor_v05.verify(root)
    baseline_v02=json.loads((root/'egor_unified_v02_audit.json').read_text())['payload']
    baseline_v03=json.loads((root/'egor_unified_v03_audit.json').read_text())['payload']
    baseline_v04=json.loads((root/'egor_unified_v04_audit.json').read_text())['payload']
    baseline_v05=json.loads((root/'egor_unified_v05_audit.json').read_text())['payload']
    historical_counts={
        'egregore_foundation_v01':baseline_v02['foundation_typed_edges'],
        'capacity_and_twin_v02':len(baseline_v02['extension_typed_edges']),
        'midpoints_v03':baseline_v03['new_edge_count'],
        'twin_fold_v04':baseline_v04['new_edge_count'],
        'equilibrium_orbits_v05':baseline_v05['new_links_count'],
    }
    assert historical_counts=={'egregore_foundation_v01':1774,'capacity_and_twin_v02':600,
         'midpoints_v03':593,'twin_fold_v04':693,'equilibrium_orbits_v05':1188}
    assert (historical_counts['twin_fold_v04']+historical_counts['equilibrium_orbits_v05']
          ==upstream['combined_v04_v05_edges'])
    prior_total=sum(historical_counts.values())
    now=eq.verify(root/'egor_integer_v06_audit.json')
    records=eq.create_audit()['records']
    edges=new_graph_edges(records)
    counts={name:sum(e['operator']==name for e in edges) for name in sorted(set(x['operator'] for x in edges))}
    assert counts=={'DIRECT_EQUAL_PAIR_MERGE':126,'EXTERNAL_ADDITION_AND_TRANSFER':600,
                    'MERGE_TAIL':900,'NEAREST_INTEGER_TRANSFER':900,
                    'TRANSFER_THEN_EQUAL_PAIR_MERGE':450}
    return {'schema':SCHEMA,'project_name':'Egor (Egregore)',
        'upstream_v05_verified':upstream,'v06_verified':now,
        'v06_typed_links':edges,'v06_new_link_counts':counts,
        'v06_new_links_total':len(edges),
        'previous_link_counts_by_release':historical_counts,
        'all_previous_link_records_count':prior_total,
        'integrated_new_and_upstream_links':prior_total+len(edges),
        'evidence_limits':{
         'near_equilibrium_implies_equal':'FALSE when sum%3 !=0',
         'direct_merge_always_equal':'FALSE',
         'external_units_always_necessary':'FALSE: folding or nearest integer balancing can preserve total',
         'prime_test_from_equilibrium':'NONE',
         'physical_energy_model':'NOT_MODELED',
        }}


def save(root=ROOT,path=None):
    if path is None:path=root/'egor_unified_v06_audit.json'
    payload=build(root)
    envelope={'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),
              'sha256':digest(payload),'payload':payload}
    Path(path).write_text(json.dumps(envelope,indent=2)+'\n',encoding='utf-8')


def verify(root=ROOT,path=None):
    if path is None:path=root/'egor_unified_v06_audit.json'
    obj=json.loads(Path(path).read_text(encoding='utf-8'))
    expected=build(root)
    if obj['schema']!=SCHEMA or obj['sha256']!=digest(obj['payload']) or obj['payload']!=expected:
        raise AssertionError('v0.6 integrated audit mismatch')
    return {'status':'PASS','previous':'PASS','new_cases':900,
            'new_links':len(expected['v06_typed_links']),
            'integrated_links':expected['integrated_new_and_upstream_links']}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['run','verify'])
    ap.add_argument('--workdir',type=Path,default=ROOT)
    ap.add_argument('--out',default='egor_unified_v06_audit.json')
    args=ap.parse_args()
    path=Path(args.out);path=path if path.is_absolute() else args.workdir/path
    if args.command=='run':save(args.workdir,path)
    print(json.dumps(verify(args.workdir,path),indent=2))

if __name__=='__main__':main()
