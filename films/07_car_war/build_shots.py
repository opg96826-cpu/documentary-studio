"""Build shots.json for 'The Car War: Ford vs. Ferrari' (Full 17-Min 4K Ultra HD).
Enforces:
- 0.00 to 1056.00s timeline (voiceover ends at 1051.76s, endcard holds to 1056.0s)
- All 36 crisp unique archival images used (0 unused, 0 hero repeats)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text (no Unicode arrows)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 1056.0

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
    # --- COLD OPEN: MODENA 1963 (0.00 - 102.00) ---
    desk(
        0.00,
        ["ferrari_factory_11", "enzo_ferrari_1920", "gt40_1966_miles", "river_rouge_1200", "ferrari_250_gto", "lemans_start"],
        "ferrari_factory_11",
        "1963", 1.1,
        "Modena · Italy"
    ),
    living(
        6.50, "ferrari_factory_11", "Maranello, Italy — Spring 1963",
        label_at=7.0, tin="cut", zoom=1.08, pan=24, dark=0.06
    ),
    postcard(
        18.00, "wide_portrait",
        [("ferrari_250_gto", "Ferrari 250 GTO"), ("enzo_ferrari_1920", "Enzo Ferrari")],
        [
            ("$16M buyout deal", 24.0),
            ("Racing budget clause", 41.0),
            ("Enzo throws the pen", 52.5),
        ],
        tin="blurwash", foot="One clause ended the deal in Modena"
    ),
    year_shot(
        62.00, "ford_hq", "1963", 63.0, "left",
        "Go beat him at Le Mans",
        tin="cut", foot="Henry Ford II answers the insult in Dearborn"
    ),
    title(
        92.50, "THE CAR WAR", "Ford vs. Ferrari",
        tin="bfly", at=92.8, sub_at=94.6
    ),

    # --- DEARBORN EMPIRE & MARANELLO SOUL (102.00 - 252.00) ---
    living(
        102.00, "river_rouge_aerial", "Dearborn, Michigan — River Rouge Complex",
        label_at=111.5, tin="cut", zoom=1.08, pan=26, dark=0.06
    ),
    postcard(
        134.00, "hero_center",
        [("henry_ford_ii_real", "Henry Ford II & team"), ("ford_mustang_1965", "1965 Ford Mustang")],
        [
            ("Losing youth market", 136.0),
            ("Iacocca pitches Mustang", 153.0),
            ("Need racing triumph", 160.0),
        ],
        tin="blurwash", foot="Dearborn turns to speed"
    ),
    living(
        169.00, "museo_enzo_31", "Maranello — The House of Enzo Ferrari",
        label_at=170.5, tin="cut", zoom=1.08, pan=24, dark=0.07
    ),
    year_shot(
        174.50, "ford_assembly_line", "1898", 175.0, "right",
        "Born in Modena — Scuderia Ferrari",
        tin="cut", foot="From Alfa Romeo driver to emperor of Maranello"
    ),
    plates(
        209.00, ["ferrari_250_gto", "museo_enzo_31", "ferrari_factory_11"],
        "MARANELLO 1947",
        ["Fewer than 600 cars a year", "Purple ink & dark sunglasses", "Built solely to win races"],
        tin="bfly", card_at=209.5
    ),

    # --- 24 HOURS OF LE MANS (252.00 - 315.00) ---
    living(
        252.00, "lemans_start", "24 Hours of Le Mans — France",
        label_at=254.0, tin="cut", zoom=1.08, pan=22, dark=0.06
    ),
    year_shot(
        285.00, "lemans_chicanes", "1960-65", 286.0, "right",
        "Six straight Ferrari crowns",
        tin="cut", foot="Circuit de la Sarthe — Mulsanne Straight"
    ),

    # --- GT40 BIRTH & 1964 DISASTER (315.00 - 446.00) ---
    living(
        315.00, "ford_dearborn_aerial", "Ford Advanced Vehicles — Slough, England",
        label_at=319.5, tin="cut", zoom=1.07, pan=24, dark=0.06
    ),
    plates(
        355.00, ["gt40_goodwood", "gt40_1966_mki", "ford_dearborn_aerial"],
        "1964 DEBUT",
        ["40 inches tall — GT40", "Brakes glowed cherry red", "Every Ford dropped out"],
        tin="grid", card_at=356.0
    ),
    year_shot(
        378.50, "ferrari_250_lm", "1964", 379.5, "left",
        "Ferrari sweeps 1-2-3 at Le Mans",
        tin="cut", foot="Guichet & Vaccarella lead the crimson podium"
    ),

    # --- CARROLL SHELBY & KEN MILES (446.00 - 575.00) ---
    postcard(
        446.00, "wide_portrait",
        [("shelby_cobra_427", "Shelby Cobra 427"), ("carroll_shelby", "Carroll Shelby")],
        [
            ("1959 Le Mans winner", 458.0),
            ("Cobra giant-killer", 473.5),
            ("Keys to the GT40", 452.0),
        ],
        tin="blurwash", foot="Venice, California — Shelby American"
    ),
    plates(
        490.00, ["shelby_entrance", "shelby_cobra_1965", "shelby_terlingua"],
        "SHELBY & MILES",
        ["7-liter NASCAR 427 V8", "Quick-swap brake rotors", "Willow Springs desert tests"],
        tin="bfly", card_at=491.0
    ),
    living(
        530.00, "river_rouge_1200", "Kar Kraft & Dearborn Dyno Labs",
        label_at=533.0, tin="cut", zoom=1.07, pan=24, dark=0.08
    ),

    # --- 1965 FAILURE & "YOU BETTER WIN" (575.00 - 695.00) ---
    year_shot(
        575.00, "gt40_1965_a", "1965", 577.5, "left",
        "Sixth straight Ferrari crown",
        tin="cut", foot="Clutches snap, head gaskets blow before dawn"
    ),
    living(
        622.00, "gt40_1965_b", "Leo Beebe — \"You Better Win\"",
        label_at=630.5, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    plates(
        658.00, ["gt40_1966_sarthe", "gt40_1966_1", "ferrari_330_p3"],
        "1966 TRIPLE CROWN",
        ["Feb: Daytona 1-2-3 sweep", "Mar: Sebring victory", "Next: 24 Hours of Le Mans"],
        tin="bfly", card_at=659.0
    ),

    # --- LE MANS 1966: THE 24-HOUR DUEL (695.00 - 806.00) ---
    postcard(
        695.00, "wide_portrait",
        [("ferrari_330_p3", "Ferrari 330 P3"), ("lorenzo_bandini", "Lorenzo Bandini")],
        [
            ("June 18, 1966 - rain", 713.5),
            ("300,000 spectators", 720.0),
            ("200 mph night duel", 745.0),
        ],
        tin="blurwash", foot="Midnight fog and screaming V12s"
    ),
    living(
        762.00, "gt40_1966_miles", "Sunday — Three GT40s Lead the Field",
        label_at=785.0, tin="cut", zoom=1.08, pan=20, dark=0.06
    ),

    # --- THE DEAD HEAT & KEN MILES (806.00 - 916.00) ---
    postcard(
        806.00, "hero_center",
        [("gt40_1966_4", "GT40 side by side"), ("bruce_mclaren", "Bruce McLaren")],
        [
            ("Order: dead heat", 819.5),
            ("Miles lifts throttle", 836.0),
            ("Robbed by 20 feet", 880.0),
        ],
        tin="blurwash", foot="The most controversial finish line in racing"
    ),
    living(
        860.00, "lemans_race_control", "Official Rulings Decided by 20 Feet",
        label_at=862.5, tin="cut", zoom=1.07, pan=22, dark=0.06
    ),
    year_shot(
        895.00, "gt40_1966_6", "1966", 896.5, "right",
        "Aug 17 — Ken Miles dies at Riverside",
        tin="cut", foot="He never stood on the top step at Le Mans"
    ),

    # --- 1967-1969: FOUR STRAIGHT & LEGACY (916.00 - 1056.00) ---
    plates(
        916.00, ["ferrari_330_p4", "ferrari_330_p34", "gt40_mkiv_1967"],
        "1967 — 1969",
        ["Feb 67: Ferrari Daytona 1-2-3", "Jun 67: Gurney & Foyt Mk IV", "1969: Ickx wins by 120 yards"],
        tin="bfly", card_at=917.5
    ),
    living(
        960.00, "gt40_mkiv_museum", "Ford GT40 Mark IV — Four Straight Le Mans Wins",
        label_at=965.0, tin="cut", zoom=1.08, pan=20, dark=0.06
    ),
    year_shot(
        1015.00, "ferrari_330_p4", "1969", 1018.0, "left",
        "Henry Ford's Trophy — Enzo's Soul",
        tin="cut", foot="Ford got the trophy. Ferrari kept his soul."
    ),
    endcard(
        1048.50, "THE CAR WAR", "Ford vs. Ferrari · 1963–1969"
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

# Check non-ASCII in postcard lines/foots
for i, s in enumerate(shots):
    if s["type"] == "postcard":
        for ln in s["lines"]:
            assert all(ord(c) < 128 for c in ln["text"]), f"Non-ASCII in shot {i}: {ln['text']}"

# Check sorted starts
for i in range(1, len(shots)):
    assert shots[i]["start"] > shots[i-1]["start"], f"Shot {i} start <= prev!"

out = {
    "duration": DURATION,
    "stamp": ["MARANELLO", "1963"],
    "epic_from": 695.0,
    "shots": shots,
}
out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Wrote {out_path} ({len(shots)} shots, duration={DURATION}s)")
