"""Recheck public reference archives for corrections within their labeled editions."""
import io
import re
import zipfile
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

def download(url):
    req=urllib.request.Request(url,headers={'User-Agent':'OklaOSINT/1.0 (+https://github.com/Josh-at-Verge/OklaOSINTv2)'})
    with urllib.request.urlopen(req,timeout=45) as r:
        with zipfile.ZipFile(io.BytesIO(r.read())) as z:
            f=next(f for f in z.infolist() if f.filename.endswith('.kml'))
            if f.file_size>30_000_000:
                raise ValueError('Oversize KML')
            return ET.fromstring(z.read(f)).findall('.//{*}Placemark')

def geometry(parent,src):
    multi=ET.SubElement(parent,'MultiGeometry')
    for kind in ('Polygon','LineString'):
        for item in src.findall('.//{*}'+kind):
            shape=ET.SubElement(multi,kind)
            for coords in item.findall('.//{*}coordinates'):
                pairs=[v.split(',')[:2] for v in coords.text.split()]
                pts=['%.6f,%.6f'%(float(x),float(y)) for x,y in pairs]
                if kind=='Polygon':
                    tag='innerBoundaryIs' if len(shape) else 'outerBoundaryIs'
                    dest=ET.SubElement(ET.SubElement(shape,tag),'LinearRing')
                else:
                    dest=shape
                ET.SubElement(dest,'coordinates').text=' '.join(pts)
    if not len(multi):
        raise ValueError('No geometry')

def build(key):
    root=ET.Element('kml',xmlns='http://www.opengis.net/kml/2.2')
    doc=ET.SubElement(root,'Document')
    def add(p,name,desc):
        row=ET.SubElement(doc,'Placemark')
        ET.SubElement(row,'name').text=name
        ET.SubElement(row,'description').text=desc
        geometry(row,p)
    if key=='paths':
        for day in ('20240426','20240427','20240430','20240506','20240519'):
            for p in download(f'https://www.weather.gov/source/oun/wxevents/{day}/gis/{day}-tornado-paths.kmz'):
                text=p.findtext('{*}description','')
                event=re.search(r'event_id</b></td>\s*<td>([^<]+)',text,re.I)
                when=re.search(r'Event Date</b></td>\s*<td>([^<]+)',text,re.I)
                name=p.findtext('{*}name','Tornado')
                add(p,name+' · '+(event[1].replace('_',' ') if event else day),'NWS Norman · '+(when[1] if when else day))
    else:
        for p in download(f'https://www2.census.gov/geo/tiger/GENZ2024/kml/cb_2024_40_{key}_500k.zip'):
            a={e.get('name'):e.text for e in p.findall('.//{*}SimpleData')}
            if a.get('STATEFP')!='40':
                raise ValueError('Unexpected state')
            add(p,a.get('NAMELSAD') or a['NAME'],'2024 Census · Oklahoma · GEOID '+a['GEOID'])
    payload=ET.tostring(root,encoding='utf-8')
    target=Path('data/maps')/(key+'.kmz')
    with zipfile.ZipFile(target) as existing:
        before=existing.read('doc.kml')
    if len(doc)<before.count(b'<Placemark>')*.9 or len(payload)>10_000_000 or not len(doc):
        raise ValueError('Unexpected archive size')
    print(key,len(doc),len(payload))
    if before==payload:
        return
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w') as z:
        z.writestr(zipfile.ZipInfo('doc.kml'),payload,compress_type=zipfile.ZIP_DEFLATED)
    target.write_bytes(out.getvalue())

for key in ('cd119','sldu','sldl','unsd','elsd','paths'):
    try:
        build(key)
    except Exception as e:
        print(f'::warning::Keeping {key} ({e})')
