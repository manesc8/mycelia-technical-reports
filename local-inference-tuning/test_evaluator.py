import unittest
from evaluator import evaluate
def sample(**changes):
    x=dict(fresh_telemetry=True,same_conditions=True,rollback_verified=True,candidate_correct=True,full_workflow_boundary=True,holdout=True,stock_successes=10,candidate_successes=10,stock_workflow_s=100,candidate_workflow_s=90)
    x.update(changes);return x
class Gate(unittest.TestCase):
    def test_gain(self):self.assertEqual(evaluate(sample())['decision'],'GO_TO_REVIEW')
    def test_small(self):self.assertEqual(evaluate(sample(candidate_workflow_s=99))['decision'],'HOLD')
    def test_bad(self):self.assertEqual(evaluate(sample(candidate_correct=False))['decision'],'REJECT')
    def test_telemetry(self):self.assertEqual(evaluate(sample(fresh_telemetry=False))['decision'],'HOLD')
    def test_boundary(self):self.assertEqual(evaluate(sample(full_workflow_boundary=False))['decision'],'HOLD')
    def test_rollback(self):self.assertEqual(evaluate(sample(rollback_verified=False))['decision'],'HOLD')
    def test_holdout(self):self.assertEqual(evaluate(sample(holdout=False))['decision'],'HOLD')
    def test_invalid(self):self.assertEqual(evaluate(sample(stock_workflow_s=0))['decision'],'HOLD')
    def test_unknown(self):self.assertEqual(evaluate({})['decision'],'HOLD')
    def test_fewer(self):self.assertEqual(evaluate(sample(candidate_successes=9))['decision'],'REJECT')
    def test_nan(self):self.assertEqual(evaluate(sample(stock_workflow_s=float('nan')))['decision'],'HOLD')
    def test_bad_threshold(self):self.assertEqual(evaluate(sample(),float('nan'))['decision'],'HOLD')
    def test_overflow(self):self.assertEqual(evaluate(sample(stock_successes=10**1000,candidate_successes=10**1000))['decision'],'HOLD')
    def test_nonfinite_goodput(self):self.assertEqual(evaluate(sample(candidate_workflow_s=1e-320))['decision'],'HOLD')
    def test_underflow(self):self.assertEqual(evaluate(sample(stock_workflow_s=1e308,candidate_workflow_s=1e-320))['decision'],'HOLD')
if __name__=='__main__':unittest.main()
