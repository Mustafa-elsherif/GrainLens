import json
from . import WEB,ROOT
from .data import rows,CLASSES
from .geometry import project,features
from .models import estimators
from .sets import cutoffs
from .split import split
from .score import score
from .export import portable
from .shift import shift


def write(file,value):
    file.write_text(json.dumps(value,allow_nan=False,indent=1)+'\n')


def train():
    raw,y=rows()
    fit,cal,test=split(raw,y)
    x=project(raw)
    report=dict(raw=len(y),sizes=list(map(len,[fit,cal,test])),classes=CLASSES,models={})
    samples=[dict(id=int(i+1),raw=x[i].tolist(),label=int(y[i])) for i in test]
    for mode in ['size','shape']:
        shape=mode=='shape'
        z=features(x,shape)
        results=report['models'][mode]={}
        for name,model in estimators().items():
            model.fit(z[fit],y[fit])
            cut=cutoffs(model.predict_proba(z[cal]),y[cal])
            p=model.predict_proba(z[test])
            results[name]=score(p,y[test],cut)
            print(mode,name,results[name]['accuracy'],flush=True)
            if name=='neural':
                write(WEB/(mode+'.json'),portable(model,shape,cut))
                results[name]['shift']=shift(model,x[test],y[test],shape,cut)
                results[name]['epochs']=model[-1].n_iter_
                write(ROOT/'docs'/(mode+'-learning.json'),dict(loss=model[-1].loss_curve_,validation=model[-1].validation_scores_))
                for row,probs in zip(samples,p,strict=True):
                    row[mode]=probs.round(9).tolist()
    write(WEB/'benchmark.json',report)
    write(ROOT/'tests/reference.json',samples)
    write(WEB/'samples.json',[dict(id=r['id'],raw=r['raw'],label=r['label']) for r in samples])


if __name__=='__main__':
    train()
