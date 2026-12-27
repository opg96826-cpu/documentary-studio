import urllib.request, urllib.parse, json, re, time, io, os
from PIL import Image

OUT_DIR = "/home/antigravity/Documents/Documentary/cola_war/img"
CREDITS_PATH = "/home/antigravity/Documents/Documentary/cola_war/credits.json"
os.makedirs(OUT_DIR, exist_ok=True)

WANT = {
    "pemberton_candler_1888": "1888AsaGCandlerCoLIPACKownER.jpg",
    "john_pemberton": "John Pemberton.jpg",
    "asa_candler": "Asa Candler.jpg",
    "asa_candler_2": "Asa Candler 2.jpg",
    "caleb_bradham": "Caleb Davis Bradham.jpg",
    "coke_ad_1912": "Coca-Cola ad - 1912-05.jpg",
    "coke_ad_1920": "Coca-Cola ad - 1920-05.jpg",
    "coke_ad_1923": "Coke ad Dec 1923 mdp.39015020918861-seq 843.jpg",
    "coke_ad_1930s": "Coca Cola Ad 1930s.jpg",
    "coke_ad_1943": "Coca Cola ad ca. 1943 IMG 3744.JPG",
    "coke_bottle": "Coca-cola bottle.jpg",
    "coke_bottle_2": "Coca Cola Bottle (16807422064).jpg",
    "coke_hq": "Coca-Cola World Headquarters.jpg",
    "coke_tower": "Coca-Cola Tower and Guggenheim Building, Atlanta, Northeast view 20160717 1.jpg",
    "coke_world_1": "World-of-Coca-Cola-Atlanta.jpg",
    "coke_world_2": "World of Coke - Atlanta, GA.jpg",
    "coke_world_3": "2013.01.26.104617 World of Coca Cola Atlanta Georgia.jpg",
    "coke_truck": "Coca-Cola Truck.jpg",
    "coke_bottling_truck": "Coca cola Bottling company truck.jpg",
    "pepsi_bottle_1": "PepsiBottle1.jpg",
    "pepsi_bottle_2": "PepsiBottle2.jpg",
    "pepsi_hq": "PepsiCo HQ Office.jpg",
    "pepsi_sign_lic": "Pepsi-Colas Sign (DSC04457).jpg",
    "pepsi_sign_2": "Pepsi-Cola Sign in LIC.jpg",
    "pepsi_fountain": "Customer using soda fountain with Pepsi sign.jpg",
    "pepsi_challenge": "Pepsi Challenge.jpg",
    "pepsi_can": "Pepsi Can.jpg",
    "mj_1984": "Michael Jackson 1984.jpg",
    "mj_1984_pub": "Michael Jackson 1984 publicity photo.jpg",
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
