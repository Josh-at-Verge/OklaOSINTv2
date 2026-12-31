# API Keys and Local Data

Expand **Data Sources → API Keys and Local Data** in the map or grid sidebar.

- **Windy.com** — Apply a [Map Forecast browser key](https://api.windy.com/keys) authorized for this origin. Open Weather Radar (Windy) in Grid View to select a layer and altitude. Clear restores the standard embed. Reloading clears the key.
- **ADS-B.lol** — No personal key is required. Once the workflow is on main, GitHub Actions targets one regional snapshot every five minutes. Schedules may run late. Repository owners can set an optional Actions secret named `ADSB_LOL_KEY` under Settings → Secrets and variables → Actions. [Anonymous key](https://www.adsb.lol/pow/challenge) · [Adhoc application](https://www.adsb.lol/request) · [Limits](https://www.adsb.lol/docs/open-data/api). The key changes the request quota, not the schedule. Remove an invalid or expired secret to return to anonymous requests. Never commit credentials.
- **Local data files** — Import KML, KMZ or GeoJSON up to 12 MB per file. Imported files stay in the current tab.

Aircraft data is for situational awareness only and may be delayed. Do not use for navigation.
