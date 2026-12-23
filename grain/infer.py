import json
import math
from functools import lru_cache
from . import WEB
from .check import check


@lru_cache(maxsize=2)
def load(mode):
    if mode not in ('shape','size'):
        raise ValueError('Unknown network')
    return json.loads((WEB/(mode+'.json')).read_text())


def predict(row,mode='size',factor=1.0):
    model=load(mode)
    a,p,l,w,h,e=check(row)
    if not .7<=factor<=1.3:
        raise ValueError('Use 70–130 percent')
    z=[l/w,a/h,4*math.pi*a/p**2,math.sqrt(4*a/math.pi)/l,4*a/(math.pi*l*w),e]
    if mode=='size':
        z.extend(math.log(v*factor**k) for v,k in zip(row[:5],[2,1,1,1,2],strict=True))
    z=[(v-m)/s for v,m,s in zip(z,model['center'],model['std'],strict=True)]
    for i,layer in enumerate(model['layers']):
        z=[b+sum(a*v for a,v in zip(col,z,strict=True))
           for col,b in zip(zip(*layer['w'],strict=True),layer['b'],strict=True)]
        if i<2:
            z=[max(0,v) for v in z]
    exp=[math.exp(v-max(z)) for v in z]
    probs=[v/sum(exp) for v in exp]
    names=model['classes']
    accepted=[names[j] for j,v in enumerate(probs) if v>=model['threshold'][j]]
    return dict(top=names[probs.index(max(probs))],confidence=max(probs),candidates=accepted,
                probabilities=probs)
