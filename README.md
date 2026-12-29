# OklaOSINTv2

[Open the live map](https://josh-at-verge.github.io/OklaOSINTv2/)

Explore Oklahoma cameras, weather, road conditions and public data in a single browser map.

![Oklahoma county lines, earthquake locations and wildland fire incidents](docs/screenshots/oklaosint-v2.jpg)

Download [index.html](index.html) using GitHub’s Download raw file button. Open it in a current WebGL-enabled browser with an internet connection. No installation, Node.js or server is needed to use the map.

## Explore

Search Assets finds cameras, stations, individual map records, measurements, provider links and layers, including ones that are switched off. Try a county, road, airport, USGS gauge ID or a sign message. Results arrive as the browser downloads public datasets. The search text stays in your browser. Selecting a mapped result turns on its layer and zooms to it. Imagery is searchable by layer name.

- Set the reference ZIP code or choose Use location. Local and Statewide change the map extent.
- Expand a category and select layers. Core enables the cameras, stations and radar. None clears the map. Display preferences are saved in this browser.
- Select a report, polygon or observation, then **Nearby cameras**. Distances are measured from the clicked point. Choose one of five nearby cameras to start playback.
- Select Station readings and choose a measurement. Shading estimates values between stations. Zoom in for more labels. Wind arrows point downwind.
- Numbers beside layers show records loaded, including records outside the viewport. A zero means the source returned no matching records. Unavailable indicates a failed request. Stale feed means data failed a freshness check.

YouTube Live groups confirmed broadcasts under Online Streams with a red Live badge. Offline Streams is collapsed by default. Unverified channels stay below both groups until a check succeeds.

YouTube Live also features Visit Elk City’s [downtown](https://www.youtube.com/watch?v=pXPVFYzxe3s) and [southeast](https://www.youtube.com/watch?v=uYSHeOIj9zM) cameras, [Visit Woodward](https://www.youtube.com/watch?v=bBhZoLZBmNs), [KFDX/KJTL Lawton](https://www.youtube.com/watch?v=n7uM73bpS3E) and [Central OK Wildlife](https://www.youtube.com/watch?v=gvJUnZHGNzs). Pins are approximate, with only a regional marker for the bird feeder. Stream availability depends on each publisher.

## Grid View

Mesonet tiles adjust to the available width and height, showing up to 16 observations and the observation time.

Drag Weather Radar from Weather or Search Assets to add an NWS radar map centered on your reference point. The Weather pane controls radar visibility and opacity, OK Mesonet pins, independent Station readings and Station heat map switches with a shared measurement, lightning, and GOES imagery on both maps. Adding a radar tile turns radar on. Turning radar off keeps the tile and its other weather layers visible. Each map loads observations for its own bounds. Select a station to see its readings. Radar refreshes every two minutes. Alerts & outlooks also controls both maps. Select a shaded area or storm report in the radar tile to read the details. Click a camera once to add it and again to remove it. Core leaves YouTube channel selections unchanged.

In Grid View, expand a camera provider, Weather → OK Mesonet, or YouTube Live under Data Sources. Hover to preview and drag an individual station, camera or channel onto a tile. Offline channels wait for the next broadcast. Search Assets also supports dragging. The chevrons switch sections without clearing your query. Camera visibility switches control the map independently. Static tiles need manual refresh. Hover over a camera or station to preview it. Click to add it, or drag a specific camera direction directly from the results. Drag it to an empty slot to add it or onto an occupied tile to replace that feed. If the asset is already displayed, the two tiles swap. On touchscreens, drag using the handle.

Choose Auto · Fit all, Equal tiles, or Featured feeds. Center stage places six smaller feeds around a main feed. Quad center gives four featured feeds a surrounding ring of 20. Video wall fits 36 tiles in 9 × 4 on panoramic screens or 6 × 6 on standard landscape displays. Older grids above 36 retain their previous layout in the browser preferences under previousLargeGrid and open with the first 36 assets. The 36-asset limit covers saved positions. Simultaneous playback depends on your device, connection and stream providers. Selecting a Nearest count larger than the current preset switches to Auto. Choose a split, a uniform grid or a layout with one or two featured feeds. Extra feeds continue below the first screen. Narrow windows temporarily use Auto. The browser remembers your preset.

Drag a tile by its header or dotted handle onto another tile to swap their positions. Use Escape to cancel a drag, or focus the handle and press an arrow key to move by one position. My grid saves the order in your browser. Direction grids remain temporary. In Auto, rows rebalance as you resize, open the picker or change the tile count. Small screens scroll vertically when necessary.

Choose the grid icon before Local to open My grid. The first visit shows four nearby cameras. Add cameras, individual ODOT directions and Oklahoma Mesonet stations from Search Assets or asset details. Up to 36 tiles are saved in this browser. The Nearest menu replaces the layout with cameras closest to your reference point.

Selecting an ODOT site with multiple directions opens a temporary grid. Use + on a direction to save it to My grid. Fill browser hides the picker and Full screen uses browser fullscreen. Choose Map to return and stop the grid streams.

## Coverage and credits

See [coverage and limitations](SOURCES.md) and [credits](CREDITS.md). Confirm urgent information with the issuing agency. The page does not deliver emergency notifications.

## Closed Cameras

Under **Closed Cameras**, select **Flock cameras** (pink) or **Other ALPR cameras** (blue) and zoom to level 12 or higher for facing arrows. Search for a manufacturer, ALPR or Flock plus a municipality, county or OpenStreetMap node number. Selecting a marker shows reported bearings and a link to its source. This layer contains no video, plate searches or vehicle records.

## Campus, railroad and marina views

Enable Cameras → Other for OSU Smile Cams (four Stillwater views), OMRA Railcams (two Oklahoma City views) and Belle Starr Marina on Lake Eufaula. Markers are approximate venue locations. Zoom into a shared marker to choose a camera. Search Assets and the Grid View picker also support each camera.

Use the hosted site for YouTube playback. Local files may lack the HTTP referrer required by the player. The arrow on a grid tile opens the provider directly. Live broadcasts may stop or change addresses.

## Regional cameras

[Mike Collier Weather](https://mikecollierwx.com/skycams/) provides 16 live views via Hazcams in the map, Search Assets and Grid View. Camera sources with fewer than 10 locations share the Other filter. Expand Other to switch individual map providers on or off. The switch beside Other controls the entire group. The browser remembers your choices and whether the list is expanded. This includes six [KSWO](https://www.kswo.com/weather/cams/) and eight [KJRH](https://www.kjrh.com/weather/weather-cams) stills at approximate locations. Use Refresh image to request the latest available image. The displayed load time is local to Oklahoma and does not establish when the station captured the image. Grid View labels stills as Static.

## Radio

Enable FM-DX · Pryor or KJ5MPH under Radio or search for SDR in Search Assets. The [RX-TX directory](https://rx-tx.info/map-sdr-points) lists two addresses for the same Oklahoma City [OpenWebRX+ receiver](http://home.kyletcreasey.me:7777/). The marker represents the approximate published location in EM15ek. Tuning opens on the operator's HTTP site. The directory entry is bundled and does not report live availability. Each receiver has a separate saved map switch.

The [FM-DX directory](https://servers.fmdx.org/) lists the [Pryor SDR](https://tuner.oocobol.net/) at 87.7–162.55 MHz. The map uses an approximate location. The operator hosts the tuning page over HTTPS. Available frequencies may vary.

### Broadcastify scanners

Enable Radio → Broadcastify scanners, then select a county or search by feed name. The bundled [Oklahoma feed directory](https://www.broadcastify.com/listen/stid/40) snapshot includes 134 distinct feeds listed online across 62 counties when checked. Some serve multiple counties. [Census county reference points](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1) represent coverage areas. Current availability and playback are provided on Broadcastify in a new tab. OklaOSINT does not host audio.

## Other · downloadable Oklahoma layers

Each switch displays one KMZ layer. Use the down arrow to save a copy. These snapshots preserve source geometry with shorter labels and descriptions. Boundaries are for reference only.

- [Census 2024 cartographic boundary KML, Oklahoma (40), 1:500,000](https://www2.census.gov/geo/tiger/GENZ2024/kml/) — [119th Congress](data/maps/cd119.kmz), [state Senate](data/maps/sldu.kmz), [state House](data/maps/sldl.kmz), [unified schools](data/maps/unsd.kmz), [elementary schools](data/maps/elsd.kmz).
- [58 historical tornado tracks](data/maps/paths.kmz) from five NWS Norman events in 2024 — [04/26](https://www.weather.gov/oun/events-20240426), [04/27](https://www.weather.gov/oun/events-20240427), [04/30](https://www.weather.gov/oun/events-20240430), [05/06](https://www.weather.gov/oun/events-20240506), [05/19](https://www.weather.gov/oun/events-20240519). This is a selection of historical surveys, not a warning feed or a complete statewide record.

## Local Data Files

Choose one or more KML, KMZ or GeoJSON files. Each creates a searchable layer with a visibility switch, Fit and Remove. The browser reads files locally and forgets them on reload. Zooming can request online basemap tiles for the viewed area. The public Other layers need an internet connection.

Use longitude and latitude coordinates. Point, line, polygon, multipart and KML track geometries are supported. Styles, image overlays, pop-up HTML and network links are ignored. Each file is limited to 12 MB, 5,000 features and 300,000 vertices. KMZ supports stored or deflated archives with up to 32 KML documents totaling 12 MB expanded.

## YouTube Live

Select a station in YouTube Live or Search Assets to open its player. Map markers are approximate. Grid View includes [KWTV News 9](https://www.youtube.com/watch?v=44nvRDCFob0), [KOTV News On 6](https://www.youtube.com/watch?v=fRqYSbxV5YQ) and [KJRH 2 News](https://www.youtube.com/watch?v=h2VDPvmtgXI). [KOCO 5](https://www.youtube.com/@KOCO/streams), [KFOR](https://www.youtube.com/@kfor4news/streams), [KOKH](https://www.youtube.com/@foxokc/streams) and [KSWO](https://www.youtube.com/@kswotv7news/streams) support automatic detection. The 24/7 label describes station programming. Stream addresses may change. Use the station link for new broadcasts. Playback starts muted and may include ads.

Pin an occasional broadcaster to Grid View or keep its map card open. The player loads automatically when a broadcast is detected and returns to standby afterward. The [scheduled check](.github/workflows/youtube-live.yml) checks public YouTube Live tabs and individual stream pages every five minutes when GitHub Actions runs on time. The visible page polls the resulting status every minute. Delays can cause short broadcasts to be missed. Unknown indicates stale or unavailable status. Channel links remain available if YouTube restricts embedding. No YouTube API key is required.

### Feed viewing controls

Use the grid icon beside any YouTube station to add it to My grid, even when the station is offline. The same stations appear in the Search Assets results in Grid View. Each embedded map and grid player has three viewing controls.

- Open in Borderless Window requests a separate minimal browser window for one feed. The browser may retain its toolbar or require pop-up permission.
- Full Window fills the current browser tab. Select Restore view to return.
- Full Screen uses browser fullscreen where supported. Press Escape to exit.

External scanner links and static snapshots do not have embedded video controls.
