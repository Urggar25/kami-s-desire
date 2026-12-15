# ============================================================
# minijeu/refutation.rpy — Mini-jeu « Réfutation »
#
# Mécanique inspirée des débats non-stop (affirmations qui défilent,
# failles à viser, argument à injecter), habillée dans la DA de
# Kami's Desires : HUD holographique cyan, cadres chanfreinés,
# failles ambre, sanctions de Kami en magenta.
#
#   $ refutation_register("id", title=..., statements=[...], ...)
#   call refutation_run("id")   ->  _return = ("success"|"failure", fragment_id)
#
# Les affirmations marquent leurs failles avec [[ ]] :
#   _("Il n'y a [[aucune règle]] qui nous interdit d'appeler l'extérieur !")
# Chaque cible est identifiée par (index de l'affirmation, index du passage).
# confirmations={(index, passage)} : le passage est à appuyer, pas à contredire.

default rf_confirmation_tutorial_seen = False
default persistent.rf_parasite_tutorial_seen = False
# ============================================================

init -1 python:
    import re as _rf_re
    import math as _rf_math
    import time as _rf_time
    import pygame_sdl2 as _rf_pygame

    REFUTATIONS = {}

    RF_CYAN = "#5cd3ff"
    RF_AMBER = "#ffb84d"
    RF_RED = "#ff646e"
    RF_BLUE = "#65baff"
    RF_KAMI = "#ff2e8a"
    RF_ASSETS = "minijeu/refutation_assets/"

    RF_CHIP_X = 40
    RF_CHIP_Y = 706
    RF_CHIP_W = 540
    RF_CHIP_H = 64
    RF_CHIP_GAP = 8
    RF_FAST_MULTIPLIER = 3.0

    def rf_ctrl_held():
        # Lire l'état physique : pas de Ctrl bloqué après un changement de fenêtre.
        try:
            return bool(_rf_pygame.key.get_focused() and (_rf_pygame.key.get_mods() & _rf_pygame.KMOD_CTRL))
        except Exception:
            return False

    _RF_FAULT = _rf_re.compile(r"\[\[(.+?)\]\]")

    def refutation_register(refutation_id, **data):
        """Déclare un duel de réfutation.

        Champs : title, location, bg, statements [(speaker, expr, texte)],
        fragments [(id, libellé)], solution {(stmt, faille): fragment_id},
        miss (fonction (fragment, stmt, faille) -> réplique) ou dict,
        success_text, lives (3), line_time (5.0 s), time_limit (None).
        """
        REFUTATIONS[refutation_id] = data

    def rf_markup(text, statement_index=None, confirmations=()):
        """Convertit les passages traduits en liens rouges ou bleus."""
        text = kd_tr(text)
        counter = [0]

        def _sub(match):
            index = counter[0]
            counter[0] += 1
            prefix = "rfc" if (statement_index, index) in confirmations else "rf"
            return "{a=%s:%d}%s{/a}" % (prefix, index, match.group(1))

        return _RF_FAULT.sub(_sub, text)

    def rf_fault_style(target):
        return style.rf_confirmation if str(target).startswith("rfc:") else style.rf_fault

    def rf_fault_hovered(target):
        state = getattr(_rf_runtime, "state", None)
        if state is not None:
            state.hover = target is not None
            renpy.restart_interaction()
        return None

    def rf_fault_clicked(target):
        state = getattr(_rf_runtime, "state", None)
        target = str(target)
        if state is None or not target.startswith(("rf:", "rfc:")):
            return None
        state.fire(int(target.split(":", 1)[1]))
        renpy.restart_interaction()
        return None

    class _RFRuntime(object):
        pass

    _rf_runtime = _RFRuntime()

    class RFState(object):
        def __init__(self, refutation_id):
            data = REFUTATIONS[refutation_id]
            self.rid = refutation_id
            self.count = len(data["statements"])
            self.lives_max = data.get("lives", 3)
            self.lives = self.lives_max
            self.line_time = data.get("line_time", 5.0)
            self.time_limit = data.get("time_limit", None)
            self.line = 0
            self.line_t = 0.0
            self.total = 0.0
            self.intro = 1.4
            self.fragment = 0
            self.locked_hint = ""
            self.hover = False
            self.shot = None
            self.shot_kind = "refute"
            self.shot_t = 0.0
            self.shot_xy = (960, 400)
            self.shot_origin = (RF_CHIP_X + RF_CHIP_W, RF_CHIP_Y)
            self.retort = ""
            self.last_fragment = None
            self.result = None
            self._clock = None
            self.fast_pad = False
            self.fast_active = False
            # Extension réutilisable : les pensées sont indépendantes des
            # arguments et expirent en secondes réelles, pas en tours.
            self.parasites = []
            self.parasite_shards = []
            self.parasite_serial = 0
            self.parasite_cleared = 0
            self.parasite_missed = 0
            self.parasite_clock = 0.0
            self.parasite_next = 0.7
            self.enemy_hit = False
            _rf_runtime.state = self

        @property
        def data(self):
            return REFUTATIONS[self.rid]

        def fragment_id(self, index=None):
            frags = self.data["fragments"]
            return frags[self.fragment if index is None else index][0]

        def fragment_available(self, index):
            """Conserve les indices en visuel, mais interdit les preuves non acquises."""
            item = self.data["fragments"][index]
            if len(item) < 3 or not item[2]:
                return True
            requirement = item[2]
            if callable(requirement):
                return bool(requirement())
            if isinstance(requirement, str):
                return bool(getattr(store, requirement, False))
            return bool(requirement)

        def select(self, index):
            if self.shot is not None:
                return
            index = index % len(self.data["fragments"])
            if self.fragment_available(index):
                self.fragment = index
                self.locked_hint = ""
            else:
                self.locked_hint = _("Argument non débloqué")

        def cycle(self, step):
            for n in range(1, len(self.data["fragments"]) + 1):
                target = (self.fragment + step * n) % len(self.data["fragments"])
                if self.fragment_available(target):
                    self.select(target)
                    break

        def chip_y(self, index):
            return RF_CHIP_Y + index * (RF_CHIP_H + RF_CHIP_GAP)

        def set_fast_pad(self, enabled):
            self.fast_pad = bool(enabled)

        def parasite_tick(self, dt):
            if not self.data.get("parasite_thoughts"):
                return
            self.parasite_clock += dt
            now = self.parasite_clock
            active = [p for p in self.parasites if p[5] > now]
            self.parasite_missed += len(self.parasites) - len(active)
            self.parasites = active
            self.parasite_shards = [p for p in self.parasite_shards if p[5] > now]
            # Ne pas créer une pensée que la fin forcée interromprait.
            if self.data.get("scripted_loss") and self.line >= self.count - 1:
                return
            if now < self.parasite_next or len(active) >= 4:
                return
            self.parasite_next = now + renpy.random.uniform(0.65, 1.05)
            pool = self.data.get("parasite_lines", (
                _("Et si j'avais halluciné ?"), _("Je ne sais plus."),
                _("Qui a effacé les images ?"), _("Ils me cachent quelque chose."),
                _("Je devrais être au lit."), _("Et si c'était moi ?"),
                _("Je n'ai aucune preuve."), _("J'ai mal à la tête."),
            ))
            text = kd_tr(renpy.random.choice(pool))
            # Coordonnées variées, y compris sur les affirmations. Répartir
            # les pensées actives sans exclure les zones du texte principal.
            x, y = 960, 540
            for attempt in range(12):
                x = renpy.random.randint(285, 1635)
                y = renpy.random.randint(205, 940)
                if all(abs(x-p[2]) > 470 or abs(y-p[3]) > 110 for p in active):
                    break
            else:
                return
            self.parasite_serial += 1
            angle = renpy.random.randint(-18, 18)
            self.parasites.append((self.parasite_serial, text, x, y, angle, now + 2.5))

        def break_parasite(self, serial):
            for p in self.parasites:
                if p[0] == serial and p[5] > self.parasite_clock:
                    self.parasites = [q for q in self.parasites if q[0] != serial]
                    self.parasite_shards.append(p[:5] + (self.parasite_clock + 0.32,))
                    self.parasite_cleared += 1
                    renpy.sound.play("audio/sfx_interrupt_impact.wav", channel="kd_fx")
                    return

        def enemy_counter_active(self):
            return bool(self.data.get("scripted_loss") and self.line == self.count - 1
                        and self.intro <= 0 and self.line_t >= self.line_time - 1.9)

        def enemy_cursor_xy(self):
            # Dernier argument à position fixe (voir le screen). Le viseur
            # de Kami se déplace depuis son fragment jusqu'au texte.
            t = max(0.0, min(1.0, (self.line_t - (self.line_time - 1.9)) / 0.8))
            t = t * t * (3.0 - 2.0 * t)
            return (int(1630 + (680 - 1630) * t), int(752 + (410 - 752) * t))

        def tick(self, dt):
            # Temps réel (et non nombre de déclenchements du timer) : le
            # rythme reste juste même si l'affichage ralentit.
            now = _rf_time.monotonic()
            real_dt = dt
            if self._clock is not None:
                real_dt = max(0.0, now - self._clock)
                dt = min(0.25, real_dt)
            self._clock = now
            if self.result is not None:
                return self.result
            # Seules les affirmations et leur chrono sont accélérés.
            # Le tutoriel, l'ouverture et le verdict gardent leur rythme.
            self.fast_active = bool(not self.data.get("scripted_loss") and self.intro <= 0 and self.shot is None and
                (getattr(self, "fast_pad", False) or rf_ctrl_held()))
            if self.intro <= 0:
                self.parasite_tick(real_dt)
            if self.fast_active:
                dt *= RF_FAST_MULTIPLIER
            self.total += dt
            if self.intro > 0:
                self.intro -= dt
                return None
            if self.shot is not None:
                self.shot_t += dt
                if self.shot_t >= 1.05:
                    if self.shot == "hit":
                        self.result = ("success", self.last_fragment)
                    elif self.lives <= 0:
                        self.result = ("failure", self.last_fragment)
                    else:
                        self.shot = None
                        self.line_t = 0.0
                    if self.result is not None:
                        return self.result
                return None
            self.line_t += dt
            if self.data.get("scripted_loss"):
                # Une seule rotation. La dernière ligne est à Noam ; le
                # contre automatique de Kami ne peut jamais être évité.
                if self.line == self.count - 1:
                    if self.line_t >= self.line_time - 0.95 and not self.enemy_hit:
                        self.enemy_hit = True
                        self.lives = 0
                        renpy.sound.play("audio/sfx_interrupt_impact.wav", channel="kd_fx")
                    if self.line_t >= self.line_time + 0.9:
                        self.result = ("failure", self.data.get("enemy_fragment_id", "reglement_conclave"))
                        return self.result
                    return None
                if self.line_t >= self.line_time:
                    self.line += 1
                    self.line_t = 0.0
                return None
            if self.line_t >= self.line_time:
                self.line = (self.line + 1) % self.count
                self.line_t = 0.0
            if self.time_limit and self.total >= self.time_limit:
                self.result = ("failure", self.last_fragment)
                return self.result
            return None

        def miss_text(self, frag, stmt, fault):
            miss = self.data.get("miss")
            if callable(miss):
                return miss(frag, stmt, fault)
            if isinstance(miss, dict):
                for key in ((frag, stmt, fault), (stmt, fault), frag, "default"):
                    if key in miss:
                        return miss[key]
            return _("Ça ne prouve rien.")

        def fire(self, fault):
            if self.data.get("scripted_loss"):
                # La faille finale appartient à Kami, pas à Noam.
                return
            if self.shot is not None or self.intro > 0:
                return
            if not self.fragment_available(self.fragment):
                self.locked_hint = _("Argument non débloqué")
                return
            frag = self.fragment_id()
            self.last_fragment = frag
            self.fast_active = False
            self.shot_xy = renpy.get_mouse_pos()
            self.shot_origin = (RF_CHIP_X + RF_CHIP_W, self.chip_y(self.fragment) + RF_CHIP_H // 2)
            self.shot_t = 0.0
            self.shot_kind = "confirm" if (self.line, fault) in self.data.get("confirmations", ()) else "refute"
            if self.data["solution"].get((self.line, fault)) == frag:
                self.shot = "hit"
                renpy.sound.play("audio/sfx_interrupt_impact.wav", channel="kd_fx")
            else:
                self.shot = "miss"
                self.lives -= 1
                self.retort = self.miss_text(frag, self.line, fault)
                renpy.sound.play("audio/trailer/trl_glitch_stutter.wav", channel="kd_fx")

        def beam(self):
            (x0, y0), (x1, y1) = self.shot_origin, self.shot_xy
            length = max(1.0, _rf_math.hypot(x1 - x0, y1 - y0))
            angle = _rf_math.degrees(_rf_math.atan2(y1 - y0, x1 - x0))
            return int((x0 + x1) / 2), int((y0 + y1) / 2), int(length), angle

        def clock(self):
            value = self.total if not self.time_limit else max(0.0, self.time_limit - self.total)
            minutes = int(value // 60)
            return "%02d:%05.2f" % (minutes, value - minutes * 60)

    def rf_reticle_follow(trans, st, at):
        x, y = renpy.get_mouse_pos()
        trans.xpos = x
        trans.ypos = y
        return 0


style rf_fault:
    color RF_RED
    hover_color "#ffffff"
    underline True
    bold True

style rf_confirmation is rf_fault:
    color RF_BLUE
    hover_color "#c8e8ff"


# ------------------------------------------------------------
# Animations
# ------------------------------------------------------------
transform rf_parasite_angle(angle):
    rotate angle
    rotate_pad True

transform rf_parasite_spark(angle, dx, dy):
    rotate angle
    alpha 1.0
    xoffset 0
    yoffset 0
    parallel:
        easeout 0.30 xoffset dx yoffset dy
    parallel:
        linear 0.30 alpha 0.0

transform rf_parasite_break(angle):
    rotate angle
    rotate_pad True
    alpha 1.0
    zoom 1.0
    parallel:
        easeout 0.30 alpha 0.0
    parallel:
        easeout 0.30 zoom 1.30

transform rf_reticle:
    anchor (0.5, 0.5)
    function rf_reticle_follow

transform rf_reticle_hot:
    anchor (0.5, 0.5)
    function rf_reticle_follow
    zoom 1.0
    ease 0.12 zoom 0.72
    ease 0.3 zoom 0.82
    repeat

transform rf_enter_left(d=5.0):
    subpixel True
    rotate_pad False
    alpha 0.0 xoffset -260 rotate -2
    easeout 0.28 alpha 1.0 xoffset 0
    linear (d - 0.5) xoffset 70
    linear 0.22 alpha 0.0

transform rf_enter_right(d=5.0):
    subpixel True
    rotate_pad False
    alpha 0.0 xoffset 260 rotate 1.5
    easeout 0.28 alpha 1.0 xoffset 0
    linear (d - 0.5) xoffset -70
    linear 0.22 alpha 0.0

transform rf_enter_zoom(d=5.0):
    subpixel True
    rotate_pad False
    alpha 0.0 zoom 1.35 rotate -1.5
    easeout 0.26 alpha 1.0 zoom 1.0
    linear (d - 0.48) zoom 0.96
    linear 0.22 alpha 0.0

transform rf_enter_rise(d=5.0):
    subpixel True
    rotate_pad False
    alpha 0.0 yoffset 120 rotate -2
    easeout 0.3 alpha 1.0 yoffset 0
    linear (d - 0.52) yoffset -40
    linear 0.22 alpha 0.0

init python:
    RF_ENTRIES = (rf_enter_left, rf_enter_zoom, rf_enter_right, rf_enter_rise)

transform rf_speaker_in:
    subpixel True
    alpha 0.0 xoffset 60
    easeout 0.25 alpha 1.0 xoffset 0

transform rf_scan:
    alpha 0.18
    yoffset -1080
    linear 3.2 yoffset 1080
    repeat

transform rf_intro_title:
    alpha 0.0 zoom 1.4
    easeout 0.18 alpha 1.0 zoom 1.0
    pause 0.95
    linear 0.25 alpha 0.0

transform rf_beam(angle):
    anchor (0.5, 0.5)
    rotate angle
    xzoom 0.0 alpha 1.0
    easeout 0.12 xzoom 1.0
    pause 0.12
    linear 0.25 alpha 0.0

transform rf_impact_ring:
    anchor (0.5, 0.5)
    zoom 0.4 alpha 1.0
    easeout 0.35 zoom 2.2 alpha 0.0

transform rf_flash(a=0.35):
    alpha 0.0
    linear 0.04 alpha a
    linear 0.3 alpha 0.0

transform rf_stamp:
    alpha 0.0 zoom 1.6
    pause 0.12
    easeout 0.12 alpha 1.0 zoom 1.0
    pause 0.6
    linear 0.15 alpha 0.0

transform rf_shatter:
    easeout 0.06 xoffset 18
    easeout 0.06 xoffset -14
    easeout 0.08 xoffset 0
    linear 0.25 alpha 0.0 zoom 1.06

transform rf_confirm_pulse:
    alpha 1.0 zoom 1.0
    easeout 0.12 zoom 1.025
    easein 0.22 zoom 1.0

transform rf_tutorial_beam:
    alpha 0.0 xzoom 0.0
    pause 0.65
    alpha 1.0
    easeout 0.35 xzoom 1.0
    pause 0.25
    linear 0.35 alpha 0.0
    pause 0.9
    repeat

transform rf_tutorial_verdict:
    alpha 0.0 zoom 1.12
    pause 1.0
    easeout 0.2 alpha 1.0 zoom 1.0
    pause 0.5
    linear 0.35 alpha 0.0
    pause 0.45
    repeat

transform rf_tutorial_glow:
    alpha 0.65
    pause 1.0
    easeout 0.2 alpha 1.0
    pause 0.5
    easein 0.35 alpha 0.65
    pause 0.45
    repeat

transform rf_shake:
    easeout 0.04 xoffset 14
    easeout 0.04 xoffset -12
    easeout 0.05 xoffset 8
    easeout 0.06 xoffset 0

transform rf_still:
    xoffset 0

transform rf_retort_in:
    alpha 0.0 yoffset 30
    easeout 0.18 alpha 1.0 yoffset 0


# ------------------------------------------------------------
# Écran principal
# ------------------------------------------------------------
screen refutation_screen(refutation_id):
    modal True
    zorder 305

    default rf = RFState(refutation_id)
    $ data = REFUTATIONS[refutation_id]
    $ statement = data["statements"][rf.line]
    $ speaker, speaker_expr = statement[0], statement[1]
    $ speaker_color = kd_char_color(speaker)
    $ shot_kind = getattr(rf, "shot_kind", "refute")
    $ use_trial_art = refutation_id == "j15_archive_privacy" and getattr(persistent, "kd_trial_stage", True)
    $ trial_rf_tag = data.get("enemy_speaker") if rf.enemy_counter_active() and data.get("enemy_speaker") else speaker
    $ trial_rf_expr = data.get("enemy_expression", "colere") if trial_rf_tag != speaker else speaker_expr

    timer 0.04 repeat True action Function(rf.tick, 0.04)

    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    key "pad_x_press" action Function(rf.set_fast_pad, True)
    key "pad_x_release" action Function(rf.set_fast_pad, False)
    key "anymod_mousedown_4" action Function(rf.cycle, -1)
    key "anymod_mousedown_5" action Function(rf.cycle, 1)
    key "anymod_K_UP" action Function(rf.cycle, -1)
    key "anymod_K_DOWN" action Function(rf.cycle, 1)
    key "anymod_K_q" action Function(rf.cycle, -1)
    key "anymod_K_e" action Function(rf.cycle, 1)
    key "pad_leftshoulder_press" action Function(rf.cycle, -1)
    key "pad_rightshoulder_press" action Function(rf.cycle, 1)

    fixed at (rf_shake if rf.shot == "miss" else rf_still):
        # J15 : conserver le mobilier, l'étalonnage et les axes de la séance.
        if use_trial_art:
            add kd_trial_refutation_scene(trial_rf_tag, trial_rf_expr)
            add Solid("#04091435")
        else:
            # --- Décor du lieu, assombri et balayé par un scan holographique.
            add data.get("bg", "bg_observation") at adaptive_fullscreen
            add Solid("#040914c4")
            add "gui/main_menu_kami/vignette.png"
            add "gui/main_menu_kami/scanlines.png" alpha 0.35
            add Solid(RF_CYAN, xysize=(1920, 2)) at rf_scan

            # --- Locuteur, cadré à droite. Kami n'a pas de sprite humain :
            # afficher son écran de diffusion plutôt qu'une image inexistante.
            for index, entry in enumerate(data["statements"]):
                if rf.line == index and rf.intro <= 0:
                    if rf.enemy_counter_active() and data.get("enemy_speaker"):
                        add Transform(character_image(data["enemy_speaker"], data.get("enemy_expression", "colere")), zoom=(1.25 if refutation_id == "j15_archive_privacy" else 1.5)) at rf_speaker_in:
                            xpos (1160 if refutation_id == "j15_archive_privacy" else 1060)
                            ypos (270 if refutation_id == "j15_archive_privacy" else -10)
                    elif entry[0] == "kami":
                        add Transform(("bg_diffusion_" + entry[1]) if renpy.has_image("bg_diffusion_" + entry[1]) else "bg_diffusion_professeur", zoom=0.55) at rf_speaker_in:
                            xpos 1050
                            ypos 110
                    else:
                        add Transform(character_image(entry[0], entry[1]), zoom=(1.25 if refutation_id == "j15_archive_privacy" else 1.5)) at rf_speaker_in:
                            xpos (1160 if refutation_id == "j15_archive_privacy" else 1060)
                            ypos (270 if refutation_id == "j15_archive_privacy" else -10)

        # --- Bandeau supérieur : locuteur et chrono.
        frame:
            background Frame(RF_ASSETS + "panel.png", 26, 26)
            xpos 40
            ypos 30
            xsize 560
            ysize 104
            padding (30, 14)
            vbox:
                spacing 2
                text kd_display_name(speaker).upper():
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 44
                    color speaker_color
                    kerning 3
                text (_("AFFIRMATION") + "  %d / %d" % (rf.line + 1, rf.count)):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 20
                    color RF_CYAN
                    kerning 2
        hbox:
            xpos 70
            ypos 140
            spacing 8
            for index in range(rf.count):
                add Solid(RF_CYAN if index == rf.line else "#24405a", xysize=(96, 4))

        frame:
            background Frame(RF_ASSETS + "panel.png", 26, 26)
            xpos 1440
            ypos 30
            xsize 440
            ysize 104
            padding (30, 14)
            vbox:
                spacing 0
                text (data.get("title") or _("RÉFUTATION")):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 20
                    color RF_CYAN
                    kerning 2
                text rf.clock():
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 46
                    color "#eef7ff"
        hbox:
            xpos 1452
            ypos 142
            spacing 4
            text _("CRÉDIBILITÉ"):
                font "fonts/Rajdhani-SemiBold.ttf"
                size 18
                color "#8fb4c8"
                yalign 0.5
            null width 8
            for index in range(rf.lives_max):
                if index < rf.lives:
                    add RF_ASSETS + "hex_on.png"
                elif index == rf.lives and rf.shot == "miss":
                    add RF_ASSETS + "hex_lost.png" at rf_flash(1.0)
                else:
                    add RF_ASSETS + "hex_off.png"

        # --- Accélération commune ; le duel scénarisé garde le temps réel.
        frame:
            background Frame(RF_ASSETS + "panel.png", 26, 26)
            xpos 1440
            ypos 182
            xsize 440
            padding (26, 12)
            vbox:
                spacing 3
                text (_("TEMPS RÉEL") if data.get("scripted_loss") else _("ACCÉLÉRATION  ×3") if getattr(rf, "fast_active", False) else _("VITESSE  ×1")):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    color (RF_CYAN if getattr(rf, "fast_active", False) else "#b9c9d6")
                    size 28
                    kerning 1
                text (_("PENSÉES BRISÉES : %d") % rf.parasite_cleared if data.get("parasite_thoughts") else _("MAINTENIR CTRL / X (MANETTE)")):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    color "#b9c9d6"
                    size 20
                    kerning 1

        # --- Affirmation en cours, failles cliquables.
        if rf.intro <= 0 and data.get("scripted_loss") and rf.line == rf.count - 1:
            # Position fixe afin que le viseur adverse touche exactement
            # le passage réfutable, quelle que soit la cadence du rendu.
            frame:
                background Frame(RF_ASSETS + "holo_frame.png", 44, 44)
                xpos 110
                ypos 230
                xsize 1100
                ysize 260
                padding (52, 38)
                text data.get("enemy_line_prefix", _("Tu ne peux pas me cacher ça.")):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 54
                    color "#ffffff"
                    xpos 0
                    ypos 0
                text (data.get("enemy_line_fault", _("Tu dois me le dire")) + " !"):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 54
                    color RF_RED
                    bold True
                    underline True
                    xalign 0.52
                    ypos 104
                    at (rf_shatter if rf.line_t >= rf.line_time - 0.95 else rf_still)
        elif rf.intro <= 0:
            for index, entry in enumerate(data["statements"]):
                if rf.line == index:
                    frame at RF_ENTRIES[index % len(RF_ENTRIES)](rf.line_time):
                        background Frame(RF_ASSETS + "holo_frame.png", 44, 44)
                        xpos 110
                        ypos 230
                        xmaximum 1100
                        padding (52, 38)
                        text rf_markup(entry[2], index, data.get("confirmations", ())):
                            font "fonts/Rajdhani-SemiBold.ttf"
                            size 54
                            color "#ffffff"
                            outlines [(3, "#03070fdd", 0, 0)]
                            line_spacing 6
                            substitute False
                            hyperlink_functions (rf_fault_style, rf_fault_clicked, rf_fault_hovered)
                            at (rf_confirm_pulse if rf.shot == "hit" and shot_kind == "confirm" else rf_shatter if rf.shot == "hit" else rf_still)

        # --- Tablette de Noam : fragments d'arguments.
        add RF_ASSETS + "tablet_header.png" xpos RF_CHIP_X ypos (RF_CHIP_Y - 62)
        text _("TABLETTE  //  FRAGMENTS"):
            font "fonts/Rajdhani-SemiBold.ttf"
            size 22
            color RF_CYAN
            kerning 2
            xpos (RF_CHIP_X + 26)
            ypos (RF_CHIP_Y - 48)
        for index, fragment in enumerate(data["fragments"]):
            $ chosen = (index == rf.fragment)
            $ available = rf.fragment_available(index)
            button:
                xpos (RF_CHIP_X + (18 if chosen else 0))
                ypos rf.chip_y(index)
                xysize (RF_CHIP_W, RF_CHIP_H)
                background Frame(RF_ASSETS + ("frag_selected.png" if chosen else "frag_idle.png"), 30, 26)
                hover_background Frame(RF_ASSETS + "frag_selected.png", 30, 26)
                sensitive (rf.shot is None and available)
                action Function(rf.select, index)
                padding (52, 0, 20, 0)
                hbox:
                    yalign 0.5
                    spacing 16
                    text ("%02d" % (index + 1)):
                        font "fonts/Rajdhani-SemiBold.ttf"
                        size 22
                        color ("#607080" if not available else (RF_CYAN if chosen else "#6f8ba0"))
                        yalign 0.5
                    text kd_tr(fragment[1]):
                        font "fonts/Rajdhani-SemiBold.ttf"
                        size (24 if refutation_id == "j15_archive_privacy" else 28)
                        color ("#73808c" if not available else ("#ffffff" if chosen else "#b9c9d6"))
                        yalign 0.5
                    if not available:
                        text _("VERROUILLÉ"):
                            size 17
                            color "#ffb84d"
                            yalign 0.5

        text (_("CLIQUE SUR LES PENSÉES PARASITES AVANT QU'ELLES DISPARAISSENT") if data.get("parasite_thoughts") else _("Q / E OU MOLETTE : FRAGMENT  •  ROUGE : RÉFUTER  •  BLEU : CONFIRMER") if data.get("confirmations") else _("MOLETTE OU Q / E : CHANGER DE FRAGMENT     •     CLIC SUR UNE FAILLE : INJECTER")):
            font "fonts/Rajdhani-SemiBold.ttf"
            size 24
            color "#b9d1df"
            kerning 1
            xalign .5
            ypos 1030

        # --- Tir : faisceau, impact, verdict.
        if rf.shot is not None:
            $ beam_x, beam_y, beam_len, beam_angle = rf.beam()
            $ beam_color = (RF_BLUE if shot_kind == "confirm" else RF_CYAN) if rf.shot == "hit" else RF_KAMI
            add Solid(beam_color, xysize=(beam_len, 14)) at rf_beam(beam_angle):
                xpos beam_x
                ypos beam_y
                alpha 0.35
            add Solid("#ffffff", xysize=(beam_len, 4)) at rf_beam(beam_angle):
                xpos beam_x
                ypos beam_y
            add RF_ASSETS + "reticle.png" at rf_impact_ring:
                xpos rf.shot_xy[0]
                ypos rf.shot_xy[1]
            add Solid((RF_BLUE if shot_kind == "confirm" else "#ffffff") if rf.shot == "hit" else RF_KAMI) at rf_flash(0.3 if rf.shot == "hit" else 0.22)

            frame at rf_stamp:
                background Frame(RF_ASSETS + "panel.png", 26, 26)
                xalign 0.36
                ypos 520
                padding (46, 18)
                text ((_("PROPOS CONFIRMÉ") if shot_kind == "confirm" else _("FAILLE CONFIRMÉE")) if rf.shot == "hit" else _("INCOHÉRENT")):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 80
                    kerning 6
                    color (RF_BLUE if rf.shot == "hit" and shot_kind == "confirm" else "#ffffff" if rf.shot == "hit" else RF_KAMI)
                    outlines [(3, beam_color, 0, 0)]

            if rf.shot == "miss":
                frame at rf_retort_in:
                    background Frame(RF_ASSETS + "panel.png", 26, 26)
                    xpos 640
                    ypos 900
                    xsize 1240
                    padding (34, 18)
                    vbox:
                        spacing 4
                        text kd_display_name(speaker).upper():
                            font "fonts/Rajdhani-SemiBold.ttf"
                            size 24
                            color speaker_color
                        text kd_tr(rf.retort):
                            size 30
                            color "#eef7ff"

        # --- Ouverture.
        if rf.intro > 0:
            vbox at rf_intro_title:
                xalign 0.45
                yalign 0.42
                spacing 10
                text (data.get("title") or _("RÉFUTATION")):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 110
                    color "#ffffff"
                    kerning 10
                    outlines [(4, RF_CYAN, 0, 0)]
                    xalign 0.5
                text (data.get("parasite_instruction", _("Écoute Kami. Brise les pensées parasites en cliquant dessus.")) if data.get("parasite_thoughts") else _("Réfute une affirmation ou confirme-la avec une preuve.") if data.get("confirmations") else _("Trouve la faille. Injecte le bon fragment.")):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 34
                    color RF_AMBER
                    xalign 0.5

    # Les pensées sont au-dessus du HUD et des affirmations, et non
    # dans le panneau des fragments. Chaque bouton possède sa propre durée.
    if data.get("parasite_thoughts") and rf.intro <= 0:
        for p in rf.parasites:
            button at rf_parasite_angle(p[4]):
                id ("rf_parasite_%d" % p[0])
                xpos p[2]
                ypos p[3]
                anchor (0.5, 0.5)
                background Solid("#220c35e8")
                hover_background Solid("#702c79ef")
                padding (14, 10)
                action Function(rf.break_parasite, p[0])
                vbox:
                    spacing 4
                    text p[1]:
                        font "fonts/Rajdhani-SemiBold.ttf"
                        size 34
                        color "#f4c2ff"
                        outlines [(2, "#170720", 0, 0)]
                        substitute False
                    # Barre non interactive : seul le bouton capte le clic.
                    fixed:
                        xysize (310, 4)
                        add Solid("#503052") xysize (310, 4)
                        add Solid("#e6a4ff") xysize (max(1, int(310 * max(0.0, p[5] - rf.parasite_clock) / 2.5)), 4)
            # Le délai est propre à chaque apparition, même en cas de clic.
        for p in rf.parasite_shards:
            text p[1] at rf_parasite_break(p[4]):
                id ("rf_parasite_shard_%d" % p[0])
                xpos p[2]
                ypos p[3]
                anchor (0.5, 0.5)
                font "fonts/Rajdhani-SemiBold.ttf"
                size 34
                color "#ffffff"
                outlines [(3, RF_KAMI, 0, 0)]
                substitute False
            for spark_angle, spark_x, spark_y in ((-35, 120, -75), (28, 145, 65), (145, -125, -70), (-145, -140, 65)):
                add Solid("#f4c2ff", xysize=(35, 3)) at rf_parasite_spark(spark_angle, spark_x, spark_y):
                    xpos p[2]
                    ypos p[3]
                    anchor (0.5, 0.5)

    if rf.enemy_counter_active():
        frame:
            background Frame(RF_ASSETS + "panel.png", 26, 26)
            xpos 1380
            ypos 690
            xsize 500
            padding (24, 14)
            vbox:
                text (data.get("enemy_name", "KAMI") + " // " + _("ARGUMENT")):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 24
                    color RF_KAMI
                text data.get("enemy_fragment", _("Règlement du Conclave")):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 34
                    color "#ffffff"
        $ enemy_x, enemy_y = rf.enemy_cursor_xy()
        add Transform(RF_ASSETS + "reticle.png", matrixcolor=TintMatrix(RF_KAMI)):
            xpos enemy_x
            ypos enemy_y
            anchor (0.5, 0.5)
        if rf.line_t >= rf.line_time - 0.95:
            $ enemy_len = int(_rf_math.hypot(1630 - 680, 752 - 410))
            $ enemy_angle = _rf_math.degrees(_rf_math.atan2(410 - 752, 680 - 1630))
            add Solid(RF_KAMI, xysize=(enemy_len, 10)) at rf_beam(enemy_angle):
                xpos 1155
                ypos 581
            add RF_ASSETS + "reticle.png" at rf_impact_ring:
                xpos 680
                ypos 410
            frame at rf_stamp:
                background Frame(RF_ASSETS + "panel.png", 26, 26)
                xalign 0.42
                ypos 535
                padding (38, 18)
                text (_("RÉFUTATION") + " — " + data.get("enemy_name", "KAMI")):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 64
                    color RF_KAMI
            if rf.line_t >= rf.line_time:
                text (data.get("enemy_name", "KAMI") + " " + _("REMPORTE LE DÉBAT")):
                    xalign 0.5
                    ypos 625
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 54
                    color "#ffffff"
                    outlines [(3, RF_KAMI, 0, 0)]
    elif rf.shot is None and rf.intro <= 0:
        add RF_ASSETS + "reticle.png" at (rf_reticle_hot if rf.hover else rf_reticle)


screen rf_confirmation_tutorial():
    modal True
    zorder 310
    default page = 0
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    add Solid("#040914f2")
    add "gui/main_menu_kami/scanlines.png" alpha 0.22
    frame:
        background Frame(RF_ASSETS + "panel.png", 26, 26)
        xalign 0.5
        yalign 0.5
        xsize 1380
        ysize 820
        padding (64, 46)
        fixed:
            vbox:
                spacing 22
                text _("NOUVELLE MÉCANIQUE // CONFIRMATION") font "fonts/Rajdhani-SemiBold.ttf" size 46 color RF_BLUE
                if page == 0:
                    text _("Une preuve ne sert pas seulement à contredire quelqu'un. Elle peut aussi appuyer ce qu'il dit.") size 33 color "#eef7ff" xmaximum 1200
                    frame:
                        background Solid("#241421")
                        xfill True
                        padding (28, 26)
                        vbox:
                            spacing 10
                            text _("ROUGE — RÉFUTER") size 30 color RF_RED bold True
                            text _("{color=#ff646e}{u}Personne ne peut le prouver.{/u}{/color}") size 42
                            text _("Choisis un argument qui contredit le passage souligné.") size 28 color "#c4d4df"
                    frame:
                        background Solid("#10273e")
                        xfill True
                        padding (28, 26)
                        vbox:
                            spacing 10
                            text _("BLEU — CONFIRMER") size 30 color RF_BLUE bold True
                            text _("{color=#65baff}{u}Ce n'est pas un cas isolé.{/u}{/color}") size 42
                            text _("Choisis une preuve qui appuie le passage souligné.") size 28 color "#c4d4df"
                else:
                    text _("Sélectionne la preuve dans ta tablette, puis clique sur le passage bleu quand il défile.") size 33 color "#eef7ff" xmaximum 1200
                    fixed:
                        xysize (1252, 415)
                        add Solid("#0a1727") xysize (1252, 415)
                        frame:
                            background Frame(RF_ASSETS + "holo_frame.png", 44, 44)
                            xpos 280
                            ypos 32
                            xsize 915
                            padding (34, 30)
                            vbox:
                                spacing 10
                                text _("AFFIRMATION") color "#a7c4d7" size 22
                                text _("{color=#65baff}{u}Ce n'est pas un cas isolé.{/u}{/color}") size 42 at rf_tutorial_glow
                        frame:
                            background Frame(RF_ASSETS + "frag_selected.png", 30, 26)
                            xpos 35
                            ypos 255
                            xsize 550
                            padding (45, 20)
                            text _("01  •  Une seconde disparition") color "#ffffff" size 32
                        add Solid(RF_BLUE, xysize=(380, 8)):
                            xpos 540
                            ypos 245
                            rotate -22
                            at rf_tutorial_beam
                        text _("PROPOS CONFIRMÉ"):
                            xpos 720
                            ypos 307
                            size 40
                            bold True
                            color RF_BLUE
                            at rf_tutorial_verdict
                    text _("Même commande, résultat différent : tu renforces le propos au lieu de briser l'affirmation.") size 25 color "#b9c9d6" xmaximum 1200
            hbox:
                xalign 1.0
                yalign 1.0
                spacing 24
                if page == 1:
                    textbutton _("RETOUR") action SetScreenVariable("page", 0)
                textbutton (_("SUIVANT  →") if page == 0 else _("COMMENCER")):
                    action (SetScreenVariable("page", 1) if page == 0 else Return(True))
                    text_size 32
                    text_color RF_BLUE

# Tutoriel autonome : aucun RFState ni chronomètre de débat avant validation.
# La démonstration tourne en boucle et les pensées peuvent être brisées.
transform rf_parasite_tutorial_bar(delay=0.0):
    xsize 310
    pause delay
    block:
        xsize 310
        linear 2.5 xsize 1
        pause 0.35
        repeat

transform rf_parasite_tutorial_in:
    alpha 0.0
    zoom 0.97
    easeout 0.22 alpha 1.0 zoom 1.0

screen rf_parasite_tutorial():
    modal True
    zorder 310
    default broken = ()
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    add Solid("#040914f2")
    add "gui/main_menu_kami/scanlines.png" alpha 0.22

    frame at rf_parasite_tutorial_in:
        background Frame(RF_ASSETS + "panel.png", 26, 26)
        xalign 0.5
        yalign 0.5
        xsize 1380
        ysize 820
        padding (64, 46)
        fixed:
            vbox:
                spacing 12
                text _("NOUVELLE MÉCANIQUE // PENSÉES PARASITES"):
                    font "fonts/Rajdhani-SemiBold.ttf"
                    size 46
                    color RF_KAMI
                text _("Durant certains débats, des pensées parasites empêchent le personnage de se concentrer."):
                    size 32
                    color "#eef7ff"
                    xmaximum 1250
                text _("Clique dessus pour les briser avant la fin des 2,5 secondes. Plusieurs peuvent apparaître en même temps, même par-dessus une affirmation."):
                    size 30
                    color "#c4d4df"
                    xmaximum 1250

                fixed:
                    xysize (1252, 365)
                    add Solid("#0a1727") xysize (1252, 365)
                    frame:
                        background Frame(RF_ASSETS + "holo_frame.png", 44, 44)
                        xpos 130
                        ypos 42
                        xsize 990
                        padding (35, 26)
                        vbox:
                            spacing 8
                            text _("AFFIRMATION EN COURS") size 22 color RF_CYAN
                            text _("Tu as toutes les informations nécessaires.") size 42 color "#eef7ff"

                    for i, thought, px, py, angle in (
                        (0, _("Et si je me trompais ?"), 365, 140, -9),
                        (1, _("Je n'ai aucune preuve."), 830, 252, 10),
                    ):
                        if i not in broken:
                            button at rf_parasite_angle(angle):
                                id ("rf_demo_thought_%d" % i)
                                xpos px
                                ypos py
                                anchor (0.5, 0.5)
                                background Solid("#220c35e8")
                                hover_background Solid("#702c79ef")
                                padding (14, 10)
                                action [SetScreenVariable("broken", broken + (i,)), Play("kd_fx", "audio/sfx_interrupt_impact.wav")]
                                vbox:
                                    spacing 5
                                    text thought:
                                        font "fonts/Rajdhani-SemiBold.ttf"
                                        size 34
                                        color "#f4c2ff"
                                        outlines [(2, "#170720", 0, 0)]
                                        substitute False
                                    fixed:
                                        xysize (310, 4)
                                        add Solid("#503052") xysize (310, 4)
                                        add Solid("#e6a4ff", xysize=(310, 4)) at rf_parasite_tutorial_bar(i * 0.65)
                        else:
                            text thought at rf_parasite_break(angle):
                                id ("rf_demo_broken_%d" % i)
                                xpos px
                                ypos py
                                anchor (0.5, 0.5)
                                font "fonts/Rajdhani-SemiBold.ttf"
                                size 34
                                color "#ffffff"
                                substitute False
                            for spark_angle, spark_x, spark_y in ((-35, 120, -75), (28, 145, 65), (145, -125, -70), (-145, -140, 65)):
                                add Solid("#f4c2ff", xysize=(35, 3)) at rf_parasite_spark(spark_angle, spark_x, spark_y):
                                    xpos px
                                    ypos py
                                    anchor (0.5, 0.5)

                    text (_("PENSÉES BRISÉES : %d / 2") % len(broken)):
                        xpos 30
                        ypos 310
                        size 27
                        color RF_CYAN

                text _("Essaie sur les deux pensées ci-dessus. Dans cette démonstration, le délai se répète pour te laisser t'entraîner."):
                    size 25
                    color "#b9c9d6"
                    xmaximum 1250

            hbox:
                xalign 1.0
                yalign 1.0
                spacing 25
                if broken:
                    textbutton _("RÉESSAYER"):
                        action SetScreenVariable("broken", ())
                        text_size 28
                textbutton _("COMMENCER LE DÉBAT"):
                    action Return(True)
                    text_size 32
                    text_color RF_CYAN

label refutation_run(refutation_id, _skipping=False):
    # Paramètre local au label : Ctrl ne déclenche pas le skip narratif.
    # Ren'Py restaure _skipping automatiquement au retour du label.
    $ renpy.stop_skipping()
    if REFUTATIONS[refutation_id].get("confirmations") and not rf_confirmation_tutorial_seen:
        call screen rf_confirmation_tutorial
        $ rf_confirmation_tutorial_seen = True
    if REFUTATIONS[refutation_id].get("parasite_thoughts") and not persistent.rf_parasite_tutorial_seen:
        call screen rf_parasite_tutorial
        $ persistent.rf_parasite_tutorial_seen = True
        $ renpy.save_persistent()
    play kd_fx "audio/trailer/trl_riser_short.wav"
    call screen refutation_screen(refutation_id)
    $ _rf_runtime.state = None
    return _return
