"""Build shots.json for 'The EV War: Tesla vs. BYD' (Full 13:52 4K).
Enforces:
- 0.00 to 832.00s timeline (voiceover ends at 828.04s, endcard holds to 832.0s)
- All 20 spotless unique verified images used (0 unused, 0 hero repeats)
- Strictly landscape images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Valid POSTCARD_LAYOUTS: hero_left, wide_portrait, hero_center
- Plain ASCII only in Quicksand postcard text
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 832.0

def dim(name):
    with Image.open(os.path.join(IMG_DIR, f"{name}.jpg")) as im:
        return im.size

def desk(start, prints, target, year_text, year_at, sub):
    return {"type": "desk", "start": start, "prints": prints, "target": target,
            "year": {"text": year_text, "at": year_at}, "sub": sub}

def living(start, image, label, label_at=None, tin="cut", zoom=1.08, pan=28, dark=0.08):
    return {"type": "living", "start": start, "in": tin, "image": image, "label": label,
            "label_at": label_at if label_at is not None else round(start + 0.45, 2),
            "zoom": zoom, "pan": pan, "dark": dark}

def postcard(start, layout, photos, lines, tin="blurwash", foot=None):
    return {"type": "postcard", "start": start, "in": tin, "layout": layout,
            "photos": [{"img": p[0], "label": p[1]} for p in photos],
            "lines": [{"text": ln[0], "at": ln[1]} for ln in lines],
            **({"foot": foot} if foot else {})}

def year_shot(start, image, year_text, year_at, side, info, tin="cut", foot=None):
    return {"type": "year", "start": start, "in": tin, "image": image,
            "year": {"text": year_text, "at": year_at, "side": side, "info": info},
            **({"foot": foot} if foot else {})}

def plates(start, imgs, card_head, card_lines, tin="bfly", card_at=None):
    return {"type": "plates", "start": start, "in": tin,
            "plates": [{"img": im, "ring_at": round(start + 0.9 + idx * 0.6, 2)} for idx, im in enumerate(imgs)],
            "card": {"head": card_head, "at": card_at if card_at is not None else round(start + 0.4, 2),
                     "lines": card_lines}}

def title(start, main, sub, tin="bfly", at=None, sub_at=None):
    return {"type": "title", "start": start, "in": tin, "title": main, "sub": sub,
            "at": at if at is not None else round(start + 0.15, 2),
            "sub_at": sub_at if sub_at is not None else round(start + 1.25, 2)}

def endcard(start, main, sub):
    return {"type": "endcard", "start": start, "in": "tvoff", "title": main, "sub": sub}

shots = [
    # --- COLD OPEN: 2011 THE LAUGH HEARD ROUND THE WORLD (0.00 - 110.00) ---
    desk(
        0.00,
        ["elon_musk", "tesla_roadster_sd", "tesla_model_3", "byd_seal", "byd_hq", "shenzhen_skyline"],
        "elon_musk",
        "2011", 1.1,
        "California · Shenzhen"
    ),
    living(
        6.50, "elon_musk", "Spring 2011 — 'Have You Seen Their Car?'",
        label_at=7.0, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    postcard(
        38.00, "hero_left",
        [("byd_seal", "BYD Seal EV sedan"), ("byd_hq", "BYD HQ, Shenzhen")],
        [
            ("2023: BYD overtakes", 41.0),
            ("4M+ EVs & hybrids", 48.4),
            ("Musk warns Detroit", 69.4),
        ],
        tin="blurwash", foot="Build Your Dreams - Shenzhen, China"
    ),
    title(
        98.50, "THE EV WAR", "Tesla  vs.  BYD",
        tin="bfly", at=98.7, sub_at=101.2
    ),

    # --- ACT I: 2003 SAN CARLOS & 2008 ROADSTER (110.00 - 200.00) ---
    year_shot(
        114.00, "tesla_roadster_2008", "2008", 173.8, "right",
        "Tesla Roadster shocks Detroit", tin="cut",
        foot="Founded 2003 in San Carlos, California"
    ),
    postcard(
        175.00, "wide_portrait",
        [("tesla_roadster_sd", "Red Tesla Roadster"), ("tesla_factory_floor", "Early Tesla assembly")],
        [
            ("Laptop battery cells", 176.0),
            ("Porsche-level speed", 178.0),
            ("Christmas Eve save", 188.0),
        ],
        tin="blurwash", foot="Hours from bankruptcy in December 2008"
    ),

    # --- ACT II: 1995 SHENZHEN & WANG CHUANFU (200.00 - 332.00) ---
    living(
        203.00, "shenzhen_skyline", "Shenzhen, China — February 1995",
        label_at=203.6, tin="cut", zoom=1.08, pan=26, dark=0.08
    ),
    postcard(
        235.00, "hero_center",
        [("wang_chuanfu", "Wang Chuanfu, BYD"), ("byd_dolphin", "BYD Dolphin EV")],
        [
            ("20 workers, $300K loan", 238.0),
            ("2003: buys automaker", 262.6),
            ("2008: Buffett $232M", 302.3),
        ],
        tin="blurwash", foot="Charlie Munger called him Edison + Welch"
    ),

    # --- ACT III: MODEL S, MODEL 3 & PRODUCTION HELL (332.00 - 432.00) ---
    title(
        334.00, "SILICON VALLEY", "Software on Four Wheels",
        tin="bfly", at=334.2, sub_at=336.0
    ),
    living(
        348.00, "tesla_model_s_chassis", "2012 Model S — Aluminum Chassis & Software",
        label_at=348.6, tin="cut", zoom=1.07, pan=24, dark=0.08
    ),
    postcard(
        368.00, "hero_left",
        [("tesla_supercharger", "Tesla Supercharger"), ("tesla_model_3", "Tesla Model 3 sedan")],
        [
            ("Supercharger moat", 369.5),
            ("Model 3 tent line", 393.8),
            ("2020: $1T valuation", 412.3),
        ],
        tin="blurwash", foot="Production hell forged Tesla's scale"
    ),

    # --- ACT IV: VERTICAL INTEGRATION & BLADE BATTERY (432.00 - 592.00) ---
    title(
        435.00, "BLADE BATTERY", "Shenzhen's Vertical Fortress",
        tin="bfly", at=435.2, sub_at=437.0
    ),
    living(
        460.00, "shenzhen_futian", "Shenzhen — Cells, Chips, Motors & Ships",
        label_at=460.6, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    year_shot(
        529.00, "byd_hq", "2020", 531.6, "left",
        "BYD reveals nail-proof Blade Battery", tin="cut",
        foot="Cobalt-free LFP cuts cost & stops fires"
    ),

    # --- ACT V: SHANGHAI, GIGAFACTORIES & GLOBAL FLEET (592.00 - 740.00) ---
    living(
        628.00, "tesla_gigafactory_1", "Tesla Gigafactory — Scale at Lightning Speed",
        label_at=628.6, tin="cut", zoom=1.08, pan=26, dark=0.08
    ),
    postcard(
        645.00, "hero_center",
        [("tesla_gigafactory_4", "Gigafactory Berlin"), ("tesla_model_y", "Tesla Model Y SUV")],
        [
            ("Giga Press castings", 653.5),
            ("Model Y: #1 globally", 714.0),
            ("NACS charging norm", 675.0),
        ],
        tin="blurwash", foot="Software, AI & global factory speed"
    ),
    plates(
        720.00,
        ["byd_seagull", "byd_atto3", "byd_ebus", "byd_seal_touring"],
        "BYD GLOBAL WAVE",
        [
            "Sub-$15K Seagull urban EV",
            "7,000-car ocean carriers",
            "Electric buses worldwide",
            "100% US tariff wall (2024)",
        ],
        tin="bfly", card_at=721.0
    ),

    # --- END CARD (827.50 - 832.00) ---
    endcard(
        827.50,
        "THE EV WAR",
        "Tesla vs. BYD  ·  A Documentary Essay"
    ),
]

# --- STRICT VALIDATION ---
all_imgs = sorted(f[:-4] for f in os.listdir(IMG_DIR) if f.endswith(".jpg"))
used_imgs = set()
hero_imgs = {}
prev_type = None
for i, s in enumerate(shots):
    t = s["type"]
    if prev_type is not None and t == prev_type and not (prev_type == "desk" and t == "living"):
        raise AssertionError(f"Consecutive same shot type at idx {i}: {t}")
    prev_type = t
    if t == "desk":
        used_imgs.update(s["prints"]); used_imgs.add(s["target"])
    elif t in ("living", "year"):
        im = s["image"]
        w, h = dim(im)
        if w < h:
            raise AssertionError(f"Portrait image in {t} shot {i}: {im} ({w}x{h})")
        if im in hero_imgs:
            raise AssertionError(f"Hero repeat: {im} at {hero_imgs[im]} and {i}")
        hero_imgs[im] = i; used_imgs.add(im)
    elif t == "postcard":
        assert s["layout"] in ("hero_left", "wide_portrait", "hero_center")
        for p in s["photos"]: used_imgs.add(p["img"])
        for ln in s["lines"]:
            assert len(ln["text"]) <= 24, f"Too long: {ln['text']}"
            assert ln["text"].isascii(), f"Non-ASCII: {ln['text']}"
        if "foot" in s: assert s["foot"].isascii()
    elif t == "plates":
        for p in s["plates"]: used_imgs.add(p["img"])

for i in range(1, len(shots)):
    assert shots[i]["start"] > shots[i-1]["start"], f"Non-increasing start at {i}"

unused = set(all_imgs) - used_imgs
if unused:
    raise AssertionError(f"Unused images: {sorted(unused)}")

out = {"duration": DURATION, "audio": "voiceover.mp3", "shots": shots}
with open(os.path.join(PROJ, "shots.json"), "w") as f:
    json.dump(out, f, indent=2)

print(f"OK: All {len(used_imgs)}/{len(all_imgs)} images used!")
print(f"OK: Zero hero repeats!")
print(f"OK: Zero consecutive same shot types!")
print(f"Wrote shots.json ({len(shots)} shots, duration={DURATION}s = {DURATION/60:.2f} min)")
