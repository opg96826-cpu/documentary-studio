"""Build shots.json for 'The Cola War: Coca-Cola vs. Pepsi' (Full 14:25 4K Ultra HD).
Enforces:
- 0.00 to 865.00s timeline (voiceover ends at 860.58s, endcard holds to 865.0s)
- All 29 crisp unique archival images used (0 unused, 0 hero repeats)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text (no Unicode arrows)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 865.0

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
    # --- COLD OPEN: NEW COKE, APRIL 23, 1985 (0.00 - 96.00) ---
    desk(
        0.00,
        ["coke_world_1", "coke_bottle", "pepsi_sign_lic", "mj_1984", "john_pemberton", "pepsi_hq"],
        "coke_world_1",
        "1985", 1.1,
        "April 23, 1985 · New York"
    ),
    living(
        6.50, "coke_world_1", "Atlanta, Georgia — A Century-Old Icon",
        label_at=7.0, tin="cut", zoom=1.08, pan=24, dark=0.06
    ),
    postcard(
        18.00, "wide_portrait",
        [("coke_bottle", "Contour bottle (1915)"), ("coke_tower", "Coca-Cola HQ, Atlanta")],
        [
            ("April 23, 1985", 22.0),
            ("Secret formula retired", 44.0),
            ("New Coke unveiled", 48.7),
        ],
        tin="blurwash", foot="The biggest marketing blunder of the century"
    ),
    living(
        64.00, "pepsi_sign_2", "Cornered by a Blind Taste Test",
        label_at=82.5, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    title(
        87.00, "THE COLA WAR", "Coca-Cola vs. Pepsi",
        tin="bfly", at=87.3, sub_at=89.0
    ),

    # --- ATLANTA 1886 & NEW BERN 1893 (96.00 - 270.00) ---
    plates(
        96.00, ["john_pemberton", "pemberton_candler_1888", "asa_candler"],
        "COCA-COLA BORN",
        ["1886: Brass kettle syrup", "1888: Sold for $2,300", "Script logo & contour bottle"],
        tin="bfly", card_at=96.5
    ),
    year_shot(
        149.00, "asa_candler_2", "1915", 169.5, "right",
        "The iconic contour glass bottle",
        tin="cut", foot="Asa Candler builds a national empire"
    ),
    plates(
        176.00, ["coke_ad_1912", "coke_ad_1920", "coke_ad_1923"],
        "SELLING AMERICA",
        ["Relentless billboards", "1915 contour glass bottle", "A nationwide icon"],
        tin="bfly", card_at=176.8
    ),
    postcard(
        196.00, "wide_portrait",
        [("pepsi_bottle_1", "Early Pepsi-Cola bottle"), ("caleb_bradham", "Caleb Bradham (1893)")],
        [
            ("New Bern, NC", 198.0),
            ("Renamed Pepsi in 1898", 217.5),
            ("Bankrupt in 1923 & 1931", 244.5),
        ],
        tin="blurwash", foot="Coca-Cola laughed Pepsi out of the room"
    ),

    # --- 1934 COMEBACK & WWII (270.00 - 405.00) ---
    plates(
        270.00, ["pepsi_bottle_2", "coke_ad_1930s", "coke_ad_1943"],
        "1934 COMEBACK",
        ["12 oz bottle for 5 cents", "Twice as much for a nickel", "WWII: Coke follows troops"],
        tin="bfly", card_at=270.8
    ),
    living(
        330.00, "coke_bottling_truck", "1941 — Five Cents for Every Soldier",
        label_at=332.8, tin="cut", zoom=1.08, pan=22, dark=0.06
    ),
    year_shot(
        380.00, "pepsi_fountain", "1950", 381.0, "left",
        "Alfred Steele & The Pepsi Generation",
        tin="cut", foot="Pepsi aims straight at the youth market"
    ),

    # --- 1975 PEPSI CHALLENGE (405.00 - 540.00) ---
    postcard(
        438.00, "hero_center",
        [("pepsi_challenge", "Pepsi Challenge table"), ("pepsi_can", "Cup M vs. Cup Q")],
        [
            ("Dallas, Texas - 1975", 441.5),
            ("Blind taste tests", 477.5),
            ("Sweeter sip wins", 510.0),
        ],
        tin="blurwash", foot="Pepsi passes Coke in supermarkets"
    ),
    living(
        522.00, "pepsi_hq", "Purchase, New York — PepsiCo HQ",
        label_at=524.0, tin="cut", zoom=1.07, pan=22, dark=0.06
    ),

    # --- MICHAEL JACKSON & PROJECT KANSAS (540.00 - 655.00) ---
    postcard(
        544.00, "hero_center",
        [("mj_1984", "Michael Jackson (1984)"), ("mj_1984_pub", "Pepsi Generation")],
        [
            ("1984 MTV blitz", 548.5),
            ("$5M Jackson deal", 558.0),
            ("200k Coke taste tests", 618.5),
        ],
        tin="blurwash", foot="Project Kansas prepares a sweeter Coke"
    ),
    year_shot(
        643.50, "coke_world_2", "1985", 644.5, "right",
        "April 23 — New Coke launches",
        tin="cut", foot="The original formula disappears"
    ),

    # --- 79 DAYS OF FURY (655.00 - 785.00) ---
    plates(
        660.00, ["coke_hq", "coke_bottle_2", "coke_world_3"],
        "79 DAYS OF FURY",
        ["8,000+ hotline calls daily", "Old Coke Drinkers protest", "Pepsi gives staff day off"],
        tin="grid", card_at=661.0
    ),
    living(
        742.00, "coke_world_3", "July 11, 1985 — Coca-Cola Classic Returns",
        label_at=743.5, tin="cut", zoom=1.08, pan=20, dark=0.06
    ),

    # --- CLASSIC ROARS BACK & LEGACY (785.00 - 865.00) ---
    year_shot(
        785.00, "coke_truck", "1985", 798.5, "left",
        "Classic reclaims the crown",
        tin="cut", foot="People aren't buying soda - they're buying memory"
    ),
    living(
        812.00, "pepsi_sign_lic", "Atlanta vs. Purchase — Red vs. Blue",
        label_at=844.0, tin="cut", zoom=1.08, pan=20, dark=0.06
    ),
    endcard(
        858.00, "THE COLA WAR", "Coca-Cola vs. Pepsi · Atlanta & Purchase"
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
    "stamp": ["ATLANTA", "1886"],
    "epic_from": 544.0,
    "shots": shots,
}
out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Wrote {out_path} ({len(shots)} shots, duration={DURATION}s)")
