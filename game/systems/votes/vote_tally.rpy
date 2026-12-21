# ============================================================
# systems/votes/vote_tally.rpy — Dépouillement animé (scrutin secret)
#
# Habillage VERSUS : écran coupé par la fracture, POUR (cyan) à gauche,
# CONTRE (rouge) à droite, ABSTENTION (ambre) au centre bas.
# Chaque bulletin sort de l'urne, se retourne, puis file en éclat vers
# sa jauge. Aucun nom n'est jamais affiché (bulletins numérotés).
# Premier CONTRE = VETO immédiat (règle d'unanimité), mis en scène.
#
# Logique inchangée : vote_phase3_tally_step() dépouille, les appelants
# préparent vote_phase3_results / vote_phase3_pending_votes puis :
#   $ renpy.call_screen("vote_phase3_tally_screen")
# Clic / Espace : accélère le dépouillement, puis passe le verdict.
#
# Assets : systems/votes/tally_assets/ (tools/gen_tally_assets.py)
# + minijeu/versus_assets/ + images/trial/.
# ============================================================

init -1 python:
    import math as _tl_math
    import time as _tl_time

    TL_DIR = "systems/votes/tally_assets/"
    TL_VS = "minijeu/versus_assets/"
    TL_TRIAL = "images/trial/"
    TL_FONT = "fonts/Rajdhani-SemiBold.ttf"
    TL_COLORS = {"pour": "#5cd3ff", "abstention": "#ffb84d", "contre": "#ff405c"}
    TL_KAMI = "#ff2e8a"
    TL_INK = "#05030a"
    TL_LABEL = {"pour": _("POUR"), "abstention": _("ABSTENTION"), "contre": _("CONTRE")}
    TL_KEYS = ("pour", "abstention", "contre")

    TL_INTRO = 0.9
    TL_CARD = (960, 622)       # centre du bulletin révélé
    TL_URN_Y = 372
    TL_COL_Y = 368
    TL_COL_X = {"pour": 80, "contre": 1370}
    TL_COL_W, TL_COL_H, TL_COL_SLANT = 470, 440, 40
    TL_SEG_W = 200
    TL_GAUGE_TOP, TL_GAUGE_BOTTOM = 112, 412
    TL_ABST = (660, 846)       # boîte ABSTENTION (vs_option 600×92)
    # Chronologie d'un bulletin (s, multipliée par la vitesse).
    TL_T_FLIP, TL_T_SHOW, TL_T_FLY, TL_T_ARRIVE = 0.24, 0.36, 0.82, 1.08
    TL_GAP = 1.0               # intervalle entre deux bulletins
    TL_FAST = 0.45             # facteur de vitesse après un clic

    def _tl_ease(t):
        t = max(0.0, min(1.0, t))
        return t * t * (3.0 - 2.0 * t)

    def _tl_out(t):
        t = max(0.0, min(1.0, t))
        return 1.0 - (1.0 - t) ** 3

    def tl_icon(kind, color, s=1.0):
        """Pictogramme + / = / − dessiné en aplats (indépendant de la police)."""
        w, h, g = int(64 * s), max(3, int(13 * s)), int(12 * s)
        bars = []
        if kind == "pour":
            bars.append(Transform(Solid(color), xysize=(w, h), xpos=0, ypos=(w - h) // 2))
            bars.append(Transform(Solid(color), xysize=(h, w), xpos=(w - h) // 2, ypos=0))
        elif kind == "contre":
            bars.append(Transform(Solid(color), xysize=(w, h), xpos=0, ypos=(w - h) // 2))
        else:
            bars.append(Transform(Solid(color), xysize=(w, h), xpos=0, ypos=w // 2 - g // 2 - h))
            bars.append(Transform(Solid(color), xysize=(w, h), xpos=0, ypos=w // 2 + g // 2))
        return Fixed(*bars, xysize=(w, w))

    def tl_plate(label, color, flip=False):
        label = kd_tr(label).replace("{", "{{")
        txt = "{size=+22}{color=%s}%s{/color}{/size}%s" % (color, label[:1], label[1:])
        return Fixed(Transform(TL_VS + "vs_plate.png", matrixcolor=TintMatrix(color), xzoom=(-1.0 if flip else 1.0)),
                     Text(txt, font=TL_FONT, size=44, color="#ffffff", kerning=4,
                          outlines=[(3, TL_INK, 0, 0)], xalign=0.5, yalign=0.42, substitute=False),
                     xysize=(620, 120))

    def tl_text(text, size, color, outline=None, kerning=0, **kw):
        return Text(kd_tr(text), font=TL_FONT, size=size, color=color, kerning=kerning,
                    outlines=outline if outline is not None else [(2, TL_INK, 0, 0)],
                    substitute=False, **kw)

    class KDTallyState(object):
        def __init__(self):
            self.total = 0.0
            self.pt = 0.0
            self._clock = None
            self.phase = "intro"
            pending = len(store.vote_phase3_pending_votes or ())
            self.n = max(1, len(store.vote_phase3_results or ()), pending + store.vote_phase3_tally_index)
            self.reveals = []
            self.pip = {}
            self.revealed = dict.fromkeys(TL_KEYS, 0)
            self.shown = dict.fromkeys(TL_KEYS, 0)
            self.bump = dict.fromkeys(TL_KEYS, -10.0)
            self.shown_idx = 0
            self.next_t = TL_INTRO + 0.2
            self.hold_until = 0.0
            self.fast = False
            self.veto_t = None
            self.flash = None
            self.shake_t = -10.0
            self.shake_amp = 0.0
            self.burst_t = -10.0
            self.adopted = None
            self.result = None
            day = getattr(store, "current_day", 0)
            self.dramatic = day == 3 or (day == 15 and getattr(store, "vote_phase3_amendment_override", None) is not None)

        # ---------------------------------------------- horloge
        def k(self):
            return TL_FAST if self.fast else 1.0

        def at(self, r, offset):
            return r["t0"] + offset * r["k"]

        def tick(self):
            now = _tl_time.monotonic()
            dt = 0.033 if self._clock is None else min(0.1, max(0.0, now - self._clock))
            self._clock = now
            if self.result is not None:
                return self.result
            self.total += dt
            self.pt += dt

            if self.phase == "intro":
                if self.pt >= TL_INTRO:
                    self.phase, self.pt = "run", 0.0
                return None

            for r in self.reveals:
                if not r["shown"] and self.total >= self.at(r, TL_T_SHOW):
                    r["shown"] = True
                    self.on_show(r)
                if not r["arrived"] and self.total >= self.at(r, TL_T_ARRIVE):
                    r["arrived"] = True
                    self.shown[r["vote"]] += 1
                    self.bump[r["vote"]] = self.total
                    self.pip[r["idx"]] = r["vote"]
            self.reveals = [r for r in self.reveals if self.total < self.at(r, TL_T_ARRIVE) + 0.5]

            if store.j3_vote_first_against_hold and self.veto_t is not None and self.total >= self.hold_until:
                store.j3_vote_first_against_hold = False

            if self.phase == "run" and self.total >= self.hold_until:
                if not store.vote_phase3_tally_done:
                    if self.total >= self.next_t:
                        self.spawn()
                elif all(r["arrived"] for r in self.reveals):
                    self.start_verdict()
            elif self.phase == "verdict" and self.pt >= 2.6:
                self.result = True
                return True
            return None

        def spawn(self):
            before = store.vote_phase3_tally_index
            vote_phase3_tally_step(play_sound=False)
            vote = store.vote_phase3_current_vote
            if store.vote_phase3_tally_index == before or vote not in TL_KEYS:
                return
            k = self.k()
            self.reveals.append(dict(vote=vote, idx=before, slot=self.revealed[vote], t0=self.total, k=k,
                                     shown=False, arrived=False, show_t=-10.0))
            self.revealed[vote] += 1
            gap = TL_GAP * k
            # Suspense : dernier bulletin quand rien n'est encore joué.
            if len(store.vote_phase3_pending_votes) == 1 and self.revealed["contre"] == 0:
                gap += 0.7
            self.next_t = self.total + gap
            if not self.fast:
                renpy.sound.play("audio/trailer/trl_swoosh.wav", channel="kd_fx")

        def on_show(self, r):
            r["show_t"] = self.total
            self.shown_idx += 1
            vote = r["vote"]
            if vote == "pour":
                vote_phase3_safe_play("audio/sfx_vote_pour.wav", "audio/sfx_beep.mp3")
            elif vote == "abstention":
                vote_phase3_safe_play("audio/sfx_vote_abstention.wav", "audio/sfx_paper.mp3")
            else:
                vote_phase3_safe_play("audio/sfx_vote_contre.wav", "audio/sfx_tambour.mp3")
            if vote == "contre" and self.veto_t is None:
                self.veto_t = self.total
                self.shake_t, self.shake_amp = self.total, 24.0
                self.flash = (TL_COLORS["contre"], self.total, 0.45)
                self.burst_t = self.total
                self.hold_until = self.total + (2.0 if self.dramatic else 1.3)
                self.next_t = max(self.next_t, self.hold_until)
                renpy.sound.play("audio/sfx_interrupt_impact.wav", channel="kd_fx")

        def start_verdict(self):
            self.phase, self.pt = "verdict", 0.0
            self.adopted = self.shown["contre"] == 0
            color = TL_COLORS["pour"] if self.adopted else TL_COLORS["contre"]
            self.flash = (color, self.total, 0.35)
            self.burst_t = self.total
            self.shake_t, self.shake_amp = self.total, 14.0
            renpy.sound.play("audio/trailer/trl_impact_deep.wav" if self.adopted else "audio/trailer/trl_sub_drop.wav",
                             channel="kd_fx")

        def advance(self):
            if self.phase == "run":
                self.fast = True
            elif self.phase == "verdict" and self.pt > 0.7:
                self.result = True
                return True
            return None

        # ---------------------------------------------- textes
        def counter_text(self):
            return "%s   %02d / %02d" % (kd_tr(_("BULLETIN")), self.shown_idx, self.n)

        def status(self):
            if self.phase == "verdict":
                if self.adopted:
                    return _("Amendement adopté : aucun vote contre."), TL_COLORS["pour"]
                return _("Amendement refusé : au moins un vote contre."), TL_COLORS["contre"]
            if self.veto_t is not None:
                return _("Amendement refusé — dépouillement en cours."), TL_COLORS["contre"]
            if self.shown_idx == 0:
                return _("En attente du premier bulletin..."), "#e8eef4"
            return _("Dépouillement en cours..."), "#e8eef4"

        def hint(self):
            if self.phase == "verdict":
                return _("CLIC : CONTINUER") if self.pt > 0.7 else ""
            if self.fast:
                return _("DÉPOUILLEMENT ACCÉLÉRÉ")
            return _("CLIC : ACCÉLÉRER LE DÉPOUILLEMENT")

        def intro(self, delay=0.0, length=0.45):
            return _tl_out((self.total - delay) / length)

        # ---------------------------------------------- décor
        def shake(self):
            t = self.total - self.shake_t
            if t > 0.4:
                return 0, 0
            a = self.shake_amp * (1.0 - t / 0.4)
            return int(a * _tl_math.sin(t * 90)), int(a * 0.5 * _tl_math.cos(t * 70))

        def band(self, y, angle, color, direction, alpha):
            off = (self.total * 120.0) % 2535
            off = -off if direction > 0 else off - 2535
            tile = Fixed(Image(TL_TRIAL + "type_band.png"),
                         Transform(TL_TRIAL + "type_band.png", xpos=2535),
                         xysize=(5070, 220))
            return Transform(tile, xpos=int(off) - 300, ypos=y, rotate=angle, alpha=alpha,
                             matrixcolor=TintMatrix(color))

        def half(self, left):
            if left:
                bg, tint, veil = TL_TRIAL + "bg_conclave1.png", "#7fc8ff", "#020a18bb"
                band = self.band(150, -7, TL_COLORS["pour"], 1, 0.20)
            else:
                bg, tint, veil = TL_TRIAL + "bg_conclave3.png", "#ff6fb6", "#14020cbb"
                band = self.band(560, 6, TL_KAMI, -1, 0.20)
            layers = [Transform(bg, xysize=(1920, 1080), fit="cover",
                                matrixcolor=TintMatrix(tint) * BrightnessMatrix(-0.32)),
                      Solid(veil), band]
            if not left and self.veto_t is not None:
                layers.append(Transform(Solid(TL_COLORS["contre"]),
                                        alpha=0.07 + 0.05 * _tl_math.sin(self.total * 5)))
            if self.phase == "verdict":
                win = self.adopted == left
                layers.append(Transform(Solid("#000000" if not win else (TL_COLORS["pour"] if left else TL_COLORS["contre"])),
                                        alpha=(0.10 if win else 0.45) * _tl_out(self.pt / 0.4)))
            mask = Transform(TL_VS + ("vs_mask_left.png" if left else "vs_mask_right.png"),
                             crop=(2000 - 960, 0, 1920, 1080))
            return AlphaMask(Fixed(*layers, xysize=(1920, 1080)), mask)

        def fracture(self):
            veto = self.veto_t is not None
            if self.phase == "verdict":
                color = TL_COLORS["pour"] if self.adopted else TL_COLORS["contre"]
            else:
                color = TL_COLORS["contre"] if veto else "#cfe8ff"
            jit = renpy.random.randint(-4, 4) if veto and self.phase == "run" else 0
            pulse = 0.7 + 0.3 * _tl_math.sin(self.total * (9 if veto else 3))
            grow = self.intro(0.0, 0.5)
            x = 960 - 120 + jit
            return Fixed(
                Transform(TL_VS + "vs_fracture_glow.png", xpos=x, matrixcolor=TintMatrix(color),
                          blend="add", alpha=pulse * grow),
                Transform(TL_VS + "vs_fracture_core.png", xpos=x, alpha=grow),
                xysize=(1920, 1080))

        def top_bar(self):
            layers, x = [], 0
            for key in TL_KEYS:
                w = int(1920 * self.shown[key] / float(self.n))
                if w > 0:
                    layers.append(Transform(Solid(TL_COLORS[key]), xpos=x, xysize=(w, 6)))
                x += w
            if x < 1920:
                layers.append(Transform(Solid("#ffffff1c"), xpos=x, xysize=(1920 - x, 6)))
            return Fixed(*layers, xysize=(1920, 10))

        def plates(self):
            e = self.intro(0.05, 0.4)
            return Fixed(
                Transform(tl_plate(_("DÉPOUILLEMENT"), TL_COLORS["pour"]), rotate=-4, rotate_pad=False,
                          xpos=30 - int(320 * (1.0 - e)), ypos=34, alpha=e),
                Transform(tl_plate(_("SCRUTIN SECRET"), TL_KAMI, flip=True), rotate=4, rotate_pad=False,
                          xpos=1270 + int(320 * (1.0 - e)), ypos=34, alpha=e),
                xysize=(1920, 200))

        def banner(self):
            e = self.intro(0.15, 0.4)
            layers = [Transform(TL_DIR + "tl_banner.png", xpos=260, ypos=186, alpha=e,
                                matrixcolor=TintMatrix(TL_COLORS["abstention"]))]
            if self.veto_t is not None:
                # Le texte est barré dès le veto : la règle d'unanimité est immédiate.
                p = _tl_out((self.total - self.veto_t - 0.15) / 0.35)
                lines = 1 if len(kd_tr(vote_phase3_amendment_text())) < 92 else 2
                layers.append(Transform(Solid(TL_COLORS["contre"]), xpos=330, ypos=(247 if lines == 1 else 263),
                                        xysize=(max(1, int(1260 * p)), 5)))
            return Fixed(*layers, xysize=(1920, 330))

        def pips(self):
            pw, gap, y = 56, 8, 338
            x0 = 960 - (self.n * pw + (self.n - 1) * gap) // 2
            active = set(r["idx"] for r in self.reveals if not r["arrived"])
            layers = []
            for i in range(self.n):
                e = self.intro(0.25 + 0.025 * i, 0.2)
                x = x0 + i * (pw + gap)
                layers.append(Transform(TL_DIR + "tl_pip.png", xpos=x, ypos=y, alpha=e,
                                        matrixcolor=TintMatrix("#9fb6c8")))
                if i in self.pip:
                    layers.append(Transform(TL_DIR + "tl_pip_fill.png", xpos=x, ypos=y,
                                            matrixcolor=TintMatrix(TL_COLORS[self.pip[i]])))
                elif i in active:
                    blink = 0.35 + 0.65 * abs(_tl_math.sin(self.total * 14))
                    layers.append(Transform(TL_DIR + "tl_pip_fill.png", xpos=x, ypos=y, alpha=blink))
            return Fixed(*layers, xysize=(1920, 360))

        def urn(self):
            e = self.intro(0.3, 0.35)
            busy = any(self.total - r["t0"] < 0.3 * r["k"] for r in self.reveals)
            last = (self.phase == "run" and len(store.vote_phase3_pending_votes) == 1)
            glow = 0.9 if busy else (0.35 + 0.35 * abs(_tl_math.sin(self.total * 6)) if last else 0.25)
            return Fixed(
                Transform(TL_DIR + "tl_urn_glow.png", xpos=960 - 340, ypos=TL_URN_Y - 60,
                          matrixcolor=TintMatrix(TL_COLORS["pour"]), blend="add", alpha=glow * e),
                Transform(TL_DIR + "tl_urn.png", xpos=960 - 280, ypos=TL_URN_Y - int(40 * (1.0 - e)), alpha=e,
                          matrixcolor=TintMatrix("#b9d1df")),
                xysize=(1920, 600))

        # ---------------------------------------------- colonnes
        def seg_geom(self, key, i):
            """(x, y, h) d'un segment de jauge, repère local de la colonne."""
            h = max(8, min(24, int(300 / float(self.n)) - 5))
            y = TL_GAUGE_BOTTOM - (i + 1) * (h + 5) + 5
            lean = TL_COL_SLANT * (1.0 - (y + h * 0.5) / float(TL_COL_H))
            if key == "pour":
                x = 3 + lean + 30
            else:
                x = TL_COL_W - 3 - TL_COL_SLANT * ((y + h * 0.5) / float(TL_COL_H)) - 30 - TL_SEG_W
            return int(x), int(y), h

        def target(self, r):
            if r["vote"] == "abstention":
                return TL_ABST[0] + 500, TL_ABST[1] + 46
            x, y, h = self.seg_geom(r["vote"], min(r["slot"], self.n - 1))
            return TL_COL_X[r["vote"]] + x + TL_SEG_W // 2, TL_COL_Y + y + h // 2

        def column(self, key):
            left = key == "pour"
            color = TL_COLORS[key]
            e = self.intro(0.1, 0.5)
            layers = [Transform(TL_DIR + "tl_column.png", xzoom=(1.0 if left else -1.0),
                                matrixcolor=TintMatrix(color), alpha=0.9)]
            layers.append(Transform(tl_text(TL_LABEL[key], 56, color, [(3, TL_INK, 0, 0)], kerning=6),
                                    xpos=(92 if left else TL_COL_W - 92), xanchor=(0.0 if left else 1.0), ypos=26))
            layers.append(Transform(tl_icon(key, color, 0.55), xpos=(390 if left else 45), ypos=44))

            incoming = set(r["slot"] for r in self.reveals if r["vote"] == key and r["shown"] and not r["arrived"])
            count = self.shown[key]
            bt = self.total - self.bump[key]
            for i in range(self.n):
                x, y, h = self.seg_geom(key, i)
                layers.append(Transform(TL_DIR + "tl_segment.png", xpos=x, ypos=y, xysize=(TL_SEG_W, h),
                                        matrixcolor=TintMatrix(color), alpha=0.55))
                if i < count:
                    layers.append(Transform(TL_DIR + "tl_segment_fill.png", xpos=x, ypos=y, xysize=(TL_SEG_W, h),
                                            matrixcolor=TintMatrix(color), alpha=0.92))
                    if i == count - 1 and bt < 0.6:
                        layers.append(Transform(TL_DIR + "tl_segment_glow.png", xpos=x - 20, ypos=y - 20,
                                                xysize=(TL_SEG_W + 40, h + 40), matrixcolor=TintMatrix(color),
                                                blend="add", alpha=1.0 - bt / 0.6))
                elif i in incoming:
                    blink = 0.3 + 0.5 * abs(_tl_math.sin(self.total * 16))
                    layers.append(Transform(TL_DIR + "tl_segment_fill.png", xpos=x, ypos=y, xysize=(TL_SEG_W, h),
                                            alpha=blink * 0.5))

            pop = 1.0 + 0.35 * (1.0 - _tl_out(bt / 0.3)) if bt < 0.3 else 1.0
            num = tl_text("%d" % count, 170, "#ffffff", [(4, color, 0, 0), (8, TL_INK, 0, 0)])
            cx = 345 if left else TL_COL_W - 345
            layers.append(Transform(num, anchor=(0.5, 0.5), xpos=cx, ypos=250, zoom=pop))
            layers.append(Transform(tl_text(_("VOIX"), 24, "#b9d1df", kerning=8),
                                    xanchor=0.5, xpos=cx, ypos=352))
            if key == "contre" and self.veto_t is not None:
                vt = self.total - self.veto_t
                layers.append(Transform(tl_text(_("VETO"), 30, "#ffffff", [(2, color, 0, 0), (4, TL_INK, 0, 0)], kerning=10),
                                        xanchor=0.5, xpos=cx, ypos=104, alpha=min(1.0, vt / 0.2)))
            dim = 0.0
            if self.phase == "verdict" and (self.adopted != left):
                dim = -0.35 * _tl_out(self.pt / 0.4)
            return Transform(Fixed(*layers, xysize=(TL_COL_W, TL_COL_H)), alpha=e,
                             xoffset=int((-260 if left else 260) * (1.0 - e)),
                             matrixcolor=BrightnessMatrix(dim))

        def abstention(self):
            color = TL_COLORS["abstention"]
            e = self.intro(0.2, 0.45)
            bt = self.total - self.bump["abstention"]
            hot = bt < 0.6
            layers = []
            if hot:
                layers.append(Transform(TL_VS + "vs_option_glow.png", xpos=-40, ypos=-40,
                                        matrixcolor=TintMatrix(color), blend="add", alpha=1.0 - bt / 0.6))
            layers.append(Transform(TL_VS + "vs_option.png", matrixcolor=TintMatrix(color)))
            layers.append(Transform(tl_icon("abstention", color, 0.45), xpos=58, yalign=0.5))
            layers.append(Transform(tl_text(TL_LABEL["abstention"], 34, color, kerning=5), xpos=110, yalign=0.5))
            pop = 1.0 + 0.4 * (1.0 - _tl_out(bt / 0.3)) if bt < 0.3 else 1.0
            layers.append(Transform(tl_text("%d" % self.shown["abstention"], 66, "#ffffff",
                                            [(3, color, 0, 0), (6, TL_INK, 0, 0)]),
                                    anchor=(0.5, 0.5), xpos=500, ypos=46, zoom=pop))
            return Transform(Fixed(*layers, xysize=(600, 92)), alpha=e, yoffset=int(60 * (1.0 - e)))

        # ---------------------------------------------- bulletins
        def card_face(self, r, face):
            color = TL_COLORS[r["vote"]]
            num = "%s %02d" % (kd_tr(_("N°")), r["idx"] + 1)
            if not face:
                return Fixed(Transform(TL_DIR + "tl_ballot_back.png", matrixcolor=TintMatrix("#9fb6c8")),
                             tl_text(num, 22, "#c7d6e2", kerning=4, xalign=0.5, ypos=22),
                             tl_text(_("SCELLÉ"), 20, "#6f8798", kerning=8, xalign=0.5, ypos=268),
                             xysize=(240, 320))
            label = TL_LABEL[r["vote"]]
            return Fixed(Transform(TL_DIR + "tl_ballot_fill.png", matrixcolor=TintMatrix(color), alpha=0.16),
                         Transform(TL_DIR + "tl_ballot_face.png", matrixcolor=TintMatrix(color)),
                         tl_text(num, 22, "#c7d6e2", kerning=4, xalign=0.5, ypos=22),
                         Transform(tl_icon(r["vote"], color, 1.3), xalign=0.5, ypos=92),
                         tl_text(label, 30 if r["vote"] == "abstention" else 44, color,
                                 [(2, TL_INK, 0, 0)], kerning=4, xalign=0.5, ypos=218),
                         xysize=(240, 320))

        def card(self, r):
            u = (self.total - r["t0"]) / r["k"]
            if u < 0 or u > TL_T_ARRIVE:
                return None
            color = TL_COLORS[r["vote"]]
            cx, cy = TL_CARD
            urn_y = TL_URN_Y + 55
            x, y, zoom, alpha = cx, cy, 1.0, 1.0
            if u < TL_T_FLIP:
                p = _tl_out(u / TL_T_FLIP)
                y = urn_y + (cy - urn_y) * p
                zoom = 0.35 + 0.65 * p
                alpha = min(1.0, u / 0.08)
            half = (TL_T_SHOW - TL_T_FLIP) / 2.0
            if u < TL_T_FLIP:
                xz, face = 1.0, False
            elif u < TL_T_FLIP + half:
                xz, face = 1.0 - (u - TL_T_FLIP) / half, False
            elif u < TL_T_SHOW:
                xz, face = (u - TL_T_FLIP - half) / half, True
            else:
                xz, face = 1.0, True
            if TL_T_SHOW <= u < TL_T_SHOW + 0.14:
                zoom *= 1.0 + 0.14 * (1.0 - (u - TL_T_SHOW) / 0.14)
            if u >= TL_T_FLY:
                q = _tl_ease((u - TL_T_FLY) / (TL_T_ARRIVE - TL_T_FLY))
                tx, ty = self.target(r)
                x = cx + (tx - cx) * q * 0.3
                y = cy + (ty - cy) * q * 0.3
                zoom *= 1.0 - 0.6 * q
                alpha *= 1.0 - q
            glow_a = 0.22 if not face else max(0.35, 1.0 - (u - TL_T_SHOW) / 0.5)
            body = Fixed(Transform(TL_DIR + "tl_ballot_glow.png", xpos=-50, ypos=-50, blend="add", alpha=glow_a,
                                   matrixcolor=TintMatrix(color if face else "#cfe8ff")),
                         self.card_face(r, face), xysize=(240, 320))
            return Transform(body, anchor=(0.5, 0.5), xpos=int(x), ypos=int(y),
                             xzoom=max(0.02, xz) * zoom, yzoom=zoom, alpha=max(0.0, alpha))

        def cards(self):
            layers = []
            for r in self.reveals:
                if r["shown"]:
                    ht = self.total - r["show_t"]
                    if ht < 0.55:
                        layers.append(Transform(TL_DIR + "tl_halo.png", anchor=(0.5, 0.5), xpos=TL_CARD[0], ypos=TL_CARD[1],
                                                zoom=0.55 + 0.75 * _tl_out(ht / 0.55), alpha=1.0 - ht / 0.55,
                                                rotate=ht * 70, matrixcolor=TintMatrix(TL_COLORS[r["vote"]]), blend="add"))
                c = self.card(r)
                if c is not None:
                    layers.append(c)
            return Fixed(*layers, xysize=(1920, 1080))

        def shards(self):
            pieces = []
            for r in self.reveals:
                tx, ty = self.target(r)
                ox, oy = TL_CARD
                color = TL_COLORS[r["vote"]]
                for lag, a in ((0.0, 1.0), (0.03, 0.45), (0.06, 0.22)):
                    u = (self.total - r["t0"]) / r["k"] - lag
                    if TL_T_FLY <= u <= TL_T_ARRIVE:
                        q = _tl_ease((u - TL_T_FLY) / (TL_T_ARRIVE - TL_T_FLY))
                        ang = _tl_math.degrees(_tl_math.atan2(ty - oy, tx - ox))
                        pieces.append(Transform(TL_VS + "vs_shard.png", anchor=(0.5, 0.5),
                                                xpos=int(ox + (tx - ox) * q), ypos=int(oy + (ty - oy) * q),
                                                rotate=ang, alpha=a, matrixcolor=TintMatrix(color), blend="add"))
                if r["arrived"]:
                    at = self.total - self.at(r, TL_T_ARRIVE)
                    if at < 0.35:
                        pieces.append(Transform(TL_DIR + "tl_halo.png", anchor=(0.5, 0.5), xpos=tx, ypos=ty,
                                                zoom=0.12 + 0.2 * _tl_out(at / 0.35), alpha=1.0 - at / 0.35,
                                                matrixcolor=TintMatrix(color), blend="add"))
            return Fixed(*pieces, xysize=(1920, 1080))

        # ---------------------------------------------- effets / verdict
        def stamp(self, text, sub, color, t, dur, y, frame_size, text_size):
            slam = _tl_out(t / 0.14)
            alpha = min(1.0, t / 0.05) * (1.0 - _tl_ease((t - (dur - 0.3)) / 0.3))
            fw, fh = frame_size
            body = Fixed(Transform(TL_DIR + "tl_stamp.png", xysize=(fw, fh), matrixcolor=TintMatrix(color)),
                         tl_text(text, text_size, "#ffffff", [(4, color, 0, 0), (9, TL_INK, 0, 0)], kerning=8,
                                 xalign=0.5, yalign=0.5),
                         xysize=(fw, fh))
            layers = [Transform(body, anchor=(0.5, 0.5), xpos=960, ypos=y, rotate=-5,
                                zoom=1.0 + 0.9 * (1.0 - slam), alpha=max(0.0, alpha))]
            if sub:
                sub_a = max(0.0, alpha * _tl_out((t - 0.12) / 0.2))
                layers.append(Transform(Solid("#05030add"), anchor=(0.5, 0.5), xpos=960, ypos=y + fh // 2 + 52,
                                        xysize=(620, 58), alpha=sub_a))
                layers.append(Transform(tl_text(sub, 38, "#ffffff", [(3, color, 0, 0), (6, TL_INK, 0, 0)], kerning=6),
                                        anchor=(0.5, 0.5), xpos=960, ypos=y + fh // 2 + 52,
                                        alpha=max(0.0, alpha * _tl_out((t - 0.12) / 0.2))))
            return layers

        def effects(self):
            layers = []
            bt = self.total - self.burst_t
            if bt < 0.55:
                layers.append(Transform(TL_TRIAL + "burst.png", anchor=(0.5, 0.5), xpos=TL_CARD[0], ypos=TL_CARD[1],
                                        zoom=0.5 + 0.9 * _tl_out(bt / 0.55), alpha=1.0 - bt / 0.55, blend="add"))
            if self.flash:
                color, t0, peak = self.flash
                ft = self.total - t0
                if ft < 0.35:
                    layers.append(Transform(Solid(color), alpha=peak * (1.0 - ft / 0.35)))
            if self.veto_t is not None and self.phase == "run":
                t = self.total - self.veto_t
                dur = self.hold_until - self.veto_t
                if t < dur:
                    layers += self.stamp(_("VETO"), _("AMENDEMENT REJETÉ"), TL_COLORS["contre"], t, dur,
                                         TL_CARD[1] - 20, (560, 170), 120)
            if self.phase == "verdict":
                t = self.pt
                color = TL_COLORS["pour"] if self.adopted else TL_COLORS["contre"]
                layers.append(Transform(Solid(TL_INK), alpha=0.55 * _tl_out(t / 0.3)))
                text = _("AMENDEMENT ADOPTÉ") if self.adopted else _("AMENDEMENT REJETÉ")
                layers += self.stamp(text, None, color, t, 99.0, 540, (1180, 230), 92)
                parts = ["{color=%s}%s  %d{/color}" % (TL_COLORS[k], kd_tr(TL_LABEL[k]), self.shown[k]) for k in TL_KEYS]
                layers.append(Transform(Text("      ".join(parts), font=TL_FONT, size=38, kerning=4,
                                             outlines=[(3, TL_INK, 0, 0)], substitute=False),
                                        anchor=(0.5, 0.5), xpos=960, ypos=730,
                                        alpha=_tl_out((t - 0.25) / 0.3)))
            return Fixed(*layers, xysize=(1920, 1080))


transform tl_fade_in(delay=0.0):
    alpha 0.0
    pause delay
    easeout 0.35 alpha 1.0


# ------------------------------------------------------------
# Écran principal (nom conservé : appelé par tous les scrutins)
# ------------------------------------------------------------
screen vote_phase3_tally_screen():
    modal True
    zorder 230

    default tl = KDTallyState()
    $ sx, sy = tl.shake()
    $ status_text, status_color = tl.status()
    $ amend = kd_tr(vote_phase3_amendment_text())

    timer 0.033 repeat True action Function(tl.tick)

    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    key "dismiss" action Function(tl.advance)

    fixed:
        xoffset sx
        yoffset sy

        add Solid(TL_INK)
        add tl.half(True)
        add tl.half(False)
        add Transform(TL_TRIAL + "light_leaks.png", blend="add", alpha=0.4)
        add tl.fracture()
        add TL_TRIAL + "frame_a.png" alpha 0.55
        add TL_TRIAL + "vignette.png"
        add TL_TRIAL + "scanlines.png" alpha 0.22

        add tl.top_bar()
        add tl.plates()
        text tl.counter_text():
            font TL_FONT
            size 26
            kerning 4
            color "#b9d1df"
            xalign 0.5
            ypos 24
            substitute False

        # --- Amendement soumis au vote.
        add tl.banner()
        vbox:
            xalign 0.5
            ypos 198
            xmaximum 1220
            spacing 4
            at tl_fade_in(0.2)
            text _("AMENDEMENT SOUMIS AU VOTE"):
                font TL_FONT
                size 22
                kerning 6
                color TL_COLORS["abstention"]
                xalign 0.5
            text amend:
                font "fonts/Barlow-SemiBold.ttf"
                size (30 if len(amend) < 110 else 25)
                color "#f2f5f8"
                text_align 0.5
                xalign 0.5
                line_spacing 2
                substitute False

        add tl.pips()
        add tl.column("pour") xpos TL_COL_X["pour"] ypos TL_COL_Y
        add tl.column("contre") xpos TL_COL_X["contre"] ypos TL_COL_Y
        add tl.urn()
        add tl.cards()
        add tl.shards()

        # --- Bandeau bas : statut, abstention, règle.
        add TL_TRIAL + "say_band.png" ypos 750 alpha 0.92
        add tl.abstention() xpos TL_ABST[0] ypos TL_ABST[1]

        vbox:
            xpos 90
            ypos 846
            xsize 540
            spacing 6
            at tl_fade_in(0.3)
            text _("STATUT"):
                font TL_FONT
                size 26
                kerning 5
                color TL_KAMI
            text kd_tr(status_text):
                font "fonts/Barlow-SemiBold.ttf"
                size 32
                color status_color
                line_spacing 2
                substitute False

        vbox:
            xpos 1300
            ypos 846
            xsize 540
            spacing 6
            at tl_fade_in(0.35)
            text _("RÈGLE D’UNANIMITÉ"):
                font TL_FONT
                size 26
                kerning 5
                color TL_COLORS["contre"]
            text _("Un seul vote CONTRE bloque l’amendement. L’abstention ne bloque pas."):
                font "fonts/Barlow-SemiBold.ttf"
                size 26
                color "#d5dde6"
                line_spacing 2

        add tl.effects()

        text kd_tr(tl.hint()):
            font TL_FONT
            size 20
            kerning 2
            color "#8fb4c8"
            xalign 0.5
            ypos 1048
            substitute False
