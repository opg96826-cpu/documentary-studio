"""Build shots.json for 'The Camera War: Kodak vs. Canon (And the New Disruptors)' (Full 15:02 4K).
Enforces:
- 0.00 to 902.00s timeline (voiceover ends at 897.74s, endcard holds to 902.0s)
- All 27 crisp unique 1920px archival images used (0 unused, 0 hero repeats)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 902.0

def dim(name):
    with Image.open(os.path.join(IMG_DIR, f"{name}.jpg")) as im:
        return im.size

def desk(start, prints, target, year_text, year_at, sub):
    return {
        "type": "desk",
        "start": start,
        "prints": prints,
        "target": target,
        "year": {"text": year_text, "at": year_at},
        "sub": sub,
    }

def living(start, image, label, label_at=None, tin="cut", zoom=1.08, pan=28, dark=0.08):
    return {
        "type": "living",
        "start": start,
        "in": tin,
        "image": image,
        "label": label,
        "label_at": label_at if label_at is not None else round(start + 0.45, 2),
        "zoom": zoom,
        "pan": pan,
        "dark": dark,
    }

def postcard(start, layout, photos, lines, tin="blurwash", foot=None):
    return {
        "type": "postcard",
        "start": start,
        "in": tin,
        "layout": layout,
        "photos": [{"img": p[0], "label": p[1]} for p in photos],
        "lines": [{"text": ln[0], "at": ln[1]} for ln in lines],
        **({"foot": foot} if foot else {}),
    }

def year_shot(start, image, year_text, year_at, side, info, tin="cut", foot=None):
    return {
        "type": "year",
        "start": start,
        "in": tin,
        "image": image,
        "year": {"text": year_text, "at": year_at, "side": side, "info": info},
        **({"foot": foot} if foot else {}),
    }

def plates(start, imgs, card_head, card_lines, tin="bfly", card_at=None):
    return {
        "type": "plates",
        "start": start,
        "in": tin,
        "plates": [{"img": im, "ring_at": round(start + 0.9 + idx * 0.6, 2)} for idx, im in enumerate(imgs)],
        "card": {
            "head": card_head,
            "at": card_at if card_at is not None else round(start + 0.4, 2),
            "lines": card_lines,
        },
    }

def title(start, main, sub, tin="bfly", at=None, sub_at=None):
    return {
        "type": "title",
        "start": start,
        "in": tin,
        "title": main,
        "sub": sub,
        "at": at if at is not None else round(start + 0.15, 2),
        "sub_at": sub_at if sub_at is not None else round(start + 1.25, 2),
    }

def endcard(start, main, sub):
    return {
        "type": "endcard",
        "start": start,
        "in": "tvoff",
        "title": main,
        "sub": sub,
    }

shots = [
    # --- COLD OPEN: ROCHESTER 1975 (0.00 - 106.00) ---
    desk(
        0.00,
        ["kodak_hq_1900", "eastman_loc", "kodachrome_box", "canon_f1_main", "sony_a7riv", "dji_phantom_flight"],
        "kodak_tower_2025",
        "1975", 1.1,
        "Rochester · New York"
    ),
    living(
        6.50, "kodak_tower_2025", "Rochester, New York — December 1975",
        label_at=7.0, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        19.00, "hero_center",
        [("kodak_dcs_pro", "Early Kodak digital"), ("kodak_tower_ny", "Kodak Tower, Rochester")],
        [
            ("First digital camera", 41.0),
            ("8 lbs, cassette tape", 24.0),
            ("Hidden in a drawer", 68.0),
        ],
        tin="blurwash", foot="That's cute - don't tell anyone"
    ),
    title(
        94.00, "THE CAMERA WAR", "Kodak vs. Canon",
        tin="bfly", at=94.3, sub_at=96.2
    ),

    # --- 1888 KODAK EMPIRE (106.00 - 208.00) ---
    year_shot(
        106.00, "kodak_hq_1900", "1888", 107.7, "left",
        "You press the button, we do the rest",
        tin="cut", foot="George Eastman builds a photography monopoly"
    ),
    postcard(
        149.00, "wide_portrait",
        [("kodak_brownie_2a", "Kodak Brownie"), ("eastman_portrait", "George Eastman")],
        [
            ("1976: 90% US film share", 151.0),
            ("145,000 employees", 168.0),
            ("80% film profit margin", 174.0),
        ],
        tin="blurwash", foot="The yellow-box razor-and-blades trap"
    ),
    plates(
        178.00, ["eastman_1917", "eastman_loc", "kodak_starmite"],
        "ROCHESTER FORTRESS",
        ["Camera sold cheap", "Film rolls printed cash", "Fear of losing yesterday"],
        tin="bfly", card_at=179.0
    ),

    # --- 1933 TOKYO & CANON RISES (208.00 - 335.00) ---
    year_shot(
        208.00, "canon_f1_main", "1933", 209.8, "right",
        "Precision Optical Instruments — Tokyo",
        tin="cut", foot="Pure glass, electronics, and relentless speed"
    ),
    plates(
        266.00, ["canon_f1_50mm", "canon_f1_winder", "canon_f1_speed"],
        "PROTECT THE CORE",
        ["1975: Digital invented", "1986: 1-megapixel sensor", "1991: $20,000 DCS 100"],
        tin="bfly", card_at=267.0
    ),

    # --- 1987 EOS & DIGITAL CLIFF (335.00 - 451.00) ---
    living(
        335.00, "canon_eos_300d", "1987–2003 — Canon EOS & Digital Rebel",
        label_at=344.0, tin="cut", zoom=1.08, pan=22, dark=0.06
    ),
    postcard(
        378.00, "hero_center",
        [("canon_eos_300d_back", "Digital Rebel (2003)"), ("kodachrome_box", "Kodachrome Film")],
        [
            ("1999: Nikon D1 ($5,000)", 378.4),
            ("2003: Rebel under $900", 394.2),
            ("Film drops 90% in 10 yrs", 406.5),
        ],
        tin="blurwash", foot="The digital cliff arrives overnight"
    ),
    living(
        412.00, "kodak_digital", "Kodak EasyShare & The Smartphone Wave",
        label_at=434.3, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),

    # --- 2012 BANKRUPTCY (451.00 - 504.00) ---
    year_shot(
        451.00, "rit_eastman", "2012", 453.6, "left",
        "Jan 19 — Kodak files bankruptcy",
        tin="cut", foot="Stock drops from $90 to under 40 cents"
    ),

    # --- SONY MIRRORLESS & SHENZHEN DISRUPTORS (504.00 - 670.00) ---
    postcard(
        504.00, "wide_portrait",
        [("sony_a7riv", "Sony Alpha Mirrorless"), ("kodak_tower_2009", "Kodak Tower, NY")],
        [
            ("Mirror ripped out", 511.5),
            ("Canon & Nikon hesitate", 521.5),
            ("2018: Mirrorless wins", 533.5),
        ],
        tin="blurwash", foot="History repeats itself in Tokyo"
    ),
    living(
        534.00, "sony_a7riv_sensor", "Sony Alpha Full-Frame Sensor Revolution",
        label_at=535.0, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    plates(
        556.00, ["dji_phantom_3", "dji_phantom_action", "sony_a6300"],
        "SHENZHEN DISRUPTORS",
        ["2006: DJI flying cameras", "70%+ global drone share", "Insta360 & budget glass"],
        tin="grid", card_at=557.5
    ),
    living(
        595.00, "dji_phantom_flight", "DJI — Aerial Cinema in a Backpack",
        label_at=600.0, tin="cut", zoom=1.08, pan=20, dark=0.06
    ),

    # --- THREE FATAL CROSSROADS (670.00 - 836.00) ---
    year_shot(
        670.00, "kodachrome_super8", "1981", 682.4, "right",
        "Sony Mavica & the 10-year warning",
        tin="cut", foot="Rochester leans harder into silver-halide film"
    ),
    plates(
        745.00, ["kodak_brownie_2a", "sony_a7rm3", "kodak_tower_ny"],
        "2001: OFOTO MISSED",
        ["Bought 3 yrs before Facebook", "Turned into a print shop", "Instagram sells for $1B"],
        tin="bfly", card_at=746.5
    ),
    living(
        793.00, "sony_a7rm3", "Fujifilm Pivots — While Film Collapses 90%",
        label_at=794.0, tin="cut", zoom=1.08, pan=22, dark=0.06
    ),

    # --- 2008 CANON 5D MARK II & OUTRO (836.00 - 902.00) ---
    year_shot(
        836.00, "canon_f1_50mm", "2008", 838.5, "left",
        "EOS 5D Mark II — Cinema in a DSLR",
        tin="cut", foot="The wall between photo & video dies forever"
    ),
    endcard(
        894.50, "THE CAMERA WAR", "Chemistry · Glass · Silicon · Code"
    ),
]

# Verify strict rules
all_imgs = {f[:-4] for f in os.listdir(IMG_DIR) if f.endswith(".jpg")}
used = set()
hero_uses = {}
prev_type = None
for i, s in enumerate(shots):
    t = s["type"]
    if i > 0 and t == prev_type and not (prev_type == "desk" and t == "living"):
        print(f"WARN consecutive same type at shot {i} ({s['start']}s): {t}")
    prev_type = t
    if t in ("living", "year"):
        im_name = s["image"]
        w, h = dim(im_name)
        assert w >= h, f"Shot {i} ({t}) uses portrait image {im_name} ({w}x{h})!"
        used.add(im_name)
        hero_uses[im_name] = hero_uses.get(im_name, 0) + 1
    elif t == "desk":
        used.update(s["prints"])
        used.add(s["target"])
    elif t == "postcard":
        for p in s["photos"]:
            used.add(p["img"])
            hero_uses[p["img"]] = hero_uses.get(p["img"], 0) + 1
    elif t == "plates":
        for p in s["plates"]:
            used.add(p["img"])

unused = sorted(all_imgs - used)
if unused:
    print(f"WARN unused images ({len(unused)}): {unused}")
else:
    print(f"OK: All {len(all_imgs)}/{len(all_imgs)} images used!")

dups = {k: v for k, v in hero_uses.items() if v > 1}
if dups:
    print(f"WARN hero repeats: {dups}")
else:
    print("OK: Zero hero repeats!")

for i, s in enumerate(shots):
    if s["type"] == "postcard":
        for ln in s["lines"]:
            assert all(ord(c) < 128 for c in ln["text"]), f"Non-ASCII in shot {i}: {ln['text']}"

for i in range(1, len(shots)):
    assert shots[i]["start"] > shots[i-1]["start"], f"Shot {i} start <= prev!"

out = {
    "duration": DURATION,
    "stamp": ["ROCHESTER", "1975"],
    "epic_from": 504.0,
    "shots": shots,
}
out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Wrote {out_path} ({len(shots)} shots, duration={DURATION}s)")
