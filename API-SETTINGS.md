# API Keys and Local Data

Expand **Data Sources → API Keys and Local Data** in the map or grid sidebar.

- **Windy.com** — Apply a [Map Forecast browser key](https://api.windy.com/keys) authorized for this origin. Open Weather Radar (Windy) in Grid View for layers and altitude. Clear restores the standard embed.
- **ADS-B.lol** — Enter an [anonymous](https://www.adsb.lol/pow/challenge) or [Adhoc](https://www.adsb.lol/request) key and choose Apply & test. Browser access currently fails the provider's CORS preflight. This does not mean the key is invalid. The app stops requests on failure. If the provider enables access, Live Aircraft requests fresh data at most once every 90 seconds while visible, outside manual tests. Check [quota limits](https://www.adsb.lol/docs/open-data/api).
- **Local data files** — Import KML, KMZ or GeoJSON up to 12 MB per file.

Keys and files stay in tab memory until cleared or reloaded. No extension, scheduled aircraft job or local relay is required.

## ADS-B.fi

Expand **Aviation → ADS-B.fi · Local dataset**. Follow Oklahoma JSON, save the JSON response, then select Open JSON. Use Live Aircraft on the map or drag it into Grid View. Reimport to refresh. Files older than 15 minutes are rejected. The file is processed locally and no aircraft dataset is published.

[adsb.fi](https://adsb.fi/) data is for personal, noncommercial use only. See [provider terms](https://github.com/adsbfi/opendata). Aircraft positions may be delayed and are unsuitable for navigation.
