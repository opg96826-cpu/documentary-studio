"""Download ~24-28 verified Wikimedia Commons images for 'The Cable War: Pirates vs. HBO'
via the MediaWiki search API + iiurlwidth=1920, saving credits.json cleanly.
"""
import json, os, time, urllib.parse, urllib.request
from io import BytesIO
from PIL import Image

OUT_DIR = "img"
os.makedirs(OUT_DIR, exist_ok=True)
UA = "DocumentaryStudioBot/1.0 (https://github.com/opg96826-cpu/documentary-studio)"

# (slug, wikimedia_search_query, require_landscape)
QUERIES = [
    ("hbo_hq", "File:HBO Headquarters.jpg", True),
    ("smpte_bars", "SMPTE Color Bars", True),
    ("dish_1000", "File:DISH 1000+.jpg", True),
    ("dish_hd", "File:DishHD2012.jpg", True),
    ("cband_dish_1", "C-band satellite dish", True),
    ("cband_dish_2", "parabolic satellite dish antenna backyard", True),
    ("satellite_earth_1", "satellite earth station uplink dish", True),
    ("satellite_earth_2", "ground station parabolic antenna", True),
    ("comms_satellite_1", "communications satellite geostationary orbit", True),
    ("comms_satellite_2", "Satcom satellite NASA", True),
    ("coaxial_cable", "coaxial cable TV connector", True),
    ("crt_tv_1980s", "1980s CRT television living room", True),
    ("tv_static", "television static noise snow", True),
    ("settop_box", "cable TV set-top box decoder", True),
    ("cable_tv_box", "satellite receiver decoder front", True),
    ("smart_card_chip", "smart card gold chip macro", True),
    ("smart_card_reader", "smart card reader electronic", True),
    ("microchip_die", "integrated circuit die microscope", True),
    ("pcb_soldering", "soldering iron circuit board electronics", True),
    ("oscilloscope_bench", "oscilloscope electronics workbench", True),
    ("directv_dish", "DirecTV satellite dish roof", True),
    ("tv_control_room", "television broadcast control room monitors", True),
    ("microwave_tower", "broadcast transmission tower antenna", True),
    ("rooftop_antenna", "rooftop TV yagi antenna", True),
    ("us_capitol_dc", "United States Capitol building", True),
    ("fbi_hq", "J. Edgar Hoover Building FBI headquarters", True),
    ("dialup_modem", "external dial-up modem retro", True),
    ("fiber_optic", "fiber optic cables glowing", True),
]

def api_get(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

def fetch_image(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()

credits = {}
used_titles = set()

for slug, q, req_land in QUERIES:
    time.sleep(0.8)
    title = None
    try:
        if q.startswith("File:"):
            candidates = [q]
        else:
            res = api_get({
                "action": "query", "format": "json",
                "list": "search", "srnamespace": 6,
                "srsearch": f"{q} filetype:bitmap",
                "srlimit": 8,
            })
            candidates = [x["title"] for x in res.get("query", {}).get("search", [])]
    except Exception as e:
        print(f"SKIP {slug}: search err {e}")
        continue

    saved = False
    for cand in candidates:
        if cand in used_titles:
            continue
        low = cand.lower()
        if any(bad in low for bad in ("logo", "icon", "svg", "diagram", "flag", "map", "chart", "stamp", "screenshot", "cartoon")):
            continue
        try:
            info = api_get({
                "action": "query", "format": "json",
                "titles": cand, "prop": "imageinfo",
                "iiprop": "url|size|extmetadata|mime",
                "iiurlwidth": 1920,
            })
            pages = info.get("query", {}).get("pages", {})
            page = next(iter(pages.values()))
            ii = (page.get("imageinfo") or [None])[0]
            if not ii:
                continue
            mime = ii.get("mime", "")
            if mime not in ("image/jpeg", "image/png", "image/webp"):
                continue
            w, h = ii.get("thumbwidth") or ii.get("width", 0), ii.get("thumbheight") or ii.get("height", 0)
            if w < 700 or h < 450:
                continue
            if req_land and w < h:
                continue
            dl_url = ii.get("thumburl") or ii.get("url")
            data = fetch_image(dl_url)
            im = Image.open(BytesIO(data)).convert("RGB")
            if im.width < 700 or im.height < 450:
                continue
            out_path = os.path.join(OUT_DIR, f"{slug}.jpg")
            im.save(out_path, "JPEG", quality=92)
            meta = ii.get("extmetadata", {})
            lic = (meta.get("LicenseShortName") or {}).get("value", "Wikimedia Commons")
            author = (meta.get("Artist") or {}).get("value", "")[:120]
            credits[slug] = {
                "title": cand,
                "license": lic,
                "author": author,
                "url": f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(cand.replace(' ', '_'))}",
                "width": im.width,
                "height": im.height,
            }
            used_titles.add(cand)
            print(f"OK   {slug:20s} {im.width}x{im.height}  {lic:16s}  {cand[:60]}")
            saved = True
            break
        except Exception as e:
            if "429" in str(e):
                time.sleep(4.0)
            continue
    if not saved:
        print(f"MISS {slug:20s} ({q})")

with open("credits.json", "w") as f:
    json.dump(credits, f, indent=2)
print(f"\nTotal saved in credits.json: {len(credits)}")
