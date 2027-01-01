#!/usr/bin/env python3
"""Egor v29 coordinator: retain v28 and add exact arithmetic twin verification."""
from __future__ import annotations
import json
import egor_v28
import igor_twins_v29

def verify():
    previous = egor_v28.verify()
    assert previous['status'] == 'PASS'
    current = igor_twins_v29.run(max_k=120)
    assert current['number_of_complementary_fraction_tests'] == 1336
    assert current['modular_predicate_checks'] == 1200
    assert current['selected']['k_18']['N_mod_999999'] == 0
    assert current['selected']['prime_index_n'] == 12612600
    return {'schema':'egor.coordinator.v29', 'status':'PASS',
            'previous_status':previous['status'],
            'decimal_fraction_checks':current['number_of_complementary_fraction_tests'],
            'modular_checks':current['modular_predicate_checks'],
            'first_999999_repeat_index':18,
            'external_world_first_claims':0,
            'independently_checked_prime_index':12612600}

if __name__=='__main__':
    print(json.dumps(verify(), indent=2, sort_keys=True))
