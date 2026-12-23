from hashlib import sha256
from urllib.request import urlopen
from zipfile import ZipFile
import csv
import io
import numpy as np
from . import WORK

URL='https://archive.ics.uci.edu/static/public/602/dry+bean+dataset.zip'
SHA='0a64eff5be87f48c3dbbfc0a12a56c5d5b5167ef8e61cd45d69b3e7c7130c06f'
CLASSES=['BARBUNYA','BOMBAY','CALI','DERMASON','HOROZ','SEKER','SIRA']


def source():
    WORK.mkdir(exist_ok=True)
    p=WORK/'beans.zip'
    if not p.exists():
        with urlopen(URL,timeout=80) as r:
            content=r.read(8_000_000)
    else:
        content=p.read_bytes()
    if sha256(content).hexdigest()!=SHA:
        raise ValueError("Unexpected source archive")
    if not p.exists():
        p.write_bytes(content)
    with ZipFile(io.BytesIO(content)) as z:
        return z.read('DryBeanDataset/Dry_Bean_Dataset.arff').decode('utf8')


def rows():
    text=source()
    body=text.lower().index('@data')
    data=[row for row in csv.reader(text[body+5:].splitlines()) if row and not row[0].startswith('%')]
    if len(data)!=13611 or any(len(r)!=17 for r in data):
        raise ValueError("Unexpected schema")
    x=np.array([r[:-1] for r in data],dtype=float)
    y=np.array([CLASSES.index(r[-1].strip()) for r in data])
    if not np.isfinite(x).all() or (x<=0).any():
        raise ValueError("Invalid measurement")
    return x,y
