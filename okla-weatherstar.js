// Only customize the embedded OklaOSINT grid player.
(()=>{
 const query=new URLSearchParams(location.search);
 if(query.get('oklaGrid')!=='1')return;
 document.addEventListener('DOMContentLoaded',()=>{
  const svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 130 100"><rect x="2" y="2" width="126" height="96" rx="19" fill="#183bc9" stroke="white" stroke-width="4"/><g fill="white" font-family="Arial,sans-serif" font-size="26" font-weight="900" text-anchor="middle"><text x="65" y="31" textLength="47" lengthAdjust="spacingAndGlyphs">THE</text><text x="65" y="59" textLength="110" lengthAdjust="spacingAndGlyphs">WEATHER</text><text x="65" y="87" textLength="110" lengthAdjust="spacingAndGlyphs">CHANNEL</text></g></svg>';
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