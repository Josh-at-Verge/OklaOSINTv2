[![OklaOSINT — Oklahoma Radar](docs/branding/oklaosint-banner.png)](https://josh-at-verge.github.io/OklaOSINTv2/)

<h2 align="center"><a href="https://josh-at-verge.github.io/OklaOSINTv2/">Open OklaOSINT</a></h2>

[Sources and coverage](SOURCES.md) · [Credits](CREDITS.md) · [API settings](API-SETTINGS.md)

Explore Oklahoma on an interactive map, then build a dashboard around the places you care about. Compare traffic cameras with weather radar, check nearby Oklahoma Mesonet stations, or follow local broadcasts and aircraft activity alongside the map.

![Twin center layout with an aircraft map and a Mesonet temperature map surrounded by cameras and station readings](docs/screenshots/twin-center.png)

## <img src="docs/branding/radar-128.png" width="36" height="36" align="absmiddle" alt=""> What does OSINT mean?

**Open-source intelligence (OSINT)** is the practice of gathering, comparing and interpreting publicly available information to answer a question. Here, “open source” describes where the information comes from.

For example, is rain affecting a stretch of I-40? Start with National Weather Service radar, check recent rainfall at nearby Mesonet stations, then open an Oklahoma Traffic camera to see the road. Compare the timestamps before drawing a conclusion. A camera image, a station reading and a radar scan can each represent a different moment.

## Explore the map

Data Sources lists categories, subcategories and individual assets in **A–Z** order. Live badges update without moving channels. Categories start collapsed.

Expand the lower-left coordinates to see distance and bearing from the reference point, approximate scale, Maidenhead locator, nearby city, county, elevation and point-specific warnings. Choose **Map center** or **Cursor**. Hold Shift to freeze the cursor position and click the coordinates to copy them. While expanded, the panel sends the selected coordinates to [NWS](https://www.weather.gov/documentation/services-web-api) and [Open-Meteo elevation](https://open-meteo.com/en/docs/elevation-api). These lookups do not change your reference point or county alert settings.

Find **Mesonet Stations** and **Alerts** under **Weather**. Find FEMA declarations under **Environment**.

**Weather Alert** beside Reference Point checks [NWS alerts](https://www.weather.gov/documentation/services-web-alerts) for the selected county every 30 seconds while the page is open. It starts off and remembers your choice. Actual **Tornado Warning** and **Severe Thunderstorm Warning** alerts appear as a red banner on WeatherStar grid tiles. Audio starts with three non-encoded buzzes, followed by the eight-second [NOAA Weather Radio warning tone](https://www.weather.gov/media/directives/010_pdfs/pd01017012curr.pdf#page=7), the spoken NWS headline and three closing buzzes. These sounds carry no SAME data. Each new county alert ID triggers playback. Other alerts remain visible and silent.

Select **Test** next to **Weather Alert** for a clearly labeled tornado warning exercise at your Reference Point, even with monitoring off. Add WeatherStar to Grid View to see the banner. A real monitored warning takes priority. **Stop audio** silences the sequence without clearing active warnings. The test leaves your saved dashboard and monitoring setting unchanged.

Select **Enable sound** if prompted after a reload. Browser speech support varies and background checks can be delayed. Keep official emergency notifications enabled.

Select a live camera to see nearby conditions below the video. The panel checks NWS warnings at the mapped location every minute and shows readings from the nearest Oklahoma Mesonet station within 60 miles. Check the station distance and observation time. Camera locations can be approximate. Follow the **NWS warnings** link for official updates.

1. Set a **Reference Point** with a ZIP code or choose **Use location**. Switch between **Local** and **Statewide** to change the map extent.
2. Open **Data Sources** or **Search Assets**. Filter by **Map** for the main map, **Grid** for standalone tiles or **Layers** for overlays inside a Grid Map. **All** shows every capability.
3. Select a marker to inspect the source. Choose **Add to grid** to keep it in view while you explore. **Core** enables cameras and NWS radar. **None** clears the selected sources.

![Map View near Oklahoma City with the KFOR Kickapoo camera open and an Add to grid button](docs/screenshots/map-camera.png)

Under **Weather**, turn on **Station readings** for individual observations or **Station heat map** for estimated conditions between stations. In the wind view, arrows point downwind. You can also explore alerts, road closures, wildfire reports, river gauges and public boundaries.

![Oklahoma Mesonet wind speeds and direction arrows alongside camera clusters across the state](docs/screenshots/mesonet-wind.png)

### Pick a reference point on a map

Click an open spot in **Map View** to find nearby assets across all available location sources, including those switched off. Set **Nearest** in the bottom bar to any number from 1 to 1,000. The map updates immediately and remembers the limit on this browser. The default is 100 total across all sources. Each ODOT intersection counts once. Continuous imagery such as radar has no individual locations to count. Results can change as sources load.

Zoom into clusters to inspect individual assets. **Restore map** brings back the previous reference point, layers and map position. You can also right-click a point or use **Find nearest here** on a layer feature.

In a **Grid Map**, click a point, pick 1–35 nearby assets and choose **Load nearest**. This sets the session reference point, keeps that map and replaces the other tiles. Save your current dashboard first if you want to return to it. The picker uses your Nearest providers, Mesonet and multiple-direction settings. The selected map takes the largest or most central slot, with nearby assets arranged by compass direction where possible. Choosing more tiles than the current layout holds switches to Auto.

ODOT selection favors the available direction facing the reference point, including diagonal headings. The labels describe nominal camera directions. They do not guarantee a clear view of the point.

## NWS Slideshow

Under **Weather**, drag **NWS Slideshow** into Grid View. The tile cycles through [NWS Norman graphics](https://www.weather.gov/oun/) every 10 seconds and checks the published list every five minutes. Use ‹ and › to step through slides, even while paused. Use the gear to enable slides and set a default duration or individual times (1–600 seconds). Clear an individual time to restore the default. This browser remembers hidden titles. New titles are enabled automatically, even when Norman reuses a filename.

## WeatherWise and NOAA radar products

Choose **Weather → Weather Radar (WeatherWise)** or drag it into Grid View. The [WeatherWise web app](https://web.weatherwise.app/) opens at the Reference Point at zoom 8 and follows changes to that point. Use the tile controls to enlarge it or open a separate window. WeatherWise handles onboarding, accounts and subscriptions. Its [terms](https://www.weatherwise.app/eula) apply. OklaOSINT does not extract its data or share its layer settings.

Open **Weather → NOAA radar products** on the Main Map or **Layers → NOAA radar products** on each Grid Map. Each map saves its own switches. Turn off the NWS mosaic to isolate a product. Expand a product legend to see color thresholds and units. Check the timestamp before interpreting a scan.

- **Single radar** uses the nearest configured site to the Reference Point. [NOAA NEXRAD Level III](https://www.roc.noaa.gov/level-three-data-types.php) via [Unidata](https://registry.opendata.aws/unidata-nexrad-level3/) supplies super-resolution reflectivity (N0B), base and storm-relative velocity, correlation coefficient and differential reflectivity.
- **[NOAA MRMS](https://www.nssl.noaa.gov/projects/mrms/)** supplies estimated hail size (MESH), absolute 0–2 km azimuthal shear, one-hour radar rainfall and 18 dBZ echo tops.

The browser checks enabled products about every two minutes, decodes files in a worker with browser decompression and [seek-bzip](https://github.com/cscott/seek-bzip), and resamples them for Oklahoma and surrounding areas (31–39.5° N, 104–93° W). Range varies by radar. Each extra product uses bandwidth and graphics memory. A blank area can indicate missing coverage or values below the display threshold. Consult official NWS warnings for safety decisions.

## Weather Models

In **Data Sources → Weather Models**, choose a model and a layer. In each Grid Map use **Layers → Weather Models**. Each map remembers its own forecast choices. **Show forecast** temporarily replaces the observed NWS radar on that map. Turn it off or press × on the forecast timeline to restore the radar preference.

- **HRRR future radar** uses [Iowa Environmental Mesonet forecast tiles](https://mesonet.agron.iastate.edu/GIS/model.phtml). Choose simulated reflectivity or precipitation type. The 73 frames cover initialization through forecast hour 18 at 15-minute intervals. The initial selection advances to the next quarter hour when the last complete run is available. Earlier frames are predictions from that run, including when their valid time has passed.
- **Hourly fields** use [Open-Meteo](https://open-meteo.com/) forecasts from HRRR, RRFS, ECMWF IFS, GFS and NBM. Choose temperature, dew point, humidity, wind, gusts, hourly precipitation, CAPE, cloud cover, hourly snowfall or visibility. Switch readings and shading separately. Each map samples its visible area after panning or zooming. Shading interpolates up to 45 points, so zoom in for more local detail. HRRR, RRFS and NBM use a continental U.S. sampling window (25–49°N, 125–66°W, excluding some offshore corners). Choose GFS or ECMWF for wider coverage. It cannot resolve all local details of the native models. The reference point reading comes from a separate point forecast.
- **Playback** works on the map or in the menu. Drag the timeline, adjust opacity, change speed or turn looping off. The displayed time is Central time. Model initialization times marked Z are UTC. Hourly data may end before +48 h. Missing data is never treated as zero.
- **Linked maps** — Enable **Link forecast times** or **Link map views** on two or more Grid Maps to coordinate them. Hourly layers round to the nearest hour within range.
- **Data use** — active forecast layers request shared, cached data in the browser. Open-Meteo receives the coordinates used for forecasts. Its [free tier](https://open-meteo.com/en/pricing) has usage limits and is for noncommercial use. [Open-Meteo attribution and terms](https://open-meteo.com/en/terms) · [NOAA HRRR](https://rapidrefresh.noaa.gov/hrrr/) · [ECMWF](https://www.ecmwf.int/en/forecasts/datasets/open-data).

**Forecast imagery is simulated.** Check [official NWS warnings](https://www.weather.gov/oun/) and observed radar for current hazards.

## Storm Chasing

**Storm Chasing → WeatherWise** opens the existing WeatherWise grid tile or a separate tab. Inside [WeatherWise](https://web.weatherwise.app/), select **Menu → Storm Chasers** and use the list icon to find active broadcasts. The shared map URL carries the location. The chaser switch is controlled inside WeatherWise.

The [Freddy McKinney shortcut](https://www.youtube.com/watch?v=EHWtlVpVSm0) reuses his existing YouTube entry under Broadcasts Live. His chase was sponsored by WeatherWise. Status and shared GPS come from the usual OklaOSINT channel checks. This is not a synchronized WeatherWise roster.

Open **Data Sources → Storm Chasing** or use **Layers → Storm Chasing** in a Grid Map. Each map has separate layer switches. The time window is shared. Chaser dots show a direction arrow when a heading is available. Optional freshness rings show positions under 15 minutes old in green, 15–29 minutes in amber and 30 minutes or older in gray.

- **Grid Map, ADS-B Exchange and WeatherWise** open in Statewide view. Local and Nationwide change only the selected tile.
- **ADS-B.lol altitude** — Aircraft on the Main Map and Grid Maps use the same color scale as ADS-B Exchange. The scale shows feet, with gray for missing altitude and orange for ground or below 2,000 ft. Grid Maps display one scale when both layers are on.
- **ADS-B Exchange aircraft layer** — Add a [Gateway API key](https://gateway.adsbexchange.com/api/aircraft/v2/docs/) under API Keys, then enable ADS-B Exchange in each Grid Map’s Layers menu. Use a plan that permits your use and browser requests. The key stays in memory until reload. Visible maps share one request per minute for aircraft within 250 nautical miles of the Reference Point. Moving the Reference Point can trigger another request. The altitude scale uses feet, with gray for unknown values. The embedded map remains available without a key.
- **ADS-B Exchange** opens in Grid View with a compact map that requests hidden navigation and sidebar controls and smaller aircraft icons. Hover or focus the tile link to open the full provider map.
- **Spotter Network** provides recent positions and field reports. Enabled chaser and freshness layers share a five-minute position refresh across the main map and Grid Maps. An overdue refresh runs when the tab becomes visible again. Storm Chasers displays the public name when available and falls back to the marker number when no name is supplied. Select the key beside Spotter Network to sign in directly through its [developer API](https://www.spotternetwork.org/pages/api). Core includes Storm Chasers after sign-in. Read-only layers also work without signing in. The browser cannot inspect another site's cookies. OklaOSINT remembers the verification time in this tab for up to eight hours and discards the password and private ID. Disconnect clears the local sign-in indicator. No location or report is submitted. Use these feeds only for personal, noncommercial viewing under the [Spotter Network terms](https://www.spotternetwork.org/pages/terms-of-use).

Feeds can be delayed, incomplete or unavailable. Follow [official NWS warnings](https://www.weather.gov/oun/) and keep independent alert channels enabled.

## Broadcasts Live

### TV Guide

Choose **Broadcasts Live → TV Guide**, search for **TV Guide**, or drag it onto a Grid View tile. The guide also opens in its own borderless window. Select any listing, including WeatherStar or radar, then choose **TV Guide 1** (left), **TV Guide 2** (right), or **Add to Grid**. **Show in Grid** locates an existing tile. Drag between a TV Guide player and a grid tile in either direction to swap their contents. An empty destination moves the asset. Drag from the sidebar to set a player, or between players to swap them. Save or export the dashboard to capture both players, including empty slots. Older backups use automatic previews. Selecting a channel already playing on the opposite side swaps the players. Offline channels wait for a live broadcast. Changing the preview mode resets manual selections. The leftmost cell of the time bar shows Central time with seconds. The guide shows confirmed YouTube stream titles when the scheduled checker supplies them.

| Guide channels | Programming |
| --- | --- |
| 01–02 | WeatherStar and Oklahoma Weather Radar (Grid Map 1) |
| 03–07, 09, 25 | KJRH, KFOR, KOCO, KOTV, KSWO, KWTV and KOKH |
| 30–32 | Ryan Hall, Y’all, Agenda-Free TV and FOX Weather |
| 33–37 | ABC News Live, NBC News NOW, CNN Headlines, LiveNOW from FOX and Bloomberg Originals |

These are virtual channel numbers. Local stations appear when they publish a live YouTube broadcast. The guide excludes storm chasers and camera feeds.

- Choose **⚙** for Classic 1990s, Digital Cable 2000s or Modern, channel selection, scrolling speed, rotating muted previews and scan lines. TV Guide adapts the scan lines and six-second sweep from [WeatherStar](https://github.com/netbymatt/ws4kp). Choose Adaptive, Thin, Medium, Thick or Off. Adaptive hides the effect on short tiles. Reduced motion disables the sweep. Live channel starts muted in the top half, preferring FOX Weather. If status is unverified, the player can try its last known stream. Hover over the list or use the header pause button to stop scrolling.
- Import an authorized XMLTV file for half-hour listings. Match display names to the station name, call letters or channel number. Live YouTube titles take priority over imported schedules. Without a schedule, the guide shows current availability.
- Music starts off. Choose a local audio file and volume in settings, then use **♫** to pause or resume. Local files stay in the tab until reload.
- During warnings and drills, TV Guide replaces the two upper players with alert text. The clock and listings remain visible below. Both players return when the alert cycle ends.

**Design credits** — Thanks to Zach Hall for [Television Simulator ’99](https://github.com/zshall/program-guide) and miakizz for [Twitchvue](https://github.com/miakizz/Twitchvue). Their scrolling guide and live-channel concepts inspired this independent implementation. TV Guide uses OklaOSINT’s own programming and includes no media from either project.


**National Media** offers continuous US news, weather and business programming from [ABC News Live](https://www.youtube.com/@ABCNews/streams), [NBC News NOW](https://www.youtube.com/@NBCNews/streams), [CNN Headlines](https://www.youtube.com/@CNN/streams), [LiveNOW from FOX](https://www.youtube.com/@LiveNOWFOX/streams), [FOX Weather](https://www.youtube.com/@FOXWeather/streams), [Bloomberg Originals](https://www.youtube.com/@business/streams). [Agenda-Free TV](https://www.youtube.com/@AgendaFreeTV/streams) and [Ryan Hall, Y’all](https://www.youtube.com/@RyanHallYall/streams) provide occasional live coverage of breaking news and severe weather. Click to open in Grid View, drag to replace a tile or use Search Assets. These channels have no local map pins. Continuous programming can include prerecorded segments.

The broadcast checker matches named feeds on official YouTube Live tabs. An unverified tile tries a known video without claiming it is live. Confirmed offline channels wait for the next feed. Playback depends on YouTube and the publisher.

Open **Broadcasts Live → Storm Chasers**. Select a channel to watch in Map View. In Grid View, hover to preview, click to add or remove, or drag a channel onto a tile to replace it. Offline channels can be saved in dashboards. They switch to muted playback when a live broadcast is detected. Use ↗ if embedding or autoplay is unavailable.

- **YouTube** — [Freddy McKinney](https://www.youtube.com/@FreddyMcKinney/streams), [Reed Timmer](https://www.youtube.com/@ReedTimmerWx/streams), [Vince Waelti](https://www.youtube.com/@StormChaserVince/streams) and [Brandon Copic](https://www.youtube.com/@BrandonCopicWx/streams). The [broadcast checker](.github/youtube_live.py) runs on the existing five-minute schedule. GitHub Actions can run late.
- **Twitch** — [StormChaserIRL](https://www.twitch.tv/stormchaserirl). The browser checks [DecAPI](https://docs.decapi.me/twitch) for broadcast status while the dashboard is visible. Use a tile at least [400 × 300 pixels](https://dev.twitch.tv/docs/embed/video-and-clips/) on the hosted page for playback.
- **Live chaser GPS** — Enable this layer independently on the main map or each Grid Map. Pins require an active stream and a shared position. The dashboard checks for a unique public [Spotter Network](https://www.spotternetwork.org/pages/api) website matching the channel URL, or an explicit public marker reference such as `Spotter Network #12345` in the broadcast title. Only Oklahoma-region GPS fixes under 15 minutes old qualify. Titles can also specify `GPS: 35.50, -97.50` directly. Titles come from [noembed](https://noembed.com/) or DecAPI and may be cached. Title coordinates are self-reported and may be out of date. Names and hometowns are never used as locations. The broadcast checker saves no GPS coordinates.

## Historical simulations

In **Grid View**, open **Upload Local Assets → Simulations**. Drag any historical broadcasts onto regular tiles alongside your other assets. Select **Play simulation** above the grid to start the shared clock. The September 11, 2001 preset starts paused at 08:48:00 Eastern time. Recordings may contain distressing footage. Play, pause, restart or jump to a time in the replay without replacing your regular grid.

| Broadcast | Eastern time | Video offset |
| --- | --- | --- |
| [CNN](https://www.youtube.com/watch?v=aATjeEmG6GU) | 08:48:00 | 00:00:39 |
| [ABC](https://www.youtube.com/watch?v=1EXx33LhlI8) | 08:51:00 | 01:51:25 |
| [CBS](https://www.youtube.com/watch?v=VsVyODADkWk) | 08:50:00 | 00:00:20 |
| [NBC](https://youtu.be/OtZKEjr-Sfg) | 08:51:00 | 00:00:05 |

Use **Add broadcast** to enter a network, YouTube link, Eastern time and corresponding video offset (HH:MM:SS). The replay supports up to 12 recordings. Export the current simulation before importing another or resetting it. JSON contains links and timing data only. The shared clock uses the supplied anchors, so edits in the recordings, ads or buffering can affect alignment. Use **Use local video** on a tile to play a matching recording from your device with the same time offset. Recordings stay in this tab until reload. After choosing a local file for every broadcast, click **Export package** to save the timing and recordings together in an .oklasim file. Use **Import** to load it on another device, then drag its broadcasts into Grid View. Use only recordings you have permission to share. **Export JSON** saves timing and links without recordings. The signed value next to playback time is the measured difference from the simulation clock in seconds. If a player stalls or reports an error, use **Retry** to reload that tile at the current simulation time. Each tile’s YouTube link opens YouTube at the corresponding time.

## Build a Grid View

**Add a YouTube video.** In **Upload Local Assets**, paste a video, Shorts, live or youtu.be link, optionally name it, then choose **Add YouTube video**. Drag the new asset to a grid tile or TV Guide player. You can also drag a YouTube link onto a tile header. Check **Save on this device** before adding to keep the link across sessions. The video stays on YouTube. Playback requests muted autoplay. Use ↗ if the provider restricts embedding.

- **Choose a layout.** Use Auto to fit the available space or select a preset. Grid View remembers up to 36 tiles in your browser.
- **Find nearby sources.** Open **Load** to expand Broadcasts, Cameras or Weather. Choose live national and local media, live storm chasers with GPS, camera providers, multiple traffic camera directions, Mesonet stations or a Grid Map. Camera All and None apply only to Cameras. National Media reserves one available tile for a live channel and fills unused slots after nearby sources. **Nearest** replaces the grid with nearby selections.
- **Arrange tiles.** Hover over a source to preview it. Drag it onto an occupied tile to replace that tile, or drag one tile header onto another to swap them. A traffic camera with multiple directions opens a temporary grid.
- **Compare up to four maps.** Choose Grid Maps 1–4 under Weather. Each remembers its position, zoom, layer overrides, radar opacity and station measurement. Layers follow the main map until you override them. Radar starts enabled.

### Save and transfer dashboards

Open the **Dashboards** folder beside **Map View**. Enter a name and select **Save current**. To update a snapshot, save under the same name and confirm replacement. Opening a dashboard replaces the active grid, so save any changes you want to keep first.

- **Export current** downloads the active grid without requiring a saved name. **Export all saved** backs up the named library. You can also export an individual saved dashboard.
- **Import** a JSON backup on another device, then choose **Open**. Duplicate names receive a numbered suffix.
- Named saves use browser site storage. They survive normal restarts and clearing cached files. **Clearing site data deletes local saves.** Keep an exported file outside the browser for recovery.

Snapshots include YouTube video links and display names used on the grid and in both TV Guide slots, even when **Save on this device** is off. Review links to unlisted videos before sharing. Older backups without links require the original local library. Snapshots also contain both TV Guide slots, tile references, preset and positions, Grid Map views and layers, Nearest options and WeatherStar preferences. They use the receiving device's reference point. Map centers can disclose locations, so review backups before sharing. API keys, uploaded media and local map files are excluded. Re-add local assets separately. Missing assets may be skipped and layouts that cannot fit use Auto.

### Rotate saved dashboards

In Grid View, open **Dashboards → Set up rotation**. Check at least two saved dashboards, set the time for each in seconds (5–86,400, default 30), then choose **Start rotation**. The selected grids repeat in list order. **Save settings** saves the selection and times without starting playback. Dashboard backups include these settings.

The toolbar shows the current dashboard and time remaining. Use **Pause**, **Resume**, **Next** or **Stop**. Stopping leaves the current grid visible. Returning to Map View ends rotation. The timer pauses while the tab is hidden or a settings dialog is open. Start playback manually after reopening the app.

### WeatherStar

Choose **Weather → WeatherStar** or search for **WeatherStar** and drag it into Grid View. The simulated screens use a “The Weather Channel” corner badge. This independent simulator is unaffiliated with The Weather Channel.

With **Weather Alert** enabled, a new county tornado or severe thunderstorm warning switches the tile to **Hazards** and **Active Warnings** for 125 seconds. The regular rotation resumes automatically. A new warning restarts the timer. If all warnings clear or you turn monitoring off, the tile returns early. Stopping audio leaves the visual warning in place. **Test** runs the same sequence with a simulated warning area around the Reference Point. Your screen selections, speed and music settings are preserved. The tile cycles through local weather in the style of a 1990s cable forecast. Change the Reference Point to switch locations. Use the tile controls to pop it out, fill the window or enter full screen.

WeatherStar defaults to Hazards, Active Warnings, Current Conditions and Latest Observations with Adaptive scan lines and music off. Existing custom selections are preserved. Choose **Defaults** to restore this preset.

Use the tile’s **⚙ WeatherStar settings** to choose among 15 screens, adjust speed, refresh interval, units and scan lines, or enable **Full controls** for the original interface. **Auto** selects standard, enhanced widescreen or enhanced portrait based on the available tile dimensions. Switching formats reloads the player. You can also lock any of the four native formats. Your choices are saved in this browser.

OklaOSINT hosts a static build of [Matt Walsh’s WeatherStar 4000+](https://github.com/netbymatt/ws4kp) in [kiosk mode](https://github.com/netbymatt/ws4kp#kiosk-mode) with music off by default. Use the music note on the WeatherStar tile bar to turn music on or off. To change volume, open **⚙ WeatherStar settings**, set **Music** to **On**, choose a volume (25%, 50%, 75% or 100%) and select **Apply**. If your browser blocks autoplay, click inside the forecast. Hover previews stay silent. The player uses your reference place and coordinates rounded to three decimal places. Requests for weather data still require internet access. Choose a ZIP code to use its reference point instead of your device location.

### Wide focus

Keep aircraft activity in the center with nearby cameras and weather stations around the edges. The ADS-B.lol overlay shows timestamped snapshots. Check the displayed time for delays.

![Wide focus layout with a central aircraft map and Oklahoma City and Yukon station observations](docs/screenshots/wide-focus.png)

### Center stage

Compare two communities using a statewide temperature map, local radio, cameras and station readings. Some providers open an external player. A **Static** label identifies a still image.

![Center stage layout comparing Altus and Woodward cameras, FM radio and Mesonet readings](docs/screenshots/center-stage.png)

## Data sources and disclaimer

OklaOSINT is an independent viewer for publicly available information. The project does not operate the cameras or host or rebroadcast third-party live audio and video. Your browser connects to the providers through embedded players or links. Providers control availability and may require an account or API key for some features.

**What this repository hosts.** In addition to the application and screenshots, the repository stores source directories, selected public map datasets and periodically refreshed snapshots, including [ADS-B.lol aircraft positions](https://github.com/Josh-at-Verge/OklaOSINTv2/tree/aircraft-data). These copies can lag behind the original sources. User-selected local files are separate from the public catalog.

Third-party content belongs to its respective owners. Public access does not imply permission to redistribute it. Please respect provider terms, licenses and individual privacy. Listing a source does not imply endorsement or affiliation.

**Check the original source before acting.** Coverage may be incomplete, locations approximate and feeds delayed or unavailable. OklaOSINT does not issue emergency notifications. Use official warnings and instructions for safety decisions. Do not use aircraft snapshots for navigation.

The [WeatherStar build workflow](.github/workflows/weatherstar.yml) compiles a [pinned upstream revision](https://github.com/netbymatt/ws4kp/tree/307f5cc7df31f6b1000260c254addccb8f7578d1) and commits the static files and [MIT license](weatherstar/LICENSE.txt) to the same branch. To upgrade, review and change the pinned revision. No build runs in your browser.

## Run locally

For a self-hosted WeatherStar, serve the repository over HTTP with the **weatherstar/** directory beside **index.html**. You can also open **weatherstar/** directly. A single downloaded HTML file uses the project's GitHub Pages copy of the player.

Download [index.html](index.html) using GitHub’s Download raw file button. Open it in a current WebGL-enabled browser with an internet connection. No installation, Node.js or server is needed to use the map. Some embedded players require the hosted site.

## Coverage and credits

See [coverage and limitations](SOURCES.md) and [credits](CREDITS.md). Confirm urgent information with the issuing agency. The page does not deliver emergency notifications.

## Closed Cameras

Under **Closed Cameras**, select **Flock cameras** (pink) or **Other ALPR cameras** (blue) and zoom to level 12 or higher for facing arrows. Search for a manufacturer, ALPR or Flock plus a municipality, county or OpenStreetMap node number. Selecting a marker shows reported bearings and a link to its source. This layer contains no video, plate searches or vehicle records.

## Campus, railroad and marina views

Enable Cameras → Other Cameras for OSU Smile Cams (four Stillwater views), OMRA Railcams (two Oklahoma City views) and Belle Starr Marina on Lake Eufaula. Markers are approximate venue locations. Zoom into a shared marker to choose a camera. Search Assets and the Grid View picker also support each camera.

Use the hosted site for YouTube playback. Local files may lack the HTTP referrer required by the player. The arrow on a grid tile opens the provider directly. Live broadcasts may stop or change addresses.

## Regional cameras

**Cameras → Hazcams** adds [Claremore](https://hazcams.com/station/claremore-ok-us-001) and [Seminole](https://hazcams.com/station/seminole-ok-us-001) with the provider’s embedded players. Their map pins and nearest distances use approximate city locations. The same category also includes 16 [Mike Collier Weather Skycams](https://mikecollierwx.com/skycams/), for 18 cameras under one switch.

[Mike Collier Weather](https://mikecollierwx.com/skycams/) provides 16 live views via Hazcams in the map, Search Assets and Grid View. Camera sources with fewer than 10 locations share the Other filter. Expand Other to switch individual map providers on or off. The switch beside Other controls the entire group. The browser remembers your choices and whether the list is expanded. This includes six [KSWO](https://www.kswo.com/weather/cams/) and eight [KJRH](https://www.kjrh.com/weather/weather-cams) stills at approximate locations. Use Refresh image to request the latest available image. The displayed load time is local to Oklahoma and does not establish when the station captured the image. Grid View labels stills as Static.

## Radio

### Public safety radio

Thanks to **Braden ([@megahertzok](https://github.com/megahertzok))** for [Oklahoma Radio Map](https://github.com/megahertzok/oklahoma-radio-map), the inspiration for the department, transmitter, signal and coverage views.

Expand **Radio & Communications → Radio License Directory** to search by callsign, frequency in MHz, town or agency. Expand a license to see related locations and open a site on the map. The directory stays in the sidebar. You can pin individual records to Grid View. The USGS topographic map provides terrain context.

#### Radio map layers

In **Radio & Communications → Radio Map Layers**, choose any combination of the four layers below. On each Grid Map, use **Layers → Public safety radio**. The four switches start off and save independently for every map. Grid dashboard exports include these choices and the MHz filter.

| Layer | What it shows |
| --- | --- |
| FCC license locations | Blue markers group licensed transmitters at the same coordinates. |
| FCC licensed areas | Solid purple outlines show mobile authorizations by radius or county. Statewide authorizations use the full Oklahoma county network. |
| Estimated transmitter ranges | Dashed amber rings show estimated radio horizons for sites with height information. |
| Transmitters by frequency | Green markers match an exact frequency such as `151.145` or an inclusive MHz band such as `150-160`. Clear the field to show all frequencies. |

Select a marker or outline for linked FCC callsigns. County and signal filters apply to the underlying transmitter sites. The MHz field affects only the frequency layer. Shared locations and outlines are grouped, so counts differ from license totals. Coverage outlines do not establish reception or current transmissions.

OklaOSINT builds [its own directory](public-radio.json) each Wednesday at 09:43 UTC from the [FCC ULS private land mobile archive](https://data.fcc.gov/download/pub/uls/complete/l_LMpriv.zip), [USGS National Structures](https://carto.nationalmap.gov/arcgis/rest/services/structures/MapServer) and [Census TIGERweb county boundaries](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1). The [refresh script](.github/refresh_public_radio.py) checks all 77 counties, archive date and record counts before publication. A failed refresh leaves the last published file in place.

Facility matches use names and geography. County references are possible leads only. Agency categories and signal formats are inferred. A license authorizes operation and does not establish current use or provide audio. **Licensed area** shows reported mobile authorizations where available. **Estimated range** uses antenna height and a 1.5 m receiver to approximate the radio horizon. It ignores terrain, power and interference. Neither outline guarantees reception.


Enable FM-DX · Pryor or KJ5MPH under Radio or search for SDR in Search Assets. The [RX-TX directory](https://rx-tx.info/map-sdr-points) lists two addresses for the same Oklahoma City [OpenWebRX+ receiver](http://home.kyletcreasey.me:7777/). The marker represents the approximate published location in EM15ek. Tuning opens on the operator's HTTP site. The directory entry is bundled and does not report live availability. Each receiver has a separate saved map switch.

The [FM-DX directory](https://servers.fmdx.org/) lists the [Pryor SDR](https://tuner.oocobol.net/) at 87.7–162.55 MHz. The map uses an approximate location. The operator hosts the tuning page over HTTPS. Available frequencies may vary.

### Broadcastify scanners

Choose **⚿ Login** beside Broadcastify Stations or open **API Keys** to access [Broadcastify sign-in](https://www.broadcastify.com/login/). Sign in on Broadcastify itself. OklaOSINT does not receive your password or verify your session.

Enable Radio & Communications → Broadcastify Stations, then select a county or search by feed name. The bundled [Oklahoma feed directory](https://www.broadcastify.com/listen/stid/40) snapshot includes 134 distinct feeds listed online across 62 counties when checked. Some serve multiple counties. [Census county reference points](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1) represent coverage areas. Current availability and playback are provided on Broadcastify in a new tab. OklaOSINT does not host audio.

## Geography & Reference

Each switch displays one KMZ layer. Use the down arrow to save a copy. These snapshots preserve source geometry with shorter labels and descriptions. Boundaries are for reference only.

- [Census 2024 cartographic boundary KML, Oklahoma (40), 1:500,000](https://www2.census.gov/geo/tiger/GENZ2024/kml/) — [119th Congress](data/maps/cd119.kmz), [state Senate](data/maps/sldu.kmz), [state House](data/maps/sldl.kmz), [unified schools](data/maps/unsd.kmz), [elementary schools](data/maps/elsd.kmz).
- [58 historical tornado tracks](data/maps/paths.kmz) from five NWS Norman events in 2024 — [04/26](https://www.weather.gov/oun/events-20240426), [04/27](https://www.weather.gov/oun/events-20240427), [04/30](https://www.weather.gov/oun/events-20240430), [05/06](https://www.weather.gov/oun/events-20240506), [05/19](https://www.weather.gov/oun/events-20240519). This is a selection of historical surveys, not a warning feed or a complete statewide record.

## Upload Local Data

Choose one or more KML, KMZ or GeoJSON files. Each creates a searchable layer with a visibility switch, Fit and Remove. The browser reads files locally and forgets them on reload. Zooming can request online basemap tiles for the viewed area. The public Geography & Reference layers need an internet connection.

Use longitude and latitude coordinates. Point, line, polygon, multipart and KML track geometries are supported. Styles, image overlays, pop-up HTML and network links are ignored. Each file is limited to 12 MB, 5,000 features and 300,000 vertices. KMZ supports stored or deflated archives with up to 32 KML documents totaling 12 MB expanded.

### Local Media

**Broadcasts Live → Local Media** shows a single channel list with live feeds first and a live count. Use the map toggle or YouTube link beside each channel. In Grid View, hover to preview, drag to a tile or click to add or remove a channel.

**Cameras → YouTube Cams** includes Woodward Downtown, Lawton Weather Cam, Central OK Bird Feeder and Visit Elk City’s [downtown](https://www.youtube.com/watch?v=pXPVFYzxe3s) and [southeast](https://www.youtube.com/watch?v=uYSHeOIj9zM) cameras, [Visit Woodward](https://www.youtube.com/watch?v=bBhZoLZBmNs), [KFDX/KJTL Lawton](https://www.youtube.com/watch?v=n7uM73bpS3E) and [Central OK Wildlife](https://www.youtube.com/watch?v=gvJUnZHGNzs). Pins are approximate, with only a regional marker for the bird feeder. Stream availability depends on each publisher.

Select a station in Local Media, YouTube Cams or Search Assets to open its player. Map markers are approximate. Grid View includes [KWTV News 9](https://www.youtube.com/watch?v=44nvRDCFob0), [KOTV News On 6](https://www.youtube.com/watch?v=fRqYSbxV5YQ) and [KJRH 2 News](https://www.youtube.com/watch?v=h2VDPvmtgXI). [KOCO 5](https://www.youtube.com/@KOCO/streams), [KFOR](https://www.youtube.com/@kfor4news/streams), [KOKH](https://www.youtube.com/@foxokc/streams) and [KSWO](https://www.youtube.com/@kswotv7news/streams) support automatic detection. The 24/7 label describes station programming. Stream addresses may change. Use the station link for new broadcasts. Playback starts muted and may include ads.

Pin an occasional broadcaster to Grid View or keep its map card open. The player loads automatically when a broadcast is detected and returns to standby afterward. The [scheduled check](.github/workflows/youtube-live.yml) checks public YouTube Live tabs and individual stream pages every five minutes when GitHub Actions runs on time. The visible page polls the resulting status every minute. Delays can cause short broadcasts to be missed. Unknown indicates stale or unavailable status. Channel links remain available if YouTube restricts embedding. No YouTube API key is required.

### Feed viewing controls

Use the grid icon beside any YouTube station to add it to Grid View, even when the station is offline. The same stations appear in the Search Assets results in Grid View. Each embedded map and grid player has three viewing controls.

- Open in Borderless Window requests a separate minimal browser window for one feed. The browser may retain its toolbar or require pop-up permission.
- Full Window fills the current browser tab. Select Restore view to return.
- Full Screen uses browser fullscreen where supported. Press Escape to exit.

External scanner links and static snapshots do not have embedded video controls.
