"""Read public Live tabs for Oklahoma stations, national news and storm chasers. No API tokens or media downloads."""
import json
import re
import time
from pathlib import Path
from urllib.request import Request, urlopen

CHASERS = {
    "chaseFreddy": "UCZSDkxJS7PRw9V0_Sm6U7jg",
    "chaseReed": "UCV6hWxB0-u_IX7e-h4fEBAw",
    "chaseVince": "UCqSk-ojoH2rgAuYadPLJgJA",
    "chaseBrandon": "UCPqLI_AohMn1jnFg8ocMyHA",
}

CHASE_HANDLES = {
    "chaseFreddy": "FreddyMcKinney",
    "chaseReed": "ReedTimmerWx",
    "chaseVince": "StormChaserVince",
    "chaseBrandon": "BrandonCopicWx",
}


def check_channel(path):
    req = Request(f"https://www.youtube.com/{path}/streams?hl=en&gl=US",
                  headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US"})
    with urlopen(req, timeout=8) as response:
        return next(live_ids(response.read().decode()), None)


CHANNELS = {
    **CHASERS,
    "YT5": "UCoIhMkbeDRBImkGiA5mZp5A",
    "YT4": "UCEUYiWFyzpEBMZ3aG7ud7xg",
    "YT25": "UCthvmvq3r_FLYGpBvvEqn8Q",
    "YT7": "UC6_xZ0d_O3-Q69xrBD-II1A",
}


LIVE_TITLES = {}


def live_ids(html, title_pattern=None):
    data, _ = json.JSONDecoder().raw_decode(html.split("var ytInitialData = ", 1)[1])
    tabs = data["contents"]["twoColumnBrowseResultsRenderer"]["tabs"]
    tab = next(t["tabRenderer"] for t in tabs if t.get("tabRenderer", {}).get("selected"))
    if tab.get("title") != "Live":
        raise ValueError("Missing Live tab")
    cards = [r.get("richItemRenderer", {}).get("content", {}).get("lockupViewModel", {})
             for r in tab["content"]["richGridRenderer"]["contents"]]
    if not any(c.get("contentId") for c in cards):
        raise ValueError("No readable broadcast cards")
    for c in cards:
        video = c.get("contentId", "")
        if re.fullmatch(r"[\w-]{11}", video, re.ASCII) and '"THUMBNAIL_OVERLAY_BADGE_STYLE_LIVE"' in json.dumps(c.get("contentImage")):
            title = c.get("metadata", {}).get("lockupMetadataViewModel", {}).get("title", {}).get("content", "")
            if not title_pattern or re.search(title_pattern, title, re.I):
                if isinstance(title, str) and title.strip():
                    LIVE_TITLES[video] = title.strip()[:250]
                yield video


FIXED = {
    "YTELK": "pXPVFYzxe3s", "YTSE": "uYSHeOIj9zM",
    "YTWOOD": "bBhZoLZBmNs", "YTLAW": "n7uM73bpS3E",
    "YTBIRD": "gvJUnZHGNzs", "YT9": "44nvRDCFob0",
    "YT6": "fRqYSbxV5YQ", "YT2": "h2VDPvmtgXI",
}


HANDLES = {
    "YTELK": "visitelkcityok", "YTSE": "visitelkcityok",
    "YTWOOD": "VisitWoodward", "YTLAW": "TexomashomepagecomKFDXKJTL",
    "YTBIRD": "centralokwildlife", "YT9": "OklahomasOwn",
    "YT6": "OklahomasOwn", "YT2": "2NewsOklahoma",
}


def fixed_status(video):
    req = Request(f"https://www.youtube.com/watch?v={video}&hl=en",
                  headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US"})
    with urlopen(req, timeout=9) as response:
        html = response.read().decode()
    player, _ = json.JSONDecoder().raw_decode(html.split("var ytInitialPlayerResponse = ", 1)[1])
    if player["videoDetails"]["videoId"] != video:
        raise ValueError("Unexpected video")
    details = player["microformat"]["playerMicroformatRenderer"]["liveBroadcastDetails"]
    if details.get("isLiveNow") is True:
        return video
    if details.get("isLiveNow") is False or details.get("endTimestamp"):
        return None
    raise ValueError("Missing live status")


NATIONAL = {
    "newsAgendaFreeTV": ("AgendaFreeTV", None, None),
    "newsRyanHallYall": ("RyanHallYall", None, None),
    "newsABCNews": ("ABCNews", "UCBi2mrWuNuyYy4gbM6fU18Q", r"ABC News Live"),
    "newsNBCNews": ("NBCNews", "UCeY0bbntWzzVIaj2z3QigXg", r"NBC News NOW"),
    "newsCNN": ("CNN", "UCupvZG-5ko_eiXAupbDfxWw", r"CNN Headlines"),
    "newsLiveNOWFOX": ("LiveNOWFOX", "UCJg9wBPyKMNA5sRDnvzmkdg", r"LiveNOW.*24/7"),
    "newsFOXWeather": ("FOXWeather", "UC1FbPiXx59_ltnFVx7IxWow", r"FOX Weather Channel Live"),
    "newsbusiness": ("business", "UCUMZ7gohGI9HcU9VNsr2FJQ", r"Bloomberg Originals LIVE"),
}


def national_status(path, pattern):
    req = Request(f"https://www.youtube.com/{path}/streams?hl=en&gl=US",
                  headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US"})
    with urlopen(req, timeout=9) as response:
        return next(live_ids(response.read().decode(), pattern), None)


def main():
    LIVE_TITLES.clear()
    path = Path("youtube-live.json")
    old = json.loads(path.read_text()) if path.exists() else {}
    now = int(time.time())
    results = {}
    for key, channel in CHANNELS.items():
        try:
            try:
                video = check_channel(f"channel/{channel}")
            except Exception:
                if key not in CHASE_HANDLES:
                    raise
                video = check_channel(f"@{CHASE_HANDLES[key]}")
            results[key] = video
            print(key, video or "Offline")
        except Exception as err:
            print(key, "Check failed:", type(err).__name__)
    tabs = {}
    for key, video in FIXED.items():
        try:
            handle = HANDLES[key]
            try:
                if handle not in tabs:
                    req = Request(f"https://www.youtube.com/@{handle}/streams?hl=en&gl=US",
                                  headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US"})
                    with urlopen(req, timeout=9) as response:
                        tabs[handle] = set(live_ids(response.read().decode()))
                results[key] = video if video in tabs[handle] else None
                print(handle, "Live tab checked")
            except Exception:
                results[key] = fixed_status(video)
            print(key, results[key] or "Offline")
        except Exception as err:
            print(key, "Check failed:", type(err).__name__)
    for key, (handle, channel, pattern) in NATIONAL.items():
        try:
            if channel:
                try:
                    results[key] = national_status(f"channel/{channel}", pattern)
                except Exception:
                    results[key] = national_status(f"@{handle}", pattern)
            else:
                results[key] = national_status(f"@{handle}", pattern)
            print(key, results[key] or "Offline")
        except Exception as err:
            print(key, "Check failed:", type(err).__name__)
    if not results:
        raise SystemExit("No channel pages readable")
    # Only write when a status changes or a heartbeat is due.
    titles = {v: LIVE_TITLES[v] for v in results.values() if v in LIVE_TITLES}
    if old.get("stations") != results or old.get("titles") != titles or now - old.get("checked", 0) >= (600 if any(results.values()) else 3600):
        path.write_text(json.dumps({"checked": now, "stations": results, "titles": titles}, indent=2) + "\n")


if __name__ == "__main__":
    main()
