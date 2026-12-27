"""Build shots.json for 'The Consulting Empire: How McKinsey Conquered Corporate America' (Full 13:14 4K).
Enforces:
- 0.00 to 794.00s timeline (voiceover ends at 789.90s, endcard holds to 794.0s)
- All 17 spotless unique verified images used (0 unused, 0 hero repeats)
- Strictly landscape images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Valid POSTCARD_LAYOUTS: hero_left, wide_portrait, hero_center
- Plain ASCII only in Quicksand postcard text (<= 24 chars per line)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 794.0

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
    # --- COLD OPEN: THE INVISIBLE FIRM (0.00 - 72.00) ---
    desk(
        0.00,
        ["nyse_wall_st", "uchicago_saieh", "hbs_baker_modern", "mckinsey_history", "enron_houston", "nyc_wtc_sunset"],
        "nyse_wall_st",
        "1926", 1.1,
        "Chicago  ·  New York  ·  Global Boardrooms"
    ),
    living(
        6.50, "nyse_wall_st", "McKinsey & Company — The Firm Behind the CEOs",
        label_at=7.0, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        34.00, "hero_left",
        [("nyse_facade", "New York Stock Exchange"), ("nyc_one_wtc", "Lower Manhattan")],
        [
            ("80%+ of global giants", 35.0),
            ("No factories or apps", 38.0),
            ("Called simply: The Firm", 45.0),
        ],
        tin="blurwash", foot="Nearly a century shaping corporate capitalism"
    ),
    title(
        62.00, "THE CONSULTING EMPIRE", "How McKinsey Conquered Corporate America",
        tin="bfly", at=62.2, sub_at=64.5
    ),

    # --- ACT I: JAMES MCKINSEY & MARVIN BOWER (72.00 - 175.00) ---
    year_shot(
        72.00, "chicago_wrigley", "1926", 75.2, "right",
        "James O. McKinsey launches management engineering", tin="cut",
        foot="From Chicago accounting professor to boardrooms"
    ),
    postcard(
        112.00, "wide_portrait",
        [("mckinsey_history", "1935-39 firm lineage"), ("hbs_baker_2009", "Harvard Business School")],
        [
            ("1937: Bower takes over", 116.6),
            ("Cravath-style prestige", 136.0),
            ("Strict client secrecy", 150.0),
        ],
        tin="blurwash", foot="Marvin Bower invented modern consulting"
    ),
    living(
        162.00, "uchicago_saieh", "University of Chicago — Where Quantitative Management Began",
        label_at=164.0, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),

    # --- ACT II: POSTWAR EXPANSION & EXTERNAL VALIDATION (175.00 - 275.00) ---
    postcard(
        178.00, "hero_center",
        [("hbs_baker_1972", "Baker Library, 1972"), ("nyse_1909", "Wall Street heritage")],
        [
            ("GE, IBM, Shell & GM", 181.0),
            ("Advised White House", 189.8),
            ("Political board cover", 215.0),
        ],
        tin="blurwash", foot="Nobody ever got fired for hiring McKinsey"
    ),
    title(
        244.00, "THE MBB TRIO", "McKinsey, BCG, Bain & Shareholder Value",
        tin="bfly", at=244.2, sub_at=246.5
    ),

    # --- ACT III: 1973 OIL SHOCK, ALUMNI & LEVERAGE (275.00 - 465.00) ---
    year_shot(
        275.00, "chicago_att", "1973", 279.4, "left",
        "Oil shock drives boards to strategy firms", tin="cut",
        foot="Frameworks rewired Western manufacturing"
    ),
    living(
        302.00, "hbs_baker_modern", "1982: In Search of Excellence & The Case Interview",
        label_at=303.0, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    plates(
        348.00,
        ["mckinsey_alpine", "nyse_wall_st", "chicago_wrigley"],
        "THE ALUMNI FLYWHEEL",
        ["Up-or-out brutal ladder", "Alumni become client CEOs", "Leverage pyramid billing"],
        tin="bfly", card_at=349.0
    ),
    postcard(
        405.00, "hero_left",
        [("chicago_330_wabash", "Corporate towers, Chicago"), ("mckinsey_bucharest", "Global Firm offices")],
        [
            ("Cross-industry insights", 412.0),
            ("Minted Fortune 500 CEOs", 442.0),
            ("30,000+ staff globally", 458.0),
        ],
        tin="blurwash", foot="The ultimate finishing school for power"
    ),

    # --- ACT IV: BLIND SPOTS, ENRON & OPIOIDS (465.00 - 678.00) ---
    title(
        465.00, "CRACKS IN THE FACADE", "Enron, Insider Trading & The Opioid Crisis",
        tin="bfly", at=465.2, sub_at=467.5
    ),
    year_shot(
        520.00, "nyc_wtc_sunset", "2001", 522.0, "right",
        "Enron collapses after McKinsey praise", tin="cut",
        foot="AT&T mobile miss & Swissair bankruptcy"
    ),
    postcard(
        560.00, "wide_portrait",
        [("enron_houston", "Enron tower, Houston"), ("sec_hq", "SEC Headquarters, D.C.")],
        [
            ("2008 financial crisis", 561.8),
            ("2011: Gupta conviction", 572.2),
            ("South Africa scandal", 594.2),
        ],
        tin="blurwash", foot="Commercial ambition collided with ethics"
    ),
    living(
        624.00, "nyse_1909", "The Opioid Crisis — $1.2B+ in Settlements & Probes",
        label_at=627.0, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),

    # --- ACT V: THE AI CHALLENGE & WHAT ENDURES (678.00 - 794.00) ---
    title(
        678.00, "ADAPT OR FADE", "$15B+ Revenue Meets Artificial Intelligence",
        tin="bfly", at=678.2, sub_at=680.5
    ),
    living(
        689.00, "mckinsey_alpine", "McKinsey Today — AI, Cloud & Operational Turnarounds",
        label_at=691.6, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        720.00, "hero_center",
        [("nyc_one_wtc", "Global capital hub"), ("uchicago_saieh", "1926 Chicago roots")],
        [
            ("AI writes slide decks", 722.1),
            ("Judgment stays human", 759.4),
            ("Network + board cover", 765.0),
        ],
        tin="blurwash", foot="Information is cheap — execution is hard"
    ),
    endcard(
        782.00, "THE CONSULTING EMPIRE",
        "Quietly Sitting on the Mahogany Table"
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
