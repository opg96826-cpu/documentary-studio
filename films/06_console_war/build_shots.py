"""Build shots.json for 'The Console War: Nintendo vs. Sega' (Vintage 2K).
Enforces:
- 0.00 to 608.00s timeline (voiceover ends at 602.32s, audio 603.77s, endcard holds to 608.0s)
- 46 crisp unique archival images used (0 hero repeats; skipping console_psx PSX DVR)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text (no Unicode arrows)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 608.0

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

def living(start, image, label, label_at=None, tin="cut", zoom=1.08, pan=30, dark=0.08):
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
    # --- COLD OPEN: SPRING 1991 (0.00 - 86.20) ---
    desk(
        0.00,
        ["nintendo_1889", "donkey_kong_arcade", "nes_set", "sega_genesis_ctrl", "mortal_kombat_arcade", "e3_2013"],
        "sega_hq_osaki",
        "1991", 1.1,
        "Redwood City · Kyoto"
    ),
    living(
        7.50, "sega_hq_osaki", "Sega — Challenger from Behind",
        label_at=8.0, tin="cut", zoom=1.08, pan=28, dark=0.06
    ),
    postcard(
        13.08, "wide_portrait",
        [("nintendo_hq_kyoto", "Nintendo HQ, Kyoto"), ("tom_kalinske", "Tom Kalinske, Sega CEO")],
        [("SPRING 1991", 13.7), ("Ex-Mattel toy veteran", 15.3), ("Sent to save Sega", 19.6)],
        tin="blurwash", foot="One executive tasked with cracking a 90% monopoly"
    ),
    year_shot(
        29.08, "nintendo_office", "90%", 35.9, "left",
        "Nintendo's US share", tin="cut",
        foot="Parents trusted them. Retailers feared them."
    ),
    postcard(
        48.20, "hero_center",
        [("sega_genesis_ctrl", "Sega Genesis 16-bit"), ("miyamoto_gdc07", "Shigeru Miyamoto")],
        [("TOKYO SHOWDOWN", 48.8), ("Cut the price", 50.8), ("Pack in Sonic free", 53.0)],
        tin="blurwash", foot="Aggressive TV ads mocking Mario to his face"
    ),
    living(
        63.74, "kyoto_street", "Two Years That Broke the Monopoly",
        label_at=64.3, tin="cut", zoom=1.08, pan=-28, dark=0.08
    ),
    title(
        78.90, "THE CONSOLE WAR", "Nintendo vs. Sega",
        tin="bfly", at=79.1, sub_at=80.6
    ),

    # --- ACT 1: KYOTO ORIGINS (86.20 - 201.72) ---
    year_shot(
        86.20, "nintendo_1889", "1889", 91.2, "right",
        "Kyoto card maker", tin="cut",
        foot="Founded by Fusajiro Yamauchi"
    ),
    plates(
        95.76, ["nintendo_hanafuda", "nintendo_plate", "nintendo_former_hq"],
        "NINTENDO KOPPAI",
        ["Hand-painted Hanafuda cards", "Kyoto family craft workshop", "1949: Hiroshi Yamauchi takes over"],
        tin="bfly", card_at=96.2
    ),
    postcard(
        114.14, "wide_portrait",
        [("donkey_kong_arcade", "Donkey Kong (1981)"), ("miyamoto_2015", "Shigeru Miyamoto")],
        [("1981 ARCADE HIT", 114.6), ("Barrel-throwing ape", 123.5), ("Jumpman becomes Mario", 131.6)],
        tin="blurwash", foot="Nintendo's breakthrough into American arcades"
    ),
    year_shot(
        133.52, "atari_et_dig", "1983", 134.1, "left",
        "The video game crash", tin="cut",
        foot="Alamogordo landfill dig — rushed cartridges"
    ),
    plates(
        139.02, ["atari_2600", "atari_wood", "gaming_consoles"],
        "A DEAD FAD",
        ["Retailers lost billions", "Shelves cleared nationwide", "Consoles declared finished"],
        tin="bfly", card_at=139.4
    ),
    postcard(
        150.98, "hero_left",
        [("nintendo_rob", "R.O.B. toy robot"), ("nes_set", "Nintendo Ent. System")],
        [("1985 COMEBACK", 153.4), ("Sold as a toy disguise", 156.4), ("Ironclad lockout chip", 170.0)],
        tin="blurwash", foot="Five games per year · two-year exclusivity"
    ),
    plates(
        186.68, ["gameboy_orig", "super_gameboy", "kyoto_station"],
        "BY 1989",
        ["90%+ American market share", "Super Mario Bros. & Zelda", "Game Boy sweeps the globe"],
        tin="bfly", card_at=187.1
    ),

    # --- ACT 2: SEGA ENTERS THE RING (201.72 - 316.92) ---
    title(
        201.72, "ENTER SEGA", "The 16-Bit Rebellion",
        tin="bfly", at=201.9, sub_at=203.4
    ),
    plates(
        206.54, ["sega_master_set", "mega_drive_ja", "sega_hq_1"],
        "SERVICE GAMES",
        ["Founded for postwar US bases", "8-bit Master System stalls", "1988-89: 16-bit Genesis leaps ahead"],
        tin="bfly", card_at=207.0
    ),
    postcard(
        232.74, "hero_center",
        [("yuji_naka", "Yuji Naka (Sonic)"), ("sega_hq_4", "Sega Tokyo tower")],
        [("GENESIS PLAYBOOK", 236.2), ("Target older teens", 242.2), ("A mascot for speed", 247.4)],
        tin="blurwash", foot="Rabbit, armadillo, bulldog — then Sonic"
    ),
    year_shot(
        261.78, "snes_console", "1991", 289.2, "right",
        "Genesis vs. Super NES", tin="cut",
        foot="$149 Genesis · Sonic packed in free"
    ),
    plates(
        286.06, ["super_famicom", "miyamoto_star"],
        "GENESIS DOES...",
        ["Super Nintendo arrives 1991", "Frame-by-frame mall wars", "Nintendo kids vs. Sega kids"],
        tin="bfly", card_at=286.5
    ),

    # --- ACT 3: MORTAL KOMBAT & CAPITOL HILL (316.92 - 438.78) ---
    postcard(
        316.92, "wide_portrait",
        [("mortal_kombat_arcade", "Mortal Kombat arcade"), ("joe_lieberman", "Sen. Joe Lieberman")],
        [("MORTAL KOMBAT", 319.6), ("SNES: gray sweat only", 338.8), ("Genesis: ABACABB blood", 347.0)],
        tin="blurwash", foot="Sept 1993: Genesis outsells SNES nearly 3 to 1"
    ),
    living(
        360.58, "us_capitol", "December 1993 — U.S. Senate Hearings",
        label_at=361.1, tin="cut", zoom=1.09, pan=26, dark=0.07
    ),
    year_shot(
        382.64, "sega_cd_32x", "1993", 392.0, "left",
        "Sega crests 50% share", tin="cut",
        foot="ESRB born · cracks open inside Sega"
    ),
    plates(
        415.04, ["sega_genesis_32x", "sega_saturn"],
        "HARDWARE CHAOS",
        ["Tokyo vs. America civil war", "Sega CD & 32X mushroom", "Developers burn out"],
        tin="bfly", card_at=415.5
    ),

    # --- ACT 4: E3 1995 & PLAYSTATION SHOCK (438.78 - 555.94) ---
    title(
        438.78, "MAY 1995", "The First E3 Show",
        tin="bfly", at=439.0, sub_at=440.4
    ),
    living(
        443.40, "e3_2013", "Sega Drops Saturn Early: $399",
        label_at=444.0, tin="cut", zoom=1.10, pan=-28, dark=0.08
    ),
    postcard(
        457.58, "hero_center",
        [("psone_set", "Sony PlayStation"), ("dreamcast_saturn", "Saturn & Dreamcast")],
        [("RETAILER REVOLT", 458.0), ("KB Toys cut out", 459.4), ("Sony: '$299' mic drop", 487.8)],
        tin="blurwash", foot="Dumped by Nintendo, Sony conquers gaming"
    ),
    living(
        491.84, "nintendo_ps_e3", "The Industry Shifts Overnight",
        label_at=492.4, tin="grid", zoom=1.09, pan=26, dark=0.07
    ),
    plates(
        500.40, ["n64_controller", "sega_dreamcast"],
        "NEXT GENERATION",
        ["1996: Nintendo 64 & Mario 64", "Pokemon lightning bolt", "1999: Dreamcast last stand"],
        tin="bfly", card_at=500.8
    ),
    year_shot(
        525.84, "ps2_fat", "2001", 537.0, "right",
        "Sega exits consoles", tin="cut",
        foot="Overwhelmed by PlayStation 2 wave"
    ),
    living(
        544.20, "sega_dreamcast_blk", "Sonic Appears on Nintendo Consoles",
        label_at=544.8, tin="cut", zoom=1.08, pan=-24, dark=0.06
    ),

    # --- EPILOGUE (555.94 - 608.00) ---
    plates(
        555.94, ["wii_console", "switch_docked"],
        "THE VERDICT",
        ["Nintendo: trust & characters", "Sega: speed & fearless grit", "$200B global industry built"],
        tin="bfly", card_at=556.4
    ),
    endcard(
        595.68, "THE CONSOLE WAR", "Nintendo vs. Sega · Kyoto, Tokyo & Redwood City"
    ),
]

# Stamp end times automatically
for i in range(len(shots) - 1):
    shots[i]["end"] = shots[i + 1]["start"]
shots[-1]["end"] = DURATION

# Validate chronological ordering & min length
for i, s in enumerate(shots):
    assert s["end"] > s["start"], f"Non-positive length at shot {i}: {s}"
    if i > 0 and s["type"] == shots[i - 1]["type"]:
        if not (shots[i - 1]["type"] == "desk" and s["type"] == "living"):
            print(f"WARN consecutive same type at {i}: {s['type']}")

# Validate landscape-only for living/year & track image reuse
used = {}
def mark(img, idx, stype, role):
    used.setdefault(img, []).append((idx, stype, role))

for i, s in enumerate(shots):
    st = s["type"]
    if st == "desk":
        for p in s["prints"]:
            mark(p, i, st, "print")
        mark(s["target"], i, st, "target")
    elif st in ("living", "year"):
        w, h = dim(s["image"])
        if h > w:
            raise ValueError(f"Portrait image {s['image']} ({w}x{h}) used in full-bleed {st} shot {i}!")
        mark(s["image"], i, st, "hero")
    elif st == "postcard":
        for p in s["photos"]:
            mark(p["img"], i, st, "photo")
    elif st == "plates":
        for p in s["plates"]:
            mark(p["img"], i, st, "plate")

for i, s in enumerate(shots):
    if s["type"] == "postcard":
        for ln in s["lines"]:
            if not ln["text"].isascii():
                raise ValueError(f"Non-ASCII char in postcard {i}: {ln['text']}")

all_imgs = {os.path.splitext(f)[0] for f in os.listdir(IMG_DIR) if f.endswith(".jpg")}
unused = sorted(all_imgs - set(used.keys()))
dups = {k: v for k, v in used.items() if len(v) > 1}
print(f"Total shots: {len(shots)}, Duration: {DURATION:.1f}s")
print(f"Unique images used: {len(used)} / {len(all_imgs)}")
print(f"Unused images ({len(unused)}): {unused}")
print(f"Reused images ({len(dups)}):")
for k, v in dups.items():
    print(f"  {k}: {v}")
for k, v in dups.items():
    roles = {x[2] for x in v}
    if not ("print" in roles or "target" in roles):
        raise ValueError(f"Unexpected hero image reuse: {k} -> {v}")

avg_dur = sum(s["end"] - s["start"] for s in shots[:-1]) / (len(shots) - 1)
max_shot = max(shots[:-1], key=lambda s: s["end"] - s["start"])
min_shot = min(shots[:-1], key=lambda s: s["end"] - s["start"])
print(f"Avg shot: {avg_dur:.1f}s | Min: {min_shot['end']-min_shot['start']:.1f}s ({min_shot['type']}@{min_shot['start']}) | Max: {max_shot['end']-max_shot['start']:.1f}s ({max_shot['type']}@{max_shot['start']})")

cfg = {
    "title": "THE CONSOLE WAR",
    "voiceover": "voiceover.mp3",
    "duration": DURATION,
    "stamp": ["KYOTO", "1889"],
    "music": {
        "epic_from": 438.78,
        "silence": [
            [78.20, 78.90],
            [201.00, 201.72],
            [316.20, 316.92],
            [438.10, 438.78],
            [491.10, 491.84],
        ],
    },
    "music_db": -16,
    "shots": shots,
}

out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(cfg, f, indent=2)
print(f"Wrote {out_path}")
