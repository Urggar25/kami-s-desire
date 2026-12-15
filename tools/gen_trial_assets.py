"""Usage : python tools/gen_trial_assets.py game/images/trial game/fonts/Rajdhani-SemiBold.ttf game/images/background/scene
Dépendances : pip install cairocffi opencv-python numpy pillow

Generates the trial-stage UI assets for Kami's Desires (original art, KD palette)."""
import math, os, random, sys
import numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
FONT = sys.argv[2]          # Rajdhani-SemiBold.ttf
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
CYAN = (0x5c/255, 0xd3/255, 1.0)
MAG = (1.0, 0x2e/255, 0x8a/255)
VIO = (0x9b/255, 0x5c/255, 1.0)
rng = random.Random(7)


def surf(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)


def to_np(s):
    """cairo ARGB32 premultiplied -> float RGBA premultiplied (h,w,4) RGBA order."""
    a = np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_width(), 4).astype(np.float32) / 255
    return a[..., [2, 1, 0, 3]].copy()


def glow(p, sigmas=((3, 1.0), (14, 0.9), (40, 0.7))):
    out = p.copy()
    for sg, gain in sigmas:
        b = cv2.GaussianBlur(p, (0, 0), sg) * gain
        out = out + b * (1 - out[..., 3:4])
    return np.clip(out, 0, 1)


def save(p, name):
    a = p[..., 3:4]
    rgb = np.where(a > 1e-4, p[..., :3] / np.maximum(a, 1e-4), 0)
    img = np.concatenate([np.clip(rgb, 0, 1), a], -1)
    Image.fromarray((img * 255 + .5).astype(np.uint8), "RGBA").save(os.path.join(OUT, name))


# ------------------------------------------------------------------ neon frame
def neon_frame(seed, name):
    r = random.Random(seed)
    s, c = surf(W, H)
    # dark shards hugging the edges
    for _ in range(9):
        side = r.choice("LRTB")
        if side == "L":
            x0, y0 = 0, r.uniform(-100, H)
            pts = [(x0, y0), (r.uniform(120, 300), y0 + r.uniform(60, 260)), (0, y0 + r.uniform(250, 500))]
        elif side == "R":
            x0, y0 = W, r.uniform(-100, H)
            pts = [(x0, y0), (W - r.uniform(120, 300), y0 + r.uniform(60, 260)), (W, y0 + r.uniform(250, 500))]
        elif side == "T":
            x0 = r.uniform(-100, W)
            pts = [(x0, 0), (x0 + r.uniform(80, 260), r.uniform(70, 150)), (x0 + r.uniform(260, 520), 0)]
        else:
            x0 = r.uniform(-100, W)
            pts = [(x0, H), (x0 + r.uniform(80, 260), H - r.uniform(60, 130)), (x0 + r.uniform(260, 520), H)]
        col = r.choice([MAG, VIO, (0.35, 0.1, 0.6)])
        g = cairo.LinearGradient(pts[0][0], pts[0][1], pts[1][0], pts[1][1])
        g.add_color_stop_rgba(0, col[0] * .55, col[1] * .55, col[2] * .55, .55)
        g.add_color_stop_rgba(1, col[0] * .2, col[1] * .2, col[2] * .2, .05)
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
        c.set_source(g); c.fill()
    shards = to_np(s)

    s, c = surf(W, H)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    # long lines that cross the frame near the edges (centre kept clear)
    for i in range(16):
        side = i % 4
        if side == 0:   # left region, steep
            p0 = (r.uniform(-200, 420), -50); p1 = (r.uniform(-300, 380), H + 50)
        elif side == 1:  # right region
            p0 = (r.uniform(W - 420, W + 200), -50); p1 = (r.uniform(W - 380, W + 300), H + 50)
        elif side == 2:  # top region, shallow
            p0 = (-50, r.uniform(-120, 200)); p1 = (W + 50, r.uniform(-160, 230))
        else:            # bottom region
            p0 = (-50, r.uniform(H - 260, H + 60)); p1 = (W + 50, r.uniform(H - 300, H + 80))
        col = r.choice([MAG, MAG, VIO, (1, .45, .85)])
        c.set_source_rgba(*col, r.uniform(.55, .95))
        c.set_line_width(r.uniform(1.6, 3.2))
        c.move_to(*p0); c.line_to(*p1); c.stroke()
    # accent diamonds on intersections-ish
    for _ in range(7):
        x = r.choice([r.uniform(30, 380), r.uniform(W - 380, W - 30)]); y = r.uniform(30, H - 30)
        c.set_source_rgba(1, .6, .9, .95)
        c.arc(x, y, r.uniform(2, 3.5), 0, 6.3); c.fill()
    lines = glow(to_np(s), ((2, 1.0), (9, .8), (28, .55)))
    out = shards * 1.0
    out = lines + out * (1 - lines[..., 3:4])
    save(out, name)


# ------------------------------------------------------------------ vignette
def vignette():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W / 2) / (W * .62)) ** 2 + ((y - H * .42) / (H * .70)) ** 2)
    a = np.clip((d - .55) / .65, 0, 1) ** 1.6 * .85
    bottom = np.clip((y - H * .66) / (H * .34), 0, 1) ** 1.4 * .55
    a = np.clip(a + bottom * (1 - a), 0, .92)
    p = np.zeros((H, W, 4), np.float32); p[..., 0] = .02 * a; p[..., 1] = .01 * a; p[..., 2] = .05 * a; p[..., 3] = a
    save(p, "vignette.png")


# ------------------------------------------------------------------ light leaks (blend add)
def light_leaks():
    p = np.zeros((H, W, 3), np.float32)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    for cx, cy, rad, col, k in [(-100, 80, 900, (1, .18, .54), .55), (W + 60, 260, 800, (.36, .83, 1), .40),
                                (W * .5, -200, 900, (.6, .36, 1), .35), (W * .2, H + 100, 700, (.9, .1, .5), .30)]:
        g = np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (2 * (rad * .5) ** 2))) * k
        p += g[..., None] * np.array(col, np.float32)
    p = np.clip(p, 0, 1)
    img = np.concatenate([p, np.ones((H, W, 1), np.float32)], -1)
    Image.fromarray((img * 255).astype(np.uint8), "RGBA").save(os.path.join(OUT, "light_leaks.png"))


# ------------------------------------------------------------------ typography band
def type_band():
    word = "CONCLAVE"
    font = ImageFont.truetype(FONT, 150)
    seg = word + "      "
    tw = int(font.getlength(seg))
    reps = 3
    bw, bh = tw * reps, 220
    im = Image.new("L", (bw + 200, bh), 0)
    d = ImageDraw.Draw(im)
    for i in range(reps):
        d.text((100 + i * tw, 20), word, font=font, fill=255)
    # italic skew
    sk = .32
    im = im.transform(im.size, Image.AFFINE, (1, sk, -sk * bh * .5, 0, 1, 0), Image.BICUBIC)
    a = np.asarray(im).astype(np.float32) / 255
    a = a[:, 100:100 + tw * reps]  # tileable crop (period tw)
    # outline-only look on alternating copies: hollow letters
    er = cv2.erode((a > .5).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32)
    hollow = np.clip(a - er, 0, 1)
    period = tw
    mask = (np.arange(a.shape[1]) // period) % 2 == 1
    a2 = a.copy(); a2[:, mask] = hollow[:, mask]
    p = np.zeros(a2.shape + (4,), np.float32)
    p[..., 0] = CYAN[0] * a2; p[..., 1] = CYAN[1] * a2; p[..., 2] = CYAN[2] * a2; p[..., 3] = a2
    p = glow(p, ((2, .9), (10, .6)))
    save(p, "type_band.png")
    return tw


# ------------------------------------------------------------------ podium (foreground console)
def podium():
    pw, ph = 2400, 560
    s, c = surf(pw, ph)
    top = 120
    # body
    g = cairo.LinearGradient(0, top, 0, ph)
    g.add_color_stop_rgba(0, .07, .08, .16, 1); g.add_color_stop_rgba(.35, .035, .04, .09, 1); g.add_color_stop_rgba(1, .01, .01, .03, 1)
    c.move_to(0, top + 60); c.curve_to(pw * .3, top - 10, pw * .7, top - 10, pw, top + 60)
    c.line_to(pw, ph); c.line_to(0, ph); c.close_path(); c.set_source(g); c.fill()
    # top surface (desk plate)
    g = cairo.LinearGradient(0, top - 30, 0, top + 70)
    g.add_color_stop_rgba(0, .30, .33, .50, 1); g.add_color_stop_rgba(1, .10, .11, .20, 1)
    c.move_to(0, top + 60); c.curve_to(pw * .3, top - 10, pw * .7, top - 10, pw, top + 60)
    c.line_to(pw, top + 100); c.curve_to(pw * .7, top + 30, pw * .3, top + 30, 0, top + 100); c.close_path()
    c.set_source(g); c.fill()
    base = to_np(s)
    # vertical panel seams + light strips
    s, c = surf(pw, ph)
    for i in range(1, 12):
        x = pw * i / 12.0
        yy = top + 60 - 70 * math.sin(math.pi * i / 12.0) + 40
        c.set_source_rgba(0, 0, 0, .55); c.set_line_width(4); c.move_to(x, yy + 20); c.line_to(x + (x - pw / 2) * .05, ph); c.stroke()
    seams = to_np(s)
    s, c = surf(pw, ph)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(0, 12):
        x = pw * (i + .5) / 12.0
        yy = top + 60 - 70 * math.sin(math.pi * (i + .5) / 12.0) + 70
        c.set_source_rgba(*CYAN, .95); c.set_line_width(7)
        c.move_to(x - 40, yy + 30); c.line_to(x + 40, yy + 30); c.stroke()
        c.set_source_rgba(*CYAN, .55); c.set_line_width(3)
        for k in range(5):
            xx = x - 60 + k * 30
            c.move_to(xx, yy + 70); c.line_to(xx + (xx - pw / 2) * .03, yy + 220); c.stroke()
    # neon rim along the desk edge
    c.set_source_rgba(*CYAN, 1); c.set_line_width(4)
    c.move_to(0, top + 100); c.curve_to(pw * .3, top + 30, pw * .7, top + 30, pw, top + 100); c.stroke()
    c.set_source_rgba(1, .45, .8, .9); c.set_line_width(2.5)
    c.move_to(0, top + 60); c.curve_to(pw * .3, top - 10, pw * .7, top - 10, pw, top + 60); c.stroke()
    lights = glow(to_np(s), ((2, 1), (10, .9), (30, .6)))
    out = seams + base * (1 - seams[..., 3:4])
    out = lights + out * (1 - lights[..., 3:4])
    # fade bottom to black-ish & soft top edge glow over the body only
    save(out, "podium.png")


# ------------------------------------------------------------------ nameplate card
CW, CH = 420, 620
CARD_PTS = [(70, 0), (CW, 40), (CW - 70, CH), (0, CH - 40)]


def card():
    s, c = surf(CW, CH)
    c.move_to(*CARD_PTS[0]); [c.line_to(*p) for p in CARD_PTS[1:]]; c.close_path()
    c.set_source_rgba(1, 1, 1, 1); c.fill()
    save(to_np(s), "card_mask.png")
    # base: dark gradient (under the face) with bottom plate for the name
    s, c = surf(CW, CH)
    c.move_to(*CARD_PTS[0]); [c.line_to(*p) for p in CARD_PTS[1:]]; c.close_path(); c.clip()
    g = cairo.LinearGradient(0, 0, 0, CH)
    g.add_color_stop_rgba(0, .05, .05, .12, 1); g.add_color_stop_rgba(1, .02, .02, .06, 1)
    c.set_source(g); c.paint()
    save(to_np(s), "card_base.png")
    # name plate gradient overlay (bottom)
    s, c = surf(CW, CH)
    c.move_to(*CARD_PTS[0]); [c.line_to(*p) for p in CARD_PTS[1:]]; c.close_path(); c.clip()
    g = cairo.LinearGradient(0, CH * .55, 0, CH)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(.45, .02, .01, .06, .85); g.add_color_stop_rgba(1, .02, .01, .06, .97)
    c.set_source(g); c.paint()
    save(to_np(s), "card_shade.png")
    # frame (white, tinted at runtime) with glow, slightly outside
    pad = 40
    s, c = surf(CW + pad * 2, CH + pad * 2)
    c.translate(pad, pad)
    c.set_line_join(cairo.LINE_JOIN_MITER)
    c.move_to(*CARD_PTS[0]); [c.line_to(*p) for p in CARD_PTS[1:]]; c.close_path()
    c.set_source_rgba(1, 1, 1, 1); c.set_line_width(5); c.stroke()
    # inner thin line
    ins = [(84, 16), (CW - 16, 52), (CW - 82, CH - 16), (16, CH - 52)]
    c.move_to(*ins[0]); [c.line_to(*p) for p in ins[1:]]; c.close_path()
    c.set_source_rgba(1, 1, 1, .35); c.set_line_width(1.5); c.stroke()
    # notch accents
    c.set_source_rgba(1, 1, 1, 1)
    c.move_to(70, 0); c.line_to(150, 11); c.line_to(140, 26); c.line_to(66, 16); c.close_path(); c.fill()
    c.move_to(CW - 70, CH); c.line_to(CW - 150, CH - 11); c.line_to(CW - 140, CH - 26); c.line_to(CW - 66, CH - 16); c.close_path(); c.fill()
    save(glow(to_np(s), ((2, 1), (8, .8), (20, .5))), "card_frame.png")


# ------------------------------------------------------------------ emblem (Kami eye)
def emblem():
    w, h = 300, 200
    s, c = surf(w, h)
    cx, cy = 150, 95
    c.set_line_width(5)
    c.set_source_rgba(*MAG, 1)
    # eye shape
    c.move_to(cx - 110, cy); c.curve_to(cx - 50, cy - 70, cx + 50, cy - 70, cx + 110, cy)
    c.curve_to(cx + 50, cy + 70, cx - 50, cy + 70, cx - 110, cy); c.close_path(); c.stroke()
    c.arc(cx, cy, 30, 0, 6.3); c.stroke()
    c.arc(cx, cy, 12, 0, 6.3); c.fill()
    # crown ticks
    for k in range(-2, 3):
        a = -math.pi / 2 + k * .32
        c.move_to(cx + math.cos(a) * 62, cy + math.sin(a) * 62 - 6); c.line_to(cx + math.cos(a) * 86, cy + math.sin(a) * 86 - 6); c.stroke()
    save(glow(to_np(s), ((2, 1), (8, .9), (22, .6))), "emblem.png")


# ------------------------------------------------------------------ whip streaks
def whip():
    ww = 2600
    s, c = surf(ww, H)
    r = random.Random(3)
    for _ in range(140):
        y = r.uniform(0, H); L = r.uniform(300, 1400); x = r.uniform(-200, ww)
        t = r.uniform(1, 9)
        col = r.choice([(1, 1, 1), CYAN, (1, .5, .85)])
        g = cairo.LinearGradient(x, 0, x + L, 0)
        g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(.5, *col, r.uniform(.25, .7)); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.rectangle(x, y, L, t); c.fill()
    p = to_np(s)
    p = cv2.GaussianBlur(p, (0, 0), sigmaX=6, sigmaY=.8)
    save(p, "whip.png")


# ------------------------------------------------------------------ radial burst (shout)
def burst():
    s, c = surf(W, H)
    r = random.Random(11)
    cx, cy = W * .5, H * .42
    for _ in range(170):
        a = r.uniform(0, 2 * math.pi); w = r.uniform(.004, .022)
        r0 = r.uniform(330, 560); r1 = 1500
        col = r.choice([(1, 1, 1), (1, 1, 1), CYAN, (1, .6, .9)])
        g = cairo.RadialGradient(cx, cy, r0, cx, cy, r1)
        g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(.25, *col, r.uniform(.5, .95)); g.add_color_stop_rgba(1, *col, .9)
        c.move_to(cx + math.cos(a - w) * r0, cy + math.sin(a - w) * r0)
        c.line_to(cx + math.cos(a) * r1, cy + math.sin(a) * r1)
        c.line_to(cx + math.cos(a + w) * r0, cy + math.sin(a + w) * r0)
        c.close_path(); c.set_source(g); c.fill()
    p = to_np(s)
    save(glow(p, ((3, .6),)), "burst.png")


# ------------------------------------------------------------------ dialogue band
def say_band():
    bw, bh = 1920, 330
    s, c = surf(bw, bh)
    g = cairo.LinearGradient(0, 0, 0, bh)
    g.add_color_stop_rgba(0, .01, .01, .04, 0); g.add_color_stop_rgba(.28, .01, .01, .04, .78); g.add_color_stop_rgba(1, .01, .0, .03, .94)
    c.set_source(g); c.rectangle(0, 0, bw, bh); c.fill()
    # slanted magenta accent shapes at left & right
    c.set_source_rgba(*MAG, .55)
    c.move_to(0, 120); c.line_to(140, 96); c.line_to(70, bh); c.line_to(0, bh); c.close_path(); c.fill()
    c.set_source_rgba(*VIO, .35)
    c.move_to(bw, 80); c.line_to(bw - 200, 112); c.line_to(bw - 120, bh); c.line_to(bw, bh); c.close_path(); c.fill()
    base = to_np(s)
    s, c = surf(bw, bh)
    c.set_source_rgba(*MAG, .95); c.set_line_width(2.5)
    c.move_to(0, 104); c.line_to(bw, 74); c.stroke()
    c.set_source_rgba(*CYAN, .7); c.set_line_width(1.5)
    c.move_to(160, 114); c.line_to(720, 104); c.stroke()
    ln = glow(to_np(s), ((2, 1), (8, .7)))
    save(ln + base * (1 - ln[..., 3:4]), "say_band.png")


# ------------------------------------------------------------------ scanlines (kami monitor)
def scanlines():
    p = np.zeros((H, W, 4), np.float32)
    p[::4, :, 3] = .22; p[1::4, :, 3] = .10
    save(p, "scanlines.png")


neon_frame(21, "frame_a.png")
neon_frame(58, "frame_b.png")
vignette(); light_leaks(); tw = type_band(); podium(); card(); emblem(); whip(); burst(); say_band(); scanlines()
print("type period", tw)


# ------------------------------------------------------------------ graded / pre-blurred conclave views
def graded_backgrounds(scene_dir):
    for i in (1, 2, 3):
        src = os.path.join(scene_dir, "conclave%d.png" % i)
        if not os.path.exists(src):
            continue
        a = np.asarray(Image.open(src).convert("RGB")).astype(np.float32) / 255
        a = a * np.array((0.80, 0.68, 1.0), np.float32)
        a = (a - .5) * 1.28 + .5
        a = np.clip(a * .52, 0, 1)
        g = a.mean(-1, keepdims=True); a = np.clip(g + (a - g) * 1.18, 0, 1)
        a = cv2.GaussianBlur(a, (0, 0), 1.8)
        Image.fromarray((a * 255 + .5).astype(np.uint8)).save(os.path.join(OUT, "bg_conclave%d.png" % i))


if len(sys.argv) > 3:
    graded_backgrounds(sys.argv[3])
