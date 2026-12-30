"""Refresh the Oklahoma map snapshot with Python's standard library."""
import io
import json
import re
import sys
import zipfile
from datetime import date
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

PAGE = Path("signals.json")
AREAS = {"0":"Chandler","1":"Lawton","2":"Bixby","5":"Shawnee","6":"Oklahoma City",
         "7":"Grove","8":"Perry","10":"Ponca City","14":"Oklahoma County"}
UA = "OklaOSINT/1.0 (https://github.com/Josh-at-Verge/OklaOSINTv2)"

def get(url):
    with urlopen(Request(url, headers={"User-Agent": UA}), timeout=100) as response:
        return response.read()

def valid(x, y):
    return -103.01 <= x <= -94.4 and 33.6 <= y <= 37.01 and (x >= -100.01 or y >= 36.49)

def arc(k, url):
    tower = k not in AREAS
    fields = ("CALLSIGN,CITY," + ("CHANNEL" if k == "9" else "FREQUENCY")) if tower else (
        "Jurisdiction" if k == "14" else "FID" if k in ("2","5","8","10") else "ObjectId" if k == "6" else "OBJECTID")
    params = {"where": "STATE='OK' AND STATUS='LIC'" if tower else "1=1",
              "outFields":fields, "outSR":4326, "f":"geojson"}
    obj = json.loads(get(url + "/query?" + urlencode(params)))
    if obj.get("properties", {}).get("exceededTransferLimit") or obj.get("exceededTransferLimit"):
        raise ValueError("incomplete GIS result")
    rows = []
    for f in obj["features"]:
        if not f.get("geometry") or f["geometry"]["type"] != "Point":
            continue
        x, y = map(lambda a: round(a, 5), f["geometry"]["coordinates"][:2])
        p = f["properties"]
        if not valid(x, y):
            continue
        if tower:
            if p["CALLSIGN"] and not p["CALLSIGN"].startswith("D"):
                rows.append([int(k),x,y,p["CALLSIGN"],p["CITY"],p.get("CHANNEL") or p.get("FREQUENCY")])
        else:
            city = p.get("Jurisdiction") or AREAS[k]
            if k != "14" or city != "Oklahoma City":
                rows.append([int(k),x,y,city])
    return rows

def scars(url):
    html = get(url).decode()
    rows = []
    for block in re.split(r"<h[234]\b",html):
        m = re.search(r">(Newcastle|Noble|Norman|Moore) Outdoor Warning Siren List",block)
        if m:
            for y,x in re.findall(r"maps\?q=(35\.\d+),(-97\.\d+)",block):
                rows.append([15,round(float(x),5),round(float(y),5),m[1]])
    if len(set(r[3] for r in rows)) != 4:
        raise ValueError("incomplete SCARS list")
    return rows

def osm():
    q = '[out:json][timeout:60];area["ISO3166-2"="US-OK"]->.a;nwr[emergency=siren](area.a);out center;'
    data = json.loads(get("https://overpass-api.de/api/interpreter?"+urlencode({"data":q})))
    if "remark" in data:
        raise ValueError("incomplete Overpass result")
    rows = []
    places = []
    try:
        gazetteer = get('https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2025_Gazetteer/2025_gaz_place_40.txt')
        for line in gazetteer.decode().splitlines()[1:]:
            fields = line.split('|')
            places.append((float(fields[-1]),float(fields[-2]),fields[4].rsplit(' ',1)[0]))
    except Exception:
        raise ValueError('Census place lookup unavailable')
    for e in data["elements"]:
        t = e["tags"]
        if "tornado" not in t.get("siren:purpose","").split(";") or t.get("disused")=="yes":
            continue
        p = e.get("center",e)
        if valid(p["lon"],p["lat"]):
            def dist(place):
                return ((place[0]-p["lon"])*0.82)**2 + (place[1]-p["lat"])**2
            nearest = min(places,key=dist)
            rows.append([16,round(p["lon"],5),round(p["lat"],5),t.get("addr:city") or "Near "+nearest[2],e["type"],e["id"]])
    return rows

def structures():
    rows = {}
    with zipfile.ZipFile(io.BytesIO(get("https://data.fcc.gov/download/pub/uls/complete/r_tower.zip"))) as z:
        def records(name):
            with z.open(name+".dat") as stream:
                for line in stream:
                    yield line.decode("latin1").strip().split("|")
        ra = {p[3]:[p[24],p[32],p[30]] for p in records("RA")
              if len(p)>32 and p[25]=="OK" and p[8]=="C" and p[3].isdigit()}
        def deg(p,i):
            return round(float(p[i])+float(p[i+1])/60+float(p[i+2])/3600,5)
        for p in records("CO"):
            if len(p)>14 and p[3] in ra and p[9]=="N" and p[14]=="W":
                x,y = -deg(p,11),deg(p,6)
                if valid(x,y):
                    rows[p[3]] = [x,y,p[3],*ra[p[3]]]
        stamp = date(*z.getinfo("RA.dat").date_time[:3]).isoformat()
    return list(rows.values()),stamp

def refresh(data):
    failures = []
    for k,url in [*data["sources"].items(), ("asr","")]:
        try:
            if k=="asr":
                rows, stamp = structures()
            elif k=="15":
                rows = scars(url)
            elif k=="16":
                rows = osm()
            else:
                rows = arc(k,url)
            old = data["sets"].get(k,[])
            if not rows or len(rows)<len(old)*0.75:
                raise ValueError("empty or unusually small dataset")
            data["sets"][k] = sorted(rows)
            if k=="asr":
                data["fccDate"] = stamp
            print(k,len(rows),flush=True)
        except Exception as exc:
            failures.append(k)
            print(f"::warning::Source {k} retained previous data ({type(exc).__name__})",flush=True)
    return failures

if __name__ == "__main__":
    data = json.loads(PAGE.read_text(encoding="utf8"))
    failed = refresh(data)
    if failed and any(not data["sets"].get(k) for k in failed):
        sys.exit("Missing initial data")
    PAGE.write_text(json.dumps(data,separators=(",",":"),sort_keys=True)+"\n",encoding="utf8")
    if failed:
        sys.exit("Retained earlier snapshots for "+",".join(failed))
