"""Paired resampling for the difference in test accuracy between the networks."""
import json
import numpy as np
from . import ROOT


def paired(rows,seed=33):
    delta=np.array([int(np.argmax(r['size'])==r['label'])-
                    int(np.argmax(r['shape'])==r['label']) for r in rows])
    rng=np.random.default_rng(seed)
    diffs=np.concatenate([rng.choice(delta,(100,len(delta))).mean(1) for _ in range(30)])
    return dict(size_only=int((delta==1).sum()),shape_only=int((delta==-1).sum()),
                tied=int((delta==0).sum()),advantage=float(delta.mean()),
                interval=np.quantile(diffs,[.025,.975]).tolist())


if __name__=='__main__':
    results=paired(json.loads((ROOT/'tests/reference.json').read_text()))
    (ROOT/'docs/paired.json').write_text(json.dumps(results,indent=2)+'\n')
