import json
import unittest
from grain import ROOT
from grain.infer import predict


class Network(unittest.TestCase):
    def test_every_test_vector(self):
        for sample in json.loads((ROOT/'tests/reference.json').read_text()):
            for mode in ('size','shape'):
                result=predict(sample['raw'],mode)
                for actual,expected in zip(result['probabilities'],sample[mode],strict=True):
                    self.assertAlmostEqual(actual,expected,places=7)
