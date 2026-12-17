# ============================================================
# minijeu/versus.rpy — Mini-jeu « VERSUS » (débat face-à-face)
#
# Écran coupé par une fracture : Noam à gauche, l'adversaire à droite.
# Deux timelines indépendantes tournent en parallèle :
#   - les PROPOS (script) : l'adversaire et Noam parlent à tour de rôle,
#     chaque propos dure son propre temps ; les contradictions majeures
#     sont marquées [[ ]] et s'affichent en rouge ;
#   - les ARGUMENTS : chacun apparaît à son heure (`at`), se charge,
#     reste disponible `life` secondes puis s'éteint. Ils peuvent donc
#     couvrir plusieurs propos ; 3 au maximum à l'écran.
# Lancer le bon argument PENDANT le propos qu'il contredit = impact :
# le temps se fige, Noam riposte, la fracture avance. Mauvais argument
# ou mauvais moment = rejet (la fracture recule, le débat continue).
# Une contradiction laissée passer fait aussi reculer la fracture.
#
#   $ versus_register("id", opponent="ryn", script=[...], arguments=[...])
#   call versus_run("id")  ->  _return = ("success"|"failure", nb_impacts)
#
# Propos (dict) : who ("opp"|"noam"), text, expr, time (option),
#   answer ("id" ou tuple d'ids) si le texte contient une contradiction,
#   reply / reply_expr (riposte de Noam), hit_expr.
# Argument (dict) : id, label, at (s de jeu), life (s, charge comprise).
#
# Assets : minijeu/versus_assets/ (tools/gen_versus_assets.py) +
# habillage du plateau de débat (images/trial/).
# ============================================================

init -1 python:
    import math as _vs_math
    import re as _vs_re
    import time as _vs_time

    VERSUSES = {}

    VS_DIR = "minijeu/versus_assets/"
    VS_TRIAL = "images/trial/"
    VS_CYAN = "#5cd3ff"
    VS_KAMI = "#ff2e8a"
    VS_AMBER = "#ffb84d"
    VS_RED = "#ff405c"
    VS_OPT_W = 600
    VS_OPT_H = 92
    VS_SHOT_HIT = 0.30
    VS_SHOT_MISS = 0.22
    VS_SHOT_END = 0.68
    VS_IMPACT = 0.60
    VS_INTRO = 1.9
    VS_END = 2.1
    # Doit rester identique à PATH dans tools/gen_versus_assets.py.
    VS_FRACTURE_PATH = ((0, -10), (10, 120), (-14, 210), (18, 300), (-30, 395), (44, 470),
                        (-6, 560), (22, 650), (-16, 760), (12, 850), (-24, 950), (8, 1090))
    VS_SLOT_Y = (300, 470, 640)
    VS_VISUAL = 0.6    # compression d'affichage du rapport de force
    VS_SLOT_JITTER = (-30, 36, -18)
    VS_NO_STACK = ("w", "p", "nw", "fast", "done", "space", "vspace", "image", "clear")
    _VS_FAULT = _vs_re.compile(r"\[\[(.+?)\]\]")

    def versus_register(versus_id, **data):
        """Déclare un débat VERSUS.

        Champs : opponent (tag), script [propos], arguments [argument],
        title, instruction, bg_left, bg_right, start (960), step (230),
        ignore_step (step / 2), win_x (1560), lose_x (360),
        charge (0.8 s), cps (38), pace (1.0 : multiplie la durée des
        propos et l'heure/durée des arguments, sans casser le calage).
        """
        VERSUSES[versus_id] = data

    def _vs_ease(t):
        t = max(0.0, min(1.0, t))
        return t * t * (3.0 - 2.0 * t)

    def _vs_out(t):
        t = max(0.0, min(1.0, t))
        return 1.0 - (1.0 - t) ** 3

    def vs_fracture_dx(y):
        path = VS_FRACTURE_PATH
        for (dx0, y0), (dx1, y1) in zip(path, path[1:]):
            if y0 <= y <= y1:
                return dx0 + (dx1 - dx0) * (y - y0) / float(y1 - y0)
        return 0

    def vs_typed(text, n):
        """Machine à écrire sans décaler la mise en page : le reste est
        présent mais transparent. Les balises ouvertes sont refermées."""
        out, hidden, stack = [], [], []
        i, count, size = 0, 0, len(text)
        while i < size:
            if text.startswith("{{", i):
                token = "{{"
                i += 2
            elif text[i] == "{":
                j = text.find("}", i)
                j = size - 1 if j < 0 else j
                tag = text[i:j + 1]
                i = j + 1
                name = tag[1:-1]
                base = name.lstrip("/").split("=")[0]
                if count < n and base not in VS_NO_STACK[:5]:
                    out.append(tag)
                    if base not in VS_NO_STACK:
                        if name.startswith("/"):
                            if stack:
                                stack.pop()
                        else:
                            stack.append(base)
                continue
            else:
                token = text[i]
                i += 1
            (out if count < n else hidden).append(token)
            count += 1
        if not hidden:
            return "".join(out)
        closing = "".join("{/%s}" % t for t in reversed(stack))
        return "".join(out) + closing + "{alpha=0.0}" + "".join(hidden) + "{/alpha}"

    def vs_plain_len(text):
        count, i, size = 0, 0, len(text)
        while i < size:
            if text.startswith("{{", i):
                i += 2
            elif text[i] == "{":
                j = text.find("}", i)
                i = size if j < 0 else j + 1
                continue
            else:
                i += 1
            count += 1
        return count

    def _vs_has(tag, expr):
        return bool(tag and expr and renpy.has_image((tag, expr), exact=True))

    class _VSRuntime(object):
        pass

    _vs_runtime = _VSRuntime()

    def vs_markup(text):
        """[[passage]] -> contradiction majeure en rouge."""
        return _VS_FAULT.sub(lambda m: "{color=%s}{b}%s{/b}{/color}" % (VS_RED, m.group(1)), text)

    class VSState(object):
        def __init__(self, versus_id):
            self.vid = versus_id
            d = VERSUSES[versus_id]
            self.opp = d["opponent"]
            self.start = d.get("start", 960)
            self.step = d.get("step", 230)
            self.ignore_step = d.get("ignore_step", self.step * 0.5)
            self.win_x = d.get("win_x", 1560)
            self.lose_x = d.get("lose_x", 360)
            self.cps = float(d.get("cps", 38))
            self.charge = d.get("charge", 0.8)
            # pace > 1 : propos et arguments plus longs (même calage).
            self.pace = float(d.get("pace", 1.0))
            self.bx = float(self.start)
            self.bx_target = float(self.start)
            self.phase = "intro"
            self.pt = 0.0          # temps dans la phase (horloge réelle)
            self.gt = 0.0          # temps de jeu : figé pendant un impact
            self.total = 0.0       # horloge réelle (animations)
            self._clock = None
            self.ui = -1           # propos en cours
            self.ut = 0.0
            self.hit_ids = set()
            self.args = [dict(a, at=a.get("at", 0.0) * self.pace, life=a.get("life", 6.0) * self.pace,
                              slot=None, spawned=False, used=False, t_on=0.0)
                         for a in d["arguments"]]
            self.shot = None
            self.stamp = None
            self.flash = None
            self.shake_t = -10.0
            self.shake_amp = 0.0
            self.burst_t = -10.0
            self.recoil_t = -10.0
            self.speaker = "opp"
            self.say = ""
            self.say_t0 = 0.0
            self.light_noam = 1.0
            self.light_opp = 1.0
            self.expr_opp = "neutre"
            self.expr_noam = "determine"
            self.hover = None
            self.hits = 0
            self.misses = 0
            self.ignored = 0
            self.outcome = None
            self.result = None
            _vs_runtime.state = self

        @property
        def data(self):
            return VERSUSES[self.vid]

        @property
        def script(self):
            return self.data["script"]

        @property
        def utt(self):
            return self.script[self.ui] if 0 <= self.ui < len(self.script) else None

        def expr(self, tag, expr, fallback="neutre"):
            return expr if _vs_has(tag, expr) else fallback

        def is_opp(self, u):
            return u is not None and u.get("who", "opp") != "noam"

        def answers(self, u):
            a = u.get("answer") if u else None
            if not a:
                return ()
            return (a,) if isinstance(a, str) else tuple(a)

        def contradiction_count(self):
            return sum(1 for u in self.script if self.answers(u))

        # ---------------------------------------------- propos
        def utt_time(self, u):
            if u.get("time"):
                return float(u["time"]) * self.pace
            return (1.4 + vs_plain_len(kd_tr(u["text"])) / self.cps + (1.6 if self.answers(u) else 0.9)) * self.pace

        def speak(self, who, text, expr=None):
            self.speaker = who
            self.say = vs_markup(kd_tr(text))
            self.say_t0 = self.total
            if expr:
                if who == "opp":
                    self.expr_opp = self.expr(self.opp, expr)
                else:
                    self.expr_noam = self.expr("noam", expr, "neutre")

        def next_utt(self):
            self.ui += 1
            self.ut = 0.0
            if self.ui >= len(self.script):
                return self.finish(self.bx_target > self.start)
            u = self.utt
            if self.is_opp(u):
                self.speak("opp", u["text"], u.get("expr", "neutre"))
            else:
                self.speak("noam", u["text"], u.get("expr", "determine"))

        def end_utt(self):
            u = self.utt
            if self.answers(u) and self.ui not in self.hit_ids:
                # Contradiction laissée passer.
                self.ignored += 1
                self.push(-self.ignore_step)
                self.stamp = (_("CONTRADICTION IGNORÉE"), VS_KAMI, self.total)
                renpy.sound.play("audio/sfx_qte_miss.wav", channel="kd_fx")
                if self.check_end():
                    return
            self.next_utt()

        def typed_time(self):
            return 0.1 + vs_plain_len(self.say) / self.cps

        def say_elapsed(self):
            return self.total - self.say_t0

        # ---------------------------------------------- arguments
        def tick_args(self):
            used_slots = set(a["slot"] for a in self.args if self.arg_alive(a))
            for a in self.args:
                if a["spawned"] or a["used"] or self.gt < a.get("at", 0.0):
                    continue
                free = [s for s in range(3) if s not in used_slots]
                if not free:
                    continue
                a["spawned"] = True
                a["slot"] = free[0]
                a["t_on"] = self.gt
                used_slots.add(free[0])
                renpy.sound.play("audio/trailer/trl_swoosh.wav", channel="kd_fx")

        def arg_alive(self, a):
            return a["spawned"] and not a["used"] and self.gt < a["t_on"] + a.get("life", 6.0)

        def arg_ready(self, a):
            return (self.phase == "run" and self.shot is None and self.arg_alive(a)
                    and self.gt >= a["t_on"] + self.charge)

        def arg_left(self, a):
            return a["t_on"] + a.get("life", 6.0) - self.gt

        def arg_x(self, a):
            y = VS_SLOT_Y[a["slot"]]
            x = self.vx + vs_fracture_dx(y) + VS_SLOT_JITTER[a["slot"]]
            # Garder l'argument entier à l'écran.
            return int(max(VS_OPT_W // 2 + 30, min(1920 - VS_OPT_W // 2 - 30, x)))

        def visible_args(self):
            if self.phase not in ("run", "hit"):
                return []
            return [a for a in self.args if a["spawned"] and not a["used"]
                    and self.gt < a["t_on"] + a.get("life", 6.0) + 0.2]

        def fire_slot(self, slot):
            for a in self.args:
                if a["slot"] == slot and self.arg_alive(a):
                    return self.fire(a)
            return None

        def fire(self, a):
            if not self.arg_ready(a):
                return None
            a["used"] = True
            u = self.utt
            good = (self.is_opp(u) and self.ui not in self.hit_ids
                    and a["id"] in self.answers(u))
            y = VS_SLOT_Y[a["slot"]]
            ox, oy = self.arg_x(a) + VS_OPT_W // 2 - 40, y
            tx, ty = self.opp_center()[0], 385
            self.shot = dict(good=good, ox=ox, oy=oy, tx=tx, ty=ty, t0=self.total, resolved=False)
            self.hover = None
            if good:
                self.phase = "hit"
                self.pt = 0.0
            renpy.sound.play("audio/sfx_balle.mp3", channel="sound")
            renpy.restart_interaction()
            return None

        def push(self, amount):
            self.bx_target = max(150.0, min(1770.0, self.bx_target + amount))
            self.shake_t = self.total
            self.shake_amp = 26.0 if amount > 0 else 18.0

        def check_end(self):
            if self.bx_target >= self.win_x:
                self.finish(True)
                return True
            if self.bx_target <= self.lose_x:
                self.finish(False)
                return True
            return False

        def resolve_hit(self):
            u = self.utt
            self.hits += 1
            self.hit_ids.add(self.ui)
            self.push(self.step)
            self.burst_t = self.total
            self.recoil_t = self.total
            self.flash = ("#ffffff", self.total, 0.22)
            self.stamp = (_("CONTRADICTION !"), VS_CYAN, self.total)
            self.expr_opp = self.expr(self.opp, u.get("hit_expr", "surpris"))
            renpy.sound.play("audio/sfx_interrupt_impact.wav", channel="kd_fx")

        def resolve_miss(self):
            self.misses += 1
            self.push(-self.step)
            self.flash = (VS_KAMI, self.total, 0.25)
            self.stamp = (_("ARGUMENT REJETÉ"), VS_KAMI, self.total)
            renpy.sound.play("audio/trailer/trl_glitch_stutter.wav", channel="kd_fx")

        def finish(self, won):
            self.outcome = "success" if won else "failure"
            self.phase = "end"
            self.pt = 0.0
            self.shot = None
            self.bx_target = 1760.0 if won else 160.0
            self.speaker = "noam" if won else "opp"
            self.say = ""
            renpy.sound.play("audio/trailer/trl_impact_deep.wav" if won else "audio/trailer/trl_sub_drop.wav", channel="kd_fx")

        def advance(self):
            """Clic pendant la riposte de Noam : finir le texte, puis reprendre."""
            if self.phase != "hit" or self.pt < VS_SHOT_HIT + VS_IMPACT:
                return None
            if self.say_elapsed() < self.typed_time():
                self.say_t0 = self.total - self.typed_time()
            else:
                self.resume()
            renpy.restart_interaction()
            return None

        def resume(self):
            self.phase = "run"
            self.shot = None
            # Sauter la fin du propos brisé : la timeline des arguments
            # reste calée sur celle des propos.
            u = self.utt
            if u is not None:
                self.gt += max(0.0, self.utt_time(u) - self.ut)
            if not self.check_end():
                self.next_utt()

        def tick(self):
            now = _vs_time.monotonic()
            dt = 0.033 if self._clock is None else min(0.1, max(0.0, now - self._clock))
            self._clock = now
            if self.result is not None:
                return self.result
            self.total += dt
            self.pt += dt
            self.bx += (self.bx_target - self.bx) * min(1.0, dt * 7.0)
            lit_noam = 1.0 if self.phase == "intro" or self.speaker == "noam" else 0.0
            lit_opp = 1.0 if self.phase == "intro" or self.speaker == "opp" else 0.0
            k = min(1.0, dt * 9.0)
            self.light_noam += (lit_noam - self.light_noam) * k
            self.light_opp += (lit_opp - self.light_opp) * k

            if self.phase == "intro":
                if self.pt >= VS_INTRO:
                    self.phase = "run"
                    self.pt = 0.0
                    self.next_utt()
            elif self.phase == "run":
                # Le débat ne s'arrête pas pendant un tir raté.
                self.gt += dt
                self.ut += dt
                s = self.shot
                if s is not None:
                    st = self.total - s["t0"]
                    if not s["resolved"] and st >= VS_SHOT_MISS:
                        s["resolved"] = True
                        self.resolve_miss()
                        if self.check_end():
                            return None
                    if st >= VS_SHOT_END:
                        self.shot = None
                self.tick_args()
                u = self.utt
                if u is not None and self.ut >= self.utt_time(u):
                    self.end_utt()
            elif self.phase == "hit":
                # Temps de jeu figé : chronos des arguments en pause.
                s = self.shot
                if s is not None and not s["resolved"] and self.pt >= VS_SHOT_HIT:
                    s["resolved"] = True
                    self.resolve_hit()
                if self.pt >= VS_SHOT_HIT + VS_IMPACT:
                    u = self.utt
                    if self.speaker != "noam":
                        if u.get("reply"):
                            self.speak("noam", u["reply"], u.get("reply_expr", "raison"))
                        else:
                            self.resume()
                    elif self.say_elapsed() >= self.typed_time() + 1.1:
                        self.resume()
            elif self.phase == "end":
                if self.pt >= VS_END:
                    self.result = (self.outcome, self.hits)
                    return self.result
            return None

        # ---------------------------------------------- rendu
        @property
        def vx(self):
            """Position AFFICHÉE de la fracture : l'écart logique est
            compressé pour que l'adversaire reste toujours visible."""
            return self.start + (self.bx - self.start) * VS_VISUAL

        def vis(self, x):
            return int(self.start + (x - self.start) * VS_VISUAL)

        def noam_center(self):
            return (max(300, int(self.vx * 0.5)), 175)

        def opp_center(self):
            return (min(1620, int((self.vx + 1920) * 0.5)), 175)

        def shake(self):
            t = self.total - self.shake_t
            if t > 0.35:
                return 0, 0
            a = self.shake_amp * (1.0 - t / 0.35)
            return int(a * _vs_math.sin(t * 90)), int(a * 0.5 * _vs_math.cos(t * 70))

        def actor(self, tag, expr, light, speaking):
            cx, top = self.noam_center() if tag == "noam" else self.opp_center()
            s = 1.0
            fx, ftop = KD_FACE_BOX.get(tag, (512, 150))
            bob = 0
            if speaking and self.say_elapsed() < self.typed_time():
                bob = -int(5 * abs(_vs_math.sin(self.total * 10)))
            recoil = 0
            if tag != "noam":
                rt = self.total - self.recoil_t
                if rt < 0.5:
                    recoil = int(60 * (1.0 - rt / 0.5) * abs(_vs_math.cos(rt * 30)))
            dim = -0.30 * (1.0 - light)
            matrix = BrightnessMatrix(dim) * SaturationMatrix(0.45 + 0.55 * light)
            if _vs_has(tag, expr) or _vs_has(tag, "neutre"):
                img = ImageReference((tag, expr if _vs_has(tag, expr) else "neutre"))
                return Transform(img, zoom=s / 0.60,
                                 xpos=int(cx - fx * s) + recoil, ypos=int(top - ftop * s) + bob,
                                 matrixcolor=matrix)
            return Transform(kd_face(tag, expr, 620), xpos=cx - 310 + recoil, ypos=top - 40 + bob,
                             matrixcolor=matrix)

        def band(self, y, angle, color, direction, alpha):
            off = (self.total * 120.0) % 2535
            off = -off if direction > 0 else off - 2535
            tile = Fixed(Image(VS_TRIAL + "type_band.png"),
                         Transform(VS_TRIAL + "type_band.png", xpos=2535),
                         xysize=(5070, 220))
            return Transform(tile, xpos=int(off) - 300, ypos=y, rotate=angle, alpha=alpha,
                             matrixcolor=TintMatrix(color))

        def side(self, left):
            d = self.data
            if left:
                bg = d.get("bg_left", VS_TRIAL + "bg_conclave1.png")
                tint, band = "#7fc8ff", self.band(120, -7, VS_CYAN, 1, 0.55)
                actor = self.actor("noam", self.expr_noam, self.light_noam, self.speaker == "noam")
                veil = "#020a18aa"
            else:
                bg = d.get("bg_right", VS_TRIAL + "bg_conclave3.png")
                tint, band = "#ff6fb6", self.band(600, 6, VS_KAMI, -1, 0.5)
                actor = self.actor(self.opp, self.expr_opp, self.light_opp, self.speaker == "opp")
                veil = "#14020caa"
            child = Fixed(Transform(bg, xysize=(1920, 1080), fit="cover",
                                    matrixcolor=TintMatrix(tint) * BrightnessMatrix(-0.25)),
                          Solid(veil), band, actor, xysize=(1920, 1080))
            bx = int(max(140, min(1780, self.vx)))
            mask = Transform(VS_DIR + ("vs_mask_left.png" if left else "vs_mask_right.png"),
                             crop=(2000 - bx, 0, 1920, 1080))
            return AlphaMask(child, mask)

        def fracture(self):
            opp = self.speaker == "opp" and self.phase not in ("intro",)
            color = VS_KAMI if opp else VS_CYAN
            jit = renpy.random.randint(-5, 5) if opp and self.phase == "run" else 0
            pulse = 0.75 + 0.25 * _vs_math.sin(self.total * (9 if opp else 4))
            grow = _vs_out(self.pt / 0.5) if self.phase == "intro" else 1.0
            x = int(self.vx) - 120 + jit
            return Fixed(
                Transform(VS_DIR + "vs_fracture_glow.png", xpos=x, matrixcolor=TintMatrix(color),
                          blend="add", alpha=pulse * grow),
                Transform(VS_DIR + "vs_fracture_core.png", xpos=x, alpha=grow),
                xysize=(1920, 1080))

        def option_visual(self, o):
            # o : argument ; horloge = temps de jeu (figé pendant un impact).
            ready = self.arg_ready(o)
            t_ready = o["t_on"] + self.charge
            t_end = o["t_on"] + o.get("life", 6.0)
            charging = self.gt < t_ready
            appear = _vs_out((self.gt - o["t_on"]) / 0.18)
            fade = 1.0 - _vs_ease((self.gt - t_end) / 0.2)
            hot = self.hover == o["slot"] and ready
            layers = []
            if ready:
                pulse = 0.45 + 0.35 * abs(_vs_math.sin(self.total * 5 + o["slot"]))
                layers.append(Transform(VS_DIR + "vs_option_glow.png", xpos=-40, ypos=-40,
                                        matrixcolor=TintMatrix(VS_AMBER if hot else VS_CYAN),
                                        blend="add", alpha=1.0 if hot else pulse))
            p = _vs_ease((self.gt - o["t_on"]) / max(0.01, self.charge))
            if charging:
                layers.append(Transform(VS_DIR + "vs_option_fill.png", crop=(0, 0, max(1, int(VS_OPT_W * p)), VS_OPT_H),
                                        matrixcolor=TintMatrix(VS_CYAN), alpha=0.32))
            elif hot:
                layers.append(Transform(VS_DIR + "vs_option_fill.png", matrixcolor=TintMatrix(VS_AMBER), alpha=0.22))
            layers.append(Transform(VS_DIR + "vs_option.png",
                                    matrixcolor=TintMatrix(VS_AMBER if hot else (VS_CYAN if ready else "#4a6578"))))
            layers.append(Text(str(o["slot"] + 1), font="fonts/Rajdhani-SemiBold.ttf", size=40,
                               color=(VS_AMBER if hot else VS_CYAN) if ready else "#56708a",
                               xpos=44, yalign=0.5, xanchor=0.5))
            layers.append(Text(kd_tr(o["label"]), font="fonts/Rajdhani-SemiBold.ttf", size=29,
                               color="#ffffff" if ready else "#8ea4b6", xpos=78, yalign=0.5,
                               xmaximum=490, line_spacing=-4, outlines=[(2, "#03070f", 0, 0)],
                               substitute=False))
            if not charging:
                left = max(0.0, (t_end - self.gt) / max(0.01, t_end - t_ready))
                warn = (t_end - self.gt) < 1.2
                color = VS_KAMI if warn and int(self.total * 12) % 2 else (VS_AMBER if warn else VS_CYAN)
                layers.append(Transform(Solid(color), xpos=60, ypos=VS_OPT_H - 4,
                                        xysize=(max(1, int(480 * left)), 4)))
            return Transform(Fixed(*layers, xysize=(VS_OPT_W, VS_OPT_H)),
                             alpha=appear * fade, xoffset=int(-40 * (1.0 - appear)))

        def shard(self):
            s = self.shot
            if s is None:
                return Null()
            pieces = []
            for lag, alpha in ((0.0, 1.0), (0.03, 0.45), (0.06, 0.22)):
                t = self.total - s["t0"] - lag
                if t < 0:
                    continue
                if s["good"]:
                    if t > VS_SHOT_HIT:
                        continue
                    k = _vs_ease(t / VS_SHOT_HIT)
                    x = s["ox"] + (s["tx"] - s["ox"]) * k
                    y = s["oy"] + (s["ty"] - s["oy"]) * k
                    ang = _vs_math.degrees(_vs_math.atan2(s["ty"] - s["oy"], s["tx"] - s["ox"]))
                    a = alpha
                    color = VS_CYAN
                else:
                    reach = 0.72
                    if t <= VS_SHOT_MISS:
                        k = _vs_ease(t / VS_SHOT_MISS) * reach
                        x = s["ox"] + (s["tx"] - s["ox"]) * k
                        y = s["oy"] + (s["ty"] - s["oy"]) * k
                        ang = _vs_math.degrees(_vs_math.atan2(s["ty"] - s["oy"], s["tx"] - s["ox"]))
                        a = alpha
                    else:
                        u = (t - VS_SHOT_MISS) / (VS_SHOT_END - VS_SHOT_MISS)
                        bx0 = s["ox"] + (s["tx"] - s["ox"]) * reach
                        by0 = s["oy"] + (s["ty"] - s["oy"]) * reach
                        x = bx0 - 260 * u
                        y = by0 - 420 * u + 520 * u * u
                        ang = 180 + 260 * u
                        a = alpha * (1.0 - u)
                    color = VS_KAMI if t > VS_SHOT_MISS else VS_CYAN
                pieces.append(Transform(VS_DIR + "vs_shard.png", anchor=(0.5, 0.5), xpos=int(x), ypos=int(y),
                                        rotate=ang, alpha=max(0.0, a), matrixcolor=TintMatrix(color), blend="add"))
            return Fixed(*pieces, xysize=(1920, 1080))

        def effects(self):
            layers = []
            bt = self.total - self.burst_t
            if bt < 0.5:
                cx, _cy = self.opp_center()
                layers.append(Transform(VS_TRIAL + "burst.png", anchor=(0.5, 0.5), xpos=cx, ypos=385,
                                        zoom=0.5 + 0.9 * _vs_out(bt / 0.5), alpha=1.0 - bt / 0.5, blend="add"))
            if self.flash:
                color, t0, peak = self.flash
                ft = self.total - t0
                if ft < 0.35:
                    layers.append(Transform(Solid(color), alpha=peak * (1.0 - ft / 0.35)))
            if self.stamp:
                text, color, t0 = self.stamp
                st = self.total - t0
                if st < 1.1:
                    zoom = 1.0 + 0.6 * (1.0 - _vs_out(st / 0.12))
                    alpha = min(1.0, st / 0.06) * (1.0 - _vs_ease((st - 0.85) / 0.25))
                    layers.append(Transform(Text(kd_tr(text), font="fonts/Rajdhani-SemiBold.ttf", size=86, kerning=6,
                                                 color="#ffffff", outlines=[(4, color, 0, 0), (8, "#05030a", 0, 0)],
                                                 substitute=False),
                                            anchor=(0.5, 0.5), xpos=int(max(520, min(1400, self.vx))), ypos=470, rotate=-6,
                                            zoom=zoom, alpha=max(0.0, alpha)))
            return Fixed(*layers, xysize=(1920, 1080))

        def _title(self, text, size, color, outline, y, zoom=1.0, alpha=1.0, rotate=0, kerning=6):
            return Transform(Text(kd_tr(text), font="fonts/Rajdhani-SemiBold.ttf", size=size, kerning=kerning,
                                  color=color, outlines=outline, substitute=False),
                             anchor=(0.5, 0.5), xpos=960, ypos=y, zoom=zoom, rotate=rotate,
                             alpha=max(0.0, min(1.0, alpha)))

        def overlay_titles(self):
            d = self.data
            t = self.pt
            layers = []
            if self.phase == "intro":
                slam = _vs_out(t / 0.22)
                out = 1.0 - _vs_ease((t - (VS_INTRO - 0.3)) / 0.3)
                layers.append(self._title("VERSUS", 190, "#ffffff", [(5, VS_KAMI, 0, 0), (10, "#05030a", 0, 0)],
                                          430, zoom=1.0 + 0.8 * (1.0 - slam), alpha=slam * out, rotate=-5, kerning=18))
                layers.append(self._title(d.get("title") or _("DÉBAT VERSUS"), 40, VS_CYAN, [(2, "#05030a", 0, 0)],
                                          580, alpha=_vs_out((t - 0.25) / 0.2) * out))
                layers.append(self._title(d.get("instruction") or _("Le bon argument, au bon moment, sur la bonne contradiction."),
                                          32, VS_AMBER, [(2, "#05030a", 0, 0)], 640,
                                          alpha=_vs_out((t - 0.45) / 0.2) * out, kerning=1))
            elif self.phase == "end":
                won = self.outcome == "success"
                slam = _vs_out(t / 0.2)
                layers.append(self._title(_("DÉBAT REMPORTÉ") if won else _("DÉBAT PERDU"), 130, "#ffffff",
                                          [(5, VS_CYAN if won else VS_KAMI, 0, 0), (10, "#05030a", 0, 0)],
                                          470, zoom=1.0 + 0.6 * (1.0 - slam), alpha=slam, rotate=-4, kerning=10))
            return Fixed(*layers, xysize=(1920, 1080))

        def say_text(self):
            if not self.say:
                return ""
            n = int(max(0.0, self.say_elapsed() - 0.1) * self.cps)
            return vs_typed(self.say, n)

        def say_box(self):
            """(x, largeur) de la réplique, sous le locuteur."""
            if self.speaker == "noam":
                return 70, int(max(760, self.vx - 130))
            x = int(min(self.vx + 60, 1920 - 840))
            return x, 1920 - 70 - x

    def vs_plate(tag, flip=False):
        color = kd_char_color(tag)
        name = (kd_display_name(tag) or tag).replace("{", "{{").upper()
        label = "{size=+30}{color=%s}%s{/color}{/size}%s" % (color, name[0], name[1:]) if name else ""
        return Fixed(Transform(VS_DIR + "vs_plate.png", matrixcolor=TintMatrix(color), xzoom=(-1.0 if flip else 1.0)),
                     Text(label, font="fonts/Rajdhani-SemiBold.ttf", size=52, color="#ffffff", kerning=4,
                          outlines=[(3, "#05030a", 0, 0)], xalign=0.5, yalign=0.42),
                     xysize=(620, 120))


# ------------------------------------------------------------
# Écran principal
# ------------------------------------------------------------
screen versus_screen(versus_id):
    modal True
    zorder 305

    default vs = VSState(versus_id)
    $ data = VERSUSES[versus_id]
    $ sx, sy = vs.shake()

    timer 0.033 repeat True action Function(vs.tick)

    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    key "dismiss" action Function(vs.advance)
    key "K_1" action Function(vs.fire_slot, 0)
    key "K_2" action Function(vs.fire_slot, 1)
    key "K_3" action Function(vs.fire_slot, 2)
    key "K_KP1" action Function(vs.fire_slot, 0)
    key "K_KP2" action Function(vs.fire_slot, 1)
    key "K_KP3" action Function(vs.fire_slot, 2)

    fixed:
        xoffset sx
        yoffset sy

        add Solid("#05030a")
        add vs.side(True)
        add vs.side(False)
        add Transform(VS_TRIAL + "light_leaks.png", blend="add", alpha=0.45)
        add vs.fracture()
        add VS_TRIAL + "frame_a.png" alpha 0.6
        add VS_TRIAL + "vignette.png"
        add VS_TRIAL + "scanlines.png" alpha 0.25

        # --- Rapport de force : barre haute, seuils de victoire et de défaite.
        add Solid(VS_CYAN, xysize=(max(1, int(vs.vx)), 6))
        add Solid(VS_KAMI, xysize=(max(1, 1920 - int(vs.vx)), 6)) xpos int(vs.vx)
        add Solid("#ffffff", xysize=(4, 22)) xpos vs.vis(vs.lose_x)
        add Solid("#ffffff", xysize=(4, 22)) xpos vs.vis(vs.win_x)

        # --- Plaques des duellistes.
        # rotate_pad False : sinon la rotation centre la plaque dans un carré (≈ +250 px).
        add Transform(vs_plate("noam"), rotate=-4, rotate_pad=False) xpos 30 ypos 34
        add Transform(vs_plate(vs.opp, flip=True), rotate=4, rotate_pad=False) xpos 1270 ypos 34

        if vs.phase not in ("intro", "end"):
            text (_("CONTRADICTIONS") + "  %d / %d" % (vs.hits, vs.contradiction_count())):
                font "fonts/Rajdhani-SemiBold.ttf"
                size 24
                kerning 3
                color "#b9d1df"
                xalign 0.5
                ypos 26

        # --- Réplique en cours, sous le locuteur.
        add VS_TRIAL + "say_band.png" ypos 750 alpha 0.92
        if vs.say:
            $ box_x, box_w = vs.say_box()
            $ who = "noam" if vs.speaker == "noam" else vs.opp
            vbox:
                xpos box_x
                ypos 858
                xsize box_w
                spacing 6
                text kd_display_name(who).upper():
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 30
                    kerning 3
                    color kd_char_color(who)
                text vs.say_text():
                    font "fonts/Barlow-SemiBold.ttf"
                    size 40
                    color "#ffffff"
                    outlines []
                    line_spacing 4
                    substitute False

        # --- Arguments sur la fracture.
        for o in vs.visible_args():
            button:
                xpos vs.arg_x(o)
                ypos VS_SLOT_Y[o["slot"]]
                anchor (0.5, 0.5)
                xysize (VS_OPT_W, VS_OPT_H)
                padding (0, 0)
                background None
                sensitive vs.arg_ready(o)
                hovered SetField(vs, "hover", o["slot"])
                unhovered SetField(vs, "hover", None)
                action Function(vs.fire, o)
                add vs.option_visual(o)

        add vs.shard()
        add vs.effects()

        if vs.phase in ("run", "hit"):
            text _("CLIC OU 1 / 2 / 3 : LANCER UN ARGUMENT PENDANT LA CONTRADICTION EN ROUGE QU'IL CONTREDIT"):
                font "fonts/Rajdhani-SemiBold.ttf"
                size 20
                kerning 1
                color "#8fb4c8"
                xalign 0.5
                ypos 1050

        # --- Ouverture et verdict (animés par l'horloge du duel).
        add vs.overlay_titles()


label versus_run(versus_id, _skipping=False):
    # Paramètre local : le skip narratif ne traverse pas le duel.
    $ renpy.stop_skipping()
    play kd_fx "audio/trailer/trl_riser_short.wav"
    call screen versus_screen(versus_id)
    $ _vs_runtime.state = None
    return _return


# ------------------------------------------------------------
# Banc d'essai (console développeur : jump versus_demo).
# Répliques neutres de test, à remplacer par les données d'une scène.
# ------------------------------------------------------------
init python:
    versus_register(
        "versus_demo",
        opponent="mara",
        title=_("BANC D'ESSAI"),
        script=[
            dict(expr="colere", text=_("Personne n'a quitté la salle [[après minuit]]."),
                 answer="registre", reply=_("Le registre montre une sortie à minuit douze.")),
            dict(who="noam", expr="determine", text=_("Alors explique-moi ce registre.")),
            dict(expr="mefiant", text=_("Quelqu'un a pu [[oublier de badger]], voilà tout."),
                 answer="badge", reply=_("Impossible : la porte ne s'ouvre pas sans badge.")),
            dict(expr="agace", text=_("Et la caméra est [[en panne depuis des jours]] !"),
                 answer="maintenance", reply=_("Réparée hier soir. C'est écrit dans le rapport.")),
        ],
        arguments=[
            dict(id="registre", label=_("Le registre de la porte"), at=0.3, life=7.0),
            dict(id="lysa", label=_("Le témoignage de Lysa"), at=0.6, life=5.0),
            dict(id="badge", label=_("Le badge est obligatoire"), at=1.0, life=12.0),
            dict(id="maintenance", label=_("Rapport de maintenance"), at=6.0, life=12.0),
            dict(id="rumeur", label=_("La rumeur du réfectoire"), at=7.5, life=6.0),
        ],
    )

label versus_demo:
    call versus_run("versus_demo") from _call_versus_run_demo
    "Résultat : [_return!q]"
    return
