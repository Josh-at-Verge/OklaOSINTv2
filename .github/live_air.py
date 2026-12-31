"""Run alongside aircraft.py. Local relay for OklaOSINT, or reverse proxy /api/air on the dashboard's HTTPS origin."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os, hashlib, threading, time, urllib.error
import aircraft
from aircraft import json, urllib, Path

lock = threading.Lock()
quota = {}
latest = {}
port = 48738
local = f'http://127.0.0.1:{port}'
origins = {local, 'https://josh-at-verge.github.io'}

if os.getenv('OKLA_ORIGIN'):
    origins.add(os.environ['OKLA_ORIGIN'])

def sample(key, limit):
    global latest
    now = int(time.time())
    day = now // 86400
    ident = hashlib.sha256(key.encode()).digest()
    entry = quota.setdefault(ident, {})
    if entry.get('day') != day:
        entry.update(day=day, used=0, after=entry.get('after',0))
    def result(error=''):
        return dict(used=entry['used'], wait=max(0,entry['after']-now), error=error,
                    snapshot=latest if latest and now-latest['time']<30 else None)
    if latest and now-latest['time']<10:
        return result()
    if entry['used']>=limit:
        entry['after']=(day+1)*86400
        return result('Daily budget reached')
    if now<entry['after']:
        return result(entry.get('error',''))
    entry.update(used=entry['used']+1, after=now+10, error='')
    try:
        request=urllib.request.Request(aircraft.URL,headers={'x-api-key':key,'User-Agent':'OklaOSINT/1.0'})
        with urllib.request.urlopen(request,timeout=7) as response:
            new=aircraft.build(json.load(response),latest,now)
        if now-new['time']>30:
            raise ValueError()
        latest=new
        return result()
    except urllib.error.HTTPError as e:
        delay=e.headers.get('Retry-After','')
        entry['after']=now+max(10,int(delay) if delay.isdigit() else 300)
        entry['error']='ADS-B.lol HTTP '+str(e.code)
    except Exception:
        entry.update(after=now+60,error='No fresh positions')
    return result(entry['error'])

class Relay(BaseHTTPRequestHandler):
    def allowed(self):
        origin=self.headers.get('Origin')
        if origin not in origins or self.path!='/api/air':
            self.send_error(403)
            return False
        return True
    def cors(self):
        self.send_header('Access-Control-Allow-Origin',self.headers['Origin'])
        self.send_header('Vary','Origin')
        self.send_header('Cache-Control','no-store')
    def do_OPTIONS(self):
        if not self.allowed(): return
        self.send_response(204)
        self.cors()
        self.send_header('Access-Control-Allow-Methods','POST')
        self.send_header('Access-Control-Allow-Headers','Content-Type')
        self.end_headers()
    def do_POST(self):
        if not self.allowed(): return
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=2048 or self.headers.get('Content-Type')!='application/json': raise ValueError()
            payload=json.loads(self.rfile.read(size))
            key=payload['key']
            if not isinstance(key,str) or not key.isascii() or not key.isprintable() or not key.strip(): raise ValueError()
        except Exception:
            return self.send_error(400)
        with lock:
            data=json.dumps(sample(key,500 if payload.get('anonymous') else 1000)).encode()
        self.send_response(200)
        self.cors()
        self.send_header('Content-Type','application/json')
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        base=Path(__file__).resolve().parent
        if self.path=='/':
            page=base.parent/'index.html' if base.name=='.github' else base/'airkeys.html'
            data=page.read_bytes()
            mime='text/html; charset=utf-8'
        elif self.path.startswith('/aircraft.json?') and (base/'aircraft.json').exists():
            data=(base/'aircraft.json').read_bytes()
            mime='application/json'
        else: return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type',mime)
        self.end_headers()
        self.wfile.write(data)

if __name__=='__main__':
    ThreadingHTTPServer(('127.0.0.1',port),Relay).serve_forever()
