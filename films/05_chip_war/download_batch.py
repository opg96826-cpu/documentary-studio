import urllib.request, urllib.parse, json, re, time, io, os, shutil
from PIL import Image

OUT_DIR = "/home/antigravity/Documents/Documentary/chip_war/img"
CREDITS_PATH = "/home/antigravity/Documents/Documentary/chip_war/credits.json"
os.makedirs(OUT_DIR, exist_ok=True)

WANT = {
    "intel_founders_1978": "Andy Grove Robert Noyce Gordon Moore 1978 edit.jpg",
    "noyce_moore_1970": "Intel CEOs Gordon Moore and Robert Noyce in 1970.jpg",
    "intel_ceos_group": "Intel CEOs Gordon Moore Craig Barrett Andy Grove Paul Otellini (8575080529).jpg",
    "andy_grove_2003": "Former Intel CEO Andy Grove in 2003.jpg",
    "gordon_moore_cubicle": "Former Intel CEO Gordon Moore in his cubicle.jpg",
    "gordon_moore_penang": "Gordon Moore Penang Groundbreaking.jpg",
    "lisa_su_crop": "AMD CEO Lisa Su 20130415 cropped.jpg",
    "lisa_su_full": "AMD CEO Lisa Su 20130415.jpg",
    "jensen_huang_sc18": "JensenHuangSC18.jpg",
    "jensen_huang_computex": "Jensen Huang at Computex Taipei 20160531a.jpg",
    "transistor_inventors_1948": "Bardeen Shockley Brattain 1948.JPG",
    "shockley_1956": "Shockley.jpg",
    "shockley_lecture_1959": "William Shockley 1959 lecture (wh478sd1288).jpg",
    "shockley_lab_marker": "Shockley Semiconductor Laboratory.jpg",
    "intel_4004_layout": "Intel 4004 Chip Layout (29983532570).jpg",
    "intel_4004_ad": "Intel 4004 ad.jpg",
    "intel_4004_board": "Intel 4004 on Busicom calculator circuit board.jpg",
    "intel_4004_open": "Intel 4004 open.jpg",
    "intel_8088": "I8088.jpg",
    "intel_386_die": "Intel 80386 DX die.JPG",
    "intel_386_closeup": "386 CPU Close-up.jpg",
    "intel_386_pins": "Intel 386-486 pins.JPG",
    "intel_486_dx": "Intel 486 DX - 33.jpg",
    "intel_486_museum": "Intel i486 in Intel Museum.jpg",
    "intel_pentium_front": "Pentium Front.jpg",
    "intel_pentium_back": "Intel Pentium Processor (backside) with heat sink.jpg",
    "intel_pentium4": "Intel Pentium 4.jpg",
    "intel_itanium2": "Intel Itanium 2 (Madison).jpg",
    "amd_386": "Amd 386 processor.jpg",
    "amd_am386dx": "Am386DX-40.jpg",
    "amd_athlon_xp": "CPU AMD Athlon 1800 XP.jpg",
    "amd_opteron_top": "AMD Opteron 6282 SE (OS6282YETGGGU)-top.jpg",
    "amd_epyc_bottom": "Amd epyc 7302 bottom side IMGP3344 smial wp.jpg",
    "amd_ryzen_5800x": "AMD Ryzen 7 5800X 19339.jpg",
    "amd_hq_sunnyvale": "Amdheadquarters.jpg",
    "amd_hq_santaclara": "2485 Augustine Drive headquarters in Santa Clara, California.jpg",
    "xilinx_sign": "Xilinx Headquarters Sign - San Jose - California.jpg",
    "intel_hq_2023": "Intel Headquarters in 2023.jpg",
    "intel_hq_sc": "Intel HQ.jpg",
    "intel_noyce_bldg": "Robert Noyce Building in Santa Clara.jpg",
    "intel_fabs_12_32": "Intel Fab 12, Fab 22, Fab 32.jpg",
    "obama_intel_fab42": "U.S. President Obama Speaks at Intel's Fab 42.jpg",
    "eu_berlaymont_1": "Berlaymont building european commission.jpg",
    "eu_berlaymont_2": "Belgique - Bruxelles - Schuman - Berlaymont - 01.jpg",
    "intel_core_wafer": "4th Generation Intel® Core™ Processor Wafer Black.jpg",
    "wafer_486": "486 Wafer.jpg",
    "wafer_processing": "A semiconductor wafer being removed from processing equipment.jpg",
    "nvidia_gpu_card": "NVIDIA GPU.jpg",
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
            print(f"OK   {key:28s} {im.size[0]:4d}x{im.size[1]:<4d}  {credits[key]['licence']}")
            break
        except Exception as e:
            if "429" in str(e):
                time.sleep(8 * (attempt + 1))
            else:
                print(f"FAIL {key}: {e}")
                break
    time.sleep(0.55)

# Also copy 10 crisp verified TSMC/wafer/DC/Nvidia images from asml_machine
asml_dir = "/home/antigravity/Documents/Documentary/asml_machine"
asml_credits = json.load(open(os.path.join(asml_dir, "credits.json")))
if isinstance(asml_credits, list):
    asml_credits = {os.path.splitext(x["file"])[0]: x for x in asml_credits}
reuse = ["tsmc_fab12b", "tsmc_fab21", "tsmc_rd", "wafer_12in", "wafer_color", "nasa_cleanroom", "nvidia_hq", "nvidia_chip", "dc_google_tony", "dc_us_infra"]
for k in reuse:
    src = os.path.join(asml_dir, "img", f"{k}.jpg")
    dst = os.path.join(OUT_DIR, f"{k}.jpg")
    if os.path.exists(src):
        shutil.copy2(src, dst)
        if k in asml_credits:
            credits[k] = asml_credits[k]
        print(f"COPY {k}")

json.dump(credits, open(CREDITS_PATH, "w"), indent=1, ensure_ascii=False)
print(f"\nTotal saved in credits.json: {len(credits)}")
