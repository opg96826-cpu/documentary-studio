#!/usr/bin/env python3
"""Build vintage_shots.json for 'Who's Really Paying for AI?' (Vintage Documentary 2K).
Strict unique image enforcement, strict type alternation, strict orientation checks."""
import json, os
from collections import Counter
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
DIMS = {}
for fn in os.listdir(os.path.join(PROJ, "img")):
    if fn.endswith(".jpg"):
        with Image.open(os.path.join(PROJ, "img", fn)) as im:
            DIMS[os.path.splitext(fn)[0]] = im.size

DURATION = 788.0

shots = [
    # ==================== HOOK (0.00 - 53.50) ====================
    {"type": "desk", "start": 0.00,
     "prints": ["nyse_floor_highsmith", "rack_nersc", "dollar_100_1914", "nvidia_aerial", "tower_crane", "dc_google_dalles"],
     "target": "nvidia_hq",
     "year": {"text": "2026", "at": 1.3, "info": ["$118 BILLION PROMISE", "Who is really paying for AI?"]}},
    {"type": "living", "start": 5.94, "in": "cut", "image": "nvidia_hq",
     "label": "Nvidia Headquarters, Santa Clara", "label_at": 6.4,
     "smoke": [], "zoom": 1.08, "pan": 36, "dark": 0.06, "mode": "bw", "ambience": "wind"},
    {"type": "postcard", "start": 10.52, "in": "blurwash", "layout": "hero_left",
     "photos": [{"img": "nvidia_sign", "label": "Nvidia Campus"}, {"img": "dollar_100_1915", "label": "$118B backstop"}],
     "lines": [{"text": ["Up to $118 billion"], "at": 11.2}, {"text": ["standing behind bills."], "at": 12.8}],
     "fg_text": "strange promise"},
    {"type": "title", "start": 17.44, "in": "bfly",
     "title": "WHO'S PAYING FOR AI?", "sub": "the circular money machine",
     "at": 17.6, "sub_at": 19.6},
    {"type": "living", "start": 25.56, "in": "cut", "image": "wall_st_strand",
     "label": "Wall Street, New York", "label_at": 26.1,
     "smoke": [], "zoom": 1.08, "pan": -34, "dark": 0.08, "mode": "sepia", "ambience": "wind"},
    {"type": "postcard", "start": 33.30, "in": "blurwash", "layout": "hero_center",
     "photos": [{"img": "rack_duga", "label": "Empty legacy server racks"}],
     "lines": [{"text": ["Cash burn at speed."], "at": 34.5}, {"text": ["A ghost from 1999."], "at": 39.4}]},
    {"type": "living", "start": 45.60, "in": "cut", "image": "nyse_floor_1963",
     "label": "New York Stock Exchange floor", "label_at": 46.1,
     "smoke": [], "zoom": 1.08, "pan": 30, "dark": 0.06, "mode": "bw", "ambience": "wind"},

    # ==================== TWO BILLION DOLLARS A DAY (53.50 - 164.20) ====================
    {"type": "title", "start": 53.50, "in": "bfly",
     "title": "TWO BILLION A DAY", "sub": "what AI really costs",
     "at": 53.7, "sub_at": 56.0},
    {"type": "living", "start": 68.64, "in": "cut", "image": "dc_google_tony",
     "label": "Hyperscale data center, Oregon", "label_at": 69.2,
     "smoke": [], "zoom": 1.08, "pan": 38, "dark": 0.04, "mode": "bw", "ambience": "wind"},
    {"type": "postcard", "start": 73.84, "in": "blurwash", "layout": "hero_left",
     "photos": [{"img": "dc_roof_cooling", "label": "Cooling towers & generators"}, {"img": "dc_us_infra", "label": "U.S. data center map"}],
     "lines": [{"text": ["Thousands of chips."], "at": 74.6}, {"text": ["Constant cooling."], "at": 79.4}]},
    {"type": "living", "start": 85.28, "in": "cut", "image": "amazon_plaza",
     "label": "Amazon Campus, Seattle", "label_at": 85.8,
     "smoke": [], "zoom": 1.08, "pan": -34, "dark": 0.04, "mode": "sepia", "ambience": "wind"},
    {"type": "plates", "start": 94.00, "in": "bfly",
     "plates": [{"img": "amazon_spheres"}, {"img": "meta_hq", "ring_at": 98.5}],
     "card": {"head": "$730 BILLION THIS YEAR", "at": 94.4,
              "lines": ["Amazon, Alphabet, Microsoft, and Meta", "spending roughly $2 billion every single day."]}},
    {"type": "living", "start": 106.06, "in": "cut", "image": "dc_google_const",
     "label": "Data center under construction", "label_at": 106.6,
     "smoke": [], "zoom": 1.09, "pan": 34, "dark": 0.05, "mode": "bw", "ambience": "wind"},
    {"type": "postcard", "start": 118.20, "in": "blurwash", "layout": "wide_portrait",
     "photos": [{"img": "pittsburgh_furnace_1880", "label": "Heavy industry, 1880"}, {"img": "hoover_concrete", "label": "Pouring concrete"}],
     "lines": [{"text": ["Now behaving like"], "at": 122.2}, {"text": ["heavy oil companies."], "at": 124.2}]},
    {"type": "living", "start": 130.28, "in": "cut", "image": "nvidia_chip",
     "label": "Nvidia GPU silicon die", "label_at": 130.8,
     "smoke": [], "zoom": 1.09, "pan": -30, "dark": 0.04, "mode": "bw", "ambience": "none"},
    {"type": "postcard", "start": 138.08, "in": "blurwash", "layout": "hero_center",
     "photos": [{"img": "nvidia_hq_2005", "label": "Nvidia, Santa Clara"}],
     "lines": [{"text": ["~$116B in 3 months."], "at": 139.0}, {"text": ["75¢ gross profit / $1."], "at": 143.0}]},
    {"type": "living", "start": 148.34, "in": "cut", "image": "steel_wire_1890",
     "label": "Industrial supply chain, 1890", "label_at": 148.9,
     "smoke": [], "zoom": 1.08, "pan": 34, "dark": 0.05, "mode": "sepia", "ambience": "wind"},

    # ==================== THE BAKERY AND THE CAFÉ (164.20 - 270.08) ====================
    {"type": "title", "start": 164.20, "in": "bfly",
     "title": "THE BAKERY & CAFÉ", "sub": "circular financing explained",
     "at": 164.4, "sub_at": 167.8},
    {"type": "living", "start": 173.12, "in": "cut", "image": "cafe_1948",
     "label": "A neighborhood café, 1948", "label_at": 173.7,
     "smoke": [], "zoom": 1.08, "pan": 32, "dark": 0.04, "mode": "bw", "ambience": "none"},
    {"type": "postcard", "start": 185.66, "in": "blurwash", "layout": "hero_left",
     "photos": [{"img": "dollar_100_modern", "label": "Your own money"}],
     "lines": [{"text": ["Winning twice on paper."], "at": 191.6}, {"text": ["Paid with your cash."], "at": 195.0}]},
    {"type": "living", "start": 202.20, "in": "cut", "image": "nyc_1884_broadway",
     "label": "Bustling commerce, c. 1884", "label_at": 202.8,
     "smoke": [], "zoom": 1.08, "pan": -32, "dark": 0.06, "mode": "sepia", "ambience": "wind"},
    {"type": "plates", "start": 216.48, "in": "bfly",
     "plates": [{"img": "dc_amazon_boardman"}, {"img": "dc_google_2020", "ring_at": 225.0}],
     "card": {"head": "ADD NINE ZEROS", "at": 216.9,
              "lines": ["Amazon: up to $50B investment in OpenAI.", "Microsoft: $250B cloud commitment from OpenAI."]}},
    {"type": "living", "start": 247.62, "in": "cut", "image": "fair_dedicatory1",
     "label": "14 circular mega-deals studied", "label_at": 248.2,
     "smoke": [], "zoom": 1.08, "pan": 30, "dark": 0.07, "mode": "bw", "ambience": "wind"},
    {"type": "title", "start": 264.40, "in": "bfly",
     "title": "PROMISED. NOT PAID.", "sub": "$1.4 trillion in future deals",
     "at": 264.8, "sub_at": 266.8},

    # ==================== THE FIELD IN OHIO (270.08 - 364.40) ====================
    {"type": "living", "start": 270.08, "in": "cut", "image": "ohio_farm_aerial",
     "label": "Rural Ohio aerial view", "label_at": 270.6,
     "smoke": [], "zoom": 1.08, "pan": 36, "dark": 0.04, "mode": "sepia", "ambience": "wind"},
    {"type": "postcard", "start": 282.56, "in": "blurwash", "layout": "hero_center",
     "photos": [{"img": "ohio_sawmill", "label": "Ohio industrial land"}, {"img": "cooling_altbach", "label": "Power & cooling"}],
     "lines": [{"text": ["20-year OpenAI lease."], "at": 286.2}, {"text": ["$105B Nvidia backstop."], "at": 290.4}]},
    {"type": "living", "start": 297.70, "in": "cut", "image": "cooling_kalinin",
     "label": "Cooling towers & grid lines", "label_at": 298.3,
     "smoke": [[920, 480, 0.7]], "zoom": 1.08, "pan": -32, "dark": 0.05, "mode": "bw", "ambience": "wind"},
    {"type": "postcard", "start": 311.84, "in": "blurwash", "layout": "hero_left",
     "photos": [{"img": "substation_portal", "label": "High-voltage substation"}],
     "lines": [{"text": ["It is a safety net."], "at": 312.2}, {"text": ["$0 paid so far."], "at": 318.8}]},
    {"type": "living", "start": 324.90, "in": "cut", "image": "pdc_server_room",
     "label": "Server hall infrastructure", "label_at": 325.4,
     "smoke": [], "zoom": 1.08, "pan": 34, "dark": 0.05, "mode": "bw", "ambience": "none"},
    {"type": "postcard", "start": 340.26, "in": "blurwash", "layout": "wide_portrait",
     "photos": [{"img": "fair_elec_int_30", "label": "Historical filings & halls"}, {"img": "rack_001", "label": "Server rack"}],
     "lines": [{"text": ["All in Nvidia's filings."], "at": 342.8}, {"text": ["Can buyers pay alone?"], "at": 361.1}]},

    # ==================== THE COMPANY BURNING BILLIONS (364.40 - 476.30) ====================
    {"type": "title", "start": 364.40, "in": "bfly",
     "title": "BURNING BILLIONS", "sub": "inside OpenAI's reported books",
     "at": 364.6, "sub_at": 368.1},
    {"type": "living", "start": 372.42, "in": "cut", "image": "rack_amravati",
     "label": "Modern server corridor", "label_at": 373.0,
     "smoke": [], "zoom": 1.09, "pan": 36, "dark": 0.06, "mode": "bw", "ambience": "none"},
    {"type": "postcard", "start": 388.22, "in": "blurwash", "layout": "hero_left",
     "photos": [{"img": "steam_boiler_1880", "label": "Burning cash like coal"}],
     "lines": [{"text": ["$35B expected revenue."], "at": 389.0}, {"text": ["~$45B cash burn."], "at": 391.2}]},
    {"type": "living", "start": 397.38, "in": "cut", "image": "nyc_1882_wall_view",
     "label": "Wall Street, New York", "label_at": 398.0,
     "smoke": [], "zoom": 1.08, "pan": -32, "dark": 0.08, "mode": "sepia", "ambience": "wind"},
    {"type": "plates", "start": 413.44, "in": "bfly",
     "plates": [{"img": "vt_xserve_cluster"}, {"img": "fiber_queens", "ring_at": 420.0}],
     "card": {"head": "3× IN 12 MONTHS", "at": 414.0,
              "lines": ["Reported target: $105 billion next year.", "Clouds, lenders, developers & Nvidia bet on it."]}},
    {"type": "living", "start": 433.62, "in": "cut", "image": "ge_aerial_1896",
     "label": "Industrial buildout at scale", "label_at": 434.2,
     "smoke": [], "zoom": 1.08, "pan": 34, "dark": 0.10, "mode": "bw", "ambience": "wind"},
    {"type": "title", "start": 446.30, "in": "bfly",
     "title": "WRONG-WAY RISK", "sub": "both sides fail together",
     "at": 446.6, "sub_at": 456.3},
    {"type": "living", "start": 459.48, "in": "cut", "image": "niagara_adams_ext2",
     "label": "Capital-intensive infrastructure", "label_at": 460.0,
     "smoke": [], "zoom": 1.08, "pan": -30, "dark": 0.12, "mode": "bw", "ambience": "wind"},

    # ==================== WHY NOBODY CAN STOP (476.30 - 570.78) ====================
    {"type": "postcard", "start": 476.30, "in": "blurwash", "layout": "hero_center",
     "photos": [{"img": "buffalo_ellicott", "label": "Corner offices & rivals"}],
     "lines": [{"text": ["Spend too much:"], "at": 499.3}, {"text": ["lose money, or company."], "at": 502.4}]},
    {"type": "living", "start": 508.26, "in": "cut", "image": "menlo_park_lab",
     "label": "The race to build faster", "label_at": 508.8,
     "smoke": [], "zoom": 1.08, "pan": 32, "dark": 0.10, "mode": "bw", "ambience": "wind"},
    {"type": "title", "start": 519.06, "in": "bfly",
     "title": "THE SECOND OPPONENT", "sub": "time & depreciation",
     "at": 519.3, "sub_at": 523.5},
    {"type": "living", "start": 525.04, "in": "cut", "image": "ggb_bw",
     "label": "Golden Gate Bridge — built for generations", "label_at": 525.6,
     "smoke": [], "zoom": 1.08, "pan": 34, "dark": 0.05, "mode": "bw", "ambience": "wind"},
    {"type": "postcard", "start": 531.98, "in": "blurwash", "layout": "hero_left",
     "photos": [{"img": "wafer_color", "label": "Silicon wafer"}, {"img": "wafer_plain", "label": "Monocrystalline wafer"}],
     "lines": [{"text": ["Faster chips arrive."], "at": 532.0}, {"text": ["Old chip value falls."], "at": 536.6}]},
    {"type": "living", "start": 544.36, "in": "cut", "image": "wafer_close",
     "label": "Integrated circuit die close-up", "label_at": 544.9,
     "smoke": [], "zoom": 1.09, "pan": -30, "dark": 0.07, "mode": "sepia", "ambience": "none"},
    {"type": "postcard", "start": 559.24, "in": "blurwash", "layout": "hero_center",
     "photos": [{"img": "wafer_12in", "label": "12-inch wafer"}],
     "lines": [{"text": ["The bill stays."], "at": 566.4}, {"text": ["The tech moves."], "at": 568.4}]},

    # ==================== THE GHOST OF 1999 (570.78 - 701.52) ====================
    {"type": "year", "start": 570.78, "in": "grid", "image": "bell_labs_holmdel",
     "year": {"text": "1999", "at": 577.2, "side": "right",
              "info": ["LUCENT TECHNOLOGIES · 1999", "VENDOR FINANCING & DOT-COM BUST"]},
     "foot": "Bell Labs Holmdel Complex, New Jersey — formerly AT&T & Lucent."},
    {"type": "living", "start": 587.58, "in": "cut", "image": "bell_labs_annex",
     "label": "Bell Labs research annex, NJ", "label_at": 588.1,
     "smoke": [], "zoom": 1.08, "pan": 32, "dark": 0.06, "mode": "bw", "ambience": "wind"},
    {"type": "postcard", "start": 597.80, "in": "blurwash", "layout": "hero_left",
     "photos": [{"img": "fiber_illum", "label": "Optical fiber"}, {"img": "fiber_install", "label": "Telecom fiber rollout"}],
     "lines": [{"text": ["$8.4B financing"], "at": 612.8}, {"text": ["to young buyers."], "at": 614.5}]},
    {"type": "living", "start": 624.66, "in": "cut", "image": "niagara_generators",
     "label": "When the buildout slowed", "label_at": 625.2,
     "smoke": [], "zoom": 1.08, "pan": -32, "dark": 0.14, "mode": "bw", "ambience": "wind"},
    {"type": "title", "start": 634.64, "in": "bfly",
     "title": "THE INTERNET WON", "sub": "but early payers still fell",
     "at": 634.9, "sub_at": 636.9},
    {"type": "living", "start": 652.74, "in": "cut", "image": "msft_redmond_aerial",
     "label": "Microsoft Campus, Redmond", "label_at": 653.3,
     "smoke": [], "zoom": 1.08, "pan": 36, "dark": 0.05, "mode": "sepia", "ambience": "wind"},
    {"type": "postcard", "start": 674.12, "in": "blurwash", "layout": "hero_center",
     "photos": [{"img": "niagara_transformers", "label": "Grid scale vs. safety net"}],
     "lines": [{"text": ["$118B max guarantee."], "at": 686.5}, {"text": ["$53.5B cash & debt."], "at": 690.5}]},

    # ==================== SO WHO IS PAYING? (701.52 - 788.00) ====================
    {"type": "title", "start": 701.52, "in": "bfly",
     "title": "WHO IS PAYING?", "sub": "four groups paying for now",
     "at": 701.7, "sub_at": 703.3},
    {"type": "living", "start": 709.34, "in": "cut", "image": "wall_st_nyse",
     "label": "Wall Street, New York", "label_at": 709.9,
     "smoke": [], "zoom": 1.08, "pan": 34, "dark": 0.08, "mode": "bw", "ambience": "wind"},
    {"type": "postcard", "start": 720.36, "in": "blurwash", "layout": "wide_portrait",
     "photos": [{"img": "wall_st_7236", "label": "Public markets & index funds"}, {"img": "nyse_facade_2015", "label": "NYSE facade"}],
     "lines": [{"text": ["Savings & retirement"], "at": 723.5}, {"text": ["tied to the bet."], "at": 729.0}]},
    {"type": "living", "start": 735.16, "in": "cut", "image": "grid_towers",
     "label": "Powering the grid ahead of demand", "label_at": 735.7,
     "smoke": [], "zoom": 1.08, "pan": -32, "dark": 0.06, "mode": "sepia", "ambience": "wind"},
    {"type": "postcard", "start": 749.94, "in": "blurwash", "layout": "hero_left",
     "photos": [{"img": "grid_tower_auburn", "label": "Transmission lines"}, {"img": "modern_solar", "label": "Energy capacity"}],
     "lines": [{"text": ["Watch one gap:"], "at": 753.8}, {"text": ["earned vs. cost."], "at": 755.8}]},
    {"type": "living", "start": 767.04, "in": "cut", "image": "ev_station",
     "label": "Real machines. Real buildings.", "label_at": 767.5,
     "smoke": [], "zoom": 1.07, "pan": 26, "dark": 0.08, "mode": "bw", "ambience": "none",
     "title": {"text": "BOOM OR BUBBLE?", "at": 774.0},
     "darken_at": 781.5},
    {"type": "endcard", "start": 783.80, "in": "tvoff",
     "title": "BOOM OR BUBBLE?", "sub": "Who's really paying for AI?"},
]

cfg = {
    "title": "Who's Really Paying for AI? (Vintage 2K)",
    "voiceover": "voiceover.mp3",
    "duration": DURATION,
    "stamp": ["WALL ST.", "2026"],
    "music": {
        "epic_from": 446.30,
        "silence": [[16.8, 17.4], [263.8, 264.35], [445.6, 446.25], [570.1, 570.72], [700.9, 701.48]]
    },
    "music_db": 0,
    "shots": shots,
}

# Strict validation
errs = []
seen = {}
for i, s in enumerate(shots):
    e = shots[i+1]["start"] if i+1 < len(shots) else DURATION
    if e <= s["start"]: errs.append(f"shot {i} non-monotonic")
    if i > 0 and s["type"] == shots[i-1]["type"]:
        errs.append(f"consecutive same type {i-1}->{i}: {s['type']}")
    imgs = []
    if s["type"] == "desk": imgs += s.get("prints", []) + [s["target"]]
    elif s["type"] in ("living", "year"):
        imgs.append(s["image"])
        w, h = DIMS[s["image"]]
        if w < h: errs.append(f"portrait in {s['type']} shot {i}: {s['image']} ({w}x{h})")
    elif s["type"] == "postcard": imgs += [p["img"] for p in s["photos"]]
    elif s["type"] == "plates": imgs += [p["img"] for p in s["plates"]]
    for k in imgs:
        if k not in DIMS: errs.append(f"missing {k}")
        if k in seen and not (i == 1 and k == shots[0]["target"]):
            errs.append(f"duplicate {k} in shot {i} (already {seen[k]})")
        seen[k] = i

if errs:
    print("ERRORS:", errs)
    raise SystemExit(1)

out_p = os.path.join(PROJ, "vintage_shots.json")
with open(out_p, "w") as f:
    json.dump(cfg, f, indent=2)
cnt = dict(Counter(s["type"] for s in shots))
print(f"OK! Wrote {out_p}: {len(shots)} shots, unique images used: {len(seen)}/{len(DIMS)}, types={cnt}")
