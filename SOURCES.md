# Coverage and limitations

## Map layers

| Category | Coverage and timing |
| --- | --- |
| Cameras | KFOR, News 9 / News On 6 and ODOT. Provider availability and stream addresses can change. |
| Weather | NWS reflectivity, NOAA nowCOAST lightning density and GOES infrared and visible mosaics. Visible imagery depends on sunlight. |
| Mesonet | Visible Oklahoma stations, temperature, downwind vectors, gusts, humidity, dew point, station pressure, altimeter pressure, solar radiation, apparent temperature, estimated heat index and wind chill, and 1, 6, 12 and 24 hour rain. The page caches readings for five minutes. Gaps are possible. Shading uses inverse distance weighting. |
| Alerts | NWS watches, warnings and advisories with polygons or affected forecast zones. SPC day one outlook and reports over the last 24 hours via Iowa Environmental Mesonet. FEMA county matches include past declarations from the latest 100 Oklahoma records. |
| Transportation | ODOT closures and project inventory, public rail crossings and public EV charging sites. Project letting dates do not establish active work. Charger availability is not measured. |
| Environment | USGS earthquakes over seven days, gauge height, streamflow and reservoir storage. WFIGS fire incidents, NASA VIIRS thermal anomalies over 24 hours via Esri, Oklahoma Forestry burn bans, drought and EPA AirNow observations. A hotspot does not confirm a wildfire. |
| Geography | Census boundaries and 2020 population density, historical tornado tracks for 2000–2017, approximate day/night shading and FEMA flood hazard tiles from zoom 12. |

## Other coverage

Mesonet soil moisture and burning index open as provider images in the details pane. Links open provider pages for reservoir information.

No verified statewide direct feed was connected for pavement temperatures, blocked crossings, current detours, local fuel prices, OKC or Tulsa fire dispatch, county emergency notices, public storm shelter availability, or utility-specific electricity, water and internet disruptions.

## Snapshot handling

The optional collector reads public OKTraffic reports and highway sign messages and an adsb.lol regional aircraft snapshot. It filters records to an Oklahoma bounding box that includes parts of adjacent states. A generated snapshot is public when committed by GitHub Actions.

The collector runs separately from the map. The Transportation panel does not load traffic.json.

Camera links and viewing options remain available without the optional collector. Dark, Bright and 3D use the same layer selections.

## Closed Cameras

[Have I Been Flocked](https://haveibeenflocked.com/america-is-flocked) provides county statistics and credits [DeFlock](https://deflock.me/). The location layer uses [OpenStreetMap](https://www.openstreetmap.org/copyright) directly via Overpass. The [downloadable database](flock.json) and embedded fallback are © OpenStreetMap contributors, available under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), with approximate municipal and county labels from [TIGERweb](https://tigerweb.geo.census.gov/).

The [weekly collector](.github/refresh_flock.py) separates Oklahoma ALPR nodes tagged with Flock as the brand, manufacturer or operator from other reported ALPRs. Other ALPRs include unidentified hardware, which could include Flock devices. The two layers use distinct OpenStreetMap node IDs. Closed Cameras indicates that public video is unavailable. Each marker represents a mapped location, not a count of active devices. Camera-specific direction takes precedence over general direction. Multiple bearings are preserved. Arrows for ranges indicate their midpoint. Bearings are clockwise from north and represent reported camera facing, not travel direction or verified coverage. Data may be outdated, incomplete or incorrect.

## Campus, railroad and marina views

Enable Cameras → Other for OSU Smile Cams (four Stillwater views), OMRA Railcams (two Oklahoma City views) and Belle Starr Marina on Lake Eufaula. Markers are approximate venue locations. Zoom into a shared marker to choose a camera. Search Assets and the Grid View picker also support each camera.

Use the hosted site for YouTube playback. Local files may lack the HTTP referrer required by the player. The arrow on a grid tile opens the provider directly. Live broadcasts may stop or change addresses.

## Regional cameras

[Mike Collier Weather](https://mikecollierwx.com/skycams/) provides 16 live views via Hazcams in the map, Search Assets and Grid View. Camera sources with fewer than 10 locations share the Other filter. Expand Other to switch individual map providers on or off. The switch beside Other controls the entire group. The browser remembers your choices and whether the list is expanded. This includes six [KSWO](https://www.kswo.com/weather/cams/) and eight [KJRH](https://www.kjrh.com/weather/weather-cams) stills at approximate locations. Use Refresh image to request the latest available image. The displayed load time is local to Oklahoma and does not establish when the station captured the image. Stills are excluded from Grid View.

## Radio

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
