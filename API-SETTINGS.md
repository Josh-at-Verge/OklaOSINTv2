# API Keys and Local Data

Expand **Data Sources → API Keys and Local Data** in the map or grid sidebar.

- **Windy.com** — Apply a [Map Forecast browser key](https://api.windy.com/keys) authorized for this origin. Open Weather Radar (Windy) in Grid View for layers and altitude. Clear restores the standard embed. Reloading clears the key.
- **Local data files** — Import KML, KMZ or GeoJSON up to 12 MB per file.

## Aviation

Enable **ADSB-lol Aircraft** for regional positions and optional sampled trails. Drag the layer to Grid View or search by callsign, registration or ICAO and choose Track in Grid View. ADS-B Exchange remains available separately.

The Oklahoma aircraft snapshot workflow tests the collector on branch changes. Only main publishes aircraft.json to the aircraft-data branch. The schedule targets five-minute intervals and may run late. Before the first successful publication, the dashboard has no shared positions to display. Positions older than 15 minutes are hidden. Do not use these data for navigation.

An optional repository Actions secret named `ADSB_LOL_KEY` authenticates requests on main. Anonymous requests work without configuration. See [ADS-B.lol limits and license](https://www.adsb.lol/docs/open-data/api).
