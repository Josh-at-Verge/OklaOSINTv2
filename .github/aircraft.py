"""Publish one shared Oklahoma ADS-B.lol snapshot and up to 30 minutes of sampled trails."""
import json
import math
import os
import re
import time
import urllib.request
from pathlib import Path

URL = 'https://api.adsb.lol/v2/lat/35.55/lon/-98.7/dist/250'

def number(v):
    return isinstance(v,(int,float)) and math.isfinite(v)

def build(data, previous, now):
    stamp = int(data['now']/1000)
    if not -60 <= now-stamp <= 300 or stamp <= previous.get('time',0):
        raise ValueError('Stale aircraft response')
    rows = {}
    for a in data['ac']:
        key = a.get('hex','').lower()
        x,y,age = a.get('lon'),a.get('lat'),a.get('seen_pos',a.get('seen'))
        if not re.fullmatch('~?[0-9a-f]{6}',key) or not all(map(number,(x,y,age))) or not (0<=age<=120 and -106<x<-91 and 30<y<41):
            continue
        t=stamp-int(age)
        prior=previous.get('planes',{}).get(key,{})
        trail=[v for v in prior.get('trail',[]) if t-1800<=v[0]<t]
        if trail and t-trail[-1][0]>900:
            trail=[]
        trail.append([t,round(x,5),round(y,5)])
        def field(*keys):
            return next((round(a[k],1) for k in keys if number(a.get(k))),None)
        def label(k):
            return str(a.get(k) or '').strip()[:30]
        rows[key]=dict(call=label('flight'),reg=label('r'),type=label('t'),
                       alt='Ground' if a.get('alt_baro')=='ground' else field('alt_baro','alt_geom'),
                       speed=field('gs'),track=field('track','true_heading','mag_heading'),trail=trail[-8:])
    if not rows:
        raise ValueError('No usable positions')
    return {'time':stamp,'source':'ADS-B.lol · ODbL 1.0 · https://www.adsb.lol/','planes':rows}

if __name__=='__main__':
    path=Path('aircraft.json')
    old=json.loads(path.read_text()) if path.exists() else {}
    req=urllib.request.Request(URL,headers={'User-Agent':'OklaOSINT/1.0 (+https://github.com/Josh-at-Verge/OklaOSINTv2)'})
    key=os.environ.get('ADSB_LOL_KEY','').strip()
    if key:
        req.add_unredirected_header('x-api-key',key)
    with urllib.request.urlopen(req,timeout=30) as r:
        result=build(json.load(r),old,time.time())
    path.write_text(json.dumps(result,separators=(',',':'))+'\n')
    print(len(result['planes']),'aircraft with recent positions')

