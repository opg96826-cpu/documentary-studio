"""Build shots.json for 'The Sky War: Boeing vs. Airbus (Fall of the TriJet)' (Full 14:16 4K).
Enforces:
- 0.00 to 856.00s timeline (voiceover ends at 851.78s, endcard holds to 856.0s)
- All 24 spotless unique landscape aviation images used (0 unused, 0 hero repeats)
- Zero consecutive same shot type (except desk -> living)
- Valid POSTCARD_LAYOUTS: hero_left, wide_portrait, hero_center
- Plain ASCII only in Quicksand postcard text
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 856.0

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
    # --- COLD OPEN: 1970 CALIFORNIA TRIJETS (0.00 - 102.00) ---
    desk(
        0.00,
        ["dc10_american", "l1011_tristar", "boeing_747_panam", "airbus_a300_proto", "boeing_777", "airbus_a380"],
        "dc10_american",
        "1970", 1.1,
        "Southern California · Seattle"
    ),
    living(
        6.50, "dc10_american", "McDonnell Douglas DC-10 — Long Beach, 1970",
        label_at=7.0, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        22.00, "hero_left",
        [("l1011_tristar", "Lockheed L-1011 TriStar"), ("boeing_747_panam", "Pan Am Boeing 747-100")],
        [
            ("TriStar vs DC-10", 24.0),
            ("Boeing's 747 Giant", 33.2),
            ("Airbus brings two", 53.2),
        ],
        tin="blurwash", foot="Three engines vs an upstart European twinjet"
    ),
    title(
        92.50, "THE SKY WAR", "Boeing  vs.  Airbus",
        tin="bfly", at=92.7, sub_at=95.0
    ),

    # --- ACT I: THE 60-MINUTE RULE & TRIJET GAMBLE (102.00 - 250.00) ---
    living(
        104.00, "boeing_747_cockpit", "The 60-Minute Rule & Golden Jet Age",
        label_at=104.6, tin="cut", zoom=1.07, pan=22, dark=0.08
    ),
    postcard(
        196.00, "wide_portrait",
        [("md11_world", "McDonnell Douglas MD-11"), ("boeing_747_mojave", "Retired 747 in Mojave")],
        [
            ("1966 airline wishlist", 198.8),
            ("Third engine in tail", 206.0),
            ("Brutal price war", 232.0),
        ],
        tin="blurwash", foot="Two rivals racing for the same small market"
    ),

    # --- ACT II: RB211 BANKRUPTCY & FLIGHT 191 (250.00 - 392.00) ---
    title(
        251.00, "1971", "Rolls-Royce & The TriStar Crisis",
        tin="bfly", at=251.2, sub_at=253.0
    ),
    year_shot(
        262.00, "rb211_engine", "1971", 263.7, "right",
        "Rolls-Royce goes bankrupt on RB211", tin="cut",
        foot="Britain nationalizes its icon to save Lockheed"
    ),
    postcard(
        308.00, "hero_center",
        [("rb211_tristar", "RB211 TriStar cutaway"), ("mojave_boneyard", "Desert jet storage")],
        [
            ("1979 Flight 191 crash", 311.4),
            ("DC-10 fleet grounded", 332.0),
            ("Only 250 TriStars", 362.7),
        ],
        tin="blurwash", foot="Lockheed loses $2.5B and exits airliners"
    ),

    # --- ACT III: AIRBUS A300 & EASTERN RESCUE (392.00 - 500.00) ---
    title(
        394.00, "AIRBUS", "Toulouse Breaks the Monopoly",
        tin="bfly", at=394.2, sub_at=396.0
    ),
    living(
        406.00, "airbus_a300_proto", "Airbus A300 — First Twin-Engine Widebody",
        label_at=406.6, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    postcard(
        448.00, "hero_left",
        [("airbus_a300_eastern", "Airbus A300 in service"), ("airbus_a300_panel", "Classic A300 flight deck")],
        [
            ("1977 Eastern gamble", 454.7),
            ("4 jets free, 6 months", 464.0),
            ("30% less fuel burned", 478.0),
        ],
        tin="blurwash", foot="Frank Borman orders 23 Airbus jets"
    ),

    # --- ACT IV: ETOPS & DEATH OF THE TRIJET (500.00 - 606.00) ---
    year_shot(
        502.00, "boeing_767", "1985", 528.3, "left",
        "ETOPS opens the oceans to twinjets", tin="cut",
        foot="Two engines fly 3 hours from land"
    ),
    postcard(
        544.00, "wide_portrait",
        [("boeing_757", "Boeing 757 twinjet"), ("boeing_757_deck", "Boeing 757 glass cockpit")],
        [
            ("ETOPS-120 & ETOPS-180", 545.0),
            ("Third engine obsolete", 552.0),
            ("Digital 777 arrives", 562.6),
        ],
        tin="blurwash", foot="Fly-by-wire A320 reshapes cockpits"
    ),
    living(
        562.00, "boeing_777", "1995 Boeing 777 — 100% Digitally Designed",
        label_at=562.6, tin="cut", zoom=1.08, pan=26, dark=0.08
    ),

    # --- ACT V: A380 vs 787 DREAMLINER (606.00 - 742.00) ---
    title(
        640.00, "TWO BETS", "Superjumbo vs. Dreamliner",
        tin="bfly", at=640.2, sub_at=642.0
    ),
    living(
        649.00, "airbus_a380", "Airbus A380 — The Double-Deck Superjumbo",
        label_at=649.6, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        662.00, "hero_center",
        [("boeing_787", "Boeing 787 Dreamliner"), ("airbus_a380_cockpit", "Airbus A380 flight deck")],
        [
            ("Carbon-fiber 787", 665.3),
            ("CAD harness mismatch", 685.8),
            ("2013 battery ground", 710.3),
        ],
        tin="blurwash", foot="Point-to-point twinjets beat mega-hubs"
    ),
    living(
        730.00, "airbus_a350", "Airbus A350 — Carbon-Fiber Successor",
        label_at=730.6, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),

    # --- ACT VI: A320neo & 737 MAX REVERSAL (742.00 - 856.00) ---
    plates(
        744.00,
        ["airbus_a320neo", "boeing_737_1960s", "boeing_737_max", "boeing_737_grounded"],
        "737 MAX CRISIS",
        [
            "Airbus launches A320neo",
            "1960s fuselage stretched",
            "MCAS hides pitch shift",
            "346 lives lost · 20-mo ban",
        ],
        tin="bfly", card_at=745.0
    ),
    endcard(
        851.00,
        "THE SKY WAR",
        "Boeing vs. Airbus  ·  Fall of the TriJet"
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
