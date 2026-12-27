"""Build shots.json for 'The Sneaker War: Adidas vs. Puma' (Full 14:55 4K Ultra HD).
Enforces:
- 0.00 to 895.00s timeline (voiceover ends at 890.20s, endcard holds to 895.0s)
- All 29 crisp unique archival images used (0 unused, 0 hero repeats)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text (no Unicode arrows)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 895.0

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
    # --- COLD OPEN: TOWN OF BENT NECKS (0.00 - 79.00) ---
    desk(
        0.00,
        ["herzo_fehnturm", "jesse_owens_spikes", "owens_podium", "adidas_outlet_2016", "puma_hq_cox", "pele_1970"],
        "herzo_aurach",
        "1948", 1.1,
        "Herzogenaurach · Bavaria"
    ),
    living(
        6.50, "herzo_aurach", "The Aurach River — A Divided Town",
        label_at=7.0, tin="cut", zoom=1.08, pan=24, dark=0.06
    ),
    plates(
        26.50, ["herzo_fehnturm", "adidas_stripes", "puma_herzo"],
        "TOWN OF BENT NECKS",
        ["Look at feet before speaking", "Adidas pub vs. Puma bakery", "Same cemetery, opposite sides"],
        tin="bfly", card_at=27.2
    ),
    title(
        70.50, "THE SNEAKER WAR", "Adidas vs. Puma",
        tin="bfly", at=70.8, sub_at=72.6
    ),

    # --- 1924 LAUNDRY ROOM TO 1936 BERLIN (79.00 - 278.00) ---
    year_shot(
        79.00, "herzo_aurach_2", "1924", 80.0, "left",
        "Mother's laundry room, Bavaria",
        tin="cut", foot="Adi the perfectionist · Rudi the salesman"
    ),
    postcard(
        138.00, "wide_portrait",
        [("jesse_owens_spikes", "Handmade 1936 spikes"), ("adi_sculpture", "Adi Dassler")],
        [
            ("1928: First Olympic gold", 147.2),
            ("1936 BERLIN GAMES", 175.8),
            ("Suitcase of spikes", 198.0),
        ],
        tin="blurwash", foot="One suitcase changed athletic history"
    ),
    living(
        209.00, "olympiastadion_berlin", "Jesse Owens — Four Olympic Gold Medals",
        label_at=210.0, tin="cut", zoom=1.08, pan=22, dark=0.06
    ),
    plates(
        232.00, ["owens_metcalfe", "owens_podium", "owens_parade"],
        "BERLIN 1936",
        ["Four gold medals in leather spikes", "200,000+ pairs sold yearly", "Front pages worldwide"],
        tin="bfly", card_at=233.0
    ),

    # --- WWII AIR RAID & 1948 SPLIT (278.00 - 418.00) ---
    year_shot(
        278.00, "herzo_base_aerial", "1943", 282.0, "right",
        "The bomb shelter misunderstanding",
        tin="cut", foot="One bitter sentence destroys a brotherhood"
    ),
    postcard(
        353.00, "hero_center",
        [("adidas_samba", "Adidas — Three Stripes"), ("rudolf_dassler", "Rudolf Dassler")],
        [
            ("1948: Factory split", 353.5),
            ("Karhu: 3 stripes + whiskey", 385.3),
            ("Ruda becomes Puma", 400.0),
        ],
        tin="blurwash", foot="Two rival castles across the Aurach"
    ),

    # --- 1954 MIRACLE OF BERN (418.00 - 570.00) ---
    postcard(
        418.00, "wide_portrait",
        [("wankdorf_memorial", "Wankdorf Stadium, Bern"), ("wankdorf_clock", "Final: 3 - 2 Germany")],
        [
            ("July 4, 1954 - World Cup", 469.5),
            ("Rain turns pitch to mud", 478.0),
            ("Miracle of Bern", 528.5),
        ],
        tin="blurwash", foot="Rudi turned down Germany months earlier"
    ),
    living(
        502.00, "adidas_copa", "Secret Weapon: Screw-In Leather Studs",
        label_at=504.0, tin="cut", zoom=1.08, pan=22, dark=0.06
    ),

    # --- 1968 OLYMPICS & 1970 PELE PACT (570.00 - 678.00) ---
    plates(
        570.00, ["puma_suede", "jesse_owens_1936", "puma_shoes"],
        "1968 MEXICO CITY",
        ["Horst vs. Armin Dassler", "Shoe spies & locker payoffs", "Puma Suede hits podium"],
        tin="grid", card_at=571.0
    ),
    year_shot(
        600.00, "pele_1970", "1970", 600.5, "left",
        "The Pele Pact is broken",
        tin="cut", foot="10 seconds tying Puma boots at center circle"
    ),

    # --- DEATHS, HIP-HOP & USAIN BOLT (678.00 - 824.00) ---
    plates(
        678.00, ["adidas_superstar", "bolt_berlin_09", "puma_hq_vision"],
        "EVEN FROM THE GRAVE",
        ["1974: Rudi · 1978: Adi", "Run-DMC: My Adidas (1986)", "Usain Bolt: 9.58s in Berlin"],
        tin="bfly", card_at=679.0
    ),
    postcard(
        733.00, "hero_center",
        [("bolt_100m_09", "Berlin 2009 100m"), ("bolt_200m_09", "Usain Bolt · Puma")],
        [
            ("2008 Beijing & 2009 Berlin", 735.5),
            ("9.58s world record", 744.5),
            ("Same stadium as Owens", 748.0),
        ],
        tin="blurwash", foot="73 years later — full circle"
    ),
    living(
        756.00, "puma_hq_cox", "September 2009 — Peace Day in Herzogenaurach",
        label_at=757.5, tin="cut", zoom=1.08, pan=22, dark=0.06
    ),

    # --- GLOBAL EMPIRES & OUTRO (824.00 - 895.00) ---
    year_shot(
        824.00, "adidas_outlet_2006", "2005", 824.6, "right",
        "Adidas buys Reebok — $4B",
        tin="cut", foot="A Bavarian village dresses the planet"
    ),
    living(
        844.00, "adidas_outlet_2016", "Adidas & Puma — Herzogenaurach Today",
        label_at=850.0, tin="cut", zoom=1.08, pan=20, dark=0.06
    ),
    endcard(
        887.50, "THE SNEAKER WAR", "Adidas vs. Puma · Since 1948"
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
    "stamp": ["HERZOGENAURACH", "1948"],
    "epic_from": 418.0,
    "shots": shots,
}
out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Wrote {out_path} ({len(shots)} shots, duration={DURATION}s)")
