import urllib.request, urllib.parse, json, re, time, io, os
from PIL import Image

OUT_DIR = "/home/antigravity/documentary-studio/films/11_camera_war/img"
CREDITS_PATH = "/home/antigravity/documentary-studio/films/11_camera_war/credits.json"
os.makedirs(OUT_DIR, exist_ok=True)

WANT = {
    "eastman_portrait": "George Eastman founder of Eastman Kodak Company.jpg",
    "eastman_1917": "George Eastman 7.jpg",
    "eastman_loc": "GeorgeEastman2.jpg",
    "eastman_color_1914": "Colorpictureofgeorgeastman.jpg",
    "kodak_hq_1900": "Eastman Kodak HQ 1900.jpg",
    "kodak_tower_2025": "Rochester July 7-8, 2025 by Pedro Terres 02 - Kodak Tower.jpg",
    "kodak_tower_ny": "Kodak Tower Rochester NY.jpg",
    "kodak_tower_2009": "Kodak Tower Rochester.jpg",
    "kodak_brownie_1": "Appareil photo - Kodak Brownie.JPG",
    "kodak_brownie_2": "Kodak Brownie Model 2 E.jpg",
    "kodak_brownie_2a": "Kodak Brownie 2A - front-angle.jpg",
    "kodak_starmite": "Kodak-brownie-starmite-camera.jpg",
    "kodachrome_box": "Kodak Kodachrome 40, Type A, original box 1.jpg",
    "kodachrome_super8": "Kodak Kodachrome 40, Type A, Super 8 film cartridge 1.jpg",
    "kodachrome_64": "Kodachrome 64.jpg",
    "kodak_dcs_pro": "Kodak DCS pro 0603.jpg",
    "kodak_digital": "Close-up view of Kodak digital camera.jpg",
    "rit_eastman": "RIT building - Eastman Building and Kodak Quad.JPG",
    "canon_f1_winder": "Canon F-1 with Power Winder F (4124346906).jpg",
    "canon_f1_50mm": "Canon F-1 with 50mm f-1.4 FD S.S.C. lens (5629789106).jpg",
    "canon_f1_main": "Canon F-1 (13746363604).jpg",
    "canon_f1_speed": "Canon F-1 with Speed Finder (4770306151).jpg",
    "canon_eos_d30": "Canon EOS D30.jpg",
    "canon_eos_300d": "Canon EOS 300D digital SLR camera (body).jpg",
    "canon_eos_300d_back": "Canon EOS 300D, Back, 1803181545, ako.jpg",
    "sony_a7rm3": "Sony Alpha ILCE-7RM3 full frame camera with lens.jpeg",
    "sony_a7riv": "Sony Alpha 7R IV body with Sony Zeiss 55mm lens.jpg",
    "sony_a7riv_sensor": "Sony Alpha 7R IV front view with exposed sensor.jpg",
    "sony_a6300": "Sony Alpha ILCE-6300 APS-C-frame camera no body cap.jpeg",
    "dji_phantom_action": "DJI Phantom 4K drone in action.jpg",
    "dji_phantom_flight": "DJI Phantom 4 in Flight March 2016.jpg",
    "dji_phantom_3": "2015 Dron DJI Phantom 3 Advanced.JPG",
}

def clean(s): return re.sub(r"<[^>]+>", "", s or "").strip()[:80]
UA = {"User-Agent": "vintage-documentary-skill/1.0 (educational history video)"}

titles_list = list(WANT.values())
by_norm = {("File:" + v).replace("_", " "): k for k, v in WANT.items()}
meta_map = {}

for i in range(0, len(titles_list), 16):
    batch = titles_list[i:i+16]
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
            print(f"Batch {i} attempt {attempt+1} err: {e}", flush=True)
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

print(f"Resolved metadata for {len(meta_map)} / {len(WANT)} files", flush=True)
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
            print(f"OK   {key:24s} {im.size[0]:4d}x{im.size[1]:<4d}  {credits[key]['licence']}", flush=True)
            break
        except Exception as e:
            if "429" in str(e):
                time.sleep(8 * (attempt + 1))
            else:
                print(f"FAIL {key}: {e}", flush=True)
                break
    time.sleep(0.55)

json.dump(credits, open(CREDITS_PATH, "w"), indent=1, ensure_ascii=False)
print(f"\nTotal saved in credits.json: {len(credits)}", flush=True)
