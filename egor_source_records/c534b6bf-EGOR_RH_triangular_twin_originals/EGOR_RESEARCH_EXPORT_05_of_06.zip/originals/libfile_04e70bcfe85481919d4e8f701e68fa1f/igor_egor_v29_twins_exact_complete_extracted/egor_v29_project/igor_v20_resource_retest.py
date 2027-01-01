#!/usr/bin/env python3
"""Audit recovery from v0.20's original too-restrictive ant worker limit."""
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path

import igor_productive_recursive_v20 as v20


def main():
    r=v20.isolated_evaluate('ant_parity_mask',{'holdout_cycles':400},
                            v20.seed_for(20261009,'evaluate/ant_parity_mask/1'),
                            timeout_s=12,max_mib=768)
    d={'schema':'igor.v20.resource_retest',
       'original_event_round':25,
       'original_error':'MemoryError under a 384 MiB RLIMIT_AS worker cap',
       'new_address_space_cap_mib':768,
       'evaluation_ok':r['ok'],
       'original_event_retained_in_checkpoint':True,
       'grade':r.get('result',{}).get('grade'),
       'counterexamples':r.get('result',{}).get('counterexamples'),
       'independent_oracle':r.get('result',{}).get('certificate',{}).get('holdout_exact_grid_match'),
       'generated_utc':datetime.now(timezone.utc).isoformat(),
       'source_sha256':hashlib.sha256(Path(v20.__file__).read_bytes()).hexdigest()}
    if not r['ok'] or d['grade']!='FINITE_VERIFIED' or d['independent_oracle'] is not True:
        raise AssertionError(r)
    path=Path(__file__).with_name('igor_v20_resource_retest.json')
    v20.atomic_json(path,d)
    print(json.dumps(d,indent=2))

if __name__=='__main__':main()
