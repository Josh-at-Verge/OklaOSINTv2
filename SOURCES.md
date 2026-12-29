# Coverage and limitations

## Map layers

| Category | Coverage and timing |
| --- | --- |
| Cameras | KFOR, News 9 / News On 6 and ODOT. Provider availability and stream addresses can change. |
| Weather | NWS reflectivity, NOAA nowCOAST lightning density and GOES infrared and visible mosaics. Visible imagery depends on sunlight. |
| Mesonet | Visible Oklahoma stations, temperature, downwind vectors, gusts, humidity, dew point, station pressure, altimeter pressure, solar radiation, apparent temperature, estimated heat index and wind chill, and 1, 6, 12 and 24 hour rain. The page caches readings for five minutes. Gaps are possible. Shading uses inverse distance weighting. |
| Alerts | NWS watches, warnings and advisories with polygons or affected forecast zones. SPC day one outlook and reports over the last 24 hours via Iowa Environmental Mesonet. |
| Transportation | ODOT closures and project inventory, public rail crossings, public EV charging sites, optional TomTom congestion tiles and timestamped OKTraffic and adsb.lol observations. Project letting dates do not establish active work. Charger availability is not measured. |
| Environment | USGS earthquakes over seven days, gauge height, streamflow and reservoir storage. WFIGS fire incidents, NASA VIIRS thermal anomalies over 24 hours via Esri, Oklahoma Forestry burn bans, drought and EPA AirNow observations. A hotspot does not confirm a wildfire. |
| Geography | Census boundaries and 2020 population density, historical tornado tracks for 2000–2017, approximate day/night shading and FEMA flood hazard tiles from zoom 12. |
| Public safety | County matches from the latest 100 FEMA Oklahoma declaration records. These include historical designations. |
| Infrastructure | PowerOutage.com county records via ArcGIS are suppressed after one hour. The feed was stale during testing. Use the utility links for current updates. |

## Other coverage

Mesonet soil moisture and burning index open as provider images in the details pane. Links open provider pages for live road conditions, detours, fuel prices, aircraft tracking, reservoir information, emergency agencies, shelter information, utility service and outages. Red Cross shelter listings do not establish tornado shelter availability.

No verified statewide direct feed was connected for pavement temperatures, blocked crossings, current detours, local fuel prices, OKC or Tulsa fire dispatch, county emergency notices, public storm shelter availability, or utility-specific electricity, water and internet disruptions. Local data files supports these categories when you have a GeoJSON FeatureCollection with Point, LineString, MultiLineString, Polygon or MultiPolygon geometry. Use a title or name property and include provider and observation time. The map does not verify imported records.

## Snapshot handling

The optional collector reads public OKTraffic reports and highway sign messages and an adsb.lol regional aircraft snapshot. It filters records to an Oklahoma bounding box that includes parts of adjacent states. A generated snapshot is public when committed by GitHub Actions. Locally selected files are not uploaded.

The map checks the main branch for traffic.json. Reports and signs expire after 30 minutes, aircraft after 15. Times shown beside those sources reflect collection in Central time. Individual reports and messages may be older. Aircraft coverage is partial and positions are historical snapshots. The workflow requests a run every ten minutes on the default branch. GitHub may delay or skip runs. A failed provider is omitted from that snapshot.

Camera links and viewing options remain available without the optional collector. Dark, Bright and 3D use the same layer selections.

## Closed Cameras

[Have I Been Flocked](https://haveibeenflocked.com/america-is-flocked) provides county statistics and credits [DeFlock](https://deflock.me/). The location layer uses [OpenStreetMap](https://www.openstreetmap.org/copyright) directly via Overpass. The [downloadable database](flock.json) and embedded fallback are © OpenStreetMap contributors, available under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), with approximate municipal and county labels from [TIGERweb](https://tigerweb.geo.census.gov/).

The [weekly collector](.github/refresh_flock.py) separates Oklahoma ALPR nodes tagged with Flock as the brand, manufacturer or operator from other reported ALPRs. Other ALPRs include unidentified hardware, which could include Flock devices. The two layers use distinct OpenStreetMap node IDs. Closed Cameras indicates that public video is unavailable. Each marker represents a mapped location, not a count of active devices. Camera-specific direction takes precedence over general direction. Multiple bearings are preserved. Arrows for ranges indicate their midpoint. Bearings are clockwise from north and represent reported camera facing, not travel direction or verified coverage. Data may be outdated, incomplete or incorrect.

## Campus, railroad and marina views

Enable Cameras → Other for OSU Smile Cams (four Stillwater views), OMRA Railcams (two Oklahoma City views) and Belle Starr Marina on Lake Eufaula. Markers are approximate venue locations. Zoom into a shared marker to choose a camera. Search Assets and the Grid View picker also support each camera.

Use the hosted site for YouTube playback. Local files may lack the HTTP referrer required by the player. The arrow on a grid tile opens the provider directly. Live broadcasts may stop or change addresses.

## Regional cameras

[Mike Collier Weather](https://mikecollierwx.com/skycams/) provides 16 live views via Hazcams in the map, Search Assets and Grid View. Camera sources with fewer than 10 locations share the Other filter. Expand Other to switch individual map providers on or off. The switch beside Other controls the entire group. The browser remembers your choices and whether the list is expanded. This includes six [KSWO](https://www.kswo.com/weather/cams/) and eight [KJRH](https://www.kjrh.com/weather/weather-cams) stills at approximate locations. Use Refresh image to request the latest available image. The displayed load time is local to Oklahoma and does not establish when the station captured the image. Stills are excluded from Grid View.
