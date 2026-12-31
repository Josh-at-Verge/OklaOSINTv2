# API Keys and Local Data

Expand **Data Sources → API Keys and Local Data** in the map or grid sidebar.

- **Windy.com** — Apply a [Map Forecast browser key](https://api.windy.com/keys) authorized for this origin. Open Weather Radar (Windy) in Grid View for layers and altitude. Clear restores the standard embed.
- **Local data files** — Import KML, KMZ or GeoJSON up to 12 MB per file.

Keys and files stay in tab memory until cleared or reloaded. No extension, scheduled aircraft job or local relay is required.

## Aircraft data collection

The Aviation category offers ADS-B Exchange, Flightradar24 and Plane Finder. The dashboard does not display or request the experimental ADS-B.lol dataset.

The Oklahoma aircraft snapshot workflow validates a regional response on branch pushes that change the workflow or collector. Only main publishes aircraft.json to the aircraft-data branch. The schedule targets five-minute intervals and may run late. An optional repository Actions secret named `ADSB_LOL_KEY` authenticates requests on main. Anonymous requests work without configuration. See [ADS-B.lol limits and license](https://www.adsb.lol/docs/open-data/api).
