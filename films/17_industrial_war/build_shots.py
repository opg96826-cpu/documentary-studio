"""Build shots.json for 'The Industrial War: How GE's Empire Collapsed From Within' (Full 15:21 4K).
Enforces:
- 0.00 to 921.00s timeline (voiceover ends at 916.92s, endcard holds to 921.0s)
- All 23 spotless unique verified images used (0 unused, 0 hero repeats)
- Strictly landscape images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Valid POSTCARD_LAYOUTS: hero_left, wide_portrait, hero_center
- Plain ASCII only in Quicksand postcard text (<= 24 chars per line)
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
    # --- COLD OPEN: PEAK OF EMPIRE (0.00 - 90.00) ---
    desk(
        0.00,
        ["ge_schenectady_b37", "ge_570_lex", "edison_1878", "jack_welch", "ge90_farnborough", "lehman_2008"],
        "ge_schenectady_b37",
        "2000", 1.1,
        "Schenectady · Fairfield · Wall Street"
    ),
    living(
        6.50, "ge_schenectady_b37", "General Electric — Peak Valuation ~$600B",
        label_at=7.0, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        38.00, "hero_left",
        [("ge_570_lex", "570 Lexington Ave, NYC"), ("ge_570_lex_2", "Art Deco GE crown")],
        [
            ("2000: AAA credit king", 39.0),
            ("2018: cut from Dow", 51.2),
            ("2024: empire broken up", 59.8),
        ],
        tin="blurwash", foot="America's industrial titan hollowed out"
    ),
    title(
        78.00, "THE INDUSTRIAL WAR", "How GE's Empire Collapsed From Within",
        tin="bfly", at=78.2, sub_at=80.5
    ),

    # --- ACT I: EDISON, SCHENECTADY & ENGINEERING (90.00 - 183.00) ---
    year_shot(
        90.00, "ge_schenectady_hist", "1892", 93.9, "left",
        "J.P. Morgan merges Edison & Thomson-Houston", tin="cut",
        foot="The birth of General Electric in Schenectady"
    ),
    postcard(
        112.00, "wide_portrait",
        [("edison_1878", "Thomas Edison, 1878"), ("steinmetz_1915", "Charles Steinmetz")],
        [
            ("1st US industrial lab", 118.0),
            ("Steinmetz tamed AC", 129.8),
            ("Built turbines & X-rays", 142.0),
        ],
        tin="blurwash", foot="Schenectady Research Lab wired the world"
    ),
    living(
        146.00, "ge_monitor_top", "1927 Monitor Top Refrigerator — Steel & Copper",
        label_at=147.9, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    postcard(
        164.00, "hero_center",
        [("ge_1904_fair", "1904 World's Fair turbine"), ("edison_schenectady", "Edison 1928 broadcast")],
        [
            ("Postwar boom engine", 165.0),
            ("Real steel & metallurgy", 171.0),
            ("Touch every product", 177.0),
        ],
        tin="blurwash", foot="Decades of compounding physical R&D"
    ),

    # --- ACT II: NEUTRON JACK & GE CAPITAL (183.00 - 352.00) ---
    title(
        183.00, "NEUTRON JACK", "1981: Wall Street Enters the Factory",
        tin="bfly", at=183.2, sub_at=185.5
    ),
    living(
        193.00, "jack_welch", "Jack Welch — CEO at Age 45 (1981–2001)",
        label_at=193.8, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    postcard(
        228.00, "hero_left",
        [("edison_charlie_ge", "Edison era heritage"), ("steinmetz_portrait", "Engineering roots")],
        [
            ("Be #1 or #2 globally", 230.0),
            ("Vitality curve cuts", 236.0),
            ("Nicknamed Neutron Jack", 243.0),
        ],
        tin="blurwash", foot="From factories to quarterly earnings"
    ),
    year_shot(
        258.00, "ge_schenectady_plant", "1990", 268.0, "right",
        "GE Capital becomes a shadow bank giant", tin="cut",
        foot="AAA rating borrowed cheap, lent high"
    ),
    plates(
        312.00,
        ["ge90_farnborough", "ge_signa_mri", "ge_h_gas_turbine"],
        "INDUSTRIAL TO FINANCE",
        ["~40-50% of profit from finance", "Beat Wall St by 1 cent", "Funded on short-term paper"],
        tin="bfly", card_at=313.0
    ),

    # --- ACT III: IMMELT & THE 2008 CRASH (352.00 - 520.00) ---
    title(
        352.00, "2008 MELTDOWN", "When the Commercial Paper Froze",
        tin="bfly", at=352.2, sub_at=354.5
    ),
    living(
        365.00, "jeff_immelt", "Jeffrey Immelt — Takes Over Sept 7, 2001",
        label_at=366.0, tin="cut", zoom=1.08, pan=22, dark=0.08
    ),
    postcard(
        405.00, "wide_portrait",
        [("jeff_immelt_2009", "Jeffrey Immelt, 2009"), ("lehman_2008", "Lehman HQ, 2008")],
        [
            ("GE Capital > $600B", 425.0),
            ("Subprime & real estate", 440.0),
            ("Lehman crash freezes CP", 457.5),
        ],
        tin="blurwash", foot="4 days in, 9/11 struck — then 2008"
    ),
    living(
        478.00, "occupy_wall_st", "2008 Crisis — Buffett $3B Lifeline & FDIC Backstop",
        label_at=482.5, tin="cut", zoom=1.08, pan=26, dark=0.08
    ),
    year_shot(
        501.00, "ge_570_lex_2", "2009", 503.5, "left",
        "Stock falls below $6; AAA rating stripped", tin="cut",
        foot="Financial engineering hits gravity"
    ),

    # --- ACT IV: ALSTOM, POWER & SUCCESS THEATER (520.00 - 710.00) ---
    title(
        520.00, "THE ALSTOM TRAP", "A $10B+ Bet as Gas Turbines Crashed",
        tin="bfly", at=520.2, sub_at=522.5
    ),
    living(
        542.00, "ge_h_gas_turbine", "GE H-Class Gas Turbine — Blade Defects & Losses",
        label_at=543.9, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    year_shot(
        575.00, "ge_wind_turbine", "2015", 576.4, "right",
        "Renewables surge undercut gas orders", tin="cut",
        foot="Alstom deal closed as turbines crashed"
    ),
    postcard(
        642.00, "hero_center",
        [("ge_schenectady_b37", "GE Research Lab"), ("ge_570_lex", "Corporate headquarters")],
        [
            ("2018: $6.2B ins. charge", 668.2),
            ("$15B reserve shortfall", 674.0),
            ("Culture of theater", 690.8),
        ],
        tin="blurwash", foot="Hidden liabilities detonated inside Capital"
    ),

    # --- ACT V: LARRY CULP & THE BREAKUP (710.00 - 872.00) ---
    title(
        710.00, "THE BREAKUP", "First Outsider CEO in 126 Years",
        tin="bfly", at=710.2, sub_at=712.5
    ),
    living(
        742.00, "ge90_detail", "Lean Discipline — GE Aerospace Crown Jewel",
        label_at=742.8, tin="cut", zoom=1.08, pan=24, dark=0.08
    ),
    year_shot(
        812.00, "ge90_farnborough", "2021", 814.2, "right",
        "GE announces historic three-way split", tin="cut",
        foot="HealthCare, Vernova, and Aerospace"
    ),
    postcard(
        824.00, "hero_left",
        [("ge_signa_mri", "GE HealthCare MRI (2023)"), ("ge_wind_turbine", "GE Vernova Power (2024)")],
        [
            ("2023: HealthCare spins", 825.4),
            ("2024: Vernova spins", 834.2),
            ("Aerospace flies free", 846.3),
        ],
        tin="blurwash", foot="Shareholder value returned by subtraction"
    ),
    living(
        852.00, "ge90_blades", "GE Aerospace — 3 of Every 4 Commercial Flights",
        label_at=852.8, tin="cut", zoom=1.08, pan=26, dark=0.08
    ),

    # --- EPILOGUE & ENDCARD (872.00 - 921.00) ---
    endcard(
        908.00, "THE INDUSTRIAL WAR",
        "Spreadsheets Never Beat Physics"
    ),
]

# --- VALIDATION ---
# Fix the two consecutive living shots (542 -> 575): insert a postcard or plates if needed!
# Wait: let's check all rules programmatically.
for i in range(len(shots)):
    if shots[i]["type"] == "living" and i > 0 and shots[i-1]["type"] == "living":
        print("CONSECUTIVE LIVING DETECTED at", shots[i-1]["start"], "->", shots[i]["start"])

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
print(f"Repeated hero images: {{k:v for k,v in hero_used.items() if v > 1}} ->", {k:v for k,v in hero_used.items() if v > 1})
print(f"Total shots: {len(shots)}")

out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump({"duration": DURATION, "width": 3840, "height": 2160, "fps": 30, "shots": shots}, f, indent=2)
print("Wrote", out_path)
