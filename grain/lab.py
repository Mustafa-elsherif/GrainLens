"""Evidence interface for local clients, using only published rows."""
from functools import lru_cache
import json
from . import WEB
from .infer import predict


@lru_cache(maxsize=1)
def samples():
    return {r['id']:r for r in json.loads((WEB/'samples.json').read_text())}


def inspect_sample(sample_id,scale=1):
    if type(sample_id) is not int or sample_id not in samples():
        raise ValueError("Select a test row")
    row=samples()[sample_id]
    return dict(id=sample_id,scale=scale,source='web/samples.json',
                size=predict(row['raw'],'size',scale),shape=predict(row['raw'],'shape',scale))


def sweep(sample_id):
    return [dict(percent=i,size_top=r['size']['top'],shape_top=r['shape']['top'])
            for i in range(70,131,10) for r in [inspect_sample(sample_id,i/100)]]
