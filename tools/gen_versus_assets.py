"""Génère les assets du mini-jeu VERSUS (game/minijeu/versus_assets/).

Usage : python tools/gen_versus_assets.py game/minijeu/versus_assets
Dépendances : cairocffi, numpy, opencv-python.

Tous les assets sont blancs/neutres : la couleur est appliquée en jeu
par TintMatrix (cyan Noam, magenta adversaire, couleur signature).
La géométrie de la fracture DOIT rester identique à VS_FRACTURE_PATH.
"""
import os
import sys

import cairocffi as cairo
import cv2
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else "game/minijeu/versus_assets"
os.makedirs(OUT, exist_ok=True)

H = 1080
# Décalages horizontaux de la fracture (dx, y) — copiés dans versus.rpy.
PATH = [(0, -10), (10, 120), (-14, 210), (18, 300), (-30, 395), (44, 470),
        (-6, 560), (22, 650), (-16, 760), (12, 850), (-24, 950), (8, 1090)]


def surface(w, h):
    return cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)


def to_np(surf):
    w, h = surf.get_width(), surf.get_height()
    a = np.frombuffer(surf.get_data(), np.uint8).reshape(h, surf.get_stride() // 4, 4)[:, :w]
    return a.copy()  # BGRA prémultiplié


def save(arr_bgra_premul, name):
    a = arr_bgra_premul.astype(np.float32)
    alpha = a[..., 3:4]
    rgb = np.where(alpha > 0, a[..., :3] * 255.0 / np.maximum(alpha, 1), 0)
    out = np.concatenate([np.clip(rgb, 0, 255), alpha], axis=2).astype(np.uint8)
    cv2.imwrite(os.path.join(OUT, name), out)


def glow(arr, radius, gain=1.0):
    k = radius * 2 + 1
    b = cv2.GaussianBlur(arr.astype(np.float32), (k, k), radius / 2.0)
    return np.clip(b * gain, 0, 255)


def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)


# ---------------------------------------------------------------- fracture
FW, FC = 240, 120
s = surface(FW, H)
c = cairo.Context(s)
c.set_line_join(cairo.LINE_JOIN_MITER)
c.set_source_rgba(1, 1, 1, 1)
poly(c, [(FC + dx, y) for dx, y in PATH])
c.set_line_width(5)
c.stroke()
# éclats secondaires aux angles
for (dx, y), sign in zip(PATH[2:-2:2], (1, -1, 1, -1, 1)):
    c.move_to(FC + dx, y)
    c.line_to(FC + dx + sign * 34, y + 26)
    c.set_line_width(2)
    c.stroke()
core = to_np(s)
save(core, "vs_fracture_core.png")
save(np.clip(glow(core, 24, 2.2) + glow(core, 6, 1.2), 0, 255), "vs_fracture_glow.png")

# ---------------------------------------------------------------- masques
# Masques 4000 px, bord à x = 2000 : en jeu, crop=(2000 - bx, 0, 1920, 1080).
EDGE = 2000
for name, right in (("vs_mask_right.png", True), ("vs_mask_left.png", False)):
    W = 4000
    s = surface(W, H)
    c = cairo.Context(s)
    c.set_source_rgba(1, 1, 1, 1)
    if right:
        pts = [(EDGE + dx, y) for dx, y in PATH] + [(W, H + 20), (W, -20)]
    else:
        pts = [(EDGE + dx, y) for dx, y in PATH] + [(0, H + 20), (0, -20)]
    poly(c, pts)
    c.close_path()
    c.fill()
    save(to_np(s), name)

# ---------------------------------------------------------------- options
OW, OH, SL = 600, 92, 24


def chip(ctx, inset=0.0):
    poly(ctx, [(SL + inset, inset), (OW - inset, inset), (OW - SL - inset, OH - inset), (inset, OH - inset)])
    ctx.close_path()


s = surface(OW, OH)
c = cairo.Context(s)
chip(c, 2)
c.set_source_rgba(0.03, 0.04, 0.08, 0.86)
c.fill_preserve()
c.set_source_rgba(1, 1, 1, 1)
c.set_line_width(3)
c.stroke()
c.set_source_rgba(1, 1, 1, 0.9)
c.rectangle(SL + 10, 6, 90, 4)
c.fill()
c.rectangle(OW - SL - 110, OH - 10, 90, 4)
c.fill()
save(to_np(s), "vs_option.png")

s = surface(OW, OH)
c = cairo.Context(s)
chip(c, 5)
c.set_source_rgba(1, 1, 1, 1)
c.fill()
save(to_np(s), "vs_option_fill.png")

PAD = 40
s = surface(OW + PAD * 2, OH + PAD * 2)
c = cairo.Context(s)
c.translate(PAD, PAD)
chip(c, 2)
c.set_source_rgba(1, 1, 1, 1)
c.set_line_width(6)
c.stroke()
save(glow(to_np(s), 16, 2.0), "vs_option_glow.png")

# ---------------------------------------------------------------- projectile
SW, SH = 300, 80
s = surface(SW, SH)
c = cairo.Context(s)
cy = SH / 2
# traînée
grad = cairo.LinearGradient(0, 0, SW - 80, 0)
grad.add_color_stop_rgba(0, 1, 1, 1, 0)
grad.add_color_stop_rgba(1, 1, 1, 1, 0.85)
c.set_source(grad)
poly(c, [(0, cy - 2), (SW - 80, cy - 12), (SW - 80, cy + 12), (0, cy + 2)])
c.close_path()
c.fill()
# pointe hexagonale
c.set_source_rgba(1, 1, 1, 1)
poly(c, [(SW - 96, cy - 18), (SW - 34, cy - 18), (SW - 8, cy), (SW - 34, cy + 18), (SW - 96, cy + 18), (SW - 84, cy)])
c.close_path()
c.fill()
shard = to_np(s)
save(np.clip(glow(shard, 14, 1.6) + shard, 0, 255), "vs_shard.png")

# ---------------------------------------------------------------- plaque de nom
PW, PH, PS = 620, 120, 34
s = surface(PW, PH)
c = cairo.Context(s)
poly(c, [(PS, 3), (PW - 3, 3), (PW - PS, PH - 3), (3, PH - 3)])
c.close_path()
c.set_source_rgba(0.02, 0.02, 0.05, 0.88)
c.fill_preserve()
c.set_source_rgba(1, 1, 1, 1)
c.set_line_width(4)
c.stroke()
c.rectangle(PS + 16, PH - 18, 160, 6)
c.fill()
save(to_np(s), "vs_plate.png")

print("assets écrits dans", OUT)
