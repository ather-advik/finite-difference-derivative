import unittest
from finite_difference_derivative import solve
INPUT={'f': None, 'x': 2, 'h': 0.01}
EXPECTED=12.0001
class TestProject(unittest.TestCase):
 def test_reference_case(self):
  result=(lambda: solve(lambda x:x*x*x,2,.01))()
  if isinstance(EXPECTED,float): self.assertAlmostEqual(result,EXPECTED,places=5)
  elif isinstance(EXPECTED,tuple):
   for a,b in zip(result,EXPECTED): self.assertAlmostEqual(a,b,places=5)
  elif isinstance(EXPECTED,list) and EXPECTED and isinstance(EXPECTED[0],float):
   for a,b in zip(result,EXPECTED): self.assertAlmostEqual(a,b,places=5)
  else: self.assertEqual(result,EXPECTED)
 def test_bad_input(self):
  with self.assertRaises((TypeError,ValueError,KeyError,ZeroDivisionError)): solve()
if __name__=="__main__": unittest.main()
