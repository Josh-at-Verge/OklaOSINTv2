# API Keys and Local Data

Select **API Keys** between Oklahoma and the clock at the bottom of the sidebar in Map View or Grid View. The settings panel opens above the footer.

- **Windy.com** — Apply a [Map Forecast browser key](https://api.windy.com/keys) authorized for this origin. Open Weather Radar (Windy) in Grid View for layers and altitude. Clear restores the standard embed. Reloading clears the key.

Under **Upload Local Assets**, add images, audio, video or text notes. Drag map pins to reposition them. Select **Save on this device** before adding files to keep them in this browser across reloads.

Under **Upload Local Data**, KML, KMZ and GeoJSON imports up to 12 MB per file remain in the current tab.

Only Cameras and Weather start expanded. Core enables live camera providers and NWS radar, leaving OK Mesonet off. None clears the selected map sources.

## Aviation

Enable **ADSB-lol Aircraft** for regional positions and optional sampled trails. Drag the layer to Grid View or search by callsign, registration or ICAO and choose Track in Grid View. ADS-B Exchange remains available separately.

The Oklahoma aircraft snapshot workflow tests the collector on branch changes. Only main publishes aircraft.json to the aircraft-data branch. The schedule targets five-minute intervals and may run late. Before the first successful publication, the dashboard has no shared positions to display. Positions older than 15 minutes are hidden. Do not use these data for navigation.

An optional repository Actions secret named `ADSB_LOL_KEY` authenticates requests on main. Anonymous requests work without configuration. See [ADS-B.lol limits and license](https://www.adsb.lol/docs/open-data/api).

To refresh aircraft positions manually, open [Oklahoma aircraft snapshot](https://github.com/Josh-at-Verge/OklaOSINTv2/actions/workflows/aviation.yml) in GitHub Actions and choose **Run workflow** on `main`. Check the timestamp in [aircraft.json](https://github.com/Josh-at-Verge/OklaOSINTv2/blob/aircraft-data/aircraft.json) after the run finishes.
