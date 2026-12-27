import urllib.request, urllib.parse, json, re, time, io, os
from PIL import Image

OUT_DIR = "/home/antigravity/Documents/Documentary/console_war/img"
CREDITS_PATH = "/home/antigravity/Documents/Documentary/console_war/credits.json"
os.makedirs(OUT_DIR, exist_ok=True)

WANT = {
    "nintendo_1889": "Nintendo 1889.jpg",
    "nintendo_hq_kyoto": "Headquarters of Nintendo Co., Ltd.jpg",
    "nintendo_former_hq": "Nintendo Former Headquarters Building.jpg",
    "nintendo_office": "Nintendo office.jpg",
    "nintendo_plate": "Nintendo former headquarter plate Kyoto.jpg",
    "sega_hq_osaki": "Osaki Garden Tower.jpg",
    "sega_hq_1": "Sega HQ 2018 1.jpg",
    "sega_hq_4": "Sega HQ 2018 4.jpg",
    "miyamoto_2015": "Shigeru Miyamoto 20150610 (cropped 4).jpg",
    "miyamoto_gdc07": "Shigeru Miyamoto GDC 2007.jpg",
    "atari_2600": "Atari-2600-Console.jpg",
    "atari_wood": "Atari-2600-Wood-4Sw-Set.jpg",
    "nes_set": "NES-Console-Set.jpg",
    "snes_console": "Nintendo-Super-NES-Console-BR.jpg",
    "super_gameboy": "Nintendo-Super-Game-Boy.jpg",
    "gameboy_orig": "Game-Boy-Original.jpg",
    "n64_controller": "Nintendo-64-wController-L.jpg",
    "wii_console": "Wii-console.jpg",
    "switch_docked": "Nintendo-Switch-Console-Docked-wJoyConRB.jpg",
    "sega_master_set": "Sega-Master-System-Set.jpg",
    "sega_genesis_ctrl": "Sega Genesis (7973381854).jpg",
    "sega_genesis_32x": "Sega-Genesis-Model2-32X.jpg",
    "sega_cd_32x": "Mega Drive II (PAL) + Sega CD II (US NTSC) + 32X (PAL).jpg",
    "sega_saturn": "Sega saturn.jpg",
    "sega_dreamcast": "Sega-Dreamcast-Console-BL.jpg",
    "sega_dreamcast_blk": "Sega-Dreamcast-Sports-Black-Console.jpg",
    "dreamcast_saturn": "Dreamcast y Sega Saturn (8568485078).jpg",
    "psone_set": "PSone-Console-Set-NoLCD.jpg",
    "console_psx": "Console psx.jpg",
    "gaming_consoles": "Gaming consoles.JPG",
    "donkey_kong_arcade": "Donkey Kong arcade - zapwizard 34102189.jpg",
    "e3_2013": "E3 2013 (9023200262).jpg",
    "nintendo_ps_e3": "Nintendo and PlayStation at E3 2018.jpg",
    "kyoto_station": "130609 Kyoto Station Kyoto Japan03s3.jpg",
    "kyoto_street": "Kyoto, Japan (32055172965).jpg",
    "miyamoto_star": "Shigeru Miyamoto star, Walk of Game.JPG",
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
        "iiurlwidth": "1280", "redirects": "1"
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
    time.sleep(0.55)

json.dump(credits, open(CREDITS_PATH, "w"), indent=1, ensure_ascii=False)
print(f"\nTotal saved in credits.json: {len(credits)}")
