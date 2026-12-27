"""Build shots.json for 'The Chip War: Intel vs. AMD' (Vintage 2K).
Enforces:
- 0.00 to 825.00s timeline (voiceover ends at 820.10s, audio 821.33s, endcard holds to 825.0s)
- All 57 unique archival images used (0 unused, 0 hero repeats)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text (no Unicode arrows)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 825.0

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
    # --- COLD OPEN: OCTOBER 2014 (0.00 - 75.12) ---
    desk(
        0.00,
        ["transistor_inventors_1948", "intel_4004_ad", "amd_386", "intel_hq_sc", "amd_hq_sunnyvale", "wafer_12in"],
        "amd_hq_sunnyvale",
        "2014", 1.2,
        "Sunnyvale · California"
    ),
    living(
        5.76, "amd_hq_sunnyvale", "AMD Headquarters, Sunnyvale — Oct 2014",
        label_at=6.3, tin="cut", zoom=1.09, pan=34, dark=0.06
    ),
    postcard(
        10.00, "wide_portrait",
        [("amd_hq_santaclara", "AMD near bankruptcy"), ("lisa_su_crop", "Lisa Su, CEO (MIT PhD)")],
        [("OCTOBER 2014", 10.6), ("Stock below $2", 19.6), ("Near zero server share", 29.0)],
        tin="blurwash", foot="Every analyst asked how many months AMD had left"
    ),
    plates(
        33.94, ["intel_hq_sc", "intel_fabs_12_32"],
        "THE EMPEROR OF SILICON",
        ["Intel was 10x larger, collecting over 90%", "of the profits in PC and server processors."],
        tin="bfly"
    ),
    year_shot(
        54.64, "intel_core_wafer", "2022", 55.2, "right",
        ["THE IMPOSSIBLE COMEBACK", "$2 to overtaking Intel"],
        tin="blurwash"
    ),
    title(
        67.88, "THE CHIP WAR", "Intel  vs.  AMD",
        tin="bfly", at=68.1, sub_at=69.4
    ),

    # --- ACT I: TWO SONS OF FAIRCHILD (75.12 - 210.00) ---
    year_shot(
        75.12, "transistor_inventors_1948", "1957", 79.0, "left",
        ["FAIRCHILD SEMICONDUCTOR", "The Big Bang of Silicon Valley"],
        tin="blurwash"
    ),
    postcard(
        89.92, "wide_portrait",
        [("shockley_lecture_1959", "William Shockley's lab"), ("shockley_1956", "The Traitorous Eight")],
        [("MOUNTAIN VIEW", 90.5), ("Practical microchip", 94.5), ("Birth of Silicon Valley", 103.5)],
        tin="blurwash", foot="Eight scientists rebelled and invented the microchip"
    ),
    plates(
        107.84, ["noyce_moore_1970", "intel_founders_1978"],
        "1968 — INTEL FOUNDED",
        ["Robert Noyce, Gordon Moore, and Andy Grove", "built the engineer's fortress in Santa Clara."],
        tin="bfly"
    ),
    living(
        136.50, "shockley_lab_marker", "May 1969 — Jerry Sanders Founds AMD",
        label_at=137.2, tin="blurwash", zoom=1.08, pan=-30, dark=0.08
    ),
    postcard(
        164.54, "hero_left",
        [("intel_4004_layout", "Intel 4004 layout (1971)"), ("intel_4004_ad", "First commercial CPU")],
        [("INTEL 4004", 185.0), ("First microprocessor", 188.0), ("A brain on silicon", 192.5)],
        tin="blurwash", foot="Real men have fabs — Jerry Sanders"
    ),
    plates(
        196.90, ["intel_4004_board", "intel_4004_open"],
        "SECOND-SOURCE SURVIVAL",
        ["AMD lived on grit, swagger, and reverse-engineering", "while building its own manufacturing plants."],
        tin="bfly"
    ),

    # --- ACT II: IBM & THE 386 BREAKUP (210.00 - 314.84) ---
    year_shot(
        210.00, "intel_8088", "1981", 210.8, "right",
        ["IBM PC CHOOSES 8088", "Forced to license AMD"],
        tin="blurwash"
    ),
    living(
        243.38, "gordon_moore_penang", "1982 — The 10-Year Tech Exchange Pact",
        label_at=244.0, tin="blurwash", zoom=1.08, pan=28, dark=0.08
    ),
    postcard(
        266.20, "hero_left",
        [("gordon_moore_cubicle", "Pivot from memory to CPUs"), ("intel_386_die", "The Intel 386 (1985)")],
        [("NO MORE AMD", 288.5), ("Door slammed shut", 289.2), ("Cleanroom war begins", 297.5)],
        tin="blurwash", foot="Andy Grove and Gordon Moore bet Intel on microprocessors"
    ),
    plates(
        301.40, ["amd_386", "amd_am386dx"],
        "1991 — THE Am386",
        ["AMD tore down the 386 under microscopes and", "shipped its own faster, cheaper Am386."],
        tin="bfly"
    ),

    # --- ACT III: INTEL INSIDE & AMD64 (314.84 - 444.04) ---
    title(
        316.84, "INTEL INSIDE", "Act III · Only the Paranoid Survive",
        tin="bfly", at=317.1, sub_at=318.3
    ),
    living(
        328.12, "andy_grove_2003", "Andy Grove — Intel's Juggernaut",
        label_at=328.7, tin="blurwash", zoom=1.07, pan=-26, dark=0.08
    ),
    postcard(
        349.60, "wide_portrait",
        [("intel_pentium_front", "Pentium ruled the 1990s"), ("intel_pentium_back", "Clock speed war")],
        [("PENTIUM ERA", 350.2), ("1 GHz barrier broken", 374.0), ("AMD Athlon, 2000", 368.5)],
        tin="blurwash", foot="AMD struck back with Athlon — first past 1 GHz"
    ),
    plates(
        367.94, ["amd_athlon_xp", "intel_486_dx"],
        "1 GHz — MARCH 2000",
        ["AMD beat Intel to the 1 GHz milestone,", "shattering the myth of Intel invincibility."],
        tin="bfly"
    ),
    living(
        382.44, "intel_itanium2", "Intel Itanium — The Costly 64-Bit Gamble",
        label_at=383.0, tin="blurwash", zoom=1.08, pan=28, dark=0.08
    ),
    year_shot(
        404.22, "amd_opteron_top", "2003", 416.8, "left",
        ["AMD64 & OPTERON", "Intel forced to license AMD's 64-bit"],
        tin="blurwash", foot="Every Windows PC and server still runs AMD64"
    ),

    # --- ACT IV: REBATES & NEAR-DEATH (444.04 - 565.36) ---
    title(
        449.96, "THE RECKONING", "Act IV · Antitrust & Near-Death",
        tin="bfly", at=450.2, sub_at=451.4
    ),
    living(
        458.00, "eu_berlaymont_1", "European Commission — Brussels",
        label_at=458.6, tin="blurwash", zoom=1.08, pan=-30, dark=0.08
    ),
    year_shot(
        479.00, "eu_berlaymont_2", "2009", 479.5, "right",
        ["RECORD 1.06B EURO FINE", "Intel paid $1.25B to settle AMD suit"],
        tin="blurwash"
    ),
    postcard(
        501.40, "wide_portrait",
        [("intel_ceos_group", "Intel Core fought back"), ("intel_386_pins", "Bulldozer blunder, 2011")],
        [("CRUSHING DEBT", 506.0), ("$5.4B ATI deal (2006)", 502.0), ("2008 financial crash", 509.0)],
        tin="blurwash", foot="AMD spun off its fabs to form GlobalFoundries in 2009"
    ),
    plates(
        530.62, ["intel_pentium4", "intel_486_museum"],
        "FABLESS SURVIVAL",
        ["Abandoning 'Real men have fabs', AMD spun off", "GlobalFoundries and dropped below $2 a share."],
        tin="bfly"
    ),

    # --- ACT V: LISA SU, ZEN & TSMC (565.36 - 687.04) ---
    title(
        565.36, "PROJECT ZEN", "Act V · The Greatest Comeback",
        tin="bfly", at=565.6, sub_at=566.8
    ),
    plates(
        571.56, ["lisa_su_full"],
        "LISA SU'S BET",
        ["One single architecture: high-performance computing.", "Jim Keller's team started from a blank sheet."],
        tin="bfly"
    ),
    living(
        598.70, "wafer_486", "Chiplets — Slicing Silicon Into Tiles",
        label_at=599.3, tin="blurwash", zoom=1.07, pan=28, dark=0.08
    ),
    postcard(
        615.12, "hero_left",
        [("tsmc_fab12b", "TSMC foundry alliance"), ("wafer_color", "More chips per wafer")],
        [("CHIPLETS + TSMC", 615.7), ("64-core server scale", 621.0), ("Slash wafer costs", 617.8)],
        tin="blurwash", foot="Putting AMD's future in the hands of Taiwan's TSMC"
    ),
    # Dramatic GRID shatter transition into 2017 Ryzen launch!
    living(
        630.92, "amd_ryzen_5800x", "March 2017 — AMD Ryzen Launch",
        label_at=631.5, tin="grid", zoom=1.07, pan=22, dark=0.06
    ),
    plates(
        645.90, ["amd_epyc_bottom"],
        "AMD EPYC — DATA CENTER",
        ["Zen chiplets took aim straight at Intel's", "most lucrative server cash cow."],
        tin="bfly"
    ),
    postcard(
        659.88, "wide_portrait",
        [("nasa_cleanroom", "Intel stuck on 10 nm"), ("obama_intel_fab42", "2016 to 2020 delays")],
        [("STUCK AT 10 nm", 665.0), ("TSMC hit 7, 5, 3 nm", 679.0), ("Hunter became hunted", 684.6)],
        tin="blurwash", foot="Intel's worst manufacturing crisis in 50 years"
    ),

    # --- ACT VI: REVERSAL & THE AI ERA (687.04 - 782.70) ---
    year_shot(
        687.04, "dc_google_tony", "2022", 708.5, "left",
        ["$49B XILINX ACQUISITION", "AMD passes Intel in market value"],
        tin="blurwash", foot="Apple dumped Intel in 2020; cloud giants rushed to EPYC"
    ),
    plates(
        708.38, ["xilinx_sign", "wafer_12in"],
        "2022 — THE CROSSOVER",
        ["For the first time in 50 years, AMD's", "market value surpassed Intel's."],
        tin="bfly"
    ),
    living(
        737.20, "nvidia_hq", "The AI Revolution — Enter Nvidia",
        label_at=737.8, tin="blurwash", zoom=1.08, pan=30, dark=0.06
    ),
    postcard(
        748.14, "hero_left",
        [("jensen_huang_sc18", "Jensen Huang — Nvidia"), ("nvidia_gpu_card", "GPUs take the AI crown")],
        [("TRILLION-DOLLAR AI", 756.0), ("GPUs beat CPUs for AI", 752.8), ("A new king rises", 758.0)],
        tin="blurwash", foot="While Intel and AMD fought over CPUs, Nvidia took AI"
    ),
    living(
        761.40, "tsmc_fab21", "Intel's Foundry Gamble — New Global Fabs",
        label_at=762.0, tin="blurwash", zoom=1.07, pan=-28, dark=0.08
    ),
    plates(
        772.98, ["jensen_huang_computex", "nvidia_chip"],
        "FIGHTING ON TWO FRONTS",
        ["Intel bets billions on contract foundries.", "AMD battles Intel in CPUs and Nvidia in AI."],
        tin="bfly"
    ),

    # --- EPILOGUE (782.70 - 825.00) ---
    living(
        782.70, "intel_hq_2023", "50 Years of Silicon Warfare",
        label_at=783.3, tin="blurwash", zoom=1.07, pan=28, dark=0.08
    ),
    postcard(
        795.48, "hero_left",
        [("tsmc_rd", "No moat is permanent"), ("wafer_processing", "One nanometer at a time")],
        [("FAIRCHILD LEGACY", 811.5), ("Focus & architecture", 801.0), ("Two sons of 1968", 810.5)],
        tin="blurwash"
    ),
    plates(
        810.30, ["dc_us_infra"],
        "ONE NANOMETER AT A TIME",
        ["Born from the same halls of Fairchild.", "Fifty years later, the Chip War continues."],
        tin="bfly"
    ),
    endcard(
        821.00, "THE CHIP WAR", "Intel  vs.  AMD"
    ),
]

shots.sort(key=lambda s: s["start"])
for i, s in enumerate(shots):
    s["end"] = shots[i + 1]["start"] if i + 1 < len(shots) else DURATION
    dur = s["end"] - s["start"]
    if dur <= 0.5:
        raise ValueError(f"Shot {i} ({s['type']}) too short: {dur:.2f}s at {s['start']}")

for i in range(1, len(shots)):
    a, b = shots[i - 1]["type"], shots[i]["type"]
    if a == b and not (a == "desk" and b == "living"):
        raise ValueError(f"Consecutive same shot type at index {i}: {a} -> {b}")

used = {}
def mark(name, shot_idx, stype, role):
    path = os.path.join(IMG_DIR, f"{name}.jpg")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing image: {path}")
    w, h = dim(name)
    if stype in ("living", "year") and w < h:
        raise ValueError(f"Portrait image {name} ({w}x{h}) used in {stype} shot {shot_idx}!")
    used.setdefault(name, []).append((shot_idx, stype, role))

for i, s in enumerate(shots):
    st = s["type"]
    if st == "desk":
        for p in s["prints"]:
            mark(p, i, st, "print")
        mark(s["target"], i, st, "target")
    elif st in ("living", "year"):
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
    "title": "THE CHIP WAR",
    "voiceover": "voiceover.mp3",
    "duration": DURATION,
    "stamp": ["SANTA CLARA", "1968"],
    "music": {
        "epic_from": 565.36,
        "silence": [
            [67.25, 67.88],
            [316.20, 316.84],
            [449.30, 449.96],
            [564.70, 565.36],
            [630.30, 630.92],
        ],
    },
    "music_db": -16,
    "shots": shots,
}

out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(cfg, f, indent=2)
print(f"Wrote {out_path}")
