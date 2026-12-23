"""Batch input checks shared by the CLI and prediction API."""
import math


def check(row):
    if len(row)!=6 or any(type(v) not in (int,float) or not 0<v<=1e9 or not math.isfinite(v) for v in row):
        raise ValueError('Expected six positive finite measurements')
    area,p,major,minor,hull,extent=row
    if minor>major or hull<area or extent>1 or p*p<4*math.pi*area*.97:
        raise ValueError('Inconsistent axes, convex area, extent or perimeter')
    return row
