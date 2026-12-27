"""Download ~24-26 verified Wikimedia Commons aviation photos for #14 The Sky War: Boeing vs. Airbus.
Uses polite pacing (sleep 2.2s) and iiurlwidth=1280 to avoid Wikimedia 429s.
"""
import json, os, time, urllib.parse, urllib.request
from io import BytesIO
from PIL import Image

OUT = "img"
os.makedirs(OUT, exist_ok=True)
UA = "DocumentaryStudioBot/1.0 (https://github.com/opg96826-cpu/documentary-studio)"

QUERIES = [
    ("dc10_american", "McDonnell Douglas DC-10 American Airlines"),
    ("dc10_tail", "DC-10 trijet tail engine"),
    ("l1011_tristar", "Lockheed L-1011 TriStar"),
    ("l1011_twa", "Lockheed L-1011 TWA"),
    ("md11_klm", "McDonnell Douglas MD-11"),
    ("boeing_747_panam", "Boeing 747-100 Pan Am"),
    ("boeing_747_everett", "Boeing Everett factory 747"),
    ("airbus_a300", "Airbus A300B4"),
    ("airbus_a300_eastern", "Airbus A300 Eastern"),
    ("rb211_engine", "Rolls-Royce RB211 turbofan"),
    ("boeing_767", "Boeing 767 widebody"),
    ("boeing_757", "Boeing 757 takeoff"),
    ("boeing_777", "Boeing 777-200 takeoff"),
    ("boeing_777_ge90", "Boeing 777 GE90 engine"),
    ("airbus_a320", "Airbus A320 cockpit"),
    ("airbus_a320_flight", "Airbus A320neo"),
    ("airbus_a380", "Airbus A380 Emirates"),
    ("airbus_a380_toulouse", "Airbus A380 Toulouse"),
    ("boeing_787", "Boeing 787 Dreamliner"),
    ("airbus_a350", "Airbus A350-900"),
    ("boeing_737_max", "Boeing 737 MAX"),
    ("boeing_737_1960s", "Boeing 737-100"),
    ("aircraft_assembly", "Airbus final assembly line"),
    ("jet_cockpit_analog", "Boeing 747 cockpit"),
    ("desert_boneyard", "Victorville boneyard airplanes"),
    ("wing_over_ocean", "airplane wing Atlantic ocean sunset"),
]

def api_get(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

credits = json.load(open("credits.json")) if os.path.exists("credits.json") else {}
used = {v["title"] for v in credits.values()}

for slug, q in QUERIES:
    if os.path.exists(os.path.join(OUT, f"{slug}.jpg")):
        continue
    time.sleep(2.2)
    try:
        res = api_get({
            "action": "query", "format": "json", "list": "search",
            "srnamespace": 6, "srsearch": f"{q} filetype:bitmap", "srlimit": 6,
        })
        cands = [x["title"] for x in res.get("query", {}).get("search", [])]
    except Exception as e:
        print(f"SKIP {slug}: {e}"); time.sleep(5); continue

    saved = False
    for cand in cands:
        if cand in used:
            continue
        low = cand.lower()
        if any(b in low for b in ("logo", "icon", "svg", "diagram", "map", "chart", "stamp", "cartoon", "model")):
            continue
        time.sleep(1.4)
        try:
            info = api_get({
                "action": "query", "format": "json", "titles": cand,
                "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime",
                "iiurlwidth": 1280,
            })
            page = next(iter(info["query"]["pages"].values()))
            ii = (page.get("imageinfo") or [None])[0]
            if not ii or ii.get("mime") not in ("image/jpeg", "image/png", "image/webp"):
                continue
            dl = ii.get("thumburl") or ii.get("url")
            raw = urllib.request.urlopen(urllib.request.Request(dl, headers={"User-Agent": UA}), timeout=25).read()
            im = Image.open(BytesIO(raw)).convert("RGB")
            if im.width < 700 or im.height < 420 or im.width < im.height:
                continue
            im.save(os.path.join(OUT, f"{slug}.jpg"), "JPEG", quality=92)
            meta = ii.get("extmetadata", {})
            credits[slug] = {
                "title": cand,
                "license": (meta.get("LicenseShortName") or {}).get("value", "Wikimedia Commons"),
                "author": (meta.get("Artist") or {}).get("value", "")[:120],
                "url": f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(cand.replace(' ', '_'))}",
                "width": im.width, "height": im.height,
            }
            used.add(cand)
            print(f"OK   {slug:22s} {im.width}x{im.height}  {cand[:55]}")
            saved = True
            with open("credits.json", "w") as f:
                json.dump(credits, f, indent=2)
            break
        except Exception as e:
            if "429" in str(e):
                print(f"429  {slug}, sleep 10s"); time.sleep(10)
            continue
    if not saved:
        print(f"MISS {slug}")

json.dump(credits, open("credits.json", "w"), indent=2)
print(f"\nTotal saved in credits.json: {len(credits)}")
