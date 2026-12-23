import math
import numpy as np


def cutoffs(p,y,alpha=.1):
    """Per-variety split conformal acceptance thresholds for predicted probability."""
    if not 0<alpha<1:
        raise ValueError("Invalid miscoverage")
    thresholds=[]
    for j in range(p.shape[1]):
        values=np.sort(1-p[y==j,j])
        rank=math.ceil((len(values)+1)*(1-alpha))
        thresholds.append(0. if rank>len(values) else float(np.sort(p[y==j,j])[len(values)-rank]))
    return thresholds


def set_metrics(p,y,threshold):
    keep=p>=np.array(threshold)
    hits=keep[np.arange(len(p)),y]
    count=keep.sum(1)
    return dict(coverage=float(hits.mean()),mean_size=float(count.mean()),
                empty=int((count==0).sum()),ambiguous=int((count>1).sum()),
                by_class=[float(hits[y==j].mean()) for j in range(p.shape[1])])
