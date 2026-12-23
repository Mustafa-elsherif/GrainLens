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
