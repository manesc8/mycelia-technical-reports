import unittest
from planner import plan,unique
def example(**kw):
    d=dict(seed=42,budget=8,axes={'width':{'min':8,'max':16,'step':2},'fraction':{'min':.1,'max':.5,'step':.1}},incumbent={'width':12,'fraction':.3})
    d.update(kw);return d
class Planner(unittest.TestCase):
    def test_seed(self):self.assertEqual(plan(example()),plan(example()))
    def test_order(self):
        p=example();q=example(axes=dict(reversed(list(p['axes'].items()))))
        self.assertEqual(plan(p),plan(q))
    def test_budget(self):self.assertEqual(plan(example())['count'],8)
    def test_incumbent(self):self.assertEqual(plan(example())['candidates'][0]['config'],example()['incumbent'])
    def test_no_duplicates(self):
        r=plan(example(budget=128));self.assertEqual(r['count'],25)
        self.assertEqual(len({tuple(c['config'].items()) for c in r['candidates']}),25)
    def test_single(self):self.assertEqual(plan(example(budget=1))['count'],1)
    def test_bounds(self):
        for c in plan(example(budget=128))['candidates']:
            self.assertIn(c['config']['width'],[8,10,12,14,16]);self.assertIn(c['config']['fraction'],[.1,.2,.3,.4,.5])
    def test_bad_budget(self):
        for b in (True,0,129,1.5):
            with self.assertRaises(ValueError):plan(example(budget=b))
    def test_bad_inc(self):
        with self.assertRaises(ValueError):plan(example(incumbent={'width':11,'fraction':.3}))
    def test_bad_numeric(self):
        for x in (float('inf'),float('nan'),10**1000,True):
            with self.assertRaises(ValueError):plan(example(axes={'a':{'min':0,'max':x,'step':1}},incumbent={'a':0}))
    def test_grid_size(self):
        with self.assertRaises(ValueError):plan(example(axes={'a':{'min':0,'max':10000,'step':1}},incumbent={'a':0}))
    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):unique([('x',1),('x',2)])
    def test_unaligned(self):
        with self.assertRaises(ValueError):plan(example(axes={'a':{'min':0,'max':1,'step':.3}},incumbent={'a':0}))
    def test_bad_precision(self):
        with self.assertRaises(ValueError):plan(example(axes={'a':{'min':0,'max':1,'step':1e-10}},incumbent={'a':0}))
if __name__=='__main__':unittest.main()
