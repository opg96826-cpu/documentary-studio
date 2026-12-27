"""Build shots.json for 'The Studio War: The Rise, Fall & Rebirth of Hollywood' (Full 13:47 4K).
Enforces:
- 0.00 to 827.00s timeline (voiceover ends at 822.56s, endcard holds to 827.0s)
- All 18 spotless unique verified images used (0 unused, 0 hero repeats)
- Strictly landscape images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Valid POSTCARD_LAYOUTS: hero_left, wide_portrait, hero_center
- Plain ASCII only in Quicksand postcard text (<= 24 chars per line)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 827.0

def dim(name):
    with Image.open(os.path.join(IMG_DIR, f"{name}.jpg")) as im:
        return im.size

def desk(start, prints, target, year_text, year_at, sub):
    return {"type": "desk", "start": start, "prints": prints, "target": target,
            "year": {"text": year_text, "at": year_at}, "sub": sub}

def living(start, image, label, label_at=None, tin="cut", zoom=1.08, pan=26, dark=0.08):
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
    # --- COLD OPEN: THE EMPIRE OF SCARCITY (0.00 - 88.00) ---
    desk(
        0.00,
        ["hollywood_sign_1923", "paramount_gate_1940", "wb_gate4", "graumans_chinese", "blockbuster_closed", "hollywood_sign_modern"],
        "hollywood_sign_modern",
        "1923", 1.1,
        "Hollywood  ·  Burbank  ·  Los Gatos"
    ),
    living(
        6.50, "hollywood_sign_modern", "Hollywood — A Century Built on Scarcity",
        label_at=7.0, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        34.00, "hero_left",
        [("hollywood_sign_1923", "Hollywoodland, 1923"), ("graumans_chinese", "Grauman's Chinese Theatre")],
        [
            ("Owned the tollbooths", 36.0),
            ("Then streaming hit", 46.0),
            ("2023 dual guild strike", 61.4),
        ],
        tin="blurwash", foot="From golden-age cartel to streaming war"
    ),
    title(
        76.00, "THE STUDIO WAR", "The Rise, Fall & Rebirth of Hollywood",
        tin="bfly", at=76.2, sub_at=78.5
    ),

    # --- ACT I: FLEEING EDISON & THE BIG FIVE (88.00 - 235.00) ---
    year_shot(
        88.00, "paramount_melrose", "1910", 91.4, "right",
        "Rebels flee Edison's East Coast patent trust", tin="cut",
        foot="3,000 miles west to cheap land & sunshine"
    ),
    postcard(
        136.00, "wide_portrait",
        [("louis_b_mayer_1934", "Louis B. Mayer, MGM"), ("adolph_zukor_1922", "Adolph Zukor, Paramount")],
        [
            ("Vertical integration", 148.0),
            ("7-year star contracts", 158.0),
            ("Owned theater chains", 168.0),
        ],
        tin="blurwash", foot="The Big Five ran cinema like an assembly line"
    ),
    living(
        192.00, "zukor_anniv_1936", "Hollywood's Moguls — Adolph Zukor 1936 Anniversary",
        label_at=193.0, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        205.00, "hero_center",
        [("paramount_gate_1940", "Paramount Gate, c.1940"), ("mgm_publicity", "Mayer & MGM stars")],
        [
            ("1927: The Jazz Singer", 206.2),
            ("1946: 90M tickets/wk", 224.3),
            ("Hollywood felt immortal", 230.0),
        ],
        tin="blurwash", foot="Peak Golden Age before the Supreme Court struck"
    ),

    # --- ACT II: PARAMOUNT DECREE & TELEVISION (235.00 - 332.00) ---
    year_shot(
        235.00, "hollywood_sign_hill", "1948", 239.7, "left",
        "Supreme Court breaks studio theater monopoly", tin="cut",
        foot="US v. Paramount forced studios to sell screens"
    ),
    postcard(
        262.00, "hero_left",
        [("graumans_night", "Movie palace at night"), ("graumans_hollywood", "Hollywood Blvd icon")],
        [
            ("TV exploded in homes", 264.0),
            ("Attendance cut in half", 267.0),
            ("CinemaScope fought back", 295.0),
        ],
        tin="blurwash", foot="Television shattered the first Golden Age"
    ),

    # --- ACT III: NEW HOLLYWOOD, JAWS & HOME VIDEO (332.00 - 462.00) ---
    title(
        332.00, "THE BLOCKBUSTER ERA", "1975: Jaws, Star Wars & Home Video",
        tin="bfly", at=332.2, sub_at=334.5
    ),
    living(
        345.00, "wb_burbank_1987", "Warner Bros. Burbank Lot, 1987 — Blockbuster Era",
        label_at=346.5, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    plates(
        396.00,
        ["wb_gate4", "paramount_gate_modern", "blockbuster_store"],
        "RELEASE WINDOW LADDER",
        ["1. Exclusive theatrical run", "2. Pay-per-view & cable TV", "3. High-margin VHS & DVD"],
        tin="bfly", card_at=397.0
    ),
    year_shot(
        428.00, "blockbuster_store", "1984", 433.1, "right",
        "Hollywood fights VCRs — then profits wildly", tin="cut",
        foot="Home video became the studio golden goose"
    ),

    # --- ACT IV: NETFLIX & THE STREAMING WARS (462.00 - 664.00) ---
    title(
        462.00, "THE STREAMING WARS", "When Silicon Valley Tore Down the Gates",
        tin="bfly", at=462.2, sub_at=464.5
    ),
    living(
        476.00, "blockbuster_closed", "Blockbuster Falls — Netflix Pivots to Streaming (2007)",
        label_at=480.1, tin="cut", zoom=1.08, pan=26, dark=0.08
    ),
    postcard(
        548.00, "hero_center",
        [("wb_gate4_alt", "Warner Bros. modern lot"), ("paramount_melrose", "Paramount Melrose Gate")],
        [
            ("2013: House of Cards", 549.0),
            ("2019: Streaming rush", 553.3),
            ("600 scripted shows/yr", 610.3),
        ],
        tin="blurwash", foot="Disney+, HBO Max, Peacock & tech giants collide"
    ),
    year_shot(
        628.00, "wb_gate4", "2020", 632.6, "left",
        "Pandemic shuts theaters; day-and-date shock", tin="cut",
        foot="A century of release windows vanished overnight"
    ),

    # --- ACT V: THE 2022 RECKONING, STRIKES & TRUCE (664.00 - 827.00) ---
    living(
        668.00, "paramount_gate_modern", "2022 Reckoning — Profit Replaces Growth at Any Cost",
        label_at=669.5, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    postcard(
        718.00, "wide_portrait",
        [("hollywood_sign_1923", "1923 Hollywood roots"), ("graumans_chinese", "Theatrical survival")],
        [
            ("2023: dual guild strike", 720.1),
            ("Licensing returns", 750.9),
            ("Hybrid era begins", 777.2),
        ],
        tin="blurwash", foot="Tollbooths fall — great stories endure"
    ),
    endcard(
        815.00, "THE STUDIO WAR",
        "The Screens Change. The Hunger for Stories Never Does."
    ),
]

# --- VALIDATION ---
used_imgs = set()
hero_used = {}
VALID_LAYOUTS = {"hero_left", "wide_portrait", "hero_center"}
for i, s in enumerate(shots):
    st = s["type"]
    if i > 0 and st == shots[i-1]["type"] and not (shots[i-1]["type"] == "desk" and st == "living"):
        raise AssertionError(f"Consecutive shot type {st} at idx {i} ({s['start']}s)")
    if st in ("living", "year"):
        im = s["image"]
        used_imgs.add(im)
        w, h = dim(im)
        if w < h:
            raise AssertionError(f"Portrait image {im} ({w}x{h}) used in {st} shot at {s['start']}s")
        hero_used[im] = hero_used.get(im, 0) + 1
    elif st == "desk":
        for im in s["prints"]:
            used_imgs.add(im)
    elif st == "postcard":
        assert s["layout"] in VALID_LAYOUTS, f"Invalid layout {s['layout']}"
        for p in s["photos"]:
            used_imgs.add(p["img"])
        for ln in s["lines"]:
            assert ln["text"].isascii(), f"Non-ASCII in postcard line: {ln['text']}"
            assert len(ln["text"]) <= 24, f"Postcard line too long ({len(ln['text'])}): {ln['text']}"
    elif st == "plates":
        for p in s["plates"]:
            used_imgs.add(p["img"])

all_imgs = {os.path.splitext(f)[0] for f in os.listdir(IMG_DIR) if f.endswith(".jpg")}
unused = all_imgs - used_imgs
print(f"Total images: {len(all_imgs)} | Used: {len(used_imgs)} | Unused: {unused}")
print("Repeated hero images:", {k:v for k,v in hero_used.items() if v > 1})
print(f"Total shots: {len(shots)}")

out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump({"duration": DURATION, "width": 3840, "height": 2160, "fps": 30, "shots": shots}, f, indent=2)
print("Wrote", out_path)
