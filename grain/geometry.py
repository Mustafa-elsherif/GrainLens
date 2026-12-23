"""Derive physically scaled and dimensionless descriptors from six input columns."""
import numpy as np
COLUMNS=['area','perimeter','major','minor','convex','extent']
RATIOS=['aspect','solidity','circularity','compactness','ellipse_fill','extent']


def project(data):
    return data[:,[0,1,2,3,6,8]]


def scale(raw,factor):
    if not .5<=factor<=2:
        raise ValueError("Scale out of range")
    return raw*np.array([factor**2,factor,factor,factor,factor**2,1])


def features(raw,shape_only):
    a,p,l,w,h,e=raw.T
    ratios=np.stack([l/w,a/h,4*np.pi*a/p**2,np.sqrt(4*a/np.pi)/l,4*a/(np.pi*l*w),e],1)
    return ratios if shape_only else np.column_stack([ratios,np.log(raw[:,:5])])
