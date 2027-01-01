import unittest
from math import gcd
import igor_twin_frontier_v30 as m

class TwinFrontierTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a=m.analyze(100_000,max_h=12,max_levels=5)

    def test_exact_four_level_witness_independent(self):
        k=42280
        for j in range(4):
            for p in (6*k*2**j-1,6*k*2**j+1):
                self.assertTrue(m.is_prime_trial(p),p)

    def test_first_exception(self):
        for p in (5,7,11,13): self.assertTrue(m.is_prime_trial(p))
        self.assertEqual(m.is_prime_trial(25),False)

    def test_modular_two_and_three(self):
        for k in range(2,250):
            if all(m.is_prime_trial(6*k*2**j+d) for j in range(2) for d in (-1,1)):
                self.assertEqual(k%5,0)
            if all(m.is_prime_trial(6*k*2**j+d) for j in range(3) for d in (-1,1)):
                self.assertEqual(k%35,0)

    def test_forced_from_residues(self):
        ps=m.small_primes(101)
        self.assertEqual(m.forced_divisor_primes(2,ps),[5])
        self.assertEqual(m.forced_divisor_primes(3,ps),[5,7])
        self.assertEqual(m.forced_divisor_primes(5,ps),[5,7,11])
        self.assertEqual(m.forced_divisor_primes(6,ps),[5,7,11,13])

    def test_shift_autocorrelation_identity(self):
        for p in (5,7,11,13,17,19,23,29):
            for h in range(0,2*p+1):
                direct=sum(all((6*(k+s)+d)%p for s in (0,h) for d in (-1,1)) for k in range(p))
                self.assertEqual(m.overlap_factor(p,h),direct)
                I=lambda v:int(v%p==0)
                self.assertEqual(m.overlap_factor(p,h),p-4+2*I(h)+I(3*h-1)+I(3*h+1))

    def test_bitpacking(self):
        arr=[0,1,2,3,7,8,9,13,51,55]
        b=m.bitset_for(arr,55)
        self.assertEqual([i for i in range(56) if (b>>i)&1],arr)

    def test_small_simulation(self):
        self.assertTrue(self.a['theorem_checks']['two_level_5_divides_k_k_ge_2'])
        self.assertEqual(len(self.a['correlations']),12)
        self.assertEqual(self.a['precision'].split(';')[0], 'unbounded Python integers')
        self.assertEqual(self.a['levels'][1]['forced_divisor_primes_for_k_above_101'],[5])
        self.assertNotIn('world_first',self.a)

    def test_monotonic_chains(self):
        nums=[x['observed_chains'] for x in self.a['levels']]
        self.assertEqual(nums,sorted(nums,reverse=True))

if __name__=='__main__':unittest.main()

class MultiplierTests(unittest.TestCase):
    def test_local_residue_exclusions(self):
        for a in range(2,13):
            for p in (5,7,11,13,17,19,23):
                for lev in range(1,5):
                    got=m.multiplier_exclusions(a,p,lev)
                    expected=sorted({k for k in range(p) if any((6*k*a**j+d)%p==0 for j in range(lev) for d in (-1,1))})
                    self.assertEqual(got,expected,(a,p,lev))
    def test_multiplier_6_four_level(self):
        for k in (2,703):
            for j in range(4):
                for d in (-1,1):
                    self.assertTrue(m.is_prime_trial(6*k*6**j+d),(k,j,d))
    def test_multiplier_6_small_prime_resonance(self):
        # 6 ≡ +1 (mod 5), 6 ≡ -1 (mod 7): each level shares the same exclusions.
        for p in (5,7):
            self.assertEqual(m.multiplier_exclusions(6,p,4),m.multiplier_exclusions(6,p,1))
