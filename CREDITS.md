# OklaOSINT sources

- [NOAA National Weather Service](https://radar.weather.gov/) provides the [CONUS base reflectivity mosaic](https://opengeo.ncep.noaa.gov/geoserver/conus/conus_bref_qcd/ows?service=WMS&request=GetCapabilities).
- [KFOR](https://kfor.com/kfor-weather-camera-network/) and [News 9 / News On 6](https://www.news9.com/skycam-network) provide broadcast camera coverage.
- [ODOT and OKTraffic](https://oktraffic.org/#/map) provide traffic camera locations and video.
- [Oklahoma Mesonet](https://www.mesonet.org/) provides station locations and weather observations.
- [OpenFreeMap](https://openfreemap.org/), [OpenMapTiles](https://openmaptiles.org/) and [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) provide map data and styling.
- [MapLibre GL JS](https://maplibre.org/) renders the map. [hls.js](https://github.com/video-dev/hls.js) supports video playback.

Media and data belong to their respective providers. OklaOSINT is independent of these organizations.

## Additional map sources

- [NOAA nowCOAST](https://nowcoast.noaa.gov/), [NWS alerts](https://api.weather.gov/alerts/active?area=OK), [SPC](https://www.spc.noaa.gov/) and [Iowa Environmental Mesonet](https://mesonet.agron.iastate.edu/lsr/) provide imagery and weather reports.
- [USGS earthquakes](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) and [USGS Water Data](https://api.waterdata.usgs.gov/) supply seismic and water observations.
- [ODOT](https://oklahoma.gov/odot.html), OKTraffic / Waze, [adsb.lol](https://www.adsb.lol/), [USDOT BTS](https://www.bts.gov/) and the [Alternative Fuels Data Center](https://afdc.energy.gov/) provide transportation data.
- [US Census Bureau](https://tigerweb.geo.census.gov/), [FEMA](https://www.fema.gov/openfema), [NFHL](https://msc.fema.gov/), [NOAA SPC](https://www.spc.noaa.gov/gis/svrgis/) and the Federal User Community provide reference geography and historical records.
- [NIFC](https://www.nifc.gov/), [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/), Esri Living Atlas, [Oklahoma Forestry Services](https://ag.ok.gov/), [US Drought Monitor](https://droughtmonitor.unl.edu/), [EPA AirNow](https://www.airnow.gov/) and [PowerOutage.com](https://poweroutage.com/) provide environmental and outage observations.
- Provider links include OG&E, PSO, OEC, Cloudflare Radar, AAA, FRA, USACE Tulsa District, American Red Cross, Oklahoma DEQ, local governments and Oklahoma emergency management.

## Closed Cameras

[Have I Been Flocked](https://haveibeenflocked.com/america-is-flocked) provides county statistics and credits [DeFlock](https://deflock.me/). The location layer uses [OpenStreetMap](https://www.openstreetmap.org/copyright) directly via Overpass. The [downloadable database](flock.json) and embedded fallback are © OpenStreetMap contributors, available under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), with approximate municipal and county labels from [TIGERweb](https://tigerweb.geo.census.gov/).

The [weekly collector](.github/refresh_flock.py) separates Oklahoma ALPR nodes tagged with Flock as the brand, manufacturer or operator from other reported ALPRs. Other ALPRs include unidentified hardware, which could include Flock devices. The two layers use distinct OpenStreetMap node IDs. Closed Cameras indicates that public video is unavailable. Each marker represents a mapped location, not a count of active devices. Camera-specific direction takes precedence over general direction. Multiple bearings are preserved. Arrows for ranges indicate their midpoint. Bearings are clockwise from north and represent reported camera facing, not travel direction or verified coverage. Data may be outdated, incomplete or incorrect.

## Campus, rail and marina webcams

- [OSU Student Union Smile Cams](https://union.okstate.edu/smile) at Oklahoma State University, Stillwater.
- [Oklahoma Model Railroad Association & Museum](https://www.omratrains.org/railfan-camera) at Nowers, Oklahoma City.
- [Belle Starr Marina](https://www.youtube.com/@bellestarrmarina/live) on Lake Eufaula. Approximate location from [Sea Magazine](https://www.seamagazine.com/locations/marina-belle-starr-marina-eufaula-oklahoma-11273).


## Regional cameras

[Mike Collier Weather](https://mikecollierwx.com/skycams/) provides 16 live views via Hazcams in the map, Search Assets and Grid View. Camera sources with fewer than 10 locations share the Other filter. This includes six [KSWO](https://www.kswo.com/weather/cams/) and eight [KJRH](https://www.kjrh.com/weather/weather-cams) stills at approximate locations. Use Refresh image to request the latest available image. The displayed load time is local to Oklahoma and does not establish when the station captured the image. Stills are excluded from Grid View.

## Radio

### Public safety radio

Thanks to **Braden ([@megahertzok](https://github.com/megahertzok))** for [Oklahoma Radio Map](https://github.com/megahertzok/oklahoma-radio-map), the inspiration for the department, transmitter, signal and coverage views.

Search for a callsign, frequency in MHz, town or agency. Filter the map by county and signal type, open a site to follow its FCC license, or pin a record and the searchable license directory to Grid View. The USGS topographic map provides terrain context.

OklaOSINT builds [its own directory](public-radio.json) each Wednesday at 09:43 UTC from the [FCC ULS private land mobile archive](https://data.fcc.gov/download/pub/uls/complete/l_LMpriv.zip), [USGS National Structures](https://carto.nationalmap.gov/arcgis/rest/services/structures/MapServer) and [Census TIGERweb county boundaries](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1). The [refresh script](.github/refresh_public_radio.py) checks all 77 counties, archive date and record counts before publication. A failed refresh leaves the last published file in place.

Facility matches use names and geography. County references are possible leads only. Agency categories and signal formats are inferred. A license authorizes operation and does not establish current use or provide audio. **Licensed area** shows reported mobile authorizations where available. **Estimated range** uses antenna height and a 1.5 m receiver to approximate the radio horizon. It ignores terrain, power and interference. Neither outline guarantees reception.


Enable FM-DX · Pryor or KJ5MPH under Radio or search for SDR in Search Assets. The [RX-TX directory](https://rx-tx.info/map-sdr-points) lists two addresses for the same Oklahoma City [OpenWebRX+ receiver](http://home.kyletcreasey.me:7777/). The marker represents the approximate published location in EM15ek. Tuning opens on the operator's HTTP site. The directory entry is bundled and does not report live availability. Each receiver has a separate saved map switch.

The [FM-DX directory](https://servers.fmdx.org/) lists the [Pryor SDR](https://tuner.oocobol.net/) at 87.7–162.55 MHz. The map uses an approximate location. The operator hosts the tuning page over HTTPS. Available frequencies may vary.

### Broadcastify scanners

Enable Radio → Broadcastify scanners, then select a county or search by feed name. The bundled [Oklahoma feed directory](https://www.broadcastify.com/listen/stid/40) snapshot includes 134 distinct feeds listed online across 62 counties when checked. Some serve multiple counties. [Census county reference points](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1) represent coverage areas. Current availability and playback are provided on Broadcastify in a new tab. OklaOSINT does not host audio.

## Other · downloadable Oklahoma layers

Each switch displays one KMZ layer. Use the down arrow to save a copy. These snapshots preserve source geometry with shorter labels and descriptions. Boundaries are for reference only.

- [Census 2024 cartographic boundary KML, Oklahoma (40), 1:500,000](https://www2.census.gov/geo/tiger/GENZ2024/kml/) — [119th Congress](data/maps/cd119.kmz), [state Senate](data/maps/sldu.kmz), [state House](data/maps/sldl.kmz), [unified schools](data/maps/unsd.kmz), [elementary schools](data/maps/elsd.kmz).
- [58 historical tornado tracks](data/maps/paths.kmz) from five NWS Norman events in 2024 — [04/26](https://www.weather.gov/oun/events-20240426), [04/27](https://www.weather.gov/oun/events-20240427), [04/30](https://www.weather.gov/oun/events-20240430), [05/06](https://www.weather.gov/oun/events-20240506), [05/19](https://www.weather.gov/oun/events-20240519). This is a selection of historical surveys, not a warning feed or a complete statewide record.

## YouTube Live

Select a station in YouTube Live or Search Assets to open its player. Map markers are approximate. Grid View includes [KWTV News 9](https://www.youtube.com/watch?v=44nvRDCFob0), [KOTV News On 6](https://www.youtube.com/watch?v=fRqYSbxV5YQ) and [KJRH 2 News](https://www.youtube.com/watch?v=h2VDPvmtgXI). [KOCO 5](https://www.youtube.com/@KOCO/streams), [KFOR](https://www.youtube.com/@kfor4news/streams), [KOKH](https://www.youtube.com/@foxokc/streams) and [KSWO](https://www.youtube.com/@kswotv7news/streams) support automatic detection. The 24/7 label describes station programming. Stream addresses may change. Use the station link for new broadcasts. Playback starts muted and may include ads.

Pin an occasional broadcaster to Grid View or keep its map card open. The player loads automatically when a broadcast is detected and returns to standby afterward. The [scheduled check](.github/workflows/youtube-live.yml) reads public YouTube Live tabs every five minutes when GitHub Actions runs on time. The visible page polls the resulting status every minute. Delays can cause short broadcasts to be missed. Unknown indicates stale or unavailable status. Channel links remain available if YouTube restricts embedding. No YouTube API key is required.

## WeatherStar

[Matt Walsh (@netbymatt)](https://github.com/netbymatt) created [WeatherStar 4000+ (ws4kp)](https://github.com/netbymatt/ws4kp), including the forecast screens and player. OklaOSINT hosts a [static build](weatherstar/) under his [MIT license](weatherstar/LICENSE.txt) and supplies the reference location, display mode and viewing preferences.
