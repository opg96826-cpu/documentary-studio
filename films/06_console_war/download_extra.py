import urllib.request, urllib.parse, json, re, time, io, os
from PIL import Image

OUT_DIR = "/home/antigravity/Documents/Documentary/console_war/img"
CREDITS_PATH = "/home/antigravity/Documents/Documentary/console_war/credits.json"
os.makedirs(OUT_DIR, exist_ok=True)

WANT = {
    "nintendo_hanafuda": "Nintendo Hanafuda.jpg",
    "tom_kalinske": "Tom Kalinske by Gage Skidmore.jpg",
    "joe_lieberman": "Joe Lieberman official portrait 2 (cropped 2).jpg",
    "atari_et_dig": "Atari E.T. Dig- Alamogordo, New Mexico (14039327125).jpg",
    "mortal_kombat_arcade": "Ultimatemortalkombat3arcade.jpg",
    "us_capitol": "United States Capitol west front edit2.jpg",
    "yuji_naka": "Yuji Naka - Magic - Monaco - 2015-03-21- P1030036.jpg",
    "ps2_fat": "Sony-PlayStation-2-30001-Console-FR.jpg",
    "super_famicom": "Nintendo-Super-Famicom-Set-FL.jpg",
    "mega_drive_ja": "Mega Drive ja.jpg",
    "nintendo_rob": "Nintendo ROB (1).jpg",
}

def clean(s): return re.sub(r"<[^>]+>", "", s or "").strip()[:80]
UA = {"User-Agent": "vintage-documentary-skill/1.0 (educational history video)"}

credits = json.load(open(CREDITS_PATH)) if os.path.exists(CREDITS_PATH) else {}

titles_list = list(WANT.values())
by_norm = {("File:" + v).replace("_", " "): k for k, v in WANT.items()}
meta_map = {}

q = {
    "action": "query", "format": "json",
    "titles": "|".join("File:" + t for t in titles_list),
    "prop": "imageinfo", "iiprop": "url|size|extmetadata",
    "iiurlwidth": "1280", "redirects": "1"
}
url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(q)
for attempt in range(5):
    try:
        raw = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()
        data = json.loads(raw)
        break
    except Exception as e:
        print(f"Batch err attempt {attempt+1}: {e}")
        time.sleep(8 * (attempt + 1))
else:
    raise SystemExit("Failed metadata fetch")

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

print(f"Resolved metadata for {len(meta_map)} / {len(WANT)} extra files")

for key, (title, ii) in meta_map.items():
    dest = os.path.join(OUT_DIR, f"{key}.jpg")
    dl_url = ii.get("thumburl") or ii.get("url")
    for attempt in range(4):
        try:
            b = urllib.request.urlopen(urllib.request.Request(dl_url, headers=UA), timeout=45).read()
            im = Image.open(io.BytesIO(b)).convert("RGB")
            if im.width > 1600:
                im = im.resize((1600, int(im.height * 1600 / im.width)), Image.LANCZOS)
            im.save(dest, quality=90)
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
    time.sleep(0.6)

json.dump(credits, open(CREDITS_PATH, "w"), indent=1, ensure_ascii=False)
print(f"\nTotal saved in credits.json: {len(credits)}")
