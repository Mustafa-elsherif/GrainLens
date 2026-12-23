"""Nearest public comparators by standardized shape, excluding target labels."""
from .infer import load
from .lab import samples


def vector(raw):
    import math
    a,p,l,w,h,e=raw
    values=[l/w,a/h,4*math.pi*a/p**2,math.sqrt(4*a/math.pi)/l,4*a/(math.pi*l*w),e]
    return [v/s for v,s in zip(values,load('shape')['std'],strict=True)]


def neighbors(sample_id,limit=4):
    if type(limit) is not int or not 1<=limit<=10 or sample_id not in samples():
        raise ValueError('Invalid sample or count')
    point=vector(samples()[sample_id]['raw'])
    distances=[]
    for i,r in samples().items():
        if i==sample_id:
            continue
        gap=sum((x-y)**2 for x,y in zip(point,vector(r['raw']),strict=True))**.5
        distances.append((gap,i))
    return [dict(id=i,distance=round(d,5),variety=load('shape')['classes'][samples()[i]['label']])
            for d,i in sorted(distances)[:limit]]
