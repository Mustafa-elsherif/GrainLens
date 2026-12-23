import unittest
import numpy as np
from grain.sets import cutoffs
from grain.split import deduplicate
from grain.geometry import features,scale


class Methods(unittest.TestCase):
    def test_class_conditional_rank(self):
        p=np.array([[.1,.9],[.4,.6],[.7,.3],[.8,.2]])
        self.assertEqual(cutoffs(p,np.array([0,0,0,1]),.5),[.4,.2])
        self.assertEqual(cutoffs(p,np.array([0,0,0,1]),.01),[0.,0.])

    def test_duplicate_conflict(self):
        with self.assertRaises(ValueError):
            deduplicate(np.ones((2,16)),np.array([1,2]))

    def test_no_size_channels_in_shape_model(self):
        x=np.array([[30000,650,210,190,30500,.7]])
        for factor in [.7,1.3]:
            np.testing.assert_allclose(features(x,True),features(scale(x,factor),True))
