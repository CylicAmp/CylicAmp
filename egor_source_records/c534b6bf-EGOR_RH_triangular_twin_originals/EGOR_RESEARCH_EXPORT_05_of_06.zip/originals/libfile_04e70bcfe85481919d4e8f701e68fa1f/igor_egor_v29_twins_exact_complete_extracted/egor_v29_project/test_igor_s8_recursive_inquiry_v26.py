import json
import tempfile
import unittest
from pathlib import Path

import igor_s8_recursive_inquiry_v26 as m
from igor_checkpoint_v25 import read


class S8RecursiveInquiryTests(unittest.TestCase):
    def test_complete_and_no_originality_inflation(self):
        r=m.run(seed=20261009,rounds=50)
        self.assertEqual(r['status'],'EXHAUSTED')
        self.assertEqual(r['rounds_completed'],20)
        self.assertEqual(r['remaining_questions'],0)
        self.assertEqual(r['external_world_first_claims'],0)
        self.assertEqual(sum(r['grade_counts'].values()),20)
        self.assertEqual(len({x['id'] for x in r['events']}),20)

    def test_dependencies_come_before_children(self):
        r=m.run(seed=20261009,rounds=50)
        indices={x['id']:i for i,x in enumerate(r['events'])}
        for e in r['events']:
            if e['parent']:
                self.assertLess(indices[e['parent']],indices[e['id']])

    def test_source_quantities_are_scoped(self):
        r={x['id']:x for x in m.run(seed=20261009,rounds=50)['events']}
        self.assertEqual(r['S8.burden']['metrics']['historical_2008_usd'],781_000_000_000)
        self.assertAlmostEqual(r['S8.burden']['metrics']['daily_minutes'],244*60/365)
        self.assertEqual(r['S8.missing']['metrics']['sample_n'],543)
        self.assertEqual(r['S8.api']['metrics']['default_max_abuse_log_days'],30)
        self.assertEqual(r['S8.intent']['grade'],'OPEN')
        self.assertEqual(r['S8.missing.denominator']['grade'],'REFUTED')

    def test_frechet_bounds_and_unknown_covariance_sign(self):
        r={x['id']:x for x in m.run(seed=20261009,rounds=50)['events']}
        v=r['S8.missing.association']['metrics']
        self.assertAlmostEqual(v['joint_min_approx'],.72)
        self.assertAlmostEqual(v['joint_if_independent'],.74*.98)
        self.assertAlmostEqual(v['joint_max_approx'],.74)
        self.assertLess(v['covariance_min_approx'],0)
        self.assertGreater(v['covariance_max_approx'],0)
        self.assertEqual(r['S8.missing.intersection']['metrics']['lower_fraction_approx'],.72)

    def test_times_not_comprehension(self):
        r={x['id']:x for x in m.run(seed=20261009,rounds=50)['events']}
        v=r['S8.missing.reading']['metrics']
        self.assertAlmostEqual(v['time_ratio_min_pct'],73/(32*60)*100,places=5)
        self.assertAlmostEqual(v['time_ratio_max_pct'],73/(29*60)*100,places=5)

    def test_deterministic_schedule_same_seed(self):
        a=m.run(seed=20261009,rounds=50)
        b=m.run(seed=20261009,rounds=50)
        self.assertEqual(a,b)

    def test_resume_checkpoint_without_duplicate_commits(self):
        with tempfile.TemporaryDirectory() as d:
            d=Path(d)
            path=d/'state.json'; checkpoint=d/'checkpoint.json'
            part=m.run(seed=1729,rounds=7,state_path=path,checkpoint=checkpoint)
            self.assertEqual(part['rounds_completed'],7)
            self.assertEqual(read(checkpoint)['counter'],7)
            all_=m.run(seed=1729,rounds=50,state_path=path,checkpoint=checkpoint)
            fresh=m.run(seed=1729,rounds=50)
            self.assertEqual(all_['events'],fresh['events'])
            self.assertEqual(read(checkpoint)['counter'],20)
            again=m.run(seed=1729,rounds=50,state_path=path,checkpoint=checkpoint)
            self.assertEqual(again['events'],all_['events'])
            self.assertEqual(read(checkpoint)['counter'],20)

    def test_detect_corrupt_resume_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'state.json'
            m.run(seed=19,rounds=2,state_path=p)
            state=json.loads(p.read_text())
            state['events'][0]['grade']='SUPPORTED' if state['events'][0]['grade']!='SUPPORTED' else 'OPEN'
            p.write_text(json.dumps(state))
            with self.assertRaises(ValueError):m.run(seed=19,rounds=10,state_path=p)

    def test_diverged_secondary_file_fails_closed(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'state.json';ch=Path(d)/'chain.json'
            m.run(seed=19,rounds=2,state_path=p,checkpoint=ch)
            # Intentionally simulate partial commit after checkpoint write.
            from igor_checkpoint_v25 import transact
            transact(ch,'injected-partial-commit')
            with self.assertRaisesRegex(ValueError,'divergence'):
                m.run(seed=19,rounds=10,state_path=p,checkpoint=ch)

if __name__=='__main__':unittest.main()
