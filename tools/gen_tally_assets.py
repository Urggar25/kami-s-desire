"""Génère les assets du dépouillement (game/minijeu/tally_assets/).

Usage : python tools/gen_tally_assets.py game/minijeu/tally_assets
Dépendances : cairocffi, numpy, opencv-python.

Même grammaire que tools/gen_versus_assets.py : formes biseautées,
assets blancs/neutres teintés en jeu par TintMatrix
(cyan POUR, ambre ABSTENTION, rouge CONTRE, magenta Kami).
"""
import math
import os
import sys

import cairocffi as cairo
import cv2
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else "game/minijeu/tally_assets"
os.makedirs(OUT, exist_ok=True)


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
    ctx.close_path()


def slant(w, h, sl, inset=0.0, ox=0.0, oy=0.0):
    i = inset
    return [(ox + sl + i, oy + i), (ox + w - i, oy + i), (ox + w - sl - i, oy + h - i), (ox + i, oy + h - i)]


DARK = (0.03, 0.03, 0.07, 0.90)

# ---------------------------------------------------------------- bulletin
BW, BH, BS = 240, 320, 22


def ballot_base(c):
    poly(c, slant(BW, BH, BS, 3))
    c.set_source_rgba(*DARK)
    c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 1)
    c.set_line_width(4)
    c.stroke()
    # filet intérieur
    poly(c, slant(BW, BH, BS, 13))
    c.set_source_rgba(1, 1, 1, 0.28)
    c.set_line_width(1.5)
    c.stroke()
    # accents (même signature que vs_option)
    c.set_source_rgba(1, 1, 1, 0.95)
    c.rectangle(BS + 18, 8, 70, 5)
    c.fill()
    c.rectangle(BW - BS - 90, BH - 13, 70, 5)
    c.fill()


# Dos : bulletin scellé (anonyme).
s = surface(BW, BH)
c = cairo.Context(s)
ballot_base(c)
c.save()
poly(c, slant(BW, BH, BS, 14))
c.clip()
c.set_source_rgba(1, 1, 1, 0.07)
c.set_line_width(10)
for k in range(-BH, BW + BH, 28):
    c.move_to(k, 0)
    c.line_to(k - BH * 0.6, BH)
    c.stroke()
c.restore()
cx, cy = BW / 2.0, BH / 2.0
# sceau hexagonal
for r, lw, a in ((54, 4, 1.0), (42, 1.5, 0.55)):
    pts = [(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    poly(c, pts)
    c.set_source_rgba(1, 1, 1, a)
    c.set_line_width(lw)
    c.stroke()
poly(c, [(cx, cy - 22), (cx + 16, cy), (cx, cy + 22), (cx - 16, cy)])
c.set_source_rgba(1, 1, 1, 1)
c.fill()
# bande de scellé
c.set_source_rgba(1, 1, 1, 0.85)
c.rectangle(BS + 6, cy - 3, 30, 6)
c.fill()
c.rectangle(BW - BS - 36, cy - 3, 30, 6)
c.fill()
save(to_np(s), "tl_ballot_back.png")

# Face : cadre vide, le verdict est écrit en jeu.
s = surface(BW, BH)
c = cairo.Context(s)
ballot_base(c)
c.set_source_rgba(1, 1, 1, 0.5)
c.rectangle(BS + 10, 54, BW - 2 * BS - 20, 2)
c.fill()
c.rectangle(BS - 6, BH - 64, BW - 2 * BS - 10, 2)
c.fill()
save(to_np(s), "tl_ballot_face.png")

# Remplissage (teinte de fond de la face).
s = surface(BW, BH)
c = cairo.Context(s)
poly(c, slant(BW, BH, BS, 8))
c.set_source_rgba(1, 1, 1, 1)
c.fill()
save(to_np(s), "tl_ballot_fill.png")

PAD = 50
s = surface(BW + PAD * 2, BH + PAD * 2)
c = cairo.Context(s)
poly(c, slant(BW, BH, BS, 3, PAD, PAD))
c.set_source_rgba(1, 1, 1, 1)
c.set_line_width(8)
c.stroke()
save(glow(to_np(s), 22, 2.2), "tl_ballot_glow.png")

# ---------------------------------------------------------------- jauges
GW, GH, GS = 300, 24, 10
s = surface(GW, GH)
c = cairo.Context(s)
poly(c, slant(GW, GH, GS, 1.5))
c.set_source_rgba(1, 1, 1, 0.08)
c.fill_preserve()
c.set_source_rgba(1, 1, 1, 0.55)
c.set_line_width(1.5)
c.stroke()
save(to_np(s), "tl_segment.png")

s = surface(GW, GH)
c = cairo.Context(s)
poly(c, slant(GW, GH, GS, 3))
c.set_source_rgba(1, 1, 1, 1)
c.fill()
c.set_source_rgba(0, 0, 0, 0)
save(to_np(s), "tl_segment_fill.png")

s = surface(GW + 60, GH + 60)
c = cairo.Context(s)
poly(c, slant(GW, GH, GS, 3, 30, 30))
c.set_source_rgba(1, 1, 1, 1)
c.fill()
save(glow(to_np(s), 12, 1.8), "tl_segment_glow.png")

# ---------------------------------------------------------------- pastilles de bulletins
PW, PH, PS = 56, 22, 9
s = surface(PW, PH)
c = cairo.Context(s)
poly(c, slant(PW, PH, PS, 1.5))
c.set_source_rgba(0.03, 0.03, 0.07, 0.85)
c.fill_preserve()
c.set_source_rgba(1, 1, 1, 0.75)
c.set_line_width(2)
c.stroke()
save(to_np(s), "tl_pip.png")

s = surface(PW, PH)
c = cairo.Context(s)
poly(c, slant(PW, PH, PS, 4))
c.set_source_rgba(1, 1, 1, 1)
c.fill()
save(to_np(s), "tl_pip_fill.png")

# ---------------------------------------------------------------- crochets de colonne
CW, CH, L = 470, 440, 64
s = surface(CW, CH)
c = cairo.Context(s)
c.set_source_rgba(1, 1, 1, 1)
c.set_line_width(4)
c.set_line_join(cairo.LINE_JOIN_MITER)
sk = 40  # biais
P = [(sk + 3, 3), (CW - 3, 3), (CW - sk - 3, CH - 3), (3, CH - 3)]
for i, p in enumerate(P):
    for q in (P[i - 1], P[(i + 1) % 4]):
        d = math.hypot(q[0] - p[0], q[1] - p[1])
        t = L / d
        c.move_to(*p)
        c.line_to(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
        c.stroke()
c.set_source_rgba(1, 1, 1, 0.22)
c.set_line_width(1.5)
poly(c, [(x + (0 if i in (1, 2) else 0), y) for i, (x, y) in enumerate(P)])
c.stroke()
save(to_np(s), "tl_column.png")

# ---------------------------------------------------------------- urne
UW, UH = 560, 110
s = surface(UW, UH)
c = cairo.Context(s)
poly(c, [(40, 6), (UW - 40, 6), (UW - 4, UH - 6), (4, UH - 6)])
c.set_source_rgba(*DARK)
c.fill_preserve()
c.set_source_rgba(1, 1, 1, 0.9)
c.set_line_width(3)
c.stroke()
# fente
poly(c, [(140, UH / 2 - 7), (UW - 140, UH / 2 - 7), (UW - 132, UH / 2 + 7), (132, UH / 2 + 7)])
c.set_source_rgba(1, 1, 1, 1)
c.fill()
for k in range(9):
    x = 70 + k * 52.5
    c.rectangle(x, UH - 20, 18, 4)
    c.set_source_rgba(1, 1, 1, 0.5)
    c.fill()
save(to_np(s), "tl_urn.png")

s = surface(UW + 120, UH + 120)
c = cairo.Context(s)
poly(c, [(60 + 140, 60 + UH / 2 - 7), (60 + UW - 140, 60 + UH / 2 - 7), (60 + UW - 132, 60 + UH / 2 + 7), (60 + 132, 60 + UH / 2 + 7)])
c.set_source_rgba(1, 1, 1, 1)
c.fill()
save(glow(to_np(s), 26, 3.0), "tl_urn_glow.png")

# ---------------------------------------------------------------- bandeau d'amendement
AW, AH, AS = 1400, 140, 40
s = surface(AW, AH)
c = cairo.Context(s)
poly(c, slant(AW, AH, AS, 2))
c.set_source_rgba(0.03, 0.03, 0.07, 0.86)
c.fill_preserve()
c.set_source_rgba(1, 1, 1, 1)
c.set_line_width(3)
c.stroke()
c.set_source_rgba(1, 1, 1, 0.9)
c.rectangle(AS + 16, 7, 160, 4)
c.fill()
c.rectangle(AW - AS - 176, AH - 11, 160, 4)
c.fill()
save(to_np(s), "tl_banner.png")

# ---------------------------------------------------------------- tampon de verdict
TW, TH = 1180, 230
s = surface(TW, TH)
c = cairo.Context(s)
c.set_source_rgba(1, 1, 1, 1)
c.set_line_width(10)
poly(c, slant(TW, TH, 50, 10))
c.stroke()
c.set_line_width(3)
poly(c, slant(TW, TH, 50, 26))
c.stroke()
st = to_np(s)
# usure « tampon encreur »
rng = np.random.default_rng(7)
noise = rng.random((TH // 3 + 1, TW // 3 + 1)).astype(np.float32)
noise = cv2.resize(cv2.GaussianBlur(noise, (5, 5), 1.2), (TW, TH))
keep = (noise > 0.36).astype(np.float32)[..., None]
save((st.astype(np.float32) * keep).astype(np.uint8), "tl_stamp.png")

# ---------------------------------------------------------------- halo de révélation
HR = 560
s = surface(HR, HR)
c = cairo.Context(s)
cx = cy = HR / 2.0
c.set_source_rgba(1, 1, 1, 1)
c.set_line_width(5)
c.arc(cx, cy, 200, 0, 2 * math.pi)
c.stroke()
c.set_line_width(2)
for k in range(48):
    a = math.radians(k * 7.5)
    r0, r1 = (214, 238) if k % 4 == 0 else (218, 228)
    c.move_to(cx + r0 * math.cos(a), cy + r0 * math.sin(a))
    c.line_to(cx + r1 * math.cos(a), cy + r1 * math.sin(a))
    c.stroke()
ring = to_np(s)
save(np.clip(glow(ring, 18, 1.8) + ring, 0, 255), "tl_halo.png")

print("assets écrits dans", OUT)
