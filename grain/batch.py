import re
from .infer import predict

HEADER='id,area,perimeter,major,minor,convex,extent'


def parse(text):
    if len(text)>500000:
        raise ValueError('Input is too large')
    lines=text.lstrip('\ufeff').strip().splitlines()
    if not 2<=len(lines)<=2001 or lines[0]!=HEADER:
        raise ValueError('Check CSV header or row count')
    rows={}
    for i,line in enumerate(lines[1:],2):
        key,*values=line.split(',')
        if not re.fullmatch('[A-Za-z0-9][A-Za-z0-9_-]{0,39}',key) or key in rows:
            raise ValueError(f'Invalid or repeated ID on row {i}')
        if len(values)!=6 or any(not re.fullmatch(r'[0-9]+(?:\.[0-9]+)?',v) for v in values):
            raise ValueError(f'Check numeric fields on row {i}')
        rows[key]=list(map(float,values))
    return rows


def assess(row):
    size,shape=predict(row),predict(row,'shape')
    reasons=[]
    if size['top']!=shape['top']:
        reasons.append('disagreement')
    if size['candidates']!=[size['top']]:
        reasons.append('uncertain')
    return dict(size=size,shape=shape,review=reasons)
