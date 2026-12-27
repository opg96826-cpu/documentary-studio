import urllib.request, urllib.parse, json, re, time, io, os
from PIL import Image

OUT_DIR = "/home/antigravity/Documents/Documentary/car_war/img"
CREDITS_PATH = "/home/antigravity/Documents/Documentary/car_war/credits.json"
os.makedirs(OUT_DIR, exist_ok=True)

WANT = {
    "henry_ford_ii": "Henry Ford II.jpg",
    "enzo_ferrari_1920": "Enzo Ferrari 1920.jpg",
    "carroll_shelby": "CarrollShelbyVIR2007.jpg",
    "bruce_mclaren": "McLarenBruce.jpg",
    "lorenzo_bandini": "Bandini1966Nürburgring.jpg",
    "river_rouge_aerial": "River Rouge aerial 4a25915r.jpg",
    "river_rouge_1200": "RIVER ROUGE PLANT OF THE FORD MOTOR COMPANY COVERS 1200 ACRES OF LAND IN DEARBORN - NARA - 549725.jpg",
    "ford_dearborn_aerial": "Ford Dearborn Factory Aerial (45574999515).jpg",
    "ford_assembly_line": "Ford Motor Company assembly line.jpg",
    "ford_hq": "Ford World Headquarters from sidewalk, against sun.jpg",
    "ford_mustang_1965": "Henry Ford Museum August 2012 73 (1965 Ford Mustang).jpg",
    "ferrari_factory_11": "Ferrari Factory (Maranello, Modena) in 2018.11.jpg",
    "ferrari_factory_12": "Ferrari Factory (Maranello, Modena) in 2018.12.jpg",
    "ferrari_factory_08": "Ferrari Factory (Maranello, Modena) in 2018.08.jpg",
    "museo_enzo_31": "Museo Enzo Ferrari Modena 31.jpg",
    "gt40_1965_a": "1965 Ford GT40 (31176376833).jpg",
    "gt40_1965_b": "1965 Ford GT40 (31948552456).jpg",
    "gt40_1966_miles": "1966 Ford GT 40 Mk II Miles-Hulme.jpg",
    "gt40_1966_sarthe": "Ford GT40 (1966) (18678242328).jpg",
    "gt40_1966_mki": "1966 Ford GT40 Mk I.jpg",
    "gt40_1966_1": "1966 Ford GT40 1.jpg",
    "gt40_1966_4": "1966 Ford GT40 4.jpg",
    "gt40_1966_6": "1966 Ford GT40 6.jpg",
    "gt40_mkiv_museum": "Ford GT40 Mark IV.jpg",
    "gt40_mkiv_1967": "Ford GT40 Mk IV (1967) (53995365358).jpg",
    "gt40_goodwood": "GT40 at Goodwood.jpg",
    "ferrari_250_gto": "1962 Ferrari 250 GTO SP25.jpg",
    "ferrari_250_lm": "FERRARI 250 LM (8967697062).jpg",
    "ferrari_330_p3": "Ferrari330p3.JPG",
    "ferrari_330_p4": "Ferrari 330 P4 (47980248496).jpg",
    "ferrari_330_p34": "Ferrari 330 P3-4 (3).jpg",
    "shelby_cobra_427": "AC Shelby Cobra 427 Oldtimertreffen Ebern 2019 6200154.jpg",
    "shelby_cobra_1965": "1965 AC Shelby Cobra 427 (5962398117).jpg",
    "lemans_race_control": "Le Mans Race Control.jpg",
    "lemans_start": "2020 24 Hours of Le Mans - Race Start.jpg",
    "lemans_chicanes": "Circuit de la Sarthe Ford Chicanes.jpg",
}

def clean(s): return re.sub(r"<[^>]+>", "", s or "").strip()[:80]
UA = {"User-Agent": "vintage-documentary-skill/1.0 (educational history video)"}

titles_list = list(WANT.values())
by_norm = {("File:" + v).replace("_", " "): k for k, v in WANT.items()}
meta_map = {}

for i in range(0, len(titles_list), 25):
    batch = titles_list[i:i+25]
    q = {
        "action": "query", "format": "json",
        "titles": "|".join("File:" + t for t in batch),
        "prop": "imageinfo", "iiprop": "url|size|extmetadata",
        "iiurlwidth": "1920", "redirects": "1"
    }
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(q)
    for attempt in range(5):
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()
            data = json.loads(raw)
            break
        except Exception as e:
            print(f"Batch {i} attempt {attempt+1} err: {e}")
            time.sleep(8 * (attempt + 1))
    else:
        continue
    norm_map = {x["to"]: x["from"] for x in data.get("query", {}).get("normalized", [])}
    redir_map = {x["to"]: x["from"] for x in data.get("query", {}).get("redirects", [])}
    for p in data.get("query", {}).get("pages", {}).values():
        t = p.get("title", "")
        orig = t
        for _ in range(4):
            orig = redir_map.get(orig, norm_map.get(orig, orig))
        key = by_norm.get(orig.replace("_", " ")) or by_norm.get(t.replace("_", " "))
        if key and "imageinfo" in p:
            meta_map[key] = (t[5:], p["imageinfo"][0])
    time.sleep(2.0)

print(f"Resolved metadata for {len(meta_map)} / {len(WANT)} files")
credits = {}

for key, (title, ii) in meta_map.items():
    dest = os.path.join(OUT_DIR, f"{key}.jpg")
    dl_url = ii.get("thumburl") or ii.get("url")
    for attempt in range(4):
        try:
            b = urllib.request.urlopen(urllib.request.Request(dl_url, headers=UA), timeout=45).read()
            im = Image.open(io.BytesIO(b)).convert("RGB")
            if im.width > 1920:
                im = im.resize((1920, int(im.height * 1920 / im.width)), Image.LANCZOS)
            im.save(dest, quality=91)
            md = ii.get("extmetadata", {})
            credits[key] = {
                "file": title,
                "licence": clean(md.get("LicenseShortName", {}).get("value", "")),
                "author": clean(md.get("Artist", {}).get("value", "")),
                "source": ii.get("descriptionurl", ""),
                "size": list(im.size),
            }
            print(f"OK   {key:24s} {im.size[0]:4d}x{im.size[1]:<4d}  {credits[key]['licence']}")
            break
        except Exception as e:
            if "429" in str(e):
                time.sleep(8 * (attempt + 1))
            else:
                print(f"FAIL {key}: {e}")
                break
    time.sleep(0.55)

json.dump(credits, open(CREDITS_PATH, "w"), indent=1, ensure_ascii=False)
print(f"\nTotal saved in credits.json: {len(credits)}")
