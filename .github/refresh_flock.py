"""Refresh Oklahoma's community-mapped ALPR layers. Standard library only."""
import json
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

QUERY = '[out:json][timeout:45];area["ISO3166-2"="US-OK"]["boundary"="administrative"]->.ok;node["man_made"="surveillance"]["surveillance:type"~"^alpr$",i](area.ok);out body;'
CENSUS = 'https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/'
FILTER = '/query?where=STATE%3D%2740%27&outFields=NAME&outSR=4326&maxAllowableOffset=0.002&f=geojson'

def get(url):
    req = Request(url, headers={'User-Agent':'OklaOSINTv2/1.0 (+https://github.com/Josh-at-Verge/OklaOSINTv2)'})
    with urlopen(req, timeout=75) as r:
        return json.load(r)

def boundaries(layer):
    areas = []
    for f in get(CENSUS+layer+FILTER)['features']:
        g = f['geometry']
        for rings in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
            xs, ys = zip(*rings[0])
            areas.append((min(xs), min(ys), max(xs), max(ys), rings, f['properties']['NAME']))
    return areas

def place(areas,x,y):
    for west,south,east,north,rings,name in areas:
        if west<=x<=east and south<=y<=north:
            inside=False
            for ring in rings:
                a,b=ring[-1]
                for c,d in ring:
                    if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a:
                        inside=not inside
                    a,b=c,d
            if inside:
                return name
    return ''

def build(osm):
    if osm.get('remark'):
        raise ValueError('Incomplete Overpass response')
    towns=boundaries('Places_CouSub_ConCity_SubMCD/MapServer/4')
    counties=boundaries('State_County/MapServer/1')
    rows=[]
    others=[]
    for n in osm['elements']:
        t=n['tags']
        flock=any(t.get(k,'').strip().lower() in ('flock safety','flock') or t.get(k+':wikidata')=='Q108485435' for k in ('brand','manufacturer','operator'))
        x,y=n['lon'],n['lat']
        bearing=t.get('camera:direction') or t.get('direction','')
        other=t.get('direction','')
        row=[n['id'],x,y,bearing,place(towns,x,y),place(counties,x,y),other if other!=bearing else '']
        if flock:
            rows.append(row)
        else:
            brands=list(dict.fromkeys(t[k].strip() for k in ('manufacturer','brand') if t.get(k,'').strip().lower() not in ('','unknown')))
            others.append(row+[' / '.join(brands)])
    return {'updated':osm['osm3s']['timestamp_osm_base'],'license':'© OpenStreetMap contributors · ODbL 1.0 · https://www.openstreetmap.org/copyright','places':'US Census Bureau TIGERweb (approximate)','sites':sorted(rows),'others':sorted(others)}

if __name__=='__main__':
    result=build(get('https://overpass-api.de/api/interpreter?data='+quote(QUERY)))
    target=Path('flock.json')
    old=json.loads(target.read_text(encoding='utf-8')) if target.exists() else {}
    if any(len(result[k])<max(1,len(old.get(k,[]))*.8) for k in ('sites','others')):
        raise ValueError('Unexpected drop in coverage. Retaining previous data.')
    target.write_text(json.dumps(result,ensure_ascii=False,separators=(',',':'))+'\n', encoding='utf-8')
    print(len(result['sites']),'Flock locations,',len(result['others']),'other ALPR locations')
