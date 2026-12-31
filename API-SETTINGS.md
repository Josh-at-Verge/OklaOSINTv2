# Optional API settings

Open the gear beside Data Sources. Keys are held in the current tab's memory. Applying empty fields disconnects providers. Never commit keys. Only use a trusted copy of the dashboard.

## ADS-B.lol

1. Download the repository ZIP for the version you are using and extract it. Install Python 3.10 or newer.
2. In the extracted project root, run `python .github/live_air.py` (Windows also supports `py .github/live_air.py`). Keep the terminal open. No packages are required.
3. Open http://127.0.0.1:48738/ or the matching GitHub Pages site. Allow local network access if prompted. Only this computer can reach the default relay.
4. Use the gear to choose [Adhoc](https://www.adsb.lol/request) or [anonymous](https://www.adsb.lol/pow/challenge), paste the corresponding key and apply. Enable Live Aircraft or add the aircraft map to Grid View.

The relay forwards the key in the ADS-B.lol request header and shares a recent regional response across viewers. Its in-memory counter tracks local attempts per key, not remaining account credit. Restarting clears the counter, not the provider quota. A 10-second target uses up to 360 requests per active hour. Provider burst limits can slow this down. Hidden tabs stop fast polling. Positions marked estimated use the last track and speed for up to 20 seconds. This display is unsuitable for navigation. [API terms and quotas](https://www.adsb.lol/docs/open-data/api)

If the relay fails, the dashboard tries the scheduled aircraft-data snapshot. Scheduled publishing requires the aviation workflow on the default branch. Without a published snapshot the last available observations age out.

### Optional hosted setup

For a dedicated HTTPS installation on your own domain, set OKLA_ORIGIN to the exact HTTPS origin (no trailing slash) before launching the relay. Reverse proxy only POST /api/air to 127.0.0.1:48738/api/air, preserve Origin, disable request body logging, and enforce request size, rate and access limits at the proxy. Use one process for a shared cache. The server operator can see submitted keys. GitHub Pages alone cannot run Python.

## Windy

Use a [Map Forecast browser key](https://api.windy.com/keys) authorized for your origin and use case. Open Weather Radar (Windy) in Grid View for layer and level selection. Without a working key the standard embed remains available.

## Broadcastify

The player still opens on Broadcastify. Catalog access requires separate [developer approval](https://bcfy.io/dev/apply/). The key field is disabled until a supported integration can be verified.
