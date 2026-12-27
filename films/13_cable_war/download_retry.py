"""Retry missing images for #13 The Cable War with gentle pacing (avoids Wikimedia 429)."""
import json, os, time, urllib.parse, urllib.request
from io import BytesIO
from PIL import Image

OUT_DIR = "img"
os.makedirs(OUT_DIR, exist_ok=True)
UA = "DocumentaryStudioBot/1.0 (opg96826-cpu@users.noreply.github.com)"

credits = json.load(open("credits.json")) if os.path.exists("credits.json") else {}
used_titles = {v["title"] for v in credits.values()}

MISSING = [
    ("hbo_hq", "File:HBO Headquarters.jpg"),
    ("smpte_bars", "File:SMPTE Color Bars.svg"),
    ("dish_hd", "File:DishHD2012.jpg"),
    ("cband_dish_1", "C-band dish"),
    ("cband_dish_2", "parabolic antenna"),
    ("satellite_earth_2", "satellite ground station"),
    ("comms_satellite_1", "communications satellite"),
    ("comms_satellite_2", "NASA satellite orbit"),
    ("coaxial_cable", "coaxial cable"),
    ("crt_tv_1980s", "CRT television"),
    ("tv_static", "television static"),
    ("settop_box", "set-top box"),
    ("cable_tv_box", "satellite receiver"),
    ("smart_card_chip", "smart card"),
    ("microchip_die", "silicon die microchip"),
    ("oscilloscope_bench", "oscilloscope"),
    ("directv_dish", "DirecTV dish"),
    ("tv_control_room", "broadcast control room"),
    ("microwave_tower", "radio tower antenna"),
    ("us_capitol_dc", "United States Capitol"),
    ("dialup_modem", "dial-up modem"),
    ("fiber_optic", "fiber optic"),
]

def api_get(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

def fetch_bytes(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()

for slug, q in MISSING:
    if os.path.exists(os.path.join(OUT_DIR, f"{slug}.jpg")):
        continue
    time.sleep(2.5)
    try:
        if q.startswith("File:"):
            cands = [q]
        else:
            res = api_get({
                "action": "query", "format": "json",
                "list": "search", "srnamespace": 6,
                "srsearch": f"{q} filetype:bitmap",
                "srlimit": 6,
            })
            cands = [x["title"] for x in res.get("query", {}).get("search", [])]
    except Exception as e:
        print(f"SKIP {slug}: {e}")
        time.sleep(5)
        continue

    saved = False
    for cand in cands:
        if cand in used_titles:
            continue
        low = cand.lower()
        if any(b in low for b in ("icon", "logo", "flag", "map", "chart", "stamp", "cartoon")):
            continue
        time.sleep(1.5)
        try:
            info = api_get({
                "action": "query", "format": "json",
                "titles": cand, "prop": "imageinfo",
                "iiprop": "url|size|extmetadata|mime",
                "iiurlwidth": 1280,
            })
            page = next(iter(info.get("query", {}).get("pages", {}).values()))
            ii = (page.get("imageinfo") or [None])[0]
            if not ii:
                continue
            dl_url = ii.get("thumburl") or ii.get("url")
            if not dl_url:
                continue
            raw = fetch_bytes(dl_url)
            im = Image.open(BytesIO(raw)).convert("RGB")
            if im.width < 640 or im.height < 400 or im.width < im.height:
                continue
            im.save(os.path.join(OUT_DIR, f"{slug}.jpg"), "JPEG", quality=92)
            meta = ii.get("extmetadata", {})
            lic = (meta.get("LicenseShortName") or {}).get("value", "Wikimedia Commons")
            credits[slug] = {
                "title": cand,
                "license": lic,
                "author": (meta.get("Artist") or {}).get("value", "")[:120],
                "url": f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(cand.replace(' ', '_'))}",
                "width": im.width,
                "height": im.height,
            }
            used_titles.add(cand)
            print(f"OK   {slug:20s} {im.width}x{im.height}  {lic:15s}  {cand[:55]}")
            saved = True
            with open("credits.json", "w") as f:
                json.dump(credits, f, indent=2)
            break
        except Exception as e:
            if "429" in str(e):
                print(f"429  {slug}, backing off 10s")
                time.sleep(10)
            continue
    if not saved:
        print(f"MISS {slug}")

with open("credits.json", "w") as f:
    json.dump(credits, f, indent=2)
print(f"\nTotal saved in credits.json: {len(credits)}")
