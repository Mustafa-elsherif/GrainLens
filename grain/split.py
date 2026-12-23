import numpy as np
from sklearn.model_selection import train_test_split


def deduplicate(x,y):
    _,first,inverse=np.unique(x,axis=0,return_index=True,return_inverse=True)
    if not (y[first[inverse]]==y).all():
        raise ValueError("Conflicting labels")
    return np.sort(first)


def split(x,y):
    unique=deduplicate(x,y)
    fit,test=train_test_split(unique,test_size=.2,stratify=y[unique],random_state=92)
    fit,cal=train_test_split(fit,test_size=.20,stratify=y[fit],random_state=93)
    return fit,cal,test
