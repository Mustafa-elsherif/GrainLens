import unittest
from grain.batch import parse,HEADER
from grain.check import check


class Batch(unittest.TestCase):
    def test_ids(self):
        for key in ['=formula','../a','+abc','-5','\tX','a'*41]:
            with self.assertRaises(ValueError):
                parse(HEADER+'\n'+key+',1,2,3,4,5,6')

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            parse(HEADER+'\nx,1,2,3,4,5,6'*2)

    def test_geometry(self):
        for row in [[1,2,3,4,5,.5],[1,6,4,3,.8,.1],[1,4,3,2,2,float('inf')]]:
            with self.assertRaises(ValueError):
                check(row)
