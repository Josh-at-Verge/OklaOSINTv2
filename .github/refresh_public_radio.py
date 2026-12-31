"""Build Oklahoma public-service radio layers directly from FCC, USGS and Census.
Inspired by Braden (megahertzok) https://github.com/megahertzok/oklahoma-radio-map
Only public agency records and licensed sites. No audio or subscriber data.
"""
from collections import defaultdict
import datetime as dt
import json, math, os, re, shutil, tempfile, time, urllib.request, urllib.parse, zipfile
from pathlib import Path

FCC = 'https://data.fcc.gov/download/pub/uls/complete/l_LMpriv.zip'
USGS = 'https://carto.nationalmap.gov/arcgis/rest/services/structures/MapServer/'
CENSUS = 'https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1'
TARGET = Path('public-radio.json')

def download(url, dest):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=180) as response, open(dest, 'wb') as out:
                shutil.copyfileobj(response, out, 1024*1024)
            return
        except OSError:
            if attempt == 2:
                raise
            time.sleep(5)

def query(url, state, fields, cache):
    args = dict(where="STATE='"+state+"'", outFields=fields, outSR=4326, f='geojson',
                geometryPrecision=5, orderByFields='NAME')
    if state == '40':
        args['maxAllowableOffset'] = .001
    if not cache.exists():
        download(url+'/query?'+urllib.parse.urlencode(args), cache)
    data = json.loads(cache.read_bytes())
    if data.get('exceededTransferLimit') or data.get('properties',{}).get('exceededTransferLimit'):
        raise ValueError('Incomplete data from '+url)
    for f in data['features']:
        yield {k.upper(): v or '' for k,v in f['properties'].items()}, f['geometry']['coordinates']

def clean(s):
    return ' '+re.sub('[^A-Z0-9]+',' ',s.upper()).strip()+' '

def group(name):
    t=clean(name)
    for pattern,code in [
        ('TRIBE|TRIBAL| NATION |INDIAN|CHICKASAW|CHEYENNE AND ARAPAHO','T'),
        ('UNIVERSITY|COLLEGE|CAMPUS','U'),
        ('HOSPITAL|MEDICAL CENTER| SCHOOL|PUBLIC WORKS| WATER DISTRICT','O'),
        (' FIRE | FIREFIGHTERS | VFD | FPD ','F'),('AMBULANCE| EMS |EMERGENCY MEDICAL','E'),
        ('HIGHWAY PATROL|OKLAHOMA DEPARTMENT|OKLAHOMA STATE OF|STATE OF OKLAHOMA','S'),
        (' COUNTY |SHERIFF|PARISH','C'),(' CITY | TOWN |POLICE|MUNICIPAL','M')]:
        if re.search(pattern,t):
            return code

def mode(e):
    if e.endswith(('F3E','F3W')): return 'A'
    if e.startswith(('8K10F1','8K10F7','9K80D7','8K70D1','8K70D7','9K70D1','9K70D7')): return 'P'
    if e.startswith(('7K60F','7K60D')): return 'D'
    if e.startswith(('4K00F','8K30F','8K30D')): return 'N'
    return 'X'

def flags(values):
    return ''.join(sorted(set(''.join(values)) - {'X'})) or 'X'

def coord(r,i):
    if not r[i]: return None
    return round((float(r[i])+float(r[i+1] or 0)/60+float(r[i+2] or 0)/3600)*(-1 if r[i+3] in ('S','W') else 1),5)

def build(root):
    counties=sorted([[p['NAME'].removesuffix(' County'),rings] for p,rings in
        query(CENSUS,'40','NAME',root/'counties.geojson')])
    if len(counties)!=77 or any(not isinstance(c[1][0][0][0],(float,int)) for c in counties):
        raise ValueError('Expected all Oklahoma county polygons')
    county={clean(c[0]).strip().replace(' ',''):i for i,c in enumerate(counties)}
    def county_id(name):
        return county.get(clean(name).replace(' COUNTY ','').replace(' ',''),-1)
    def locate(y,x):
        for i,(_,rings) in enumerate(counties):
            for ring in rings:
                inside=False
                for (a,b),(c,d) in zip(ring,ring[1:]):
                    if (b>y)!=(d>y) and x < a+(y-b)*(c-a)/(d-b):
                        inside=not inside
                if inside:return i
        return -1
    departments=[]
    for layer,kind in [(15,'E'),(16,'F'),(18,'M')]:
        for p,(x,y) in query(USGS+str(layer),'OK','NAME,ADDRESS,CITY',root/(str(layer)+'.geojson')):
            name=p['NAME']
            if not name:continue
            k=group(name)
            if k not in ('T','U','S','C') or kind!='M':k=kind
            if k=='S':continue
            departments.append([name,k,p['ADDRESS'],p['CITY'],y,x,locate(y,x)])
    archive=root/'lm.zip'
    if not archive.exists():download(FCC,archive)
    z=zipfile.ZipFile(archive)
    version=dt.date(*z.getinfo('HD.dat').date_time[:3]).isoformat()
    print('FCC weekly archive',version,flush=True)
    def rows(table,ids=None):
        with z.open(table+'.dat') as fh:
            for line in fh:
                if ids is not None and line.partition(b'|')[2].partition(b'|')[0] not in ids:continue
                yield line.decode('cp1252','replace').rstrip().split('|')
    loc={};areas=defaultdict(list);ids=set()
    for r in rows('LO'):
        if len(r)<27:continue
        if r[6]=='M' and r[16]=='A' and r[15] and r[10]:
            areas[r[1].encode()].append(['base',float(r[15]),r[10]])
            continue
        if r[14]!='OK':continue
        uid=r[1].encode()
        co=county_id(r[13])
        y,x=coord(r,19),coord(r,23)
        if r[6]=='F' and y and x and 33.55<y<37.1 and -103.1<x<-94.35:
            loc[uid,r[8]]=[y,x,r[11],r[12],co if co>=0 else locate(y,x)]
            ids.add(uid)
        elif r[6]=='M':
            if r[16]=='C' and co>=0:areas[uid].append(['c',co])
            elif r[16]=='S':areas[uid].append(['s'])
            elif r[16] in ('P','A') and r[15] and y and x:areas[uid].append(['r',float(r[15]),y,x])
    hd={}
    for r in rows('HD',ids):
        if r[5]!='A' or r[6] not in ('PW','YW','GE','GF','GP','YE','YF','YP','YI','IG','YG','SY','SL','SG','QT','QM'):continue
        hd[r[1].encode()]=[r[4],int(r[1]),dt.datetime.strptime(r[8],'%m/%d/%Y').date().isoformat() if r[8] else '',r[6]]
    names={}
    for r in rows('EN',hd):
        if r[5]!='L' or not r[7].strip():continue
        uid=r[1].encode();name=r[7].strip();k=group(name)
        if k and (hd[uid][3] not in ('IG','YG','YI') or k in ('U','T','F','E','O')):
            names[uid]=(name,k)
    heights={};em=defaultdict(set)
    for r in rows('AN',names):
        heights[r[1],r[6],r[7]]=float(r[10] or 0)
    for r in rows('EM',names):
        if r[7]:em[r[1],r[5],r[6],float(r[7])].add(mode(r[9]))
    sites={};license_ids={};licenses=[];agencies=[];agency_ids={};lic_modes=defaultdict(set)
    for r in rows('FR',names):
        uid=r[1].encode()
        if not r[8].startswith('FB') or not r[10] or (uid,r[6]) not in loc:continue
        y,x,addr,city,co=loc[uid,r[6]]
        name,k=names[uid]
        if name not in agency_ids:
            agency_ids[name]=len(agencies);agencies.append([name,k,[]])
        ai=agency_ids[name]
        if uid not in license_ids:
            li=license_ids[uid]=len(licenses)
            agencies[ai][2].append(li)
            area=[]
            for a in areas[uid]:
                if a[0]=='base':
                    if (uid,a[2]) not in loc:continue
                    a=['r',a[1],*loc[uid,a[2]][:2]]
                if a not in area:area.append(a)
            licenses.append(hd[uid][:3]+['',area])
        li=license_ids[uid]
        site=sites.setdefault((ai,y,x),[y,x,ai,addr,city,co,0,0,0,'',[], ''])
        site[6]=max(site[6],heights.get((r[1],r[6],r[7]),0))
        mhz=float(r[10]);signal=flags(em[r[1],r[6],r[7],mhz]);lic_modes[li].update(signal)
        use=2 if r[8].startswith(('FB8','FB6')) or hd[uid][3].startswith('Y') else 1 if r[8].startswith('FB2') else 0
        ch=[mhz,use,float(r[16] or 0),signal,li]
        if ch not in site[10]:site[10].append(ch)
    z.close()
    for i,l in enumerate(licenses):l[3]=flags(lic_modes[i])
    for s in sites.values():
        s[9]=flags(c[3] for c in s[10])
        if s[6]>0:s[8]=round(4.12*(math.sqrt(s[6])+math.sqrt(1.5)),1)
    agency_names=[clean(a[0]) for a in agencies]
    for r in departments:
        town=clean(r[3]);co=clean(counties[r[6]][0]) if r[6]>=0 else ''
        matches=[]
        for i,a in enumerate(agencies):
            n=agency_names[i]
            if r[1] in ('U','T') and a[1]==r[1] and n in clean(r[0]):matches.append(i)
            elif r[1]=='C' and a[1]=='C' and co and co in n:matches.append(i)
            elif r[1] in ('F','E','M') and a[1] in (r[1],'M') and town.strip() and town in n and (' CITY OF ' in n or ' TOWN OF ' in n or n.startswith(town) or n.endswith(' OF '+town)):matches.append(i)
        fallback=not matches and bool(co)
        if fallback:matches=[i for i,a in enumerate(agencies) if a[1]=='C' and co in agency_names[i]]
        r.extend([matches,int(fallback and bool(matches)),flags(licenses[j][3] for i in matches for j in agencies[i][2])])
    return dict(v=version,priv=0,C=counties,D=departments,S=list(sites.values()),L=licenses,A=agencies,
                source='FCC ULS / USGS National Structures / Census TIGERweb',rangeModel='radio horizon')

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        data=build(Path(os.environ.get('RADIO_CACHE',tmp)))
    previous=json.loads(TARGET.read_text(encoding='utf8')) if TARGET.exists() else {}
    for k,limit in [('D',1300),('S',1200),('L',1000)]:
        print(k,len(data[k]))
        if len(data[k])<max(limit,len(previous.get(k,[]))*.8):raise ValueError('Unexpected record loss: '+k)
    if data['v']<previous.get('v',''):raise ValueError('FCC snapshot is older than last publication')
    TARGET.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n',encoding='utf8')
