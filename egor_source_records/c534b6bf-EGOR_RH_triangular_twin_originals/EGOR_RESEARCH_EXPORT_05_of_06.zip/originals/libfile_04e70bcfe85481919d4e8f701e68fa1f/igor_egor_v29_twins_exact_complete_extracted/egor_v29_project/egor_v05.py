#!/usr/bin/env python3
"""Egor v0.5 unified coordinator preserving v0.4 verification and v0.5 orbit rules."""
from __future__ import annotations
import argparse, hashlib, json
from datetime import datetime,timezone
from pathlib import Path
import egor_v04
import egor_equilibrium_orbit as orbit

ROOT=Path(__file__).resolve().parent
SCHEMA='egor.unified.v0.5'

def digest(obj):return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def build(root=ROOT):
    old=egor_v04.verify(root,root/'egor_unified_v04_audit.json')
    new=orbit.verify(root/'twin_midpoints_user_99.csv',root/'egor_equilibrium_v05_audit.json')
    aud=orbit.audit(root/'twin_midpoints_user_99.csv')
    links=orbit.graph_edges(aud)
    return {'schema':SCHEMA,'project_name':'Egor (Egregore)',
            'upstream_v04_verification':old,
            'new_v05_verification':new,
            'new_v05_links':links,
            'new_links_count':len(links),
            'old_v04_links_count':old['new_edges'],
            'combined_v04_and_v05_links_count':old['new_edges']+len(links),
            'note':'v0.4 baseline preserved; older modules and audits independently verified by upstream coordinator; v0.5 adds slot-rotation and single-unit balancing.'}

def save(root=ROOT,out=None):
    if out is None:out=root/'egor_unified_v05_audit.json'
    data=build(root)
    env={'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),
         'sha256':digest(data),'payload':data}
    Path(out).write_text(json.dumps(env,indent=2)+'\n',encoding='utf-8')

def verify(root=ROOT,path=None):
    if path is None:path=root/'egor_unified_v05_audit.json'
    saved=json.loads(Path(path).read_text(encoding='utf-8'))
    expected=build(root)
    if saved['schema']!=SCHEMA or saved['sha256']!=digest(saved['payload']) or saved['payload']!=expected:
        raise AssertionError('Egor v0.5 integrated audit mismatch')
    return {'status':'PASS','upstream':expected['upstream_v04_verification']['status'],
            'orbits':expected['new_v05_verification']['pairs'],
            'new_edges':expected['new_links_count'],
            'combined_v04_v05_edges':expected['combined_v04_and_v05_links_count']}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['run','verify'])
    ap.add_argument('--workdir',type=Path,default=ROOT)
    ap.add_argument('--out',type=Path,default=Path('egor_unified_v05_audit.json'))
    args=ap.parse_args()
    out=args.out if args.out.is_absolute() else args.workdir/args.out
    if args.command=='run':save(args.workdir,out)
    print(json.dumps(verify(args.workdir,out),indent=2))

if __name__=='__main__':main()
