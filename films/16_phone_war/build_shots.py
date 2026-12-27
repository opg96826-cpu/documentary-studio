"""Build shots.json for 'The Phone War: iPhone vs. BlackBerry & Nokia' (Full 13:30 4K).
Enforces:
- 0.00 to 810.00s timeline (voiceover ends at 806.26s, endcard holds to 810.0s)
- All 19 spotless unique verified images used (0 unused, 0 hero repeats)
- Strictly landscape images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Valid POSTCARD_LAYOUTS: hero_left, wide_portrait, hero_center
- Plain ASCII only in Quicksand postcard text
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 810.0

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
    # --- COLD OPEN: JAN 9 2007 MACWORLD (0.00 - 126.00) ---
    desk(
        0.00,
        ["steve_jobs_iphone", "iphone_macworld", "nokia_3310", "blackberry_curve", "apple_park_aerial", "samsung_android"],
        "steve_jobs_iphone",
        "2007", 1.1,
        "San Francisco · Waterloo · Espoo"
    ),
    living(
        6.50, "steve_jobs_iphone", "January 9, 2007 — Macworld Keynote",
        label_at=7.0, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    postcard(
        52.00, "hero_left",
        [("mike_lazaridis", "Mike Lazaridis, RIM"), ("nokia_3310", "Nokia 3310 icon")],
        [
            ("RIM: 'It's a toy'", 54.5),
            ("Nokia: 40% share", 74.0),
            ("Both crushed in 5 yrs", 96.0),
        ],
        tin="blurwash", foot="Hardware kings laugh off multi-touch glass"
    ),
    title(
        118.00, "THE PHONE WAR", "iPhone  vs.  BlackBerry & Nokia",
        tin="bfly", at=118.2, sub_at=120.5
    ),

    # --- ACT I: NOKIA EMPIRE & GSM (126.00 - 200.00) ---
    living(
        132.00, "nokia_3310", "Nokia — 1 Million Phones Sold Every Day",
        label_at=132.6, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        155.00, "hero_center",
        [("nokia_n95_open", "Nokia N95 flagship"), ("nokia_n95_keys", "N95 media slider")],
        [
            ("1865: rubber & paper", 156.0),
            ("1990s GSM pivot", 159.5),
            ("2006: global titan", 186.2),
        ],
        tin="blurwash", foot="Finland's undisputed mobile superpower"
    ),

    # --- ACT II: BLACKBERRY & PUSH EMAIL (200.00 - 270.00) ---
    year_shot(
        203.00, "blackberry_curve", "1999", 215.0, "right",
        "BlackBerry invents push email", tin="cut",
        foot="Wall Street & Capitol Hill's 'CrackBerry'"
    ),

    # --- ACT III: PROJECT PURPLE & APP STORE (270.00 - 450.00) ---
    title(
        274.00, "PROJECT PURPLE", "Apple Cannibalizes the iPod",
        tin="bfly", at=274.2, sub_at=276.0
    ),
    postcard(
        288.00, "wide_portrait",
        [("ipod_dock", "iPod classic era"), ("iphone_newton", "Newton & iPhone")],
        [
            ("2004 secret lab", 292.0),
            ("Glass beat clickwheel", 315.6),
            ("June 29, 2007 launch", 330.6),
        ],
        tin="blurwash", foot="Steve Jobs breaks carrier control forever"
    ),
    living(
        336.00, "iphone_macworld", "June 29, 2007 — Original iPhone Behind Glass",
        label_at=336.6, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    year_shot(
        416.00, "iphone_2g", "2008", 418.7, "left",
        "App Store launches — 10M apps in 72h", tin="cut",
        foot="Ecosystems replace hardware keyboards"
    ),

    # --- ACT IV: BLACKBERRY STORM, PLAYBOOK & ANDROID (450.00 - 580.00) ---
    postcard(
        455.00, "hero_left",
        [("blackberry_playbook", "BlackBerry PlayBook"), ("blackberry_playbook_2", "PlayBook hardware")],
        [
            ("2008 Storm flopped", 456.3),
            ("PlayBook lacked email", 491.0),
            ("2011 3-day outage", 547.0),
        ],
        tin="blurwash", foot="Unbreakable reliability broke on live TV"
    ),
    living(
        504.00, "samsung_android", "Google Android Pivots to Full Touch",
        label_at=504.6, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),

    # --- ACT V: BURNING PLATFORM & WINDOWS PHONE (580.00 - 708.00) ---
    title(
        620.00, "BURNING PLATFORM", "February 2011 — Nokia's Leap",
        tin="bfly", at=620.2, sub_at=622.0
    ),
    living(
        632.00, "stephen_elop", "Stephen Elop — 'The Burning Platform'",
        label_at=632.6, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    plates(
        648.00,
        ["nokia_lumia_800", "nokia_lumia_710", "smartphone_museum"],
        "END OF AN ERA",
        [
            "Windows Phone app spiral",
            "2013: Microsoft buys Nokia",
            "2016: RIM exits phones",
            "QNX lives inside cars",
        ],
        tin="bfly", card_at=649.0
    ),

    # --- ACT VI: iOS & ANDROID DUOPOLY (708.00 - 810.00) ---
    living(
        718.00, "apple_park_aerial", "Apple Park — The iOS & Android Duopoly",
        label_at=718.6, tin="cut", zoom=1.08, pan=26, dark=0.08
    ),
    postcard(
        742.00, "hero_center",
        [("apple_park_visitor", "Apple Park glass"), ("nokia_3310", "End of keypad era")],
        [
            ("8 billion pockets", 743.0),
            ("Success blinds fast", 772.9),
            ("What replaces glass?", 801.0),
        ],
        tin="blurwash", foot="Defending yesterday loses tomorrow"
    ),
    endcard(
        805.50,
        "THE PHONE WAR",
        "iPhone vs. BlackBerry & Nokia"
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
