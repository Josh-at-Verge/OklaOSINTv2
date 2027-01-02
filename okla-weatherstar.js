// Only customize the embedded OklaOSINT grid player.
(()=>{
 const query=new URLSearchParams(location.search);
 if(query.get('oklaGrid')!=='1')return;
 document.addEventListener('DOMContentLoaded',()=>{
  const svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 130 100"><rect x="2" y="2" width="126" height="96" rx="12" fill="#0765c4" stroke="white" stroke-width="3"/><g fill="white" font-family="Arial,sans-serif" font-size="23" font-weight="900"><text x="9" y="29">The</text><text x="9" y="59">Weather</text><text x="9" y="87">Channel</text></g></svg>';
  for(const img of document.querySelectorAll('img[src*="logo-corner.svg"]')){
   img.src='data:image/svg+xml,'+encodeURIComponent(svg);img.alt='The Weather Channel'
  }
 });
 if(!query.has('warningCycle'))return;
 const original=window.fetch;
 window.fetch=function(input,...args){
  const url=new URL(input.url||input,location.href);
  if(url.origin==='https://api.weather.gov'&&url.pathname==='/alerts/active'){
   try{
    const cycle=parent.document.getElementById('countyAlert')?.cycle;
    if(cycle&&String(cycle.id)===query.get('warningCycle')){
     const features=cycle.features.filter(f=>Date.parse(f.properties.expires)>Date.now());
     return Promise.resolve(Response.json({type:'FeatureCollection',features}))
    }
   }catch{} // A separately hosted player can still use its own NWS feed.
  }
  return original.call(window,input,...args)
 }
})();