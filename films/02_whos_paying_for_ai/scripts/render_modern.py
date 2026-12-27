#!/usr/bin/env python3
"""2K (2560x1440, 30 fps) Modern Dark Editorial Motion-Graphics Renderer.
Vox / ColdFusion / Bloomberg Originals aesthetic, driven by modern_shots.json.
Supports CHUNK/CHUNKS env vars for exact 50-runner parallel GitHub Actions rendering.
"""
import json, math, os, shutil, subprocess, sys
import multiprocessing as mp
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 2560, 1440, 30
PROJ = ""
CFG = {}
SHOTS = []
G = {}

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(HERE, "assets", "fonts") + "/"

# Palette
BG0 = (9, 12, 17)
BG1 = (16, 23, 34)
CARD = (20, 27, 39)
CARD_BORDER = (46, 58, 78)
WHITE = (248, 250, 252)
MUTED = (148, 163, 184)
DIM = (71, 85, 105)
ACCENTS = {
    "green": (118, 185, 0),    # Nvidia
    "cyan":  (56, 189, 248),   # Compute / AI
    "amber": (245, 158, 11),   # Capital / Warning
    "red":   (239, 68, 68),    # Cash burn / Crash
    "white": (226, 232, 240),  # Neutral editorial
    "gold":  (234, 179, 8),
}

def acc(name):
    return ACCENTS.get(name, ACCENTS["cyan"])

def ffmpeg_bin():
    f = shutil.which("ffmpeg")
    if f: return f
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

_FCACHE = {}
def font(name, size, wght=None):
    key = (name, size, wght)
    if key not in _FCACHE:
        f = ImageFont.truetype(FD + name, size)
        if wght is not None:
            try: f.set_variation_by_axes([wght])
            except Exception: pass
        _FCACHE[key] = f
    return _FCACHE[key]

def cl(x): return min(max(x, 0.0), 1.0)
def ease(x): x = cl(x); return x * x * (3 - 2 * x)
def eout(x): x = cl(x); return 1 - (1 - x) ** 3
def eout5(x): x = cl(x); return 1 - (1 - x) ** 5
def ein(x): x = cl(x); return x ** 3
def lerp(a, b, t): return a + (b - a) * t
def rgba(c, a=255): return (c[0], c[1], c[2], int(max(0, min(255, a))))

def make_bg(accent_rgb):
    yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32)
    ny = yy / (H / 4.0)
    nx = xx / (W / 4.0)
    # vertical gradient BG0 -> BG1
    arr = np.zeros((H // 4, W // 4, 3), np.float32)
    for k in range(3):
        arr[..., k] = BG0[k] * (1 - ny) + BG1[k] * ny
    # soft radial accent glow upper-right & subtle cool glow lower-left
    g1 = np.exp(-(((nx - 0.78) ** 2) * 2.2 + ((ny - 0.25) ** 2) * 2.8))
    g2 = np.exp(-(((nx - 0.18) ** 2) * 2.6 + ((ny - 0.82) ** 2) * 3.0))
    for k in range(3):
        arr[..., k] += g1 * accent_rgb[k] * 0.11 + g2 * ACCENTS["cyan"][k] * 0.045
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    # subtle dot grid
    d = ImageDraw.Draw(bg)
    step = 64
    for y in range(32, H, step):
        for x in range(32, W, step):
            d.point((x, y), fill=(48, 60, 80))
            d.point((x + 1, y), fill=(36, 46, 62))
    return bg

def get_bg(name):
    if name not in G["bgs"]:
        G["bgs"][name] = make_bg(acc(name))
    return G["bgs"][name]

def load_photo(key):
    if key in G["photos"]:
        return G["photos"][key]
    p = os.path.join(PROJ, "img", key + ".jpg")
    im = Image.open(p).convert("RGB")
    # sleek desaturated editorial grade (preserve crisp contrast, slight cool tint)
    a = np.asarray(im, np.float32) / 255.0
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[..., None]
    a = a * 0.28 + lum * 0.72
    a = np.clip((a - 0.5) * 1.15 + 0.48, 0, 1)
    # slight cool editorial shadow tint
    a[..., 0] *= 0.94; a[..., 1] *= 0.98; a[..., 2] = np.clip(a[..., 2] * 1.05, 0, 1)
    out = Image.fromarray((a * 255).astype(np.uint8))
    G["photos"][key] = out
    return out

def draw_pill(d, x, y, text, color, alpha=255):
    f = font("Montserrat.ttf", 28, 700)
    txt = text.upper()
    tw = f.getlength(txt)
    pw, ph = int(tw + 44), 52
    d.rounded_rectangle([x, y, x + pw, y + ph], radius=26,
                        fill=rgba((color[0] // 5, color[1] // 5, color[2] // 5), alpha * 0.85),
                        outline=rgba(color, alpha * 0.8), width=2)
    d.ellipse([x + 18, y + 19, x + 32, y + 33], fill=rgba(color, alpha))
    d.text((x + 42, y + 26), txt, font=f, fill=rgba(color, alpha), anchor="lm")
    return pw

def draw_chrome(lay, s, t):
    """Subtle top chapter badge + bottom progress bar."""
    d = ImageDraw.Draw(lay)
    chap = s.get("chapter", "")
    color = acc(s.get("accent", "cyan"))
    if chap:
        f = font("Montserrat.ttf", 24, 600)
        d.text((110, 72), chap.upper(), font=f, fill=rgba(MUTED, 190), anchor="lm")
        d.rectangle([110, 96, 174, 100], fill=rgba(color, 210))
    # Subtle brand mark top right
    d.text((W - 110, 72), "WHO'S REALLY PAYING FOR AI?", font=font("Montserrat.ttf", 22, 600),
           fill=rgba(DIM, 170), anchor="rm")
    # Thin bottom progress line
    prog = cl(t / max(1.0, CFG["duration"]))
    d.rectangle([0, H - 6, W, H], fill=(24, 32, 46, 220))
    d.rectangle([0, H - 6, int(W * prog), H], fill=rgba(color, 230))
    # Optional live capex counter corner pill
    if s.get("show_capex_ticker"):
        # $2B/day = $23,148/sec; show elapsed since video start
        spent = t * 23148.15
        txt = f"BIG TECH CAPEX THIS VIDEO:  +${spent / 1e6:,.2f}M"
        f = font("Montserrat.ttf", 22, 700)
        tw = f.getlength(txt)
        bx = W - 110 - int(tw + 44)
        d.rounded_rectangle([bx, H - 96, W - 110, H - 48], radius=10,
                            fill=rgba((18, 24, 36), 220), outline=rgba(ACCENTS["amber"], 170), width=2)
        d.text((bx + 22, H - 72), txt, font=f, fill=rgba(ACCENTS["amber"], 240), anchor="lm")

def wrap_text(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if f.getlength(test) <= max_w:
            cur = test
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def draw_card(d, box, fill=CARD, border=CARD_BORDER, alpha=255, radius=24, width=2):
    d.rounded_rectangle(box, radius=radius, fill=rgba(fill, alpha * 0.92), outline=rgba(border, alpha), width=width)

def draw_arrow_curve(d, p0, p1, ctrl, prog, color, width=8, alpha=255):
    steps = 48
    pts = []
    n = max(2, int(steps * cl(prog)))
    for i in range(n + 1):
        u = (i / steps)
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * ctrl[0] + u ** 2 * p1[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * ctrl[1] + u ** 2 * p1[1]
        pts.append((x, y))
    if len(pts) > 1:
        d.line(pts, fill=rgba(color, alpha), width=width, joint="curve")
    if prog > 0.15 and len(pts) >= 2:
        ex, ey = pts[-1]
        px, py = pts[-2]
        ang = math.atan2(ey - py, ex - px)
        ah = 22
        a1 = (ex - ah * math.cos(ang - 0.45), ey - ah * math.sin(ang - 0.45))
        a2 = (ex - ah * math.cos(ang + 0.45), ey - ah * math.sin(ang + 0.45))
        d.polygon([(ex, ey), a1, a2], fill=rgba(color, alpha))
    return pts

# ======================== SCENE RENDERERS ========================

def r_hero_stat(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    c = acc(s.get("accent", "green"))
    p = eout5(lt / 0.85)
    pc = ease(lt / min(1.4, dur * 0.55))
    # pulsing ring behind stat
    cx, cy = W // 2, H // 2 - 20
    rad = int(310 + 28 * math.sin(lt * 2.1))
    d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], outline=rgba(c, int(42 * p)), width=3)
    rad2 = int(390 + 18 * math.cos(lt * 1.4))
    d.ellipse([cx - rad2, cy - rad2, cx + rad2, cy + rad2], outline=rgba(c, int(22 * p)), width=2)

    if s.get("eyebrow"):
        pf = font("Montserrat.ttf", 28, 700)
        pw_est = int(pf.getlength(s["eyebrow"].upper()) + 44)
        draw_pill(d, cx - pw_est // 2, 270, s["eyebrow"], c, alpha=int(255 * eout(lt / 0.45)))

    # animated number
    prefix = s.get("prefix", "")
    suffix = s.get("suffix", "")
    num = s.get("value", 0)
    dec = s.get("decimals", 0)
    val = num * pc
    num_str = f"{prefix}{val:,.{dec}f}{suffix}" if isinstance(num, (int, float)) else str(num)
    sz = s.get("size", 240)
    f_big = font("Montserrat.ttf", sz, 800)
    while f_big.getlength(num_str) > 2100 and sz > 120:
        sz -= 10
        f_big = font("Montserrat.ttf", sz, 800)
    yo = int(40 * (1 - p))
    d.text((cx, cy - 20 + yo), num_str, font=f_big, fill=rgba(c, 255 * p), anchor="mm")

    if s.get("headline"):
        f_h = font("Montserrat.ttf", 62, 700)
        d.text((cx, cy + 165 + int(25 * (1 - eout((lt - 0.2) / 0.55)))), s["headline"],
               font=f_h, fill=rgba(WHITE, 255 * eout((lt - 0.2) / 0.55)), anchor="mm")
    if s.get("sub"):
        f_s = font("Montserrat.ttf", 36, 500)
        for i, line in enumerate(wrap_text(s["sub"], f_s, 1700)[:2]):
            d.text((cx, cy + 250 + i * 48), line, font=f_s, fill=rgba(MUTED, 230 * eout((lt - 0.35) / 0.55)), anchor="mm")

def r_headline(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    c = acc(s.get("accent", "cyan"))
    p = eout5(lt / 0.65)
    cx, cy = W // 2, H // 2 - 20
    if s.get("eyebrow"):
        draw_pill(d, 180, cy - 250, s["eyebrow"], c, alpha=int(255 * eout(lt / 0.4)))
    f_t = font("Montserrat.ttf", s.get("size", 104), 800)
    lines = wrap_text(s["title"], f_t, 2000)
    total_h = len(lines) * int(s.get("size", 104) * 1.18)
    y0 = cy - total_h // 2 - 10
    for i, ln in enumerate(lines):
        pi = eout5((lt - i * 0.1) / 0.55)
        d.text((180, y0 + i * int(s.get("size", 104) * 1.18) + int(35 * (1 - pi))),
               ln, font=f_t, fill=rgba(WHITE, 255 * pi), anchor="lm")
    # animated accent bar
    bw = int(320 * eout((lt - 0.2) / 0.55))
    by = y0 + total_h + 24
    d.rectangle([180, by, 180 + bw, by + 10], fill=rgba(c, 255))
    if s.get("sub"):
        f_s = font("Montserrat.ttf", 44, 500)
        p2 = eout((lt - 0.35) / 0.55)
        for j, sln in enumerate(wrap_text(s["sub"], f_s, 1800)[:2]):
            d.text((180, by + 62 + j * 58), sln, font=f_s, fill=rgba(MUTED, 235 * p2), anchor="lm")

def r_split_bars(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    c = acc(s.get("accent", "cyan"))
    d.text((160, 205), s["title"], font=font("Montserrat.ttf", 66, 800), fill=rgba(WHITE, 255 * eout(lt / 0.4)), anchor="lm")
    if s.get("sub"):
        d.text((160, 282), s["sub"], font=font("Montserrat.ttf", 34, 500), fill=rgba(MUTED, 235 * eout((lt - 0.15) / 0.45)), anchor="lm")
    bars = s["bars"]
    max_v = max(abs(b["value"]) for b in bars) * 1.08
    n = len(bars)
    chart_x, chart_y, chart_w, chart_h = 180, 390, 2200, 760
    draw_card(d, [chart_x - 30, chart_y - 30, chart_x + chart_w + 30, chart_y + chart_h + 70], alpha=int(255 * eout(lt / 0.35)))
    # horizontal layout
    gap = 48
    bh = min(135, (chart_h - (n - 1) * gap) // n)
    top0 = chart_y + (chart_h - (n * bh + (n - 1) * gap)) // 2
    lbl_w = 540
    bar_x0 = chart_x + lbl_w
    bar_max_w = chart_w - lbl_w - 280
    for i, b in enumerate(bars):
        y = top0 + i * (bh + gap)
        pb = eout5((lt - 0.2 - i * 0.22) / 0.85)
        bc = acc(b.get("color", "cyan"))
        d.text((bar_x0 - 34, y + bh // 2), b["label"], font=font("Montserrat.ttf", 38, 700), fill=rgba(WHITE, 245), anchor="rm")
        # track
        d.rounded_rectangle([bar_x0, y, bar_x0 + bar_max_w, y + bh], radius=14, fill=(30, 41, 59, 170))
        bw = max(12, int(bar_max_w * (abs(b["value"]) / max_v) * pb))
        if b.get("dashed"):
            d.rounded_rectangle([bar_x0, y, bar_x0 + bw, y + bh], radius=14, fill=rgba(bc, 55), outline=rgba(bc, 255), width=4)
        else:
            d.rounded_rectangle([bar_x0, y, bar_x0 + bw, y + bh], radius=14, fill=rgba(bc, 235))
        d.text((bar_x0 + bw + 26, y + bh // 2), b["display"], font=font("Montserrat.ttf", 44, 800),
               fill=rgba(bc, int(255 * pb)), anchor="lm")
    if s.get("foot"):
        d.text((180, chart_y + chart_h + 108), s["foot"], font=font("Montserrat.ttf", 28, 500),
               fill=rgba(DIM, 230), anchor="lm")

def r_flow_loop(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    c = acc(s.get("accent", "amber"))
    d.text((W // 2, 185), s["title"], font=font("Montserrat.ttf", 68, 800), fill=rgba(WHITE, 255 * eout(lt / 0.4)), anchor="mm")
    if s.get("sub"):
        d.text((W // 2, 260), s["sub"], font=font("Montserrat.ttf", 34, 500), fill=rgba(MUTED, 230 * eout((lt - 0.15) / 0.45)), anchor="mm")

    lx, rx, ny = 660, W - 660, 740
    # curved arrows top (investment out) and bottom (revenue back)
    c1 = acc(s.get("top_color", "amber"))
    c2 = acc(s.get("bot_color", "green"))
    p_a1 = ease((lt - 0.35) / 0.8)
    p_a2 = ease((lt - 1.1) / 0.8)
    pts_top = draw_arrow_curve(d, (lx + 240, ny - 105), (rx - 240, ny - 105), (W // 2, 340), p_a1, c1, width=10)
    pts_bot = draw_arrow_curve(d, (rx - 240, ny + 105), (lx + 240, ny + 105), (W // 2, 1140), p_a2, c2, width=10)

    # glowing particles moving continuously along both arcs
    if p_a1 > 0.9:
        for k in range(4):
            u = (lt * 0.45 + k * 0.25) % 1.0
            px = (1 - u) ** 2 * (lx + 240) + 2 * (1 - u) * u * (W // 2) + u ** 2 * (rx - 240)
            py = (1 - u) ** 2 * (ny - 105) + 2 * (1 - u) * u * 340 + u ** 2 * (ny - 105)
            d.ellipse([px - 14, py - 14, px + 14, py + 14], fill=rgba(c1, 255))
    if p_a2 > 0.9:
        for k in range(4):
            u = (lt * 0.45 + k * 0.25) % 1.0
            px = (1 - u) ** 2 * (rx - 240) + 2 * (1 - u) * u * (W // 2) + u ** 2 * (lx + 240)
            py = (1 - u) ** 2 * (ny + 105) + 2 * (1 - u) * u * 1140 + u ** 2 * (ny + 105)
            d.ellipse([px - 14, py - 14, px + 14, py + 14], fill=rgba(c2, 255))

    # Edge labels
    d.rounded_rectangle([W // 2 - 280, 405, W // 2 + 280, 485], radius=16, fill=rgba(CARD, 240), outline=rgba(c1, 220), width=3)
    d.text((W // 2, 445), s["top_label"], font=font("Montserrat.ttf", 34, 800), fill=rgba(c1, int(255 * p_a1)), anchor="mm")
    d.rounded_rectangle([W // 2 - 280, 995, W // 2 + 280, 1075], radius=16, fill=rgba(CARD, 240), outline=rgba(c2, 220), width=3)
    d.text((W // 2, 1035), s["bot_label"], font=font("Montserrat.ttf", 34, 800), fill=rgba(c2, int(255 * p_a2)), anchor="mm")

    # Nodes
    for cx, title, desc, col, dly in (
        (lx, s["left_title"], s["left_sub"], c1, 0.0),
        (rx, s["right_title"], s["right_sub"], c2, 0.2),
    ):
        pn = eout5((lt - dly) / 0.55)
        draw_card(d, [cx - 260, ny - 135, cx + 260, ny + 135], border=col, alpha=int(255 * pn), radius=28, width=4)
        d.text((cx, ny - 30), title, font=font("Montserrat.ttf", 52, 800), fill=rgba(WHITE, 255 * pn), anchor="mm")
        d.text((cx, ny + 48), desc, font=font("Montserrat.ttf", 30, 500), fill=rgba(MUTED, 235 * pn), anchor="mm")

    if s.get("center_note"):
        d.text((W // 2, ny), s["center_note"], font=font("Montserrat.ttf", 36, 800),
               fill=rgba(WHITE, int(220 * eout((lt - 1.6) / 0.5))), anchor="mm")

def r_chain(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    d.text((W // 2, 185), s["title"], font=font("Montserrat.ttf", 66, 800), fill=rgba(WHITE, 255 * eout(lt / 0.4)), anchor="mm")
    if s.get("sub"):
        d.text((W // 2, 258), s["sub"], font=font("Montserrat.ttf", 34, 500), fill=rgba(MUTED, 235 * eout((lt - 0.15) / 0.4)), anchor="mm")
    nodes = s["nodes"]
    xs = [460, W // 2, W - 460]
    ny = 690
    for i, nd in enumerate(nodes[:3]):
        pn = eout5((lt - i * 0.45) / 0.55)
        col = acc(nd.get("color", "cyan"))
        draw_card(d, [xs[i] - 285, ny - 190, xs[i] + 285, ny + 190], border=col, alpha=int(255 * pn), radius=28, width=4)
        draw_pill(d, xs[i] - 115, ny - 150, nd["tag"], col, alpha=int(255 * pn))
        d.text((xs[i], ny - 15), nd["title"], font=font("Montserrat.ttf", 48, 800), fill=rgba(WHITE, 255 * pn), anchor="mm")
        for j, ln in enumerate(wrap_text(nd["sub"], font("Montserrat.ttf", 30, 500), 490)[:2]):
            d.text((xs[i], ny + 65 + j * 42), ln, font=font("Montserrat.ttf", 30, 500), fill=rgba(MUTED, 235 * pn), anchor="mm")
        if i < 2:
            pa = ease((lt - i * 0.45 - 0.35) / 0.45)
            x0, x1 = xs[i] + 292, xs[i + 1] - 292
            d.line([(x0, ny), (x0 + (x1 - x0) * pa, ny)], fill=rgba(col, 240), width=8)
            if pa > 0.7:
                d.polygon([(x1, ny), (x1 - 24, ny - 16), (x1 - 24, ny + 16)], fill=rgba(col, 240))
    # Feedback arc underneath connecting last node back to first
    if s.get("return_label"):
        pr = ease((lt - 1.4) / 0.8)
        draw_arrow_curve(d, (xs[2], ny + 205), (xs[0], ny + 205), (W // 2, 1180), pr, acc("green"), width=8)
        d.text((W // 2, 1095), s["return_label"], font=font("Montserrat.ttf", 34, 800),
               fill=rgba(ACCENTS["green"], int(255 * pr)), anchor="mm")

def r_imf_stack(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    d.text((160, 200), s["title"], font=font("Montserrat.ttf", 66, 800), fill=rgba(WHITE, 255 * eout(lt / 0.4)), anchor="lm")
    d.text((160, 276), s["sub"], font=font("Montserrat.ttf", 34, 500), fill=rgba(MUTED, 235), anchor="lm")
    # Left stack: $300B Equity + $650B Debt = $950B
    # Right tall dashed bar: $1.4T PROMISED (NOT PAID)
    base_y = 1130
    scale = 700 / 1400.0
    p1 = eout5((lt - 0.25) / 0.7)
    p2 = eout5((lt - 0.65) / 0.7)
    p3 = eout5((lt - 1.15) / 0.85)

    h_eq = int(300 * scale * p1)
    h_dt = int(650 * scale * p2)
    h_pr = int(1400 * scale * p3)

    d.rounded_rectangle([420, base_y - h_eq, 980, base_y], radius=12, fill=rgba(ACCENTS["cyan"], 235))
    d.text((700, base_y - h_eq // 2), "$300B  EQUITY", font=font("Montserrat.ttf", 36, 800), fill=rgba(BG0, 255 * p1), anchor="mm")

    d.rounded_rectangle([420, base_y - h_eq - h_dt - 8, 980, base_y - h_eq - 8], radius=12, fill=rgba(ACCENTS["amber"], 235))
    d.text((700, base_y - h_eq - 8 - h_dt // 2), "$650B  DEBT", font=font("Montserrat.ttf", 36, 800), fill=rgba(BG0, 255 * p2), anchor="mm")
    d.text((700, base_y + 52), "CAPITAL COMMITTED ($950B)", font=font("Montserrat.ttf", 30, 700), fill=rgba(MUTED, 240), anchor="mm")

    # arrow
    d.line([(1040, base_y - 260), (1320, base_y - 260)], fill=rgba(WHITE, 200 * p3), width=7)
    d.polygon([(1340, base_y - 260), (1310, base_y - 280), (1310, base_y - 240)], fill=rgba(WHITE, 200 * p3))

    # promised bar
    d.rounded_rectangle([1400, base_y - h_pr, 1980, base_y], radius=14,
                        fill=rgba(ACCENTS["red"], 48), outline=rgba(ACCENTS["red"], 255), width=6)
    d.text((1690, base_y - h_pr // 2 - 28), "$1.4 TRILLION", font=font("Montserrat.ttf", 56, 800), fill=rgba(ACCENTS["red"], 255 * p3), anchor="mm")
    d.text((1690, base_y - h_pr // 2 + 44), "PROMISED — NOT PAID", font=font("Montserrat.ttf", 30, 800), fill=rgba(WHITE, 240 * p3), anchor="mm")
    d.text((1690, base_y + 52), "PROMISED FUTURE BUSINESS", font=font("Montserrat.ttf", 30, 700), fill=rgba(MUTED, 240), anchor="mm")
    d.line([(280, base_y), (2180, base_y)], fill=rgba(CARD_BORDER, 255), width=3)

def r_matrix_2x2(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    d.text((W // 2, 175), s["title"], font=font("Montserrat.ttf", 66, 800), fill=rgba(WHITE, 255 * eout(lt / 0.4)), anchor="mm")
    d.text((W // 2, 248), s["sub"], font=font("Montserrat.ttf", 34, 500), fill=rgba(MUTED, 235), anchor="mm")
    gx0, gy0, cw, ch, gap = 580, 380, 680, 340, 28
    # column headers
    d.text((gx0 + cw // 2, gy0 - 44), "RIVALS SPEND HEAVY", font=font("Montserrat.ttf", 28, 700), fill=rgba(ACCENTS["amber"], 240), anchor="mm")
    d.text((gx0 + cw + gap + cw // 2, gy0 - 44), "RIVALS HOLD BACK", font=font("Montserrat.ttf", 28, 700), fill=rgba(MUTED, 220), anchor="mm")
    # row headers
    d.text((gx0 - 40, gy0 + ch // 2), "YOU\nSPEND", font=font("Montserrat.ttf", 28, 700), fill=rgba(ACCENTS["cyan"], 240), anchor="rm")
    d.text((gx0 - 40, gy0 + ch + gap + ch // 2), "YOU\nHOLD BACK", font=font("Montserrat.ttf", 28, 700), fill=rgba(MUTED, 220), anchor="rm")

    cells = [
        (0, 0, "OVERBUILD TRAP", "Everyone spends billions.\nRisk of massive waste.", ACCENTS["red"], True),
        (1, 0, "MARKET DOMINANCE", "You capture customers,\ndevelopers & the decade.", ACCENTS["green"], False),
        (0, 1, "IRRELEVANCE", "Rivals pull ahead.\nYou may lose the company.", ACCENTS["amber"], False),
        (1, 1, "STAGNATION", "Safe cash, zero edge\nif AI delivers.", DIM, False),
    ]
    for ci, ri, head, body, col, hi in cells:
        p = eout5((lt - (ri * 2 + ci) * 0.18) / 0.5)
        x = gx0 + ci * (cw + gap); y = gy0 + ri * (ch + gap)
        draw_card(d, [x, y, x + cw, y + ch], border=col, fill=(38, 22, 26) if hi else CARD, alpha=int(255 * p), width=5 if hi else 2)
        if hi:
            draw_pill(d, x + 36, y + 32, "WHERE WE ARE", col, alpha=int(255 * p))
        d.text((x + 36, y + (140 if hi else 100)), head, font=font("Montserrat.ttf", 40, 800), fill=rgba(col if hi else WHITE, 255 * p), anchor="lm")
        d.multiline_text((x + 36, y + (196 if hi else 156)), body, font=font("Montserrat.ttf", 30, 500), fill=rgba(MUTED, 235 * p), spacing=12)

def r_line_crash(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    d.text((160, 195), s["title"], font=font("Montserrat.ttf", 66, 800), fill=rgba(WHITE, 255 * eout(lt / 0.4)), anchor="lm")
    d.text((160, 270), s["sub"], font=font("Montserrat.ttf", 34, 500), fill=rgba(MUTED, 235), anchor="lm")
    gx, gy, gw, gh = 260, 390, 2040, 680
    draw_card(d, [gx - 60, gy - 40, gx + gw + 60, gy + gh + 90], alpha=240)
    # grid lines
    for v in (0, 10, 20, 30, 40):
        yy = gy + gh - int(gh * v / 42)
        d.line([(gx, yy), (gx + gw, yy)], fill=(38, 49, 68, 200), width=2)
        d.text((gx - 22, yy), f"${v}B", font=font("Montserrat.ttf", 26, 600), fill=rgba(DIM, 230), anchor="rm")
    # Lucent revenue data points: 1999=$38B -> 2000=$33.8B -> 2001=$21.3B -> 2002=$11.8B
    pts_data = [(1999, 38.0), (2000, 33.8), (2001, 21.3), (2002, 11.8)]
    p = ease((lt - 0.35) / 1.8)
    coords = []
    for i, (yr, val) in enumerate(pts_data):
        x = gx + int(gw * (i / (len(pts_data) - 1)))
        y = gy + gh - int(gh * val / 42)
        coords.append((x, y, yr, val))
        d.text((x, gy + gh + 44), str(yr), font=font("Montserrat.ttf", 32, 700), fill=rgba(MUTED, 240), anchor="mm")
    # animated polyline
    total_segs = len(coords) - 1
    seg_f = p * total_segs
    drawn = [coords[0][:2]]
    for i in range(total_segs):
        if seg_f >= i + 1:
            drawn.append(coords[i + 1][:2])
        elif seg_f > i:
            u = seg_f - i
            drawn.append((lerp(coords[i][0], coords[i + 1][0], u), lerp(coords[i][1], coords[i + 1][1], u)))
    if len(drawn) > 1:
        # area fill under curve
        poly = drawn + [(drawn[-1][0], gy + gh), (drawn[0][0], gy + gh)]
        d.polygon(poly, fill=rgba(ACCENTS["red"], 42))
        d.line(drawn, fill=rgba(ACCENTS["red"], 255), width=10, joint="curve")
    for i, (x, y, yr, val) in enumerate(coords):
        if seg_f >= i - 0.05:
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=rgba(ACCENTS["red"], 255), outline=rgba(WHITE, 255), width=4)
            label_txt = f"${val:.0f}B" if i < 3 else "<$12B"
            d.text((x, y - 44), label_txt, font=font("Montserrat.ttf", 40, 800),
                   fill=rgba(WHITE if i < 3 else ACCENTS["red"], 255), anchor="mm")
    if p > 0.75:
        pb = eout((p - 0.75) / 0.25)
        draw_card(d, [1380, 440, 2240, 590], border=ACCENTS["amber"], fill=(38, 28, 16), alpha=int(255 * pb), width=4)
        d.text((1420, 488), "$8.4B VENDOR FINANCING", font=font("Montserrat.ttf", 34, 800), fill=rgba(ACCENTS["amber"], 255 * pb), anchor="lm")
        d.text((1420, 540), "Committed to young customers by early 2000", font=font("Montserrat.ttf", 26, 500), fill=rgba(MUTED, 235 * pb), anchor="lm")

def r_dual_collapse(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    d.text((160, 195), s["title"], font=font("Montserrat.ttf", 66, 800), fill=rgba(WHITE, 255 * eout(lt / 0.4)), anchor="lm")
    d.text((160, 270), s["sub"], font=font("Montserrat.ttf", 34, 500), fill=rgba(MUTED, 235), anchor="lm")
    gx, gy, gw, gh = 240, 390, 2080, 660
    draw_card(d, [gx - 50, gy - 35, gx + gw + 50, gy + gh + 70], alpha=240)
    p = ease((lt - 0.3) / 2.2)
    n = max(2, int(80 * p))
    pts1, pts2 = [], []
    for i in range(n):
        u = i / 79.0
        # stable climb then sharp synchronized crash after u=0.55
        if u < 0.52:
            v1 = 0.72 + 0.18 * math.sin(u * 2.9)
            v2 = 0.62 + 0.16 * math.sin(u * 2.8)
        else:
            drop = ((u - 0.52) / 0.48) ** 1.45
            v1 = 0.90 * (1 - 0.78 * drop)
            v2 = 0.78 * (1 - 0.80 * drop)
        x = gx + u * gw
        pts1.append((x, gy + gh - v1 * gh))
        pts2.append((x, gy + gh - v2 * gh))
    d.line(pts1, fill=rgba(ACCENTS["amber"], 255), width=9, joint="curve")
    d.line(pts2, fill=rgba(ACCENTS["red"], 255), width=9, joint="curve")
    # legend
    d.rectangle([gx + 40, gy + 26, gx + 96, gy + 38], fill=rgba(ACCENTS["amber"], 255))
    d.text((gx + 114, gy + 32), "CUSTOMER SPENDING", font=font("Montserrat.ttf", 28, 700), fill=rgba(WHITE, 235), anchor="lm")
    d.rectangle([gx + 540, gy + 26, gx + 596, gy + 38], fill=rgba(ACCENTS["red"], 255))
    d.text((gx + 614, gy + 32), "YOUR INVESTMENT VALUE", font=font("Montserrat.ttf", 28, 700), fill=rgba(WHITE, 235), anchor="lm")
    if p > 0.62:
        dx = gx + int(gw * 0.52)
        d.line([(dx, gy), (dx, gy + gh)], fill=rgba(WHITE, 120), width=3)
        d.text((dx + 28, gy + 44), "BOTH SIDES FAIL TOGETHER", font=font("Montserrat.ttf", 34, 800),
               fill=rgba(ACCENTS["red"], 255), anchor="lm")

def r_timeline_deprec(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    d.text((160, 200), s["title"], font=font("Montserrat.ttf", 66, 800), fill=rgba(WHITE, 255 * eout(lt / 0.4)), anchor="lm")
    d.text((160, 276), s["sub"], font=font("Montserrat.ttf", 34, 500), fill=rgba(MUTED, 235), anchor="lm")
    x0, x1 = 220, W - 220
    tw = x1 - x0
    p = ease((lt - 0.25) / 1.4)
    # 20-year data center lease bar
    d.text((x0, 445), "DATA CENTER LEASE  ·  20 YEARS", font=font("Montserrat.ttf", 30, 800), fill=rgba(ACCENTS["amber"], 255), anchor="lm")
    d.rounded_rectangle([x0, 485, x0 + int(tw * p), 595], radius=16, fill=rgba(ACCENTS["amber"], 220))
    d.text((x0 + 36, 540), "YEAR 0 ————— FIXED BILL STAYS FOR 20 YEARS ————— YEAR 20",
           font=font("Montserrat.ttf", 30, 800), fill=rgba(BG0, int(255 * p)), anchor="lm")
    # 5 chip replacement cycles
    d.text((x0, 745), "AI CHIP GENERATIONS  ·  REPLACED EVERY ~3–4 YEARS", font=font("Montserrat.ttf", 30, 800), fill=rgba(ACCENTS["cyan"], 255), anchor="lm")
    n_gen = 5
    gw = (tw - (n_gen - 1) * 18) // n_gen
    for i in range(n_gen):
        pg = eout5((lt - 0.45 - i * 0.22) / 0.55)
        gx = x0 + i * (gw + 18)
        col = ACCENTS["cyan"] if i < 2 else (ACCENTS["red"] if i >= 4 else ACCENTS["cyan"])
        d.rounded_rectangle([gx, 790, gx + gw, 940], radius=16, fill=rgba(CARD, 235), outline=rgba(col, int(255 * pg)), width=4)
        d.text((gx + gw // 2, 845), f"GEN {i + 1}", font=font("Montserrat.ttf", 38, 800), fill=rgba(col, int(255 * pg)), anchor="mm")
        d.text((gx + gw // 2, 902), f"Yr {i * 4}–{(i + 1) * 4}", font=font("Montserrat.ttf", 26, 600), fill=rgba(MUTED, int(235 * pg)), anchor="mm")
    d.text((W // 2, 1110), "THE BILL STAYS.  THE TECHNOLOGY MOVES.",
           font=font("Montserrat.ttf", 52, 800), fill=rgba(WHITE, int(255 * eout((lt - 1.3) / 0.6))), anchor="mm")

def r_four_payers(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    d.text((W // 2, 165), s["title"], font=font("Montserrat.ttf", 66, 800), fill=rgba(WHITE, 255 * eout(lt / 0.4)), anchor="mm")
    rows = s["rows"]
    y0 = 280
    rh = 158
    gap = 28
    for i, r in enumerate(rows):
        pr = eout5((lt - i * 0.55) / 0.55)
        y = y0 + i * (rh + gap)
        col = acc(r["color"])
        draw_card(d, [280, y, W - 280, y + rh], border=col, alpha=int(255 * pr), width=4)
        d.rounded_rectangle([320, y + 34, 412, y + 124], radius=18, fill=rgba(col, int(235 * pr)))
        d.text((366, y + 79), str(i + 1), font=font("Montserrat.ttf", 50, 800), fill=rgba(BG0, int(255 * pr)), anchor="mm")
        d.text((456, y + 58), r["head"], font=font("Montserrat.ttf", 44, 800), fill=rgba(WHITE, int(255 * pr)), anchor="lm")
        d.text((456, y + 108), r["sub"], font=font("Montserrat.ttf", 30, 500), fill=rgba(MUTED, int(235 * pr)), anchor="lm")
    # pulsing customer slot
    if s.get("bottom"):
        pb = eout5((lt - len(rows) * 0.55) / 0.55)
        yb = y0 + len(rows) * (rh + gap) + 12
        draw_card(d, [280, yb, W - 280, yb + 132], border=ACCENTS["red"], fill=(42, 20, 24), alpha=int(255 * pb), width=4)
        d.text((W // 2, yb + 66), s["bottom"], font=font("Montserrat.ttf", 40, 800),
               fill=rgba(ACCENTS["red"], int(255 * pb)), anchor="mm")

def r_gap_chart(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    d.text((W // 2, 180), s["title"], font=font("Montserrat.ttf", 66, 800), fill=rgba(WHITE, 255 * eout(lt / 0.4)), anchor="mm")
    d.text((W // 2, 252), s["sub"], font=font("Montserrat.ttf", 34, 500), fill=rgba(MUTED, 235), anchor="mm")
    gx, gy, gw, gh = 260, 380, 2040, 680
    draw_card(d, [gx - 50, gy - 30, gx + gw + 50, gy + gh + 70], alpha=240)
    p = ease((lt - 0.3) / 1.8)
    n = max(2, int(70 * p))
    cost_pts, earn_pts = [], []
    for i in range(n):
        u = i / 69.0
        cost = 0.58 + 0.25 * u
        earn = 0.16 + 0.42 * (u ** 1.3)
        cost_pts.append((gx + u * gw, gy + gh - cost * gh))
        earn_pts.append((gx + u * gw, gy + gh - earn * gh))
    d.line(cost_pts, fill=rgba(ACCENTS["red"], 255), width=10, joint="curve")
    d.line(earn_pts, fill=rgba(ACCENTS["green"], 255), width=10, joint="curve")
    d.text((gx + 40, gy + 110), "WHAT AI COSTS", font=font("Montserrat.ttf", 32, 800), fill=rgba(ACCENTS["red"], 255), anchor="lm")
    d.text((gx + 40, gy + gh - 90), "WHAT AI EARNS", font=font("Montserrat.ttf", 32, 800), fill=rgba(ACCENTS["green"], 255), anchor="lm")
    if p > 0.7:
        mx = int((cost_pts[-1][0]))
        y_top, y_bot = int(cost_pts[-1][1]), int(earn_pts[-1][1])
        d.line([(mx - 120, y_top), (mx - 120, y_bot)], fill=rgba(ACCENTS["amber"], 255), width=6)
        d.text((mx - 150, (y_top + y_bot) // 2), "THE GAP", font=font("Montserrat.ttf", 40, 800),
               fill=rgba(ACCENTS["amber"], 255), anchor="rm")

def r_photo_editorial(s, t, lt, dur, lay):
    img = load_photo(s["image"])
    c = acc(s.get("accent", "cyan"))
    q = cl(lt / max(0.5, dur))
    # full-bleed subtle Ken Burns darkened background photo
    scale_bg = max(W / img.width, H / img.height) * lerp(1.03, 1.11, ease(q))
    rw, rh = int(img.width * scale_bg), int(img.height * scale_bg)
    ph = img.resize((rw, rh), Image.BICUBIC)
    px = int((rw - W) / 2 + lerp(-25, 25, q))
    py = int((rh - H) / 2)
    crop = ph.crop((max(0, px), max(0, py), max(0, px) + W, max(0, py) + H))
    # dark editorial gradient scrim
    base = Image.blend(crop, Image.new("RGB", (W, H), BG0), 0.56).convert("RGBA")
    lay.alpha_composite(base)
    d = ImageDraw.Draw(lay)
    # left accent vertical scrim bar & text
    p = eout5(lt / 0.6)
    if s.get("eyebrow"):
        draw_pill(d, 160, 760, s["eyebrow"], c, alpha=int(255 * p))
    f_t = font("Montserrat.ttf", s.get("size", 82), 800)
    y0 = 860
    for i, ln in enumerate(wrap_text(s["title"], f_t, 1900)[:2]):
        d.text((160, y0 + i * 96 + int(24 * (1 - p))), ln, font=f_t, fill=rgba(WHITE, 255 * p), anchor="lm")
    if s.get("sub"):
        d.text((160, y0 + 210), s["sub"], font=font("Montserrat.ttf", 36, 500), fill=rgba(MUTED, 235 * eout((lt - 0.2) / 0.5)), anchor="lm")
    if s.get("credit"):
        d.text((W - 110, H - 56), s["credit"], font=font("Montserrat.ttf", 22, 500), fill=rgba(MUTED, 160), anchor="rm")

def r_quote_card(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    c = acc(s.get("accent", "amber"))
    p = eout5(lt / 0.6)
    d.text((220, 420), "“", font=font("Cinzel.ttf", 240, 700), fill=rgba(c, int(190 * p)), anchor="lm")
    f_q = font("Montserrat.ttf", s.get("size", 74), 700)
    lines = wrap_text(s["quote"], f_q, 1820)
    y0 = H // 2 - len(lines) * 48
    for i, ln in enumerate(lines):
        pi = eout5((lt - i * 0.12) / 0.5)
        d.text((340, y0 + i * 102 + int(24 * (1 - pi))), ln, font=f_q, fill=rgba(WHITE, 255 * pi), anchor="lm")
    if s.get("attr"):
        d.text((340, y0 + len(lines) * 102 + 54), "— " + s["attr"].upper(),
               font=font("Montserrat.ttf", 32, 700), fill=rgba(c, int(240 * eout((lt - 0.3) / 0.5))), anchor="lm")

def r_endcard(s, t, lt, dur, lay):
    d = ImageDraw.Draw(lay)
    p = eout5(lt / 0.8)
    fade_out = 1.0 - ease((t - (s["end"] - 0.6)) / 0.6)
    a = p * fade_out
    cx, cy = W // 2, H // 2
    d.text((cx, cy - 70), s["title"], font=font("Montserrat.ttf", 124, 800), fill=rgba(WHITE, int(255 * a)), anchor="mm")
    bw = int(420 * p)
    d.rectangle([cx - bw // 2, cy + 32, cx + bw // 2, cy + 40], fill=rgba(ACCENTS["amber"], int(255 * a)))
    d.text((cx, cy + 112), s.get("sub", ""), font=font("Montserrat.ttf", 40, 500), fill=rgba(MUTED, int(235 * a)), anchor="mm")

RENDERERS = {
    "hero_stat": r_hero_stat,
    "headline": r_headline,
    "split_bars": r_split_bars,
    "flow_loop": r_flow_loop,
    "chain": r_chain,
    "imf_stack": r_imf_stack,
    "matrix_2x2": r_matrix_2x2,
    "line_crash": r_line_crash,
    "dual_collapse": r_dual_collapse,
    "timeline_deprec": r_timeline_deprec,
    "four_payers": r_four_payers,
    "gap_chart": r_gap_chart,
    "photo_editorial": r_photo_editorial,
    "quote_card": r_quote_card,
    "endcard": r_endcard,
}

def render_shot(s, t):
    lt = max(0.0, t - s["start"])
    dur = max(0.1, s["end"] - s["start"])
    bg = get_bg(s.get("accent", "cyan")).copy().convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    RENDERERS[s["type"]](s, t, lt, dur, lay)
    if s["type"] != "endcard":
        draw_chrome(lay, s, t)
    bg.alpha_composite(lay)
    return bg.convert("RGB")

def frame(t):
    for i, s in enumerate(SHOTS):
        if s["start"] <= t < s["end"] or i == len(SHOTS) - 1:
            fr = render_shot(s, t)
            # clean 0.25s crossfade transition between consecutive shots
            lt = t - s["start"]
            if i > 0 and lt < 0.25:
                prev = render_shot(SHOTS[i - 1], s["start"] - 0.001)
                fr = Image.blend(prev, fr, ease(lt / 0.25))
            if i == 0 and t < 0.45:
                fr = Image.blend(Image.new("RGB", (W, H), BG0), fr, ease(t / 0.45))
            return fr

def load(path):
    global CFG, SHOTS, PROJ
    PROJ = os.path.dirname(os.path.abspath(path))
    CFG = json.load(open(path))
    SHOTS = CFG["shots"]
    for i, s in enumerate(SHOTS):
        s["end"] = SHOTS[i + 1]["start"] if i + 1 < len(SHOTS) else CFG["duration"]
    G["bgs"] = {}
    G["photos"] = {}

def worker(fi):
    return frame(fi / FPS).tobytes()

if __name__ == "__main__":
    mode = sys.argv[2]
    load(sys.argv[1])
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        cols = 4; rows = (len(ts) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 640, rows * 360), BG0)
        d = ImageDraw.Draw(sheet)
        for i, t in enumerate(ts):
            sheet.paste(frame(t).resize((640, 360), Image.BICUBIC), ((i % cols) * 640, (i // cols) * 360))
            d.text(((i % cols) * 640 + 10, (i // cols) * 360 + 10), f"{t:.1f}s", fill=(255, 255, 0), font=font("Montserrat.ttf", 24, 700))
        out = sys.argv[4] if len(sys.argv) > 4 else os.path.join(PROJ, "preview_modern.jpg")
        sheet.save(out, quality=90)
        print("wrote", out)
    else:
        dur_all = float(CFG["duration"])
        out = sys.argv[3]
        if "CHUNK" in os.environ and "CHUNKS" in os.environ:
            ck, cks = int(os.environ["CHUNK"]), int(os.environ["CHUNKS"])
            total_f = int(round(dur_all * FPS))
            f0 = (total_f * ck) // cks
            f1 = (total_f * (ck + 1)) // cks
            fis = list(range(f0, f1))
        else:
            st = float(os.environ.get("START", 0)); en = float(os.environ.get("END", dur_all))
            fis = list(range(int(round(st * FPS)), int(round(en * FPS))))
        crf = os.environ.get("CRF", "21")
        preset = os.environ.get("PRESET", "medium")
        print(f"rendering 2K {W}x{H} frames {fis[0]}..{fis[-1]} ({len(fis)} frames)", flush=True)
        ff = subprocess.Popen([ffmpeg_bin(), "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                               "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", preset, "-crf", crf, "-pix_fmt", "yuv420p",
                               "-g", str(FPS), "-bf", "2", "-video_track_timescale", "30000", out],
                              stdin=subprocess.PIPE)
        ctx = mp.get_context("fork") if hasattr(os, "fork") else mp.get_context()
        workers = int(os.environ.get("WORKERS", max(1, os.cpu_count() or 2)))
        with ctx.Pool(workers) as pool:
            for i, b in enumerate(pool.imap(worker, fis, chunksize=4)):
                ff.stdin.write(b)
                if i % 60 == 0: print(f"frame {i}/{len(fis)}", flush=True)
        ff.stdin.close()
        rc = ff.wait()
        if rc != 0: raise SystemExit(f"ffmpeg exited with {rc}")
        print("done", out, flush=True)
