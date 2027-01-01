import unittest
from egor_v11 import build,verify

class EgorV11Tests(unittest.TestCase):
    def test_integrated_audit(self):
        self.assertEqual(verify()['status'],'PASS')
    def test_upstream_v10(self):
        self.assertEqual(build()['upstream_v10_status']['total_edges'],11185)

if __name__=='__main__':unittest.main()
