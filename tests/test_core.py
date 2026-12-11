import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import estimate_tokens,estimate_cost
class TokenMeterTests(unittest.TestCase):
 def test_token_estimate(self): self.assertEqual(estimate_tokens("12345"),2); self.assertEqual(estimate_tokens(""),0)
 def test_cost_calculation(self):
  r=estimate_cost("abcd","abcdefgh",1,2,10); self.assertAlmostEqual(r["estimated_total_usd"],.05)
 def test_zero_requests(self): self.assertEqual(estimate_cost("a","b",1,1,0)["estimated_total_usd"],0)
