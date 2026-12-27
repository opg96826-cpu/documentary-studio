"""Build shots.json for 'The Cable War: Pirates vs. HBO' (Full 15:21 4K).
Enforces:
- 0.00 to 921.00s timeline (voiceover ends at 916.80s, endcard holds to 921.0s)
- All 24 spotless unique archival images used (0 unused, 0 hero repeats)
- Strictly landscape images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Valid POSTCARD_LAYOUTS: hero_left, wide_portrait, hero_center
- Plain ASCII only in Quicksand postcard text
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 921.0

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
    # --- COLD OPEN: 1986 PIRATES VS HBO (0.00 - 118.00) ---
    desk(
        0.00,
        ["hbo_hq", "satellite_earth_2", "smpte_bars", "smart_card_chip", "pcb_soldering", "directv_dish"],
        "hbo_hq",
        "1986", 1.1,
        "North America · Orbit"
    ),
    living(
        7.00, "hbo_hq", "HBO Headquarters — Pay TV's Crown Jewel",
        label_at=7.5, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        48.00, "hero_left",
        [("dish_antenna_2", "Backyard satellite dish"), ("crt_tv_classic", "1980s living room CRT")],
        [
            ("Free from the sky", 56.3),
            ("Garage code-crackers", 69.3),
            ("FBI raids & kills", 77.4),
        ],
        tin="blurwash", foot="If it falls in your yard, who owns it?"
    ),
    title(
        108.50, "THE CABLE WAR", "Pirates  vs.  HBO",
        tin="bfly", at=108.7, sub_at=111.5
    ),

    # --- ACT I: 1972 COAXIAL TO 1975 SATELLITE (118.00 - 225.00) ---
    year_shot(
        118.00, "coaxial_cable", "1972", 122.5, "right",
        "HBO launches on 365 cable homes", tin="cut",
        foot="Wilkes-Barre, Pennsylvania - November 1972"
    ),
    living(
        168.00, "telstar_sat", "September 30, 1975 — TV Escapes the Wire",
        label_at=168.6, tin="cut", zoom=1.07, pan=20, dark=0.08
    ),
    postcard(
        198.00, "wide_portrait",
        [("intelsat_early", "Early satellite engineers"), ("intelsat_iva", "INTELSAT IVA spacecraft")],
        [
            ("Satcom 1 uplink", 200.0),
            ("Zero encryption!", 209.1),
            ("Anyone could tune in", 218.0),
        ],
        tin="blurwash", foot="Microwave beams rained down unscrambled"
    ),

    # --- ACT II: BIG UGLY DISHES & CONGRESS (225.00 - 335.00) ---
    living(
        228.00, "satellite_earth_2", "The Backyard 'Big Ugly Dish' Boom",
        label_at=228.6, tin="cut", zoom=1.07, pan=24, dark=0.08
    ),
    postcard(
        265.00, "hero_center",
        [("space_diva_dish", "Parabolic receiver dish"), ("rooftop_antenna", "Rooftop TV antennas")],
        [
            ("1.5M backyard dishes", 270.0),
            ("Rural TV freedom", 280.0),
            ("Zero monthly bills", 321.9),
        ],
        tin="blurwash", foot="1984 Cable Act allowed unencrypted dishes"
    ),
    year_shot(
        294.00, "us_capitol", "1984", 295.0, "left",
        "Congress legalizes unencrypted dishes", tin="cut",
        foot="Unless broadcasters scramble the signal first"
    ),

    # --- ACT III: VIDEOCIPHER II & JAN 15 1986 (335.00 - 430.00) ---
    title(
        336.00, "VIDEOCIPHER II", "War on the Sky — 1986",
        tin="bfly", at=336.2, sub_at=338.0
    ),
    living(
        352.00, "oscilloscope_tek", "DES Encryption — Turning Movies to Snow",
        label_at=352.6, tin="cut", zoom=1.07, pan=22, dark=0.08
    ),
    postcard(
        396.00, "hero_left",
        [("settop_box", "Set-top decoder hardware"), ("tv_control_room", "Broadcast master control")],
        [
            ("Jan 15, 1986 midnight", 398.9),
            ("1M+ screens scrambled", 408.0),
            ("Furious dish owners", 416.8),
        ],
        tin="blurwash", foot="HBO flips the master scramble switch"
    ),

    # --- ACT IV: CAPTAIN MIDNIGHT (430.00 - 548.00) ---
    title(
        431.00, "CAPTAIN MIDNIGHT", "April 27, 1986 — Galaxy 1",
        tin="bfly", at=431.2, sub_at=433.0
    ),
    living(
        452.00, "satellite_earth_1", "Ocala Uplink — Hijacking HBO Live",
        label_at=452.6, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    year_shot(
        473.00, "smpte_bars", "1986", 474.4, "right",
        "4 minutes, 22 seconds over HBO", tin="cut",
        foot="GOOD EVENING HBO - FROM CAPTAIN MIDNIGHT"
    ),
    living(
        512.00, "fbi_hq", "FCC & FBI Manhunt — The Typeface Clue",
        label_at=512.6, tin="cut", zoom=1.07, pan=24, dark=0.08
    ),

    # --- ACT V: SILICON HACKERS & BLACK SUNDAY (548.00 - 693.00) ---
    postcard(
        552.00, "hero_center",
        [("pcb_soldering", "Cloning keys at the bench"), ("oscilloscope_modern", "Signal analysis rig")],
        [
            ("Acid-etched chips", 570.0),
            ("Three Musketeers hack", 590.0),
            ("ECM kill switches", 650.6),
        ],
        tin="blurwash", foot="Cloned subscriber keys unlocked the sky"
    ),

    # --- ACT VI: 18-INCH DISHES & GAME OVER (693.00 - 828.00) ---
    title(
        693.00, "BLACK SUNDAY II", "Smart Cards & 'Game Over'",
        tin="bfly", at=693.2, sub_at=695.0
    ),
    living(
        703.00, "directv_dish", "18-Inch Digital Dishes — DirecTV & Dish",
        label_at=703.6, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    plates(
        720.00,
        ["smart_card_chip", "dish_1000", "dish_hd"],
        "SMART CARD WAR",
        [
            "NDS plastic access cards",
            "Dial-up IRC pirate rings",
            "Jan 21, 2001 kill bomb",
            "100,000+ cards: GAME OVER",
        ],
        tin="bfly", card_at=721.0
    ),

    # --- ACT VII: FIBER & STREAMING (828.00 - 921.00) ---
    living(
        838.00, "fiber_optic", "Broadband Fiber — End of the Dish Era",
        label_at=838.6, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    endcard(
        916.00,
        "THE CABLE WAR",
        "Pirates vs. HBO  ·  A Documentary Essay"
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
        used_imgs.update(s["prints"])
        used_imgs.add(s["target"])
    elif t in ("living", "year"):
        im = s["image"]
        w, h = dim(im)
        if w < h:
            raise AssertionError(f"Portrait image in {t} shot {i}: {im} ({w}x{h})")
        if im in hero_imgs:
            raise AssertionError(f"Hero repeat: {im} at {hero_imgs[im]} and {i}")
        hero_imgs[im] = i
        used_imgs.add(im)
    elif t == "postcard":
        if s["layout"] not in ("hero_left", "wide_portrait", "hero_center"):
            raise AssertionError(f"Invalid layout {s['layout']} at shot {i}")
        for p in s["photos"]:
            used_imgs.add(p["img"])
        for ln in s["lines"]:
            assert len(ln["text"]) <= 24, f"Postcard line too long ({len(ln['text'])}): {ln['text']}"
            assert ln["text"].isascii(), f"Non-ASCII postcard line: {ln['text']}"
        if "foot" in s:
            assert s["foot"].isascii(), f"Non-ASCII foot: {s['foot']}"
    elif t == "plates":
        for p in s["plates"]:
            used_imgs.add(p["img"])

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
