# Kami's Desires — TikTok épisode 1 : réveil au Conclave -> choix de la porte
# Usage : python3 render_ep1.py <racine_projet> <dossier_sortie> [beat_id ...] [--still t]
import os, sys, math, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = sys.argv[1]
OUT = sys.argv[2]
G = os.path.join(ROOT, "game")
SPR = os.path.join(ROOT, "Claude outputs", "tiktok_ep1", "sprites")
W, H, FPS = 1080, 1920, 30

COL = {"noam": "#3ddc97", "lysa": "#ff8a3d", "mara": "#ffcf5c", "julian": "#b9c7d4",
       "iris": "#8fd3ff", "elias": "#c98a5a", "elen": "#d6f05a", "kael": "#9b8cff",
       "nyra": "#ff8fb0", "ryn": "#c05cff", "sael": "#e0a050", "tomas": "#6f9fd8",
       "kami": "#ff2e8a"}
FACE = {"noam": (522, 153), "lysa": (478, 164), "mara": (500, 109), "julian": (515, 146),
        "iris": (504, 134), "elias": (477, 87), "elen": (497, 148), "kael": (435, 112),
        "nyra": (507, 263), "ryn": (438, 195), "sael": (487, 128), "tomas": (502, 131)}
CYAN = "#5CD3FF"; MAG = "#FF2E8A"; AMBER = "#FFB547"; RED = "#FF4D5E"


def hexc(h, a=255):
    h = h.lstrip("#"); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def F(name, size):
    return ImageFont.truetype(os.path.join(G, "fonts", name), size)

FT_TXT = lambda s: F("Barlow-SemiBold.ttf", s)
FT_MED = lambda s: F("Barlow-Medium.ttf", s)
FT_TTL = lambda s: F("Rajdhani-SemiBold.ttf", s)

# ---------------------------------------------------------------- assets
_cache = {}
def img(path):
    if path not in _cache:
        _cache[path] = cv2.cvtColor(np.array(Image.open(path).convert("RGBA")), cv2.COLOR_RGBA2BGRA)
    return _cache[path]

def bg(name):
    return img(os.path.join(G, "images", "background", "scene", name + ".png"))[:, :, :3]

def sprite(key):
    return img(os.path.join(SPR, key + ".png"))

# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x

# ---------------------------------------------------------------- compositing (float32 BGR frame)
def warp_bg(src, cx, cy, z, dark=0.0, tint=None):
    M = np.float32([[z, 0, W / 2 - cx * z], [0, z, H / 2 - cy * z]])
    f = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if dark: f *= (1 - dark)
    if tint is not None:
        t = np.array(tint[:3][::-1], np.float32)
        f = f * (1 - tint[3]) + t * tint[3]
    return f

def over_warp(frame, rgba, M, alpha=1.0, mul=1.0):
    """Pose un calque BGRA transformé par M (2x3) sur la frame."""
    lay = cv2.warpAffine(rgba, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = lay[:, :, 3:4].astype(np.float32) / 255.0 * alpha
    ys, xs = np.nonzero(lay[:, :, 3])
    if len(ys) == 0: return frame
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    c = lay[y0:y1, x0:x1, :3].astype(np.float32) * mul
    aa = a[y0:y1, x0:x1]
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - aa) + c * aa
    return frame

def over_pil(frame, pil_rgba, x, y, alpha=1.0):
    arr = cv2.cvtColor(np.array(pil_rgba), cv2.COLOR_RGBA2BGRA)
    h, w = arr.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return frame
    sub = arr[y0 - y:y1 - y, x0 - x:x1 - x]
    a = sub[:, :, 3:4].astype(np.float32) / 255.0 * alpha
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - a) + sub[:, :, :3].astype(np.float32) * a
    return frame

def place_sprite(frame, key, scale, fx=540, fy=560, dx=0, dy=0, alpha=1.0, mul=1.0, flip=False):
    """Place un sprite pour que le centre de son visage tombe en (fx, fy)."""
    tag = key.split("_")[0]
    cx, top = FACE[tag]
    sx, sy = cx, top + 210
    s = sprite(key)
    if flip:
        s = s[:, ::-1]; sx = 1024 - sx
    M = np.float32([[scale, 0, fx + dx - sx * scale], [0, scale, fy + dy - sy * scale]])
    return over_warp(frame, s, M, alpha, mul)

def camera(frame, z=1.0, ox=0.0, oy=0.0, rot=0.0, cx=W / 2, cy=H / 2):
    if z == 1.0 and ox == 0 and oy == 0 and rot == 0: return frame
    M = cv2.getRotationMatrix2D((cx, cy), rot, z)
    M[0, 2] += ox; M[1, 2] += oy
    return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def shake(t, amp, freq=38, seed=0):
    return (amp * math.sin(t * freq + seed) * math.cos(t * freq * 0.7 + 1.3 * seed),
            amp * math.cos(t * freq * 1.13 + seed * 2) * math.sin(t * freq * 0.53))

# overlays fixes
_ov = {}
def overlay(name, size=(W, H)):
    if name not in _ov:
        p = {"vignette": "gui/main_menu_kami/vignette.png", "scan": "gui/main_menu_kami/scanlines.png",
             "noise": "gui/day1/wakeup_noise.png", "wvig": "gui/day1/wakeup_vignette.png"}[name]
        im = Image.open(os.path.join(G, p)).convert("RGBA")
        if name == "scan":
            # scanlines : tuile horizontale, recadrée en portrait
            im = im.crop((0, 0, W, 1080)); full = Image.new("RGBA", (W, H)); full.paste(im, (0, 0)); full.paste(im, (0, 1080 - 240))
            im = full
        else:
            im = im.resize(size, Image.LANCZOS)
        _ov[name] = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
    return _ov[name]

def add_overlay(frame, name, alpha=1.0):
    o = overlay(name)
    a = o[:, :, 3:4].astype(np.float32) / 255.0 * alpha
    return frame * (1 - a) + o[:, :, :3].astype(np.float32) * a

def radial_vignette(strength=0.55):
    if ("rv", strength) not in _ov:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((x - W / 2) / (W * 0.62)) ** 2 + ((y - H / 2) / (H * 0.62)) ** 2)
        _ov[("rv", strength)] = (1 - strength * clamp_arr(d - 0.35, 0, 1) ** 1.4)[..., None]
    return _ov[("rv", strength)]

def clamp_arr(a, lo, hi): return np.clip(a, lo, hi)

# ---------------------------------------------------------------- texte
def wrap(draw, text, font, maxw):
    words = text.split(" "); lines = []; cur = ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

_tcache = {}
def dialogue_box(speaker, text, shown, kind="say", shout=False):
    """Boîte de dialogue verticale. kind: say | think | narr. Renvoie (PIL RGBA, x, y)."""
    key = (speaker, text, shown, kind, shout)
    if key in _tcache: return _tcache[key]
    bw = 900; pad = 40
    fsize = 56 if shout else 50
    font = FT_TXT(fsize)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    lines = wrap(tmp, text, font, bw - 2 * pad - 10)
    lh = int(fsize * 1.24)
    bh = pad * 2 + lh * len(lines) - int(fsize * 0.15)
    tagh = 66 if kind != "narr" else 0
    im = Image.new("RGBA", (bw + 20, bh + tagh + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = hexc(COL.get(speaker, CYAN))
    by = tagh
    # panneau
    d.rectangle((0, by, bw, by + bh), fill=(7, 11, 24, 228))
    d.rectangle((0, by, bw, by + 4), fill=col if kind != "narr" else hexc(CYAN))
    d.rectangle((0, by, 9, by + bh), fill=col if kind != "narr" else hexc(CYAN, 160))
    # coin technique
    d.line((bw - 60, by + bh - 14, bw - 14, by + bh - 14), fill=hexc(CYAN, 170), width=3)
    d.line((bw - 14, by + bh - 14, bw - 14, by + bh - 46), fill=hexc(CYAN, 170), width=3)
    # étiquette de nom
    if kind != "narr":
        name = speaker.upper() + ("  ·  PENSÉE" if kind == "think" else "")
        nf = FT_TTL(48)
        nw = int(d.textlength(name, font=nf)) + 64
        poly = [(0, 4), (nw, 4), (nw - 22, tagh), (0, tagh)]
        if kind == "think":
            d.polygon(poly, fill=(7, 11, 24, 228)); d.line(poly + [poly[0]], fill=col, width=3)
            d.text((22, 6), name, font=nf, fill=col)
        else:
            d.polygon(poly, fill=col)
            d.text((22, 6), name, font=nf, fill=(8, 10, 18, 255))
    # texte (machine à écrire)
    left = shown
    tcol = (255, 255, 255, 255)
    if kind == "think": tcol = (196, 238, 220, 255)
    if kind == "narr": tcol = (210, 226, 240, 255)
    for i, ln in enumerate(lines):
        if left <= 0: break
        part = ln[:left]; left -= len(ln) + 1
        d.text((pad + 8, by + pad - 6 + i * lh), part, font=font, fill=tcol)
    res = (im, 50, 1250 - tagh)
    _tcache[key] = res
    return res

def draw_dialogue(frame, beat, t):
    sp, tx = beat.get("who"), beat.get("text")
    if not tx: return frame
    kind = beat.get("kind", "say")
    cps = beat.get("cps", 75)
    t0 = beat.get("text_at", 0.08)
    shown = len(tx) if t > t0 + len(tx) / cps else int(max(0, t - t0) * cps)
    im, x, y = dialogue_box(sp, tx, shown, kind, beat.get("shout", False))
    a = ease_out((t - t0 + 0.08) / 0.14)
    yy = y + int((1 - a) * 30)
    return over_pil(frame, im, x, yy, a)

def big_text(text, size, fill=(255, 255, 255, 255), stroke=(0, 0, 0, 255), sw=6, font=None, spacing=0):
    font = font or FT_TTL(size)
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    bb = [int(math.floor(v)) if i < 2 else int(math.ceil(v)) for i, v in enumerate(d.multiline_textbbox((0, 0), text, font=font, stroke_width=sw, align="center", spacing=spacing))]
    im = Image.new("RGBA", (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20))
    ImageDraw.Draw(im).multiline_text((10 - bb[0], 10 - bb[1]), text, font=font, fill=fill, stroke_width=sw,
                                      stroke_fill=stroke, align="center", spacing=spacing)
    return im

_bt = {}
def cached_big(key, *a, **k):
    if key not in _bt: _bt[key] = big_text(*a, **k)
    return _bt[key]

def glow(im, radius=18, color=CYAN, strength=1.0):
    a = im.split()[3].filter(ImageFilter.GaussianBlur(radius))
    g = Image.new("RGBA", im.size, hexc(color)); g.putalpha(a.point(lambda v: int(min(255, v * strength))))
    out = Image.new("RGBA", im.size); out.alpha_composite(g); out.alpha_composite(im)
    return out

# ---------------------------------------------------------------- HUD
_hud = {}
def hud(frame, t_abs, show=True):
    if not show: return frame
    if "h" not in _hud:
        im = Image.new("RGBA", (W, 120)); d = ImageDraw.Draw(im)
        f1 = FT_TTL(38); f2 = FT_TTL(30)
        d.text((52, 18), "KAMI'S DESIRES", font=f1, fill=(240, 248, 255, 235))
        d.rectangle((52, 66, 52 + 250, 69), fill=hexc(CYAN, 220))
        d.text((52, 76), "ÉPISODE 1  ·  JOUR 1", font=f2, fill=hexc(CYAN, 235))
        _hud["h"] = im
        r = Image.new("RGBA", (300, 60)); d = ImageDraw.Draw(r)
        d.text((40, 8), "KAMI · REC", font=FT_TTL(36), fill=(255, 255, 255, 230))
        _hud["r"] = r
    frame = over_pil(frame, _hud["h"], 0, 150)
    frame = over_pil(frame, _hud["r"], 760, 164)
    if int(t_abs * 2) % 2 == 0:
        cv2.circle(frame, (782, 194), 11, (94, 77, 255), -1, cv2.LINE_AA)
    return frame

# ---------------------------------------------------------------- beats
# Chaque beat : durée, fonction de rendu. t local (s), T absolu.

def std_scene(bgname, cam, who_key, *, enter="slide", z=1.12, fy=600, darken=0.18, side=1,
              shake_amp=0.0, punch=False, extra=None):
    def fn(frame_t, beat):
        t = frame_t
        cx, cy, zz = cam(t) if callable(cam) else cam
        f = warp_bg(bg(bgname), cx, cy, zz, dark=darken)
        f *= radial_vignette(0.5)
        if who_key:
            a = ease_out(t / 0.22) if enter else 1.0
            dx = (1 - a) * 160 * side if enter == "slide" else 0
            breath = 1 + 0.006 * math.sin(t * 2.4)
            f = place_sprite(f, who_key, z * breath, fy=fy, dx=dx, alpha=a if enter else 1.0)
        if extra: f = extra(f, t)
        zc, ox, oy = 1.0, 0.0, 0.0
        if punch:
            p = clamp(t / 0.18); zc = 1.0 + 0.10 * (1 - ease_out(p)) + 0.04
        if shake_amp:
            amp = shake_amp * max(0.0, 1 - t / 0.55)
            ox, oy = shake(t, amp)
        f = camera(f, zc, ox, oy)
        return f
    return fn


def flash(f, t, t0=0.0, dur=0.18, color=(255, 255, 255)):
    k = 1 - clamp((t - t0) / dur)
    if k > 0 and t >= t0:
        f = f * (1 - k * 0.85) + np.array(color[::-1], np.float32) * k * 0.85
    return f


def scene_wake(sub):
    """Réveil : gros plan Lysa, flou -> net, clignements, secousses."""
    keys = {0: "lysa_blase", 1: "lysa_blase", 2: "lysa_blase", 3: "lysa_taquin", 4: "lysa_reflexion"}
    def fn(t, beat):
        T = beat["T0"] + t  # temps depuis le début de la vidéo
        f = warp_bg(bg("conclave2"), 768, 470, 2.25, dark=0.25)
        # gros plan visage
        z = 2.15 - 0.10 * clamp(T / 13.0)
        f = place_sprite(f, keys[sub], z, fy=760 + 30 * math.sin(T * 0.8))
        # secousse POV (Lysa secoue Noam)
        amp = 0
        if sub == 1: amp = 22 * (0.6 + 0.4 * math.sin(t * 9))
        if sub == 0: amp = 6
        ox, oy = shake(T, amp, freq=11)
        f = camera(f, 1.0, ox, oy, rot=0.8 * math.sin(T * 1.7) if sub < 2 else 0)
        # flou d'éveil, décroissant
        blur = max(0.0, 1.0 - T / 9.0)
        if blur > 0.02:
            k = int(3 + blur * 40) | 1
            b = cv2.GaussianBlur(f, (k, k), 0)
            f = f * (1 - blur) + b * blur
            # dédoublement
            sh = int(18 * blur)
            if sh: f = f * 0.78 + np.roll(f, sh, axis=1) * 0.22
        f *= radial_vignette(0.75 - 0.35 * clamp(T / 10))
        f = add_overlay(f, "wvig", 0.9 * max(0.2, 1 - T / 12))
        f = add_overlay(f, "noise", 0.18)
        # paupières
        lid = 0.0
        for c, dur in ((0.0, 0.9), (2.4, 0.42), (5.4, 0.32)):
            if c <= T < c + dur:
                p = (T - c) / dur
                lid = (1 - p) if c == 0.0 else (1 - abs(2 * p - 1))
        if lid > 0:
            hh = int(lid * H / 2)
            f[:hh] *= 0.02; f[H - hh:] *= 0.02
        return f
    return fn


def scene_lineup():
    """Recul : pano sur les douze du Conclave."""
    order = [("lysa_neutre", 0), ("ryn_colere", 1), ("mara_rire", 0), ("tomas_reflechit", 1),
             ("elen_surpris", 0), ("julian_peur", 1), ("iris_inquiet", 0), ("nyra_triste", 1),
             ("kael_calme", 0), ("elias_neutre", 1), ("sael_raison", 0), ("noam_inquiet", 1)]
    world = {}
    def build():
        WW, WH = 3000, 1920
        base = cv2.resize(bg("conclave1"), (WW, int(WW * 1024 / 1536)), interpolation=cv2.INTER_CUBIC)
        oy = (base.shape[0] - WH) // 2
        base = base[oy:oy + WH].astype(np.float32) * 0.80
        canvas = base.copy()
        # rangée du fond puis du devant
        for row in (1, 0):
            for i, (k, r) in enumerate(order):
                if r != row: continue
                tag = k.split("_")[0]
                sc = 0.78 if row == 0 else 0.66
                fx = 240 + i * 228
                fy = 980 if row == 0 else 900
                cx, top = FACE[tag]
                s = sprite(k)
                M = np.float32([[sc, 0, fx - cx * sc], [0, sc, fy - (top + 210) * sc]])
                lay = cv2.warpAffine(s, M, (WW, WH), flags=cv2.INTER_AREA, borderValue=(0, 0, 0, 0))
                a = lay[:, :, 3:4].astype(np.float32) / 255
                canvas = canvas * (1 - a) + lay[:, :, :3].astype(np.float32) * (0.78 if row else 1.0) * a
        world["c"] = np.clip(canvas, 0, 255).astype(np.uint8)
    def fn(t, beat):
        if "c" not in world: build()
        d = beat["dur"]
        p = ease_io(t / d)
        z = lerp(1.18, 1.0, ease_out(t / 1.0))
        cx = lerp(560, 2440, p); cy = 1000
        M = np.float32([[z, 0, W / 2 - cx * z], [0, z, H / 2 - cy * z]])
        f = cv2.warpAffine(world["c"], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        f *= radial_vignette(0.45)
        # titre
        a = ease_out((t - 0.25) / 0.35)
        if a > 0:
            if "conclg" not in _bt:
                _bt["conclg"] = glow(big_text("LE CONCLAVE", 150, fill=(244, 250, 255, 255), stroke=(5, 10, 25, 255), sw=5), 22, CYAN, 1.4)
            ttl = _bt["conclg"]
            f = over_pil(f, ttl, (W - ttl.width) // 2, 330 + int((1 - a) * 40), a)
            sub = cached_big("concls", "12 SIÈGES  ·  12 INCONNUS  ·  1 IA", 46, fill=hexc(CYAN), stroke=(5, 10, 25, 255), sw=4)
            f = over_pil(f, sub, (W - sub.width) // 2, 520, ease_out((t - 0.55) / 0.3))
        return f
    return fn


def scene_cutin(tag, key, line):
    def fn(t, beat):
        col = hexc(COL[tag])
        f = np.zeros((H, W, 3), np.float32)
        f[:] = np.array(col[:3][::-1], np.float32) * 0.35
        # bandes diagonales défilantes
        stripes = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(stripes)
        off = int(t * 900) % 160
        for k in range(-30, 30):
            x = k * 160 + off
            d.polygon([(x, 0), (x + 70, 0), (x + 70 - 900, H), (x - 900, H)], fill=col[:3] + (70,))
        f = over_pil(f, stripes, 0, 0)
        # bande centrale
        band = Image.new("RGBA", (W + 400, 980), (8, 6, 16, 235))
        band = band.rotate(-8, expand=True, resample=Image.BICUBIC)
        f = over_pil(f, band, -200 - (band.width - W - 400) // 2, 380)
        # visage
        a = ease_out(t / 0.16)
        cx, top = FACE[tag]
        z = 2.05
        f = place_sprite(f, key, z, fx=600 + (1 - a) * 500, fy=860)
        # ligne
        tx = cached_big(("cut", line), line, 116, fill=(255, 255, 255, 255), stroke=(10, 6, 20, 255), sw=9)
        tx = tx.rotate(6, expand=True, resample=Image.BICUBIC)
        ta = ease_out((t - 0.12) / 0.14)
        s = 1.0 + 0.5 * (1 - ta)
        tw = tx.resize((int(tx.width * s), int(tx.height * s)), Image.BICUBIC)
        f = over_pil(f, tw, (W - tw.width) // 2, 1330 - (tw.height - tx.height) // 2, ta)
        nm = cached_big(("cutn", tag), tag.upper(), 70, fill=col, stroke=(10, 6, 20, 255), sw=6)
        f = over_pil(f, nm, 70, 400)
        ox, oy = shake(t, 26 * max(0, 1 - t / 0.7))
        f = camera(f, 1.0, ox, oy)
        f = flash(f, t, 0.0, 0.16)
        return f
    return fn


def scene_kami():
    logo = {}
    def fn(t, beat):
        if "k" not in logo:
            L = Image.open(os.path.join(G, "images", "logo.png")).convert("RGBA").crop((420, 60, 1120, 740))
            L = L.resize((1000, 971), Image.LANCZOS)
            yy, xx = np.mgrid[0:L.height, 0:L.width].astype(np.float32)
            dd = np.sqrt(((xx - L.width / 2) / (L.width * 0.5)) ** 2 + ((yy - L.height * 0.47) / (L.height * 0.5)) ** 2)
            m = np.clip((1.0 - dd) / 0.25, 0, 1)
            L.putalpha(Image.fromarray((m * 255).astype(np.uint8)))
            logo["k"] = L
        f = warp_bg(bg("conclave2"), 768, 300, 2.4, dark=0.72, tint=(120, 0, 40, 0.35))
        k = logo["k"]
        z = 1.0 + 0.05 * t
        kk = k.resize((int(k.width * z), int(k.height * z)), Image.BILINEAR)
        a = ease_out(t / 0.4) * 0.92
        f = over_pil(f, kk, (W - kk.width) // 2, 230 - int((kk.height - k.height) / 2), a)
        # glitch
        if (int(t * 12) % 7) == 0:
            y = int((t * 937) % (H - 80))
            f[y:y + 40] = np.roll(f[y:y + 40], 40, axis=1)
        f = add_overlay(f, "scan", 0.5)
        f *= radial_vignette(0.8)
        return f
    return fn


def door_cam(t, z0, z1, d):
    p = ease_io(t / d)
    return (lerp(1290, 1340, p), lerp(560, 500, p), lerp(z0, z1, p))


def scene_door(phase):
    """phase 0 : scan ; 1 : refus ; 2 : zoom lent pensée."""
    def fn(t, beat):
        d = beat["dur"]
        if phase == 0: cx, cy, z = door_cam(t, 2.05, 2.25, d)
        elif phase == 1: cx, cy, z = door_cam(t, 2.25, 2.35, d)
        else: cx, cy, z = door_cam(t, 2.0, 2.9, d)
        f = warp_bg(bg("conclave3"), cx, cy, z, dark=0.2)
        f *= radial_vignette(0.6)
        # lecteur : poignée de la porte (src ~ 1405, 760)
        hx = W / 2 + (1410 - cx) * z; hy = H / 2 + (500 - cy) * z
        if phase == 0:
            p = clamp((t - 0.6) / 1.4)
            if p > 0:
                r = 70 + 40 * math.sin(t * 10)
                cv2.circle(f, (int(hx), int(hy)), int(r), (120, 255, 140), 4, cv2.LINE_AA)
                yy = int(hy - 120 + 240 * ((t * 1.6) % 1.0))
                cv2.line(f, (int(hx - 90), yy), (int(hx + 90), yy), (140, 255, 160), 5, cv2.LINE_AA)
        if phase == 1:
            pulse = 0.5 + 0.5 * math.sin(t * 14)
            cv2.circle(f, (int(hx), int(hy)), 90, (94, 77, 255), 6, cv2.LINE_AA)
            f = f * (1 - 0.18 * pulse) + np.array([60, 40, 255], np.float32) * 0.18 * pulse
            a = ease_out(t / 0.15)
            if "refusg" not in _bt:
                _bt["refusg"] = glow(big_text("ACCÈS REFUSÉ", 120, fill=hexc(RED), stroke=(20, 4, 10, 255), sw=7), 20, RED, 1.2)
            card = _bt["refusg"]
            sc = 1.0 + 0.35 * (1 - a)
            cw = card.resize((int(card.width * sc), int(card.height * sc)), Image.BICUBIC)
            f = over_pil(f, cw, (W - cw.width) // 2, 520 - (cw.height - card.height) // 2, a)
            s2 = cached_big("tent", "PERMISSION DENIED  ·  TENTATIVES : 1/3", 44, fill=(255, 220, 225, 255), stroke=(20, 4, 10, 255), sw=4)
            f = over_pil(f, s2, (W - s2.width) // 2, 700, ease_out((t - 0.2) / 0.2))
            ox, oy = shake(t, 14 * max(0, 1 - t / 0.4))
            f = camera(f, 1.0, ox, oy)
        return f
    return fn


def scene_choice():
    st = {}
    def build():
        b = warp_bg(bg("conclave1"), 300, 560, 2.1, dark=0.45)
        b = cv2.GaussianBlur(b, (0, 0), 6)
        st["bg"] = b
        # cartes
        def card(num, label, col):
            im = Image.new("RGBA", (920, 200)); d = ImageDraw.Draw(im)
            d.rectangle((0, 0, 920, 200), fill=(7, 11, 24, 235))
            d.rectangle((0, 0, 14, 200), fill=hexc(col))
            d.rectangle((0, 0, 920, 4), fill=hexc(col)); d.rectangle((0, 196, 920, 200), fill=hexc(col, 120))
            d.ellipse((50, 45, 160, 155), outline=hexc(col), width=6)
            nf = FT_TTL(80); tw = d.textlength(num, font=nf)
            d.text((105 - tw / 2, 48), num, font=nf, fill=hexc(col))
            lf = FT_TTL(64)
            lines = label.split("\n")
            y0 = 100 - len(lines) * 36
            for i, ln in enumerate(lines):
                d.text((200, y0 + i * 70), ln, font=lf, fill=(245, 250, 255, 255))
            return im
        st["c1"] = card("1", "TENTER D'OUVRIR\nLA PORTE", AMBER)
        st["c2"] = card("2", "ATTENDRE", CYAN)
        q = big_text("QUE DEVRIONS-\nNOUS FAIRE ?", 112, fill=(255, 255, 255, 255), stroke=(5, 8, 20, 255), sw=6, spacing=4)
        st["q"] = glow(q, 20, MAG, 1.1)
        st["k"] = big_text("DÉCISION CRITIQUE", 46, fill=hexc(MAG), stroke=(5, 8, 20, 255), sw=4)
        st["cta"] = big_text("COMMENTE  1  OU  2", 66, fill=(255, 255, 255, 255), stroke=(5, 8, 20, 255), sw=6)
        # bloc abonnement + Discord
        pnl = Image.new("RGBA", (940, 330)); d = ImageDraw.Draw(pnl)
        d.rectangle((0, 0, 940, 330), fill=(7, 11, 24, 238))
        d.rectangle((0, 0, 940, 4), fill=hexc(MAG)); d.rectangle((0, 326, 940, 330), fill=hexc(CYAN, 160))
        pill = (40, 28, 900, 128)
        d.rounded_rectangle(pill, 50, fill=hexc(MAG))
        f1 = FT_TTL(60); t1 = "+ ABONNE-TOI POUR LA SUITE"
        d.text(((940 - d.textlength(t1, font=f1)) / 2, 38), t1, font=f1, fill=(255, 255, 255, 255))
        f2 = FT_TTL(50); t2 = "REJOINS LE DISCORD"
        d.text(((940 - d.textlength(t2, font=f2)) / 2, 152), t2, font=f2, fill=hexc(CYAN))
        f3 = FT_TXT(46); t3 = "discord.gg/37F8Gq2ktZ"
        d.text(((940 - d.textlength(t3, font=f3)) / 2, 210), t3, font=f3, fill=(255, 255, 255, 255))
        f4 = FT_MED(36); t4 = "Lien dans le profil + en commentaire"
        d.text(((940 - d.textlength(t4, font=f4)) / 2, 270), t4, font=f4, fill=(190, 210, 225, 255))
        st["sub"] = pnl
    def fn(t, beat):
        if not st: build()
        f = st["bg"].copy()
        # porte (à gauche dans conclave1) : halo pulsé
        hb = (t % 0.92) / 0.92
        pulse = math.exp(-hb * 6) + 0.6 * math.exp(-max(0, hb - 0.22) * 8) * (hb > 0.22)
        f *= radial_vignette(0.7)
        f = f * (1 - 0.12 * pulse) + np.array([60, 30, 255], np.float32) * 0.12 * pulse
        a = ease_out(t / 0.3)
        f = over_pil(f, st["k"], (W - st["k"].width) // 2, 290, a)
        qz = 1.0 + 0.015 * pulse
        q = st["q"]
        if qz != 1.0: q = q.resize((int(q.width * qz), int(q.height * qz)), Image.BILINEAR)
        f = over_pil(f, q, (W - q.width) // 2, 355 - (q.height - st["q"].height) // 2, a)
        a1 = ease_out((t - 0.35) / 0.3); a2 = ease_out((t - 0.55) / 0.3)
        f = over_pil(f, st["c1"], 80 + int((1 - a1) * -200), 620, a1)
        f = over_pil(f, st["c2"], 80 + int((1 - a2) * 200), 840, a2)
        a3 = ease_out((t - 1.0) / 0.35)
        f = over_pil(f, st["cta"], (W - st["cta"].width) // 2, 1065 + int((1 - a3) * 30), a3)
        a4 = ease_out((t - 2.6) / 0.35)
        if a4 > 0:
            sz = 1.0 + 0.012 * pulse
            sp = st["sub"] if a4 < 1 and False else st["sub"]
            if sz != 1.0: sp = sp.resize((int(sp.width * sz), int(sp.height * sz)), Image.BILINEAR)
            f = over_pil(f, sp, (W - sp.width) // 2, 1250 + int((1 - a4) * 60) - (sp.height - 330) // 2, a4)
        # minuteur qui se vide
        d = beat["dur"]
        p = clamp((t - 0.8) / (d - 1.0))
        x0, x1, y = 120, 960, 1190
        cv2.rectangle(f, (x0, y), (x1, y + 10), (60, 40, 30), -1)
        xe = int(lerp(x1, x0, p))
        cv2.rectangle(f, (x0, y), (xe, y + 10), (138, 46, 255), -1)
        f = add_overlay(f, "scan", 0.35)
        if t < 0.25: f = flash(f, t, 0, 0.25, (255, 46, 138))
        return f
    return fn

# ---------------------------------------------------------------- découpage
def cam_static(cx, cy, z): return lambda t: (cx, cy, z)
def cam_drift(cx0, cx1, cy, z, d): return lambda t: (lerp(cx0, cx1, t / d), cy, z)

BEATS = []
def B(id_, dur, fn, **kw):
    if kw.get("text"):
        for c in "?!:;":
            kw["text"] = kw["text"].replace(" " + c, "\u00a0" + c)
    b = dict(id=id_, dur=dur, fn=fn, **kw); BEATS.append(b); return b

# 1 — Réveil
B("w1", 2.7, scene_wake(0), who="lysa", text="Hé. Hé, tu m'entends ?", text_at=0.7, hook=True)
B("w2", 2.4, scene_wake(1), who="lysa", text="Tu vas te réveiller, oui ?!", hook=True)
B("w3", 2.3, scene_wake(2), who="noam", text="Mh... Arrête de me secouer...")
B("w4", 3.4, scene_wake(3), who="lysa", text="J'ai cru que tu comptais dormir jusqu'au prochain Conclave.")
B("w5", 2.1, scene_wake(4), who="noam", text="Le prochain... quoi ?")
# 2 — Révélation
B("r1", 4.4, scene_lineup(), who="noam", kind="think", text="Douze sièges en cercle. Aucun visage que je reconnais.", text_at=1.1)
B("r2", 3.0, std_scene("conclave2", cam_drift(700, 820, 520, 2.1, 3.0), "lysa_reflexion"), who="lysa",
  text="Ça ressemble bien à ce que Kami pourrait appeler le Conclave.")
# 3 — Ryn explose
B("y1", 2.6, std_scene("conclave1", cam_static(1150, 520, 2.1), "ryn_colere", enter=None, shake_amp=34, punch=True,
                         extra=lambda f, t: flash(f, t, 0, 0.14)), who="ryn", text="Mais on est où, là ?! Qui a fait ça ?!", shout=True)
B("y2", 3.1, std_scene("conclave2", cam_drift(500, 580, 520, 2.1, 3.1), "mara_rire", side=-1), who="mara",
  text="Tu veux dire... à part l'IA qui tient le monde en laisse ?")
B("y3", 2.7, std_scene("conclave1", cam_static(1150, 520, 2.1), "ryn_colere", shake_amp=12), who="ryn",
  text="Vous êtes de mèche avec ceux qui m'ont attaqué ?!")
B("y4", 2.4, std_scene("conclave2", cam_drift(560, 520, 520, 2.1, 2.4), "mara_taquin", side=-1), who="mara",
  text="Ah parce qu'en plus tu as perdu la bagarre ?")
B("y5", 1.7, scene_cutin("ryn", "ryn_colere", "TU TE FOUS\nDE MOI ?!"))
# 4 — Chaos
B("c1", 2.6, std_scene("conclave3", cam_static(500, 520, 2.1), "elen_fatigue", punch=True), who="elen",
  text="Aaaah ! En plus j'ai envie d'aller faire pipi !")
B("c2", 2.9, std_scene("conclave2", cam_drift(1000, 1060, 520, 2.1, 2.9), "julian_reflexion", side=-1), who="julian",
  text="C'est exactement ce qu'elle veut : qu'on s'engueule.")
B("c3", 2.9, std_scene("conclave1", cam_drift(900, 960, 520, 2.1, 2.9), "tomas_reflechit"), who="tomas",
  text="T-Tu sais qu'elle entend tout ce qu'on dit ? Tout le temps.")
B("c4", 3.5, scene_kami(), who="noam", kind="think",
  text="Ici, le prof peut tuer les élèves à tout moment. Et à distance.", text_at=0.3)
# 5 — La porte
B("d1", 2.5, scene_door(0), who=None, kind="narr", text="Lysa pose la main sur le lecteur de la porte.")
B("d2", 2.1, scene_door(1))
B("d3", 2.8, std_scene("conclave1", cam_drift(880, 940, 520, 2.1, 2.8), "tomas_hesitation"), who="tomas",
  text="D-Donc il y a un système de permission... par personne.")
B("d4", 3.3, scene_door(2), who="noam", kind="think", text="L'un d'entre nous a-t-il la permission d'ouvrir cette porte ?")
# 6 — Tension
B("t1", 1.8, std_scene("conclave1", cam_static(1150, 520, 2.1), "ryn_determine", punch=True), who="ryn", text="Ça, je peux le faire.")
B("t2", 2.4, std_scene("conclave3", cam_static(420, 520, 2.1), "iris_peur", side=-1, shake_amp=16), who="iris",
  text="Non ! C'est justement ce qu'il ne faut pas faire !")
B("t3", 2.0, std_scene("conclave2", cam_static(768, 520, 2.1), "sael_raison"), who="sael", text="Soit on tente d'ouvrir la porte.")
B("t4", 1.9, std_scene("conclave2", cam_static(768, 520, 2.3), "sael_raison", enter=None, z=1.2), who="sael", text="Soit on attend.")
# 7 — Choix
B("x1", 11.5, scene_choice())

T = 0.0
for b in BEATS:
    b["T0"] = T; T += b["dur"]
TOTAL = T

_hook = {}
def hook_banner(f, b, t):
    if not b.get("hook"): return f
    if "h" not in _hook:
        _hook["h"] = big_text("Tu te réveilles enfermé\navec 11 inconnus.", 72, fill=(255, 255, 255, 255),
                              stroke=(0, 0, 0, 255), sw=7, spacing=6)
    a = ease_out((b["T0"] + t - 0.4) / 0.3)
    return over_pil(f, _hook["h"], (W - _hook["h"].width) // 2, 330, a)


def render_frame(b, t):
    f = b["fn"](t, b)
    f = hook_banner(f, b, t)
    f = draw_dialogue(f, b, t)
    f = hud(f, b["T0"] + t, b.get("hud", True))
    return np.clip(f, 0, 255).astype(np.uint8)


def render_beat(bid):
    b = next(x for x in BEATS if x["id"] == bid)
    n = int(round(b["dur"] * FPS))
    tmp = os.path.join(OUT, "parts", b["id"] + ".tmp.mp4")
    final = os.path.join(OUT, "parts", b["id"] + ".mp4")
    os.makedirs(os.path.dirname(tmp), exist_ok=True)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(render_frame(b, i / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, final)
    return final


if __name__ == "__main__":
    args = sys.argv[3:]
    if args and args[0] == "--still":
        for ts in args[1:]:
            ts = float(ts)
            for b in BEATS:
                if b["T0"] <= ts < b["T0"] + b["dur"]:
                    fr = render_frame(b, ts - b["T0"])
                    cv2.imwrite(os.path.join(OUT, f"still_{ts:05.1f}.jpg"), fr, [cv2.IMWRITE_JPEG_QUALITY, 88])
        sys.exit()
    if args and args[0] == "--timeline":
        print(json.dumps({b["id"]: round(b["T0"], 2) for b in BEATS}), round(TOTAL, 2)); sys.exit()
    ids = set(args)
    todo = [b for b in BEATS if not ids or b["id"] in ids]
    from multiprocessing import Pool
    import multiprocessing as mp
    with mp.get_context("fork").Pool(2) as pool:
        for r in pool.imap_unordered(render_beat, [b["id"] for b in sorted(todo, key=lambda x: -x["dur"])]):
            print("ok", r, flush=True)
