"""Build shots.json for 'The Space War: NASA vs. Soviet Space Program' (Full 14:20 4K Ultra HD).
Enforces:
- 0.00 to 860.00s timeline (voiceover ends at 855.86s, endcard holds to 860.0s)
- All 32 crisp unique archival images used (0 unused, 0 hero repeats)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text (no Unicode arrows)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 860.0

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
    # --- COLD OPEN: OCTOBER 4, 1957 (0.00 - 67.00) ---
    desk(
        0.00,
        ["sputnik_asm", "gagarin_1961", "jfk_rice_alt", "apollo11_liftoff", "aldrin_apollo11", "apollo11_bootprint"],
        "sputnik_model",
        "1957", 1.1,
        "October 4, 1957"
    ),
    living(
        6.50, "sputnik_model", "Beep. Beep. Beep.",
        label_at=13.5, tin="cut", zoom=1.10, pan=24, dark=0.10
    ),
    postcard(
        19.00, "hero_left",
        [("sputnik_1", "Sputnik 1 (1957)")],
        [
            ("184-lb aluminum sphere", 24.0),
            ("18,000 mph in orbit", 30.0),
            ("First artificial satellite", 42.0),
        ],
        tin="blurwash", foot="USSR · October 4, 1957"
    ),
    year_shot(
        48.00, "sputnik_replica", "1957", 49.0, "right",
        "The starting gun of the Space Race",
        tin="cut"
    ),
    title(
        59.50, "THE SPACE WAR", "NASA vs. Soviet Space Program",
        tin="bfly", at=59.8, sub_at=61.5
    ),

    # --- KOROLEV VS. VON BRAUN (67.00 - 205.00) ---
    living(
        67.00, "korolev_cockpit", "Sergei Korolev — The Chief Designer",
        label_at=77.5, tin="cut", zoom=1.08, pan=26, dark=0.08
    ),
    postcard(
        92.00, "hero_center",
        [("vostok_rocket", "R-7 / Vostok Rocket"), ("von_braun_1960", "Wernher von Braun")],
        [
            ("Korolev: Gulag to R-7", 100.0),
            ("State secret until 1966", 120.0),
            ("Von Braun: V-2 to NASA", 143.0),
        ],
        tin="blurwash", foot="Baikonur vs. Huntsville, Alabama"
    ),
    plates(
        172.00, ["von_braun_1970", "laika_replica", "sputnik_1"],
        "OPERATION PAPERCLIP",
        ["German engineers to Huntsville", "Nov 1957: Laika in orbit", "Early Soviet dominance"],
        tin="grid", card_at=173.0
    ),

    # --- VANGUARD, EXPLORER & NASA (205.00 - 286.00) ---
    year_shot(
        205.00, "sputnik_asm", "1958", 255.0, "right",
        "Explorer 1 & the birth of NASA",
        tin="cut", foot="After Vanguard explodes on live TV"
    ),
    living(
        266.00, "soviet_cosmonauts", "Star City — The Cosmonaut Corps",
        label_at=268.0, tin="cut", zoom=1.08, pan=22, dark=0.06
    ),

    # --- GAGARIN, TERESHKOVA & LEONOV (286.00 - 390.00) ---
    postcard(
        286.00, "hero_center",
        [("gagarin_1961", "Yuri Gagarin"), ("gagarin_headline", "Huntsville Times, 1961")],
        [
            ("Apr 12, 1961: Vostok 1", 288.5),
            ("Poyekhali! Let's go!", 310.0),
            ("108 minutes in orbit", 320.0),
        ],
        tin="blurwash", foot="First Human in Space"
    ),
    plates(
        344.00, ["tereshkova_1963", "leonov_stamp", "leonov_suit"],
        "SOVIET FIRSTS",
        ["1963: Valentina Tereshkova", "1965: Alexei Leonov", "First human spacewalk"],
        tin="bfly", card_at=345.0
    ),

    # --- JFK AT RICE UNIVERSITY & SATURN V (390.00 - 554.00) ---
    year_shot(
        390.00, "jfk_rice_podium", "1962", 408.5, "left",
        "September 12 — Rice University",
        tin="cut", foot="We choose to go to the Moon in this decade"
    ),
    living(
        416.00, "jfk_rice_alt", "We Choose to Go to the Moon",
        label_at=420.0, tin="cut", zoom=1.07, pan=24, dark=0.08
    ),
    postcard(
        462.00, "wide_portrait",
        [("jfk_rice_wide", "JFK at Rice Stadium"), ("saturn_v_pad39a", "Saturn V · Pad 39A")],
        [
            ("240,000 mi to Moon", 464.0),
            ("36-story skyscraper", 493.5),
            ("7.5M lbs of thrust", 510.0),
        ],
        tin="blurwash", foot="400,000 workers · $25 billion"
    ),
    plates(
        524.00, ["saturn_v_closeup", "apollo11_launch2", "apollo11_liftoff"],
        "APOLLO 1 TRAGEDY",
        ["Jan 27, 1967 flash fire", "Complete cabin redesign", "Never lose faith in Moon"],
        tin="bfly", card_at=525.0
    ),

    # --- KOROLEV'S DEATH & N1 DISASTER (554.00 - 672.00) ---
    living(
        554.00, "apollo11_mocr_traj", "January 14, 1966 — The Chief Designer Dies",
        label_at=555.5, tin="cut", zoom=1.07, pan=20, dark=0.08
    ),
    postcard(
        595.00, "hero_left",
        [("n1_mockup_1967", "Soviet N1 Moon Rocket")],
        [
            ("30 engines at base", 603.0),
            ("4 tries, 4 explosions", 618.0),
            ("July 3, 1969: Pad lost", 628.7),
        ],
        tin="grid", foot="Baikonur Cosmodrome · 1969"
    ),

    # --- APOLLO 11: LIFTOFF TO MOONWALK (672.00 - 810.00) ---
    living(
        672.00, "apollo11_crew", "Apollo 11 — Armstrong, Collins, Aldrin",
        label_at=689.5, tin="cut", zoom=1.07, pan=22, dark=0.06
    ),
    postcard(
        695.00, "hero_center",
        [("apollo11_launch", "July 16, 1969 Liftoff"), ("apollo11_high_angle", "Saturn V Ignition")],
        [
            ("9:32 AM liftoff", 695.7),
            ("Earth shook for miles", 701.5),
            ("Bound for the Moon", 715.0),
        ],
        tin="blurwash", foot="Kennedy Space Center · Pad 39A"
    ),
    living(
        718.00, "apollo11_eagle_orbit", "Lunar Module Eagle — 1202 Alarm",
        label_at=736.0, tin="cut", zoom=1.08, pan=20, dark=0.04
    ),
    year_shot(
        761.00, "apollo11_mocr_end", "1969", 779.0, "left",
        "The Eagle has landed.",
        tin="cut", foot="Less than 25 seconds of hover fuel left"
    ),
    postcard(
        789.50, "wide_portrait",
        [("aldrin_apollo11", "Buzz Aldrin · Moonwalk"), ("apollo11_bootprint", "One Giant Leap")],
        [
            ("600M watching live", 794.5),
            ("Silent gray dust", 801.5),
            ("One giant leap", 807.5),
        ],
        tin="blurwash", foot="Sea of Tranquility · July 20, 1969"
    ),

    # --- SCOREBOARD & LEGACY (810.00 - 860.00) ---
    plates(
        810.00, ["leonov_suit", "sputnik_1", "apollo11_lm"],
        "THE FINAL SCOREBOARD",
        ["USSR: First satellite, man, EVA", "USA: First on the Moon", "Humanity left its cradle"],
        tin="bfly", card_at=811.0
    ),
    living(
        835.00, "apollo11_lm", "Earth Rising Over the Lunar Horizon",
        label_at=845.0, tin="cut", zoom=1.09, pan=20, dark=0.05
    ),
    endcard(
        853.00, "THE SPACE WAR", "The Sky Is Never the Limit"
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

for i, s in enumerate(shots):
    if s["type"] == "postcard":
        for ln in s["lines"]:
            assert all(ord(c) < 128 for c in ln["text"]), f"Non-ASCII in shot {i}: {ln['text']}"

for i in range(1, len(shots)):
    assert shots[i]["start"] > shots[i-1]["start"], f"Shot {i} start <= prev!"

out = {
    "duration": DURATION,
    "stamp": ["BAIKONUR", "1957"],
    "epic_from": 595.0,
    "shots": shots,
}
out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Wrote {out_path} ({len(shots)} shots, duration={DURATION}s)")
