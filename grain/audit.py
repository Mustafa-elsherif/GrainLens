"""Describe review workload and mistakes using labels only for scoring."""
import json
from . import ROOT,WEB
from .batch import assess


def audit(rows):
    counts=[]
    names=json.loads((WEB/'size.json').read_text())['classes']
    for r in rows:
        output=assess(r['raw'])
        counts.append((names[r['label']],bool(output['review']),
                       output['size']['top']!=names[r['label']]))
    report={}
    for name in ['ALL',*names]:
        group=[(flag,error) for n,flag,error in counts if n==name or name=='ALL']
        report[name]=dict(total=len(group),review=sum(flag for flag,_ in group),
                          errors=sum(err for _,err in group),
                          missed=sum(err and not flag for flag,err in group))
    return report


if __name__=='__main__':
    result=audit(json.loads((WEB/'samples.json').read_text()))
    (ROOT/'docs/review.json').write_text(json.dumps(result,indent=2)+'\n')
