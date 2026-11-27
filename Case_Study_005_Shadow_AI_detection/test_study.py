import unittest
from study import *
class Tests(unittest.TestCase):
 def test_seed(self):self.assertEqual(list(generate(50)),list(generate(50)))
 def test_approval(self):
  e=dict(id=1,domain=1,signature=0,process=0,dlp=1,approval='unapproved'); self.assertEqual(detect(e)['decision'],'shadow'); e['approval']='unknown';self.assertEqual(detect(e)['decision'],'review');e['approval']='approved';self.assertEqual(detect(e)['decision'],'approved')
 def test_missing(self):
  e=dict(id=1,domain=0,signature=0,process=0,dlp=0,approval='unapproved');self.assertEqual(detect(e)['decision'],'no_indicator')
 def test_metrics(self):self.assertEqual(metrics([(1,1),(0,0),(1,0),(0,1)])['f1'],.5)
