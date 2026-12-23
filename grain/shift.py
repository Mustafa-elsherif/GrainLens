from .geometry import features,scale
from .sets import set_metrics


def shift(model,x,y,shape,cut):
    results=[]
    reference=model.predict(features(x,shape))
    for factor in [.7,.8,.9,1,1.1,1.2,1.3]:
        p=model.predict_proba(features(scale(x,factor),shape))
        results.append(dict(scale=factor,accuracy=float((p.argmax(1)==y).mean()),
            changed=float((p.argmax(1)!=reference).mean()),coverage=set_metrics(p,y,cut)['coverage']))
    return results
