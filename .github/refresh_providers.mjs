// Node 22 standard library. The browser uses the embedded catalog if this export is unavailable.
import fs from 'node:fs';
const read=f=>fs.readFileSync(f,'utf8'), html=read('index.html'), file='providers.json';
const catalog=fs.existsSync(file)?JSON.parse(read(file)):{version:1};
const seed=name=>{const line=html.split('\n').find(l=>l.trimStart().startsWith('const '+name+'='));return JSON.parse(line.slice(line.indexOf('['),line.lastIndexOf(']')+1))};
const log=(name,msg)=>console.log(name,msg);
const clean=s=>s.replaceAll('&amp;','&').replaceAll('&#039;',"'").replaceAll('&quot;','"').trim();
const valid=(lat,lon)=>lat>=33.6&&lat<=37.01&&lon>=-103.01&&lon<=-94.4;
const get=async url=>{
 const res=await fetch(url,{signal:AbortSignal.timeout(22000),headers:{'User-Agent':'OklaOSINT/1.0 (+https://github.com/Josh-at-Verge/OklaOSINTv2)'}});
 if(!res.ok)throw Error('HTTP '+res.status);
 return res.text()
};
const json=async u=>JSON.parse(await get(u));
const issues=[];
async function update(name,minimum,fn){
 try{
  const rows=await fn();
  if(rows.length<Math.max(minimum,(catalog[name]?.length||0)*.75))throw Error('incomplete response');
  if(['news','kfor','campus','kswo','kjrh','mcwx'].includes(name))catalog[name]=[...new Map([...(catalog[name]||[]),...rows])];else catalog[name]=rows;log(name,rows.length)
 }catch(e){issues.push(name);console.warn('::warning::'+name+' retained previous directory ('+e.message.slice(0,100)+')')}
}
async function mesonet(){
 const data=await json('https://www.mesonet.org/index.php/api/siteinfo/from_all_active_with_geo_fields/format/json/');
 return Object.values(data).filter(x=>/^[A-Z0-9]{4}$/.test(x.stid)&&valid(+x.nlat,+x.elon)&&x.name&&String(x.datd)>=new Date().toISOString().slice(0,10).replaceAll('-',''))
 .map(x=>[x.stid,[+x.nlat,+x.elon,x.name]]).sort()
}
async function traffic(){
 const scope={where:{type:'Web',status:'Free',blockAtis:0},fields:['id','direction','latitude','longitude','blockAtis','type','status'],include:'streamDictionary'};
 const poles=await json('https://oktraffic.org/api/CameraPoles?filter='+encodeURIComponent(JSON.stringify({fields:['id','name'],include:{relation:'mapCameras',scope}})));
 const rows=[];
 for(const p of poles){
  const angles=[];
  for(const c of p.mapCameras||[]){
   const token=c.streamDictionary?.streamSrc?.match(/^https:\/\/stream\.oktraffic\.org\/delay-stream\/([\w-]{6,80})\.stream\/playlist\.m3u8$/)?.[1];
   if(token&&c.streamDictionary.mapCameraId===c.id&&valid(+c.latitude,+c.longitude)&&c.type==='Web'&&c.status==='Free'&&+c.blockAtis===0)
    angles.push([c.direction||'',c.id,+c.latitude,+c.longitude,token])
  }
  if(angles.length&&p.name)rows.push([p.name,p.id,angles.sort((a,b)=>a[1]-b[1])])
 }
 return rows.sort((a,b)=>a[1]-b[1])
}
async function scanners(){
 const state=await get('https://www.broadcastify.com/listen/stid/40');
 const old=new Map((catalog.scanners||seed('scannerCounties')).map(r=>[r[0],r]));
 const counties=await json('https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1/query?where=STATE%3D%2740%27&outFields=NAME,INTPTLAT,INTPTLON&returnGeometry=false&f=json').catch(()=>({features:[]}));
 const geo=new Map(counties.features.map(({attributes:a})=>[a.NAME,[+a.INTPTLON,+a.INTPTLAT]]));
 const matches=[...state.matchAll(/href="\/listen\/ctid\/(\d+)"><span class="portal-grid-card-name">([^<]+)<\/span><span class="portal-grid-card-count">(\d+)/g)];
 if(matches.length<50)throw Error('county list unavailable');
 let good=0;
 for(const [,id,city,count] of matches){
  if(!+count)continue;
  const prior=old.get(+id),coords=prior?.slice(2,4)||geo.get(city+' County');
  if(!coords)continue;
  try{
   await new Promise(r=>setTimeout(r,650));
   const page=await get('https://www.broadcastify.com/listen/ctid/'+id),feeds=[];
   for(const row of page.split('</tr>')){
    const m=row.match(/title="(Online|Offline)"><i [^>]+><\/i><\/span><\/td><td><a href="\/listen\/feed\/(\d+)">([^<]+)<\/a>/);
    if(m)feeds.push([+m[2],clean(m[3]),clean(row.match(/listen-genre-badge">([^<]+)/)?.[1]||'Scanner'),m[1]])
   }
   if(feeds.length<Math.ceil(count*.75))throw Error('partial list');
   old.set(+id,[+id,city,...coords,feeds]);good++
  }catch(e){console.warn('::warning::Retaining '+city+' County');if(/429|403/.test(e.message))break}
 }
 if(good<matches.length*.75)throw Error('county refresh incomplete');
 return [...old.values()].sort((a,b)=>a[0]-b[0])
}
async function radio(){
 const api='https://api.iheart.com/api/v2/content/';
 const markets=(await json(api+'markets?countryCode=US&limit=1000')).hits.filter(m=>m.stateAbbreviation==='OK');
 const stations=new Map((catalog.radio||seed('localStations')).map(r=>[r[0],r]));
 const tx=JSON.parse(read('signals.json')).sets;
 const licensed=new Map([...tx[12],...tx[22]].map(([i,x,y,call,city,freq])=>[call.split('-')[0]+'|'+parseFloat(freq)+'|'+(i===12?'FM':'AM'),city.toLowerCase()]));
 const cities=new Map([...stations.values()].map(r=>[r[4].toLowerCase(),r.slice(4,7)]));
 const matched=new Set();
 for(const m of markets){
  const d=await json(api+'liveStations?marketId='+m.marketId+'&limit=100');
  for(const x of d.hits){
   if(!x.isActive||!['AM','FM'].includes(x.band)||!x.markets.some(m=>m.primary&&m.stateAbbreviation==='OK'))continue;
   let call=x.callLetters?.split('-')[0],r=stations.get(x.id);
   if(!r&&call&&Number.isInteger(x.id)){
    const place=cities.get(licensed.get(call+'|'+Number(x.freq)+'|'+x.band));
    if(place){r=[x.id,call,Number(x.freq),x.band,...place,x.name,''];stations.set(x.id,r)}
   }
   if(!r||r[1]!==call||r[3]!==x.band||+x.freq!==r[2])continue;
   matched.add(x.id);r[7]=x.name||r[7];
   const stream=x.streams?.secure_shoutcast_stream;
   if(stream?.startsWith('https://')&&!stream.includes('?')&&stream!==r[8]){
    const ctrl=new AbortController(),timer=setTimeout(()=>ctrl.abort(),6000);
    try{
     const res=await fetch(stream,{signal:ctrl.signal});
     if(res.ok&&res.url.startsWith('https:')&&/^audio\/(mpeg|aac|mp3)/i.test(res.headers.get('content-type'))&&(await res.body.getReader().read()).value?.length)r[8]=stream
    }catch{}finally{clearTimeout(timer);ctrl.abort()}
   }
  }
 }
 if(matched.size<90)throw Error('insufficient station matches');
 return [...stations.values()]
}


async function news(){
 const page=await get('https://www.news9.com/skycam-network'),out=[],used=new Set();
 const rows=[...page.matchAll(/data-video-src="(https:\/\/api\.wetmet\.net\/widgets\/stream\/frame\.php\?uid=[0-9a-f]+)"\s+data-title="([^"]+)"/g)];
 for(const [name,old,kind] of seed('data')){
  if(kind!=='News 9')continue;
  const matches=rows.filter(m=>clean(m[2])===name.split(' · ')[0]);
  const found=matches.length===1?matches[0]:matches.find(m=>m[1]===old);
  if(found&&!used.has(found[1])){out.push([old,found[1]]);used.add(found[1])}
 }
 return out
}
async function kfor(){
 const page=clean(await get('https://kfor.com/kfor-weather-camera-network/'));
 const urls=[...page.matchAll(/https:\/\/plynexstar\.videstra\.live\/?\?id=[\da-f-]+&token=[\w.~-]+/gi)].map(m=>m[0]);
 const out=[];
 for(const [,old,kind] of seed('data')){
  if(kind!=='KFOR')continue;
  const next=urls.find(u=>new URL(u).searchParams.get('id')===new URL(old).searchParams.get('id'));
  if(next)out.push([old,next])
 }
 return out
}
async function mcwx(){
 const page=clean(await get('https://mikecollierwx.com/skycams/'));
 return [...page.matchAll(/src="(https:\/\/hazcams.com\/embed\/station\/[\w-]+\?[^"]+)"/g)].map(m=>[new URL(m[1]).pathname,m[1]])
}
async function still(source,re){
 const t=await get(source);
 return [...new Set([...t.matchAll(re)].map(m=>m[0]))].map(u=>[new URL(u).pathname.split('/').at(-1).toLowerCase(),u])
}
async function streams(handle){
 const t=await get('https://www.youtube.com/@'+handle+'/streams?hl=en&gl=US');
 const block=t.split('var ytInitialData = ')[1]?.split(';</script>')[0];
 const tabs=JSON.parse(block).contents.twoColumnBrowseResultsRenderer.tabs;
 const cards=tabs.find(t=>t.tabRenderer?.selected).tabRenderer.content.richGridRenderer.contents;
 return cards.map(c=>c.richItemRenderer?.content?.lockupViewModel).filter(c=>c&&/^[\w-]{11}$/.test(c.contentId)&&JSON.stringify(c.contentImage).includes('THUMBNAIL_OVERLAY_BADGE_STYLE_LIVE')).map(c=>[c.contentId,c.metadata.lockupMetadataViewModel.title.content])
}
async function campus(){
 const result=new Map(catalog.campus||[]);
 let hits=0;
 for(const [handle,old,match] of [['OSUSmileCam1-qj6nk','RacbTByh41Y',/atrium/i],['OSUSmileCam4-ln8gr','LzImRKBjooo',/north plaza/i],['OSUSmileCam3-dj4ni','e6aHxuFH-j0',/garden/i],['OSUSmileCam2-um7cq','etW-7ybVLhA',/university store/i],['OMRA','jdUc9qYuFHw',/ptz/i],['OMRA','eLB5xRR67Oc',/static/i]]){
  try{const m=(await streams(handle)).find(a=>match.test(a[1]));if(m){result.set(old,m[0]);hits++}}catch{}
 }
 for(const [,old] of html.matchAll(/\['OSU','[^']+','([\w-]{11})'/g)){
  if(result.has(old))continue;
  try{const text=await get('https://www.youtube.com/watch?v='+old);if(text.includes('"isLiveNow":true')&&text.includes('"videoId":"'+old+'"')){result.set(old,old);hits++}}catch{}
 }
 if(!hits)throw Error('No matching live tabs');
 return [...result]
}
async function fmdx(){
 const rows=(await json('https://servers.fmdx.org/api/')).dataset;
 const x=rows.find(r=>new URL(r.url,'https://servers.fmdx.org').hostname==='tuner.oocobol.net');
 if(!x||!valid(...x.coords))return [];
 return [['pryor',+x.coords[0],+x.coords[1],x.url]]
}
async function rx(){
 const t=await get('https://rx-tx.info/map-sdr-points');
 const m=t.match(/<h3>KJ5MPH<\/h3>\s*<a href="(https?:\/\/(?:home\.kyletcreasey\.me|coldpool\.myqnapcloud\.com):7777\/?)"[^]*?EM15ek: \(([\d.]+), ([-\d.]+)\)/i);
 return m&&valid(+m[2],+m[3])?[['kj5mph',+m[2],+m[3],m[1]]]:[]
}
const tasks=[
 ['stations',100,mesonet],['roads',100,traffic],['radio',100,radio],['scanners',45,scanners],
 ['news',18,news],['kfor',10,kfor],['mcwx',10,mcwx],['campus',1,campus],
 ['kswo',2,()=>still('https://www.kswo.com/weather/cams/',/https:\/\/webpubcontent\.gray\.tv\/kswo\/[\w-]+\.jpg/ig)],
 ['kjrh',2,()=>still('https://www.kjrh.com/weather/weather-cams',/https:\/\/mediaassets\.kjrh\.com\/weatherimages\/[\w-]+\.jpg/ig)],
 ['fmdx',1,fmdx],['rx',1,rx]
];
const selected=tasks.filter(([name])=>!process.argv[2]||process.argv.slice(2).includes(name));
await Promise.all(selected.map(t=>update(...t)));
if(issues.length===selected.length)throw Error('No providers refreshed');
fs.writeFileSync(file,JSON.stringify(catalog)+'\n');


