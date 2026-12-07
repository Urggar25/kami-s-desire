# ============================================================
# minijeu/paradox_j12.rpy — Procès du jour 12 : PARADOX
#
# Combat de boss en trois phases. Liberté individuelle contre
# sécurité collective : aucune réponse n'est imposée, mais chaque
# choix déplace la balance de Noam.
#
#   call j12_paradox_begin
#   call j12_paradox_phase1   -> _return = bilan phase 1 (dict)
#   call j12_paradox_phase2   -> _return = bilan phase 2 (dict)
#   call j12_paradox_phase3   -> _return = bilan phase 3 (dict)
#   call j12_paradox_verdict  -> _return = "security" | "freedom"
#
# Le verdict remplit j12011_wire_result et j12011_vote_data, lus
# par la fin du jour 12 et les embranchements du jour 13.
# ============================================================

# Compatibilité avec les embranchements narratifs du jour 13.
default j12011_wire_result = None
default j12011_vote_data = None

init python:
    import time as _px_time
    import math as _px_math

    PX_CYAN = "#5cd3ff"
    PX_AMBER = "#ffb84d"
    PX_KAMI = "#ff2e8a"
    PX_RED = "#ff646e"
    PX_WHITE = "#eef7ff"
    PX_MUTED = "#8fb4c8"
    PX_FONT = "fonts/Rajdhani-SemiBold.ttf"
    PX_ASSETS = "minijeu/paradox_assets/"
    PX_RF = "minijeu/refutation_assets/"

    def px_now():
        return _px_time.monotonic()

    def px_lerp(a, b, t):
        return a + (b - a) * t

    def px_side_color(side):
        return PX_CYAN if side == "lib" else PX_AMBER

    # ------------------------------------------------------------------
    # Procès complet : orientation, intégrité du boss, indices débloqués.
    # ------------------------------------------------------------------
    class ParadoxRun(object):
        def __init__(self):
            self.sec = 0.0
            self.lib = 0.0
            self.integrity = 100.0
            self.p1 = None
            self.p2 = None
            self.p3 = None
            self.clues = set([1, 2])

        def add(self, side, amount):
            if side == "sec":
                self.sec += amount
            else:
                self.lib += amount

        def balance(self):
            """-1 = liberté totale, +1 = sécurité totale."""
            diff = self.sec - self.lib
            return max(-1.0, min(1.0, diff / 12.0))

        def damage(self, amount):
            self.integrity = max(0.0, self.integrity - amount)

        def result(self):
            # Égalité : l'unanimité n'est pas atteinte, l'interdiction reste.
            return "security" if self.sec >= self.lib else "freedom"

    def px_run():
        if store.j12_paradox is None:
            store.j12_paradox = ParadoxRun()
        return store.j12_paradox

    # ------------------------------------------------------------------
    # PHASE 1 — COLLISION
    # ------------------------------------------------------------------
    PX1_ARGS = (
        ("lib", _("Une porte fermée n'est pas un aveu.")),
        ("lib", _("Être seul n'est pas un crime.")),
        ("lib", _("Ce qu'on surveille finit par obéir.")),
        ("lib", _("Mon intimité ne se négocie pas.")),
        ("lib", _("Une preuve ne justifie pas tout.")),
        ("lib", _("La peur ne fait pas les lois.")),
        ("lib", _("Je veux parler sans témoin.")),
        ("lib", _("Le brouilleur protège aussi la victime.")),
        ("lib", _("Kami n'a pas besoin de plus d'yeux.")),
        ("sec", _("Un voleur adore les angles morts.")),
        ("sec", _("Sans images, aucune enquête.")),
        ("sec", _("Une photo a disparu. Qui l'a vue ?")),
        ("sec", _("Une caméra ne ment pas.")),
        ("sec", _("La transparence protège les plus faibles.")),
        ("sec", _("Si tu n'as rien à cacher...")),
        ("sec", _("Sept jours, c'est trop tard.")),
        ("sec", _("Un brouilleur, c'est une cachette.")),
        ("sec", _("La sécurité de tous avant le confort.")),
    )

    PX1_PARASITES = (
        _("Et si c'était l'un d'eux ?"), _("Les images ont été effacées."),
        _("Lysa me regarde."), _("J'ai mal à la tête."),
        _("Je n'ai aucune preuve."), _("Qui était dans le couloir ?"),
        _("J'ai peut-être tout imaginé."), _("Je devrais dormir."),
        _("Ils vont me prendre pour un fou."),
    )

    PX1_TAUNTS = (
        (0.0, _("Choisis. Tu ne pourras pas tout garder.")),
        (14.0, _("Tu défends ta porte ou celle des autres ?")),
        (28.0, _("Plus vite. Les certitudes, ça se périme.")),
        (42.0, _("Tu hésites. C'est déjà une réponse.")),
    )

    PX1_GRADES = {
        "perfect": (100, _("PARFAIT")),
        "good": (60, _("BIEN")),
        "late": (30, _("JUSTE")),
    }

    PX1_CARD_W = 440
    PX1_CARD_H = 112

    class PX1Card(object):
        def __init__(self, serial, side, text, t_spawn, t_hit, start, target):
            self.serial = serial
            self.side = side
            self.text = text
            self.t_spawn = t_spawn
            self.t_hit = t_hit
            self.start = start
            self.target = target
            self.done = None      # "defend" | "reject" | "miss"
            self.t_done = 0.0
            self.grade = None
            self.points = 0
            self.done_pos = target

        def pos(self, t):
            span = max(0.01, self.t_hit - self.t_spawn)
            u = (t - self.t_spawn) / span
            if u <= 1.0:
                e = 1.0 - (1.0 - max(0.0, u)) ** 3
                return (px_lerp(self.start[0], self.target[0], e), px_lerp(self.start[1], self.target[1], e))
            drift = (t - self.t_hit) * 90.0
            direction = 1.0 if self.target[0] > self.start[0] else -1.0
            return (self.target[0] + drift * direction, self.target[1])

        def approach(self, t):
            span = max(0.01, self.t_hit - self.t_spawn)
            return max(0.0, min(1.0, (t - self.t_spawn) / span))

    class PX1Parasite(object):
        def __init__(self, serial, text, t_spawn, life, x, y, angle):
            self.serial = serial
            self.text = text
            self.t_spawn = t_spawn
            self.t_end = t_spawn + life
            self.life = life
            self.x = x
            self.y = y
            self.angle = angle
            self.done = None
            self.t_done = 0.0

    class PX1State(object):
        def __init__(self, seed=None):
            rnd = renpy.random.Random(seed)
            self.t = -2.6          # compte à rebours d'ouverture
            self._clock = None
            self.cards = []
            self.parasites = []
            self.fx = []           # (x, y, texte, couleur, t)
            self.score = 0
            self.combo = 0
            self.combo_max = 0
            self.defended = {"lib": 0, "sec": 0}
            self.rejected = {"lib": 0, "sec": 0}
            self.missed = 0
            self.parasite_cleared = 0
            self.parasite_missed = 0
            self.flash = -10.0
            self.finished = False
            self.schedule = []
            args = list(PX1_ARGS)
            rnd.shuffle(args)
            # Trois vagues : le rythme accélère et la dernière arrive en paires.
            times = []
            t = 1.0
            for i in range(6):
                times.append((t, 2.8)); t += 3.1
            for i in range(6):
                times.append((t, 2.2)); t += 2.5
            for i in range(3):
                times.append((t, 1.8)); times.append((t + 0.55, 1.8)); t += 3.0
            used = []
            for index, (spawn, travel) in enumerate(times):
                side, text = args[index]
                target = (960, 480)
                for attempt in range(16):
                    target = (rnd.randint(560, 1360), rnd.randint(330, 700))
                    if all(abs(target[0] - u[0]) > 470 or abs(target[1] - u[1]) > 150 or abs(spawn - u[2]) > 3.6 for u in used):
                        break
                used.append((target[0], target[1], spawn))
                from_left = rnd.random() < 0.5
                start = (-PX1_CARD_W if from_left else 1920 + PX1_CARD_W, target[1] + rnd.randint(-220, 220))
                self.schedule.append(("card", spawn, travel, side, text, start, target))
            self.end_time = t + 2.6
            for i, text in enumerate(PX1_PARASITES):
                spawn = 4.0 + i * (self.end_time - 9.0) / len(PX1_PARASITES) + rnd.uniform(-0.8, 0.8)
                self.schedule.append(("parasite", spawn, 2.4, text, rnd.randint(300, 1620), rnd.randint(230, 860), rnd.randint(-14, 14)))
            self.schedule.sort(key=lambda e: e[1])
            self.serial = 0
            self.max_score = 0
            for i in range(len(PX1_ARGS)):
                self.max_score += int(100 * (1.0 + min(i + 1, 10) * 0.1))
            self.max_score += 50 * len(PX1_PARASITES)

        # --- horloge
        def tick(self):
            now = px_now()
            dt = 0.0 if self._clock is None else min(0.1, now - self._clock)
            self._clock = now
            if self.finished:
                return
            self.t += dt
            while self.schedule and self.schedule[0][1] <= self.t:
                e = self.schedule.pop(0)
                self.serial += 1
                if e[0] == "card":
                    self.cards.append(PX1Card(self.serial, e[3], e[4], e[1], e[1] + e[2], e[5], e[6]))
                else:
                    self.parasites.append(PX1Parasite(self.serial, e[3], e[1], e[2], e[4], e[5], e[6]))
            for card in self.cards:
                if card.done is None and self.t > card.t_hit + 0.55:
                    card.done = "miss"
                    card.t_done = self.t
                    self.missed += 1
                    self.combo = 0
                    self.fx.append((card.target[0], card.target[1] - 70, _("MANQUÉ"), PX_RED, self.t))
            for p in self.parasites:
                if p.done is None and self.t > p.t_end:
                    p.done = "missed"
                    p.t_done = self.t
                    self.parasite_missed += 1
                    self.combo = 0
                    self.flash = self.t
                    renpy.sound.play("audio/trailer/trl_glitch_stutter.wav", channel="kd_fx")
            self.cards = [c for c in self.cards if c.done is None or self.t - c.t_done < 0.5]
            self.parasites = [p for p in self.parasites if p.done is None or self.t - p.t_done < 0.4]
            self.fx = [f for f in self.fx if self.t - f[4] < 0.8]
            if not self.schedule and self.t >= self.end_time and not any(c.done is None for c in self.cards):
                self.finished = True
                renpy.sound.play("audio/sfx_victory.mp3", channel="kd_fx")

        def active_cards(self):
            return [c for c in self.cards if c.done is None]

        def taunt(self):
            line = PX1_TAUNTS[0][1]
            for start, text in PX1_TAUNTS:
                if self.t >= start:
                    line = text
            return line

        # --- actions
        def act(self, serial, action):
            for card in self.cards:
                if card.serial != serial or card.done is not None:
                    continue
                dt = self.t - card.t_hit
                if abs(dt) <= 0.16:
                    grade = "perfect"
                elif abs(dt) <= 0.40:
                    grade = "good"
                else:
                    grade = "late"
                base, label = PX1_GRADES[grade]
                if grade == "late":
                    self.combo = 0
                else:
                    self.combo += 1
                    self.combo_max = max(self.combo_max, self.combo)
                points = int(base * (1.0 + min(self.combo, 10) * 0.1))
                self.score += points
                card.done = action
                card.t_done = self.t
                card.grade = grade
                card.points = points
                x, y = card.pos(self.t)
                card.done_pos = (x, y)
                if action == "defend":
                    self.defended[card.side] += 1
                    renpy.sound.play("audio/sfx_qte_hit.wav", channel="kd_fx")
                else:
                    self.rejected[card.side] += 1
                    renpy.sound.play("audio/sfx_interrupt_impact.wav", channel="kd_fx")
                verb = _("DÉFENDU") if action == "defend" else _("REJETÉ")
                color = px_side_color(card.side) if action == "defend" else PX_WHITE
                self.fx.append((x, y - 78, "%s  ·  %s" % (kd_tr(label), kd_tr(verb)), color, self.t))
                return

        def break_parasite(self, serial):
            for p in self.parasites:
                if p.serial == serial and p.done is None:
                    p.done = "broken"
                    p.t_done = self.t
                    self.parasite_cleared += 1
                    self.score += 50
                    renpy.sound.play("audio/sfx_interrupt_impact.wav", channel="kd_fx")
                    return

        # --- bilan
        def performance(self):
            return max(0.0, min(1.0, float(self.score) / max(1, self.max_score)))

        def rank(self):
            p = self.performance()
            for threshold, letter in ((0.85, "S"), (0.70, "A"), (0.55, "B"), (0.38, "C")):
                if p >= threshold:
                    return letter
            return "D"

        def orientation(self):
            sec = self.defended["sec"] + 0.5 * self.rejected["lib"]
            lib = self.defended["lib"] + 0.5 * self.rejected["sec"]
            return sec, lib

    PX1_CLUE_THRESHOLD = 0.55

    def px1_finish(state):
        run = px_run()
        sec, lib = state.orientation()
        run.add("sec", sec)
        run.add("lib", lib)
        perf = state.performance()
        unlocked = perf >= PX1_CLUE_THRESHOLD
        if unlocked:
            run.clues.add(3)
        run.damage(10 + 25 * perf)
        run.p1 = {
            "score": state.score, "rank": state.rank(), "performance": perf,
            "combo_max": state.combo_max, "defended": dict(state.defended),
            "rejected": dict(state.rejected), "clue": unlocked,
            "sec": sec, "lib": lib,
        }
        return run.p1

    # ------------------------------------------------------------------
    # PHASE 2 — BATTLEFIELD
    # ------------------------------------------------------------------
    PX2_N = 8
    PX2_FLEET = (4, 3, 3, 2)
    PX2_ENEMY_CAMERAS = 2
    PX2_ENEMY_SKILL = 0.75  # exploitation des meilleures cases, difficulté moyenne
    PX2_ADVANTAGES = (
        ("camera", _("CAMÉRAS DE SURVEILLANCE"), _("Révèle une zone ennemie de 3 × 3."), 2, "ic_camera.png"),
        ("fleet", _("FLOTTE MOBILE"), _("Déplace un de tes navires intacts."), 1, "ic_fleet.png"),
        ("hshot", _("TIR HORIZONTAL"), _("Touche trois cases en ligne."), 2, "ic_hshot.png"),
        ("vshot", _("TIR VERTICAL"), _("Touche trois cases en colonne."), 2, "ic_vshot.png"),
        ("intercept", _("INTERCEPTION"), _("Bloque la prochaine frappe réussie."), 1, "ic_intercept.png"),
    )

    def px2_cells(r, c, length, horizontal):
        return [(r, c + i) if horizontal else (r + i, c) for i in range(length)]

    class PX2Board(object):
        def __init__(self, rnd):
            self.rnd = rnd
            self.ships = []       # listes de cases
            self.shots = set()    # cases visées par l'adversaire
            self.place_all()

        def occupancy(self, skip=None):
            occ = {}
            for index, ship in enumerate(self.ships):
                if index == skip:
                    continue
                for cell in ship:
                    occ[cell] = index
            return occ

        def random_ship(self, length, occ, avoid=()):
            for attempt in range(400):
                horizontal = self.rnd.random() < 0.5
                r = self.rnd.randrange(PX2_N - (0 if horizontal else length - 1))
                c = self.rnd.randrange(PX2_N - (length - 1 if horizontal else 0))
                cells = px2_cells(r, c, length, horizontal)
                if any(x in occ or x in avoid for x in cells):
                    continue
                return cells
            return None

        def place_all(self):
            while True:
                self.ships = []
                ok = True
                for length in PX2_FLEET:
                    cells = self.random_ship(length, self.occupancy())
                    if cells is None:
                        ok = False
                        break
                    self.ships.append(cells)
                if ok:
                    return

        def ship_at(self, cell):
            return self.occupancy().get(cell)

        def sunk(self, index):
            return bool(self.ships[index]) and all(c in self.shots for c in self.ships[index])

        def sunk_count(self):
            return sum(1 for i in range(len(self.ships)) if self.sunk(i))

        def alive_cells(self):
            return sum(1 for ship in self.ships for c in ship if c not in self.shots)

        def all_sunk(self):
            return self.sunk_count() == len(self.ships)

        def relocate(self, index):
            ship = self.ships[index]
            if any(c in self.shots for c in ship):
                return False
            cells = self.random_ship(len(ship), self.occupancy(skip=index), avoid=self.shots | set(ship))
            if cells is None:
                return False
            self.ships[index] = cells
            return True

    class PX2State(object):
        def __init__(self, seed=None):
            self.rnd = renpy.random.Random(seed)
            self.me = PX2Board(self.rnd)       # flotte du joueur, visée par PARADOX
            self.enemy = PX2Board(self.rnd)    # flotte de PARADOX, visée par le joueur
            self.me.ships = [[] for length in PX2_FLEET]
            self.deploy_index = 0
            self.deploy_horizontal = True
            self.phase = "place"
            self.mode = None
            self.charges = dict((a[0], a[3]) for a in PX2_ADVANTAGES)
            self.uses = dict((a[0], 0) for a in PX2_ADVANTAGES)
            self.revealed = set()
            self.intercept_armed = False
            self.intercepted = []
            self.enemy_hits = []
            self.enemy_sunk_cells = set()
            self.enemy_remaining = list(PX2_FLEET)
            self.enemy_camera_left = PX2_ENEMY_CAMERAS
            self.enemy_scan = {}  # seulement les cases effectivement observées
            self.enemy_last_scan = []
            self.enemy_scan_t = -10.0
            self.turn = 1
            self.wait_until = 0.0
            self.last_player = []          # (cellule, touché)
            self.last_enemy = None         # (cellule, touché, surveillance)
            self.shot_t = -10.0
            self.enemy_t = -10.0
            self.log = [(PX_CYAN, _("Place tes quatre navires. PARADOX ne voit pas ta grille."))]
            self.hover = None
            self.result = None
            self.surveillance_hits = 0

        def say(self, color, text):
            self.log.append((color, text))
            self.log = self.log[-4:]

        # --- déploiement
        def deploy_ready(self):
            return len(self.me.ships) == len(PX2_FLEET) and all(len(ship) == length for ship, length in zip(self.me.ships, PX2_FLEET)) and len(self.me.occupancy()) == sum(PX2_FLEET)

        def deploy_select(self, index):
            if self.phase != "place":
                return
            self.deploy_index = index
            ship = self.me.ships[index]
            if ship:
                self.deploy_horizontal = ship[0][0] == ship[-1][0]

        def deploy_rotate(self):
            if self.phase == "place" and self.deploy_index is not None:
                self.deploy_horizontal = not self.deploy_horizontal

        def deploy_cancel(self):
            if self.phase == "place":
                self.deploy_index = None
            else:
                self.mode = None

        def deploy_remove(self):
            if self.phase == "place" and self.deploy_index is not None:
                self.me.ships[self.deploy_index] = []

        def deploy_clear(self):
            if self.phase == "place":
                self.me.ships = [[] for length in PX2_FLEET]
                self.deploy_index = 0
                self.deploy_horizontal = True
                self.log = [(PX_CYAN, _("Grille vide. Place tes quatre navires."))]

        def deploy_preview(self, cell):
            if self.deploy_index is None:
                return []
            return px2_cells(cell[0], cell[1], PX2_FLEET[self.deploy_index], self.deploy_horizontal)

        def deploy_valid(self, cells):
            if self.deploy_index is None or not cells:
                return False
            occ = self.me.occupancy(skip=self.deploy_index)
            return all(0 <= r < PX2_N and 0 <= c < PX2_N and (r, c) not in occ for r, c in cells)

        def deploy_click(self, cell):
            if self.phase != "place":
                return
            if self.deploy_index is None:
                index = self.me.ship_at(cell)
                if index is not None:
                    self.deploy_select(index)
                return
            cells = self.deploy_preview(cell)
            if not self.deploy_valid(cells):
                self.log = [(PX_RED, _("Impossible : chevauchement ou bord de grille."))]
                return
            self.me.ships[self.deploy_index] = cells
            self.deploy_index = next((i for i, ship in enumerate(self.me.ships) if not ship), None)
            self.log = [(PX_CYAN, _("Navire placé. Sélectionne un navire pour le déplacer.") if self.deploy_ready() else _("Navire placé. Choisis la prochaine position."))]
            renpy.sound.play("audio/sfx_beep.mp3", channel="kd_fx")

        def reshuffle(self):
            if self.phase == "place":
                self.me.place_all()
                self.deploy_index = None
                self.log = [(PX_CYAN, _("Flotte déployée. Tu peux encore modifier chaque navire."))]
                renpy.sound.play("audio/sfx_beep.mp3", channel="kd_fx")

        def start(self):
            if self.phase == "place" and self.deploy_ready():
                self.deploy_index = None
                self.hover = None
                self.phase = "player"
                self.log = []
                renpy.sound.play("audio/sfx_minigame_start.mp3", channel="kd_fx")
                self.say(PX_CYAN, _("À toi de tirer."))

        # --- avantages
        def advantage_used(self):
            return sum(self.uses.values())

        def distinct_used(self):
            return sum(1 for v in self.uses.values() if v)

        def arm(self, key):
            if self.phase != "player" or self.charges.get(key, 0) <= 0:
                return
            if key == "intercept":
                if self.intercept_armed:
                    return
                self.charges[key] -= 1
                self.uses[key] += 1
                self.intercept_armed = True
                self.say(PX_CYAN, _("Interception armée : la prochaine frappe sera bloquée."))
                renpy.sound.play("audio/sfx_kami_alert.wav", channel="kd_fx")
                return
            self.mode = None if self.mode == key else key

        def cell_preview(self, cell):
            """Cases concernées par le mode courant (survol de la grille adverse)."""
            r, c = cell
            if self.mode == "camera":
                return [(r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                        if 0 <= r + dr < PX2_N and 0 <= c + dc < PX2_N]
            if self.mode == "hshot":
                c0 = max(0, min(PX2_N - 3, c - 1))
                return [(r, c0 + i) for i in range(3)]
            if self.mode == "vshot":
                r0 = max(0, min(PX2_N - 3, r - 1))
                return [(r0 + i, c) for i in range(3)]
            return [cell]

        def click_enemy(self, cell):
            if self.phase != "player":
                return
            if self.mode == "camera":
                for x in self.cell_preview(cell):
                    self.revealed.add(x)
                self.charges["camera"] -= 1
                self.uses["camera"] += 1
                self.mode = None
                renpy.sound.play("audio/sfx_photo.mp3", channel="kd_fx")
                self.say(PX_AMBER, _("Caméras activées. Tu vois ce qu'il cache."))
                return
            targets = self.cell_preview(cell) if self.mode in ("hshot", "vshot") else [cell]
            targets = [x for x in targets if x not in self.enemy.shots]
            if not targets:
                return
            if self.mode in ("hshot", "vshot"):
                self.charges[self.mode] -= 1
                self.uses[self.mode] += 1
                self.mode = None
            self.last_player = []
            hit_any = False
            for x in targets:
                self.enemy.shots.add(x)
                hit = self.enemy.ship_at(x) is not None
                hit_any = hit_any or hit
                self.last_player.append((x, hit))
            self.shot_t = px_now()
            sunk_before = getattr(self, "_enemy_sunk", 0)
            self._enemy_sunk = self.enemy.sunk_count()
            if self._enemy_sunk > sunk_before:
                self.say(PX_CYAN, _("Navire de PARADOX coulé."))
                renpy.sound.play("audio/trailer/trl_impact_deep.wav", channel="kd_fx")
            elif hit_any:
                self.say(PX_CYAN, _("Touché."))
                renpy.sound.play("audio/sfx_qte_hit.wav", channel="kd_fx")
            else:
                self.say(PX_MUTED, _("À l'eau."))
                renpy.sound.play("audio/sfx_qte_miss.wav", channel="kd_fx")
            if self.enemy.all_sunk():
                self.finish(True)
                return
            self.phase = "enemy_wait"
            self.wait_until = px_now() + 0.85

        def click_mine(self, cell):
            if self.phase == "place":
                self.deploy_click(cell)
                return
            if self.phase != "player" or self.mode != "fleet":
                return
            index = self.me.ship_at(cell)
            if index is None:
                return
            if self.me.relocate(index):
                # PARADOX sait qu’un navire a bougé, mais ignore lequel et où.
                self.enemy_scan.clear()
                self.charges["fleet"] -= 1
                self.uses["fleet"] += 1
                self.mode = None
                self.say(PX_AMBER, _("Navire déplacé. Ses informations sont périmées."))
                renpy.sound.play("audio/trailer/trl_swoosh.wav", channel="kd_fx")
            else:
                self.say(PX_RED, _("Impossible : ce navire est déjà touché."))

        # --- tour de PARADOX
        def enemy_scores(self):
            # Connaissances publiques : tirs, navires coulés, deux scans au maximum.
            # Ne jamais lire la flotte réelle dans la routine de décision.
            shots = self.me.shots
            hits = set(self.enemy_hits) - self.enemy_sunk_cells
            misses = shots - set(self.enemy_hits)
            blocked = misses | self.enemy_sunk_cells | {c for c, found in self.enemy_scan.items() if not found}
            free = [(r, c) for r in range(PX2_N) for c in range(PX2_N) if (r, c) not in shots]
            hunt = dict((c, 0) for c in free)
            target = dict((c, 0) for c in free)
            for length in self.enemy_remaining:
                for r in range(PX2_N):
                    for c in range(PX2_N):
                        for horizontal in (True, False):
                            cells = px2_cells(r, c, length, horizontal)
                            if any(x[0] >= PX2_N or x[1] >= PX2_N or x in blocked for x in cells):
                                continue
                            matched = len(hits.intersection(cells))
                            for x in cells:
                                if x in hunt:
                                    hunt[x] += 1
                                    if matched:
                                        target[x] += matched * matched
            return hunt, target

        def enemy_camera(self, hunt):
            if self.enemy_camera_left <= 0:
                return
            # Choisir une zone non explorée à partir des probabilités, jamais des bateaux réels.
            candidates = []
            for r in range(1, PX2_N - 1):
                for c in range(1, PX2_N - 1):
                    zone = [(r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)]
                    unknown = [x for x in zone if x in hunt and x not in self.enemy_scan]
                    if unknown:
                        candidates.append((sum(hunt[x] + 2 for x in unknown), zone))
            if not candidates:
                return
            candidates.sort(key=lambda item: item[0], reverse=True)
            zone = self.rnd.choice(candidates[:min(5, len(candidates))])[1]
            # Seul ce bloc de neuf cases est révélé à PARADOX.
            for x in zone:
                self.enemy_scan[x] = self.me.ship_at(x) is not None
            self.enemy_camera_left -= 1
            self.enemy_last_scan = zone
            self.enemy_scan_t = px_now()
            self.say(PX_KAMI, kd_tr(_("PARADOX scanne une zone de 3 × 3. Caméras restantes : %d.")) % self.enemy_camera_left)
            renpy.sound.play("audio/sfx_photo.mp3", channel="kd_fx")

        def enemy_pick(self):
            hunt, target = self.enemy_scores()
            confirmed = [c for c in hunt if self.enemy_scan.get(c, False)]
            # Deux reconnaissances, la première dès le 4e tour, la seconde dès le 12e.
            # L'IA attend d'avoir épuisé ses pistes certaines, sauf en fin de bataille.
            if self.enemy_camera_left and not confirmed and (self.turn >= (4 if self.enemy_camera_left == 2 else 12)):
                self.enemy_camera(hunt)
                hunt, target = self.enemy_scores()
                confirmed = [c for c in hunt if self.enemy_scan.get(c, False)]
            if confirmed:
                return self.rnd.choice(confirmed), True
            # Après une touche : priorité aux segments compatibles, surtout alignés.
            available = [c for c in hunt if self.enemy_scan.get(c) is not False]
            if not available:
                available = list(hunt)
            pursuit = [c for c in available if target[c] > 0]
            if pursuit:
                best = max(target[c] for c in pursuit)
                top = [c for c in pursuit if target[c] == best]
                pool = top if self.rnd.random() < PX2_ENEMY_SKILL else pursuit
                return self.rnd.choice(pool), False
            # Recherche en damier, avec une part d'imprécision volontaire.
            parity = [c for c in available if (c[0] + c[1]) % 2 == 0]
            pool = parity or available
            best = max(hunt[c] for c in pool)
            top = [c for c in pool if hunt[c] >= best * 0.85]
            return self.rnd.choice(top if self.rnd.random() < PX2_ENEMY_SKILL else pool), False

        def enemy_fire(self):
            cell, surveillance = self.enemy_pick()
            board = self.me
            ship_index = board.ship_at(cell)
            hit = ship_index is not None
            if hit and self.intercept_armed:
                self.intercept_armed = False
                self.intercepted.append(cell)
                self.last_enemy = (cell, False, surveillance)
                self.say(PX_CYAN, _("Frappe interceptée."))
                renpy.sound.play("audio/sfx_metal_clank.mp3", channel="kd_fx")
            else:
                board.shots.add(cell)
                self.last_enemy = (cell, hit, surveillance)
                if hit:
                    self.enemy_hits.append(cell)
                    if board.sunk(ship_index):
                        # Un navire coulé est annoncé, ses cases déjà touchées deviennent publiques.
                        sunk_ship = board.ships[ship_index]
                        self.enemy_sunk_cells.update(sunk_ship)
                        if len(sunk_ship) in self.enemy_remaining:
                            self.enemy_remaining.remove(len(sunk_ship))
                        self.say(PX_KAMI, _("PARADOX a coulé un de tes navires."))
                    if surveillance:
                        self.surveillance_hits += 1
                        self.say(PX_KAMI, _("PARADOX touche un navire repéré par caméra."))
                    else:
                        self.say(PX_KAMI, _("PARADOX te touche."))
                    renpy.sound.play("audio/trailer/trl_impact_deep.wav", channel="kd_fx")
                else:
                    self.say(PX_MUTED, _("PARADOX tire à l'eau."))
                    renpy.sound.play("audio/sfx_qte_miss.wav", channel="kd_fx")
            self.enemy_t = px_now()
            if board.all_sunk():
                self.finish(False)
                return
            self.phase = "player_wait"
            self.wait_until = px_now() + 0.7

        def tick(self):
            now = px_now()
            if self.phase == "enemy_wait" and now >= self.wait_until:
                self.enemy_fire()
            elif self.phase == "player_wait" and now >= self.wait_until:
                self.phase = "player"
                self.turn += 1

        def finish(self, win):
            self.result = "win" if win else "lose"
            self.phase = "end"
            self.wait_until = px_now() + 1.1
            renpy.sound.play("audio/sfx_victory.mp3" if win else "audio/trailer/trl_sub_drop.wav", channel="kd_fx")

        def accuracy(self):
            shots = len(self.enemy.shots)
            hits = sum(1 for x in self.enemy.shots if self.enemy.ship_at(x) is not None)
            return hits, shots

    def px2_finish(state):
        run = px_run()
        win = state.result == "win"
        used = state.advantage_used()
        run.add("sec", used)
        run.add("lib", max(0, 3 - state.distinct_used()))
        if state.uses["camera"] > 0:
            run.clues.add(4)
        if win:
            run.clues.add(5)
        run.damage(30 if win else 10)
        run.p2 = {
            "win": win, "uses": dict(state.uses), "used": used,
            "turns": state.turn, "surveillance_hits": state.surveillance_hits,
            "enemy_camera_used": PX2_ENEMY_CAMERAS - state.enemy_camera_left,
        }
        return run.p2

    # ------------------------------------------------------------------
    # PHASE 3 — THE SILENT MURDER
    # ------------------------------------------------------------------
    PX3_GRID = ("AAABBB", "ADDBBC", "ADDECC", "FFDECC", "FFEEEC", "FFFEEC")
    PX3_ROOMS = {
        "A": _("DORTOIR"), "B": _("CAFÉTÉRIA"), "C": _("INFIRMERIE"),
        "D": _("ARCHIVES"), "E": _("MAINTENANCE"), "F": _("OBSERVATION"),
    }
    PX3_VICTIM = (1, 4)
    PX3_SUSPECTS = ("ryn", "mara", "julian", "iris", "tomas")
    PX3_SOLUTION = {"ryn": (0, 1), "julian": (2, 3), "iris": (3, 2), "tomas": (4, 5), "mara": (5, 0)}
    PX3_MURDERER = "julian"
    PX3_PROOF = "ceinture"
    PX3_EVIDENCE = {
        "couteau": _("Couteau de cuisine"),
        "corde": _("Corde de manutention"),
        "cle": _("Clé à molette"),
        "ceinture": _("Ceinture gravée « J »"),
    }
    # case -> (mobilier, peut-on s'y tenir, titre, constat, preuve trouvée)
    PX3_OBJECTS = {
        (0, 1): ("lit", True, _("Lit du dortoir"), _("Les draps sont défaits et encore tièdes. Quelqu'un dormait ici pendant les faits."), None),
        (1, 0): ("armoire", False, _("Armoire du dortoir"), _("Le sweat de Ryn est plié sur l'étagère. Il n'a pas passé la nuit à l'infirmerie."), None),
        (0, 3): ("camera", False, _("Caméra de la cafétéria"), _("L'objectif est tourné vers la porte. La table et la chaise de la victime sont dans son angle mort."), None),
        (0, 4): ("table", False, _("Table de la cafétéria"), _("Deux tasses. Un couteau propre, jamais utilisé. Un ticket de Goumi confirme que Tomas se trouvait à l'infirmerie, rangée 5."), "couteau"),
        (0, 5): ("chaise", True, _("Chaise de la cafétéria"), _("Une chaise vide, repoussée contre le mur. Rien d'anormal."), None),
        (1, 2): ("etagere", False, _("Étagère des archives"), _("Un registre manque. Iris l'avait emprunté le soir même."), None),
        (2, 1): ("chaise", True, _("Chaise des archives"), _("Le coussin n'a pas gardé de forme. Personne ne s'est assis là depuis longtemps."), None),
        (2, 4): ("plante", False, _("Plante de l'infirmerie"), _("Quelques feuilles arrachées. Sael déteste qu'on touche à ses plantes. Sans rapport avec le meurtre."), None),
        (2, 5): ("lit", True, _("Lit de l'infirmerie"), _("Les draps sont tendus à la perfection. Personne ne s'y est allongé cette nuit."), None),
        (3, 0): ("plante", False, _("Plante de l'observation"), _("La terre est sèche. Une fausse piste."), None),
        (3, 3): ("etabli", False, _("Établi de maintenance"), _("Une clé à molette propre, rangée à sa place. Aucune trace de lutte."), "cle"),
        (3, 5): ("armoire", False, _("Armoire de l'infirmerie"), _("Une corde de manutention, rêche et épaisse. Elle laisserait une marque large."), "corde"),
        (4, 2): ("tiroir", False, _("Tiroir de maintenance"), _("Une ceinture en cuir roulée en vitesse. La boucle est gravée d'un « J »."), "ceinture"),
        (4, 3): ("chaise", True, _("Chaise de maintenance"), _("L'assise est froide et couverte de poussière. Personne ne s'est assis ici."), None),
        (5, 1): ("canape", True, _("Canapé de l'observation"), _("Les coussins sont froids et bien alignés. Personne ne s'y est installé."), None),
        (5, 2): ("canape", True, _("Canapé de l'observation"), _("Une couverture pliée. Personne ne s'en est servi cette nuit."), None),
        (5, 4): ("armoire", False, _("Armoire de maintenance"), _("Des combinaisons de travail. La note de service confirme que Mara était dans la salle d'observation, rangée 6."), None),
    }
    PX3_CLUES = {
        1: (_("CONSTAT MÉDICAL"), _("Strangulation avec une sangle fine et plate, marquée par une boucle. L'agresseur était sur une case directement en diagonale du corps. Cherche aussi la sangle dans le tiroir de maintenance."), None),
        2: (_("TÉMOIGNAGE INITIAL"), _("Ryn dormait sur le lit du dortoir : sa position est confirmée. Iris était aux archives, rangée 4. Pour Mara et Tomas, inspecte l'armoire de maintenance et la table de la cafétéria."), None),
        3: (_("SURVEILLANCE DU VOISINAGE"), _("Les voisins confirment que Mara se trouvait dans la salle d'observation, rangée 6, colonne A."), _("Performance en phase 1")),
        4: (_("SURVEILLANCE VIDÉO"), _("Une caméra montre Julian en maintenance, rangée 3, colonne D."), _("Caméras activées en phase 2")),
        5: (_("HISTORIQUE DES DÉPLACEMENTS"), _("Badges confirmés : Tomas F5 (infirmerie), Iris C4 (archives), Julian D3 (maintenance)."), _("Victoire en phase 2")),
    }
    PX3_CELL = 110
    PX3_BOARD_X = 616
    PX3_BOARD_Y = 176
    PX3_MARGIN = 14

    def px3_room(cell):
        return PX3_GRID[cell[0]][cell[1]]

    def px3_cell_xy(cell):
        return (PX3_BOARD_X + PX3_MARGIN + cell[1] * PX3_CELL, PX3_BOARD_Y + PX3_MARGIN + cell[0] * PX3_CELL)

    def px3_tray_xy(sid):
        i = PX3_SUSPECTS.index(sid)
        return (1376 + (i % 3) * 168, 238 + (i // 3) * 166)

    def px3_standable(cell):
        if cell == PX3_VICTIM:
            return False
        obj = PX3_OBJECTS.get(cell)
        return obj is None or obj[1]

    class PX3State(object):
        def __init__(self, hearts=3):
            run = px_run()
            self.hearts_max = 3
            self.hearts = hearts
            self.place = {"ryn": PX3_SOLUTION["ryn"]}  # position confirmée
            self.checked = {}
            self.hints = 0
            self.selected = None
            self.inspected = set()
            self.evidence = []
            self.notes = []               # (titre, texte)
            self.opened = set([1, 2])
            self.available = set(run.clues)
            self.popup = None             # (titre, texte, preuve)
            self.validated = False
            self.stage = "board"          # board | accuse | proof | won | lost
            self.accused = None
            self.feedback = None          # (couleur, texte, instant)
            self.hover = None
            self.errors = 0
            self.tab = "clues"

        # --- dossier
        def open_clue(self, number):
            if number in self.available and number not in self.opened:
                self.opened.add(number)
                px_run().add("sec", 1)
                renpy.sound.play("audio/sfx_paper.mp3", channel="kd_fx")

        # --- placement
        def at(self, cell):
            for sid, pos in self.place.items():
                if pos == cell:
                    return sid
            return None

        def put(self, sid, cell):
            if self.validated or sid == "ryn" or not px3_standable(cell) or self.at(cell) == "ryn":
                return False
            other = self.at(cell)
            previous = self.place.get(sid)
            if other is not None and other != sid:
                if previous is not None:
                    self.place[other] = previous
                else:
                    del self.place[other]
            self.place[sid] = cell
            self.checked.pop(sid, None)
            if other is not None:
                self.checked.pop(other, None)
            self.selected = None
            renpy.sound.play("audio/sfx_beep.mp3", channel="kd_fx")
            return True

        def remove(self, sid):
            if self.validated or sid == "ryn":
                return
            self.checked.pop(sid, None)
            self.place.pop(sid, None)
            self.selected = None

        def conflicts(self):
            bad = set()
            items = list(self.place.items())
            for i, (a, pa) in enumerate(items):
                for b, pb in items[i + 1:]:
                    if pa[0] == pb[0] or pa[1] == pb[1] or px3_room(pa) == px3_room(pb):
                        bad.add(a)
                        bad.add(b)
                if pa[0] == PX3_VICTIM[0] or pa[1] == PX3_VICTIM[1] or px3_room(pa) == px3_room(PX3_VICTIM):
                    bad.add(a)
            return bad

        # --- clic sur une case
        def click_cell(self, cell):
            if self.stage not in ("board", "proof"):
                return
            if self.stage == "proof" or self.validated:
                self.inspect(cell)
                return
            if self.selected is not None and px3_standable(cell):
                self.put(self.selected, cell)
                return
            occupant = self.at(cell)
            if occupant is not None and not self.validated:
                self.select(occupant)
                return
            self.inspect(cell)

        def inspect(self, cell):
            obj = PX3_OBJECTS.get(cell)
            if obj is None:
                return
            kind, standable, title, text, proof = obj
            if cell not in self.inspected:
                self.inspected.add(cell)
                self.notes.insert(0, (title, text))
                if proof and proof not in self.evidence:
                    self.evidence.append(proof)
            self.popup = (title, text, proof)
            renpy.sound.play("audio/sfx_paper.mp3", channel="kd_fx")

        def select(self, sid):
            if self.validated or sid == "ryn":
                return
            self.selected = None if self.selected == sid else sid

        # --- validation / accusation
        def lose_heart(self, text):
            self.hearts -= 1
            self.errors += 1
            self.feedback = (PX_KAMI, text, px_now())
            renpy.sound.play("audio/trailer/trl_glitch_stutter.wav", channel="kd_fx")
            if self.hearts <= 0:
                self.stage = "lost"

        def assist(self):
            if self.stage != "board" or self.validated:
                return
            for sid in ("iris", "tomas", "mara", "julian"):
                cell = PX3_SOLUTION[sid]
                if self.place.get(sid) != cell:
                    other = self.at(cell)
                    if other is not None:
                        self.remove(other)
                    self.put(sid, cell)
                    self.checked[sid] = True
                    self.hints += 1
                    self.feedback = (PX_CYAN, kd_tr(_("Position confirmée : %s.")) % kd_display_name(sid), px_now())
                    return
            self.feedback = (PX_CYAN, _("Toutes les positions sont correctes. Tu peux valider."), px_now())

        def validate(self):
            if self.stage != "board" or self.validated or len(self.place) < len(PX3_SUSPECTS):
                return
            self.checked = {sid: self.place.get(sid) == PX3_SOLUTION[sid] for sid in PX3_SUSPECTS}
            wrong = sum(1 for correct in self.checked.values() if not correct)
            if self.conflicts():
                self.feedback = (PX_AMBER, _("Conflit de ligne, colonne ou salle : corrige les cases rouges."), px_now())
                return
            if wrong == 0:
                self.validated = True
                self.selected = None
                self.feedback = (PX_CYAN, _("RECONSTITUTION CONFIRMÉE. Désigne l'assassin."), px_now())
                renpy.sound.play("audio/sfx_victory.mp3", channel="kd_fx")
            else:
                self.lose_heart(kd_tr(_("%d position(s) à corriger. Les bonnes sont marquées en vert.")) % wrong)

        def accuse(self, sid):
            if not self.validated or self.stage != "board":
                return
            if sid == PX3_MURDERER:
                self.accused = sid
                self.stage = "proof"
                renpy.sound.play("audio/sfx_interrupt_impact.wav", channel="kd_fx")
            else:
                self.lose_heart(_("Accusation rejetée. Relis le constat médical."))

        def present(self, proof):
            if self.stage != "proof":
                return
            if proof == PX3_PROOF:
                self.stage = "won"
                renpy.sound.play("audio/trailer/trl_final_hit.wav", channel="kd_fx")
            else:
                self.lose_heart(_("Cette preuve ne correspond pas à la blessure."))
                if self.stage != "lost":
                    self.stage = "proof"

    def px3_finish(state):
        run = px_run()
        win = state.stage == "won"
        if win:
            run.integrity = 0.0
        run.p3 = {
            "win": win, "hearts": state.hearts, "errors": state.errors,
            "opened": sorted(state.opened), "inspected": len(state.inspected), "hints": state.hints,
        }
        return run.p3

    def px_finalize():
        run = px_run()
        store.j12011_wire_result = run.result()
        store.j12011_vote_data = {
            "result": run.result(),
            "security": run.sec,
            "freedom": run.lib,
            "phase1": run.p1,
            "phase2": run.p2,
            "phase3": run.p3,
        }
        return store.j12011_vote_data


# ============================================================
# Habillage commun
# ============================================================
style px_title:
    font PX_FONT
    color PX_WHITE
    kerning 2

style px_label:
    font PX_FONT
    size 20
    color PX_MUTED
    kerning 2

style px_body:
    size 26
    color "#dbe9f3"

style px_button_text:
    font PX_FONT
    size 28
    color PX_WHITE
    hover_color PX_CYAN
    insensitive_color "#56687a"
    kerning 2

transform px_fx(a=1.0, z=1.0, r=0):
    subpixel True
    rotate_pad False
    alpha a
    zoom z
    rotate r

transform px_scan:
    alpha 0.16
    yoffset -1080
    linear 3.4 yoffset 1080
    repeat

transform px_pulse:
    alpha 0.75
    ease 1.1 alpha 1.0
    ease 1.1 alpha 0.75
    repeat

transform px_core_breath(z=0.36):
    subpixel True
    zoom z
    ease 1.6 zoom (z * 1.035)
    ease 1.6 zoom z
    repeat

transform px_glow_breath:
    alpha 0.12
    ease 1.6 alpha 0.32
    ease 1.6 alpha 0.12
    repeat

transform px_panel_in(d=0.0):
    alpha 0.0 yoffset 24
    pause d
    easeout 0.28 alpha 1.0 yoffset 0

transform px_pop_in(d=0.0):
    alpha 0.0 zoom 1.25
    pause d
    easeout 0.22 alpha 1.0 zoom 1.0

transform px_banner_slide:
    xoffset -2000
    easeout 0.32 xoffset 0
    pause 1.55
    easein 0.28 xoffset 2000

transform px_banner_text:
    alpha 0.0 zoom 1.6
    pause 0.22
    easeout 0.16 alpha 1.0 zoom 1.0
    pause 1.4
    linear 0.22 alpha 0.0

transform px_banner_flash:
    alpha 0.0
    pause 0.36
    linear 0.04 alpha 0.55
    linear 0.4 alpha 0.0

transform px_knob_slide(x0, x1):
    xpos x0
    pause 0.5
    easein_back 1.4 xpos x1

transform px_shatter(dx, dy, r):
    subpixel True
    alpha 1.0 xoffset 0 yoffset 0 rotate 0
    pause 0.15
    easeout 1.1 xoffset dx yoffset dy rotate r alpha 0.0

transform px_core_death:
    subpixel True
    zoom 0.62 alpha 1.0
    ease 0.08 xoffset 14
    ease 0.08 xoffset -12
    ease 0.08 xoffset 8
    ease 0.08 xoffset 0
    pause 0.05
    easeout 0.35 zoom 0.9 alpha 0.0

transform px_reveal_line(d):
    alpha 0.0 xoffset -30
    pause d
    easeout 0.35 alpha 1.0 xoffset 0


screen px_backdrop(dim="#040914cc"):
    add "bg_conclave" at adaptive_fullscreen
    add Solid(dim)
    add "gui/main_menu_kami/vignette.png"
    add "gui/main_menu_kami/scanlines.png" alpha 0.12
    add Solid(PX_CYAN, xysize=(1920, 2)) at px_scan


# Bandeau supérieur : phase courante et intégrité de PARADOX.
screen px_hud(index, title):
    $ run = px_run()
    frame:
        background Frame(PX_RF + "panel.png", 26, 26)
        xpos 36
        ypos 26
        xsize 470
        padding (28, 12)
        vbox:
            spacing 0
            text (kd_tr(_("PROCÈS DU JOUR 12  //  PHASE %d / 3")) % index) style "px_label" size 18 color PX_CYAN
            text kd_tr(title) style "px_title" size (32 if index == 3 else 42)
    hbox:
        xpos 64
        ypos 128
        spacing 8
        for i in range(1, 4):
            add Solid(PX_CYAN if i == index else ("#3b6f8c" if i < index else "#1c2f40"), xysize=(140, 4))

    frame:
        background Frame(PX_RF + "panel.png", 26, 26)
        xpos 1414
        ypos 26
        xsize 470
        padding (28, 14)
        vbox:
            spacing 6
            hbox:
                xfill True
                text _("PARADOX") style "px_title" size 30 color PX_WHITE
                text ("%d %%" % int(run.integrity)) style "px_title" size 30 color PX_KAMI xalign 1.0
            fixed:
                xysize (414, 12)
                add Solid("#1d1324", xysize=(414, 12))
                add Solid(PX_KAMI, xysize=(max(2, int(414 * run.integrity / 100.0)), 12))
                add Solid("#ffffff55", xysize=(max(2, int(414 * run.integrity / 100.0)), 2))
            text _("INTÉGRITÉ DU NOYAU") style "px_label" size 16


# Balance liberté / sécurité, commune aux trois phases.
screen px_gauge(y=1004):
    $ run = px_run()
    $ knob_x = 960 + int(run.balance() * 372)
    text _("LIBERTÉ") style "px_title" size 26 color PX_CYAN xpos 560 ypos (y - 2) xanchor 1.0
    text _("SÉCURITÉ") style "px_title" size 26 color PX_AMBER xpos 1360 ypos (y - 2)
    add PX_ASSETS + "gauge.png" xpos 580 ypos y
    add PX_ASSETS + "knob.png" xpos knob_x ypos (y + 18) anchor (0.5, 0.5)
    text ("%.1f" % run.lib) style "px_label" size 18 color PX_CYAN xpos 590 ypos (y + 40)
    text ("%.1f" % run.sec) style "px_label" size 18 color PX_AMBER xpos 1330 ypos (y + 40) xanchor 1.0


# Carton de phase (script : show screen + pause, jamais call screen).
screen px_phase_card(index, title, subtitle):
    zorder 320
    add Solid("#02050cdd")
    add Solid(PX_WHITE) at px_banner_flash
    fixed at px_banner_slide:
        add PX_ASSETS + "banner.png" xalign 0.5 yalign 0.5
        vbox at px_banner_text:
            xalign 0.5
            yalign 0.5
            spacing 0
            text (kd_tr(_("PHASE %d")) % index) style "px_title" size 30 color PX_AMBER xalign 0.5 kerning 12
            text kd_tr(title) style "px_title" size 104 kerning 14 xalign 0.5 outlines [(3, PX_CYAN, 0, 0)]
            text kd_tr(subtitle) style "px_label" size 26 xalign 0.5 color "#c7d9e6"


# Écran d'explication (call screen : le bouton renvoie True).
screen px_howto(index, title, lines, controls):
    modal True
    zorder 310
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    use px_backdrop("#040914ee")
    frame at px_panel_in():
        background Frame(PX_RF + "panel.png", 26, 26)
        xalign 0.5
        yalign 0.5
        xsize 1320
        padding (64, 48)
        vbox:
            spacing 22
            hbox:
                spacing 28
                add PX_ASSETS + "core.png" zoom 0.30 yalign 0.5
                vbox:
                    yalign 0.5
                    text (kd_tr(_("PHASE %d / 3")) % index) style "px_label" size 22 color PX_AMBER
                    text kd_tr(title) style "px_title" size 66 outlines [(2, PX_CYAN, 0, 0)]
            add Solid("#2a4a62", xysize=(1192, 2))
            for i, line in enumerate(lines):
                hbox at px_reveal_line(0.15 + i * 0.12):
                    spacing 18
                    text ("%02d" % (i + 1)) style "px_title" size 30 color PX_CYAN yalign 0.0
                    text kd_tr(line) style "px_body" size 30 xmaximum 1080
            add Solid("#2a4a62", xysize=(1192, 2))
            text kd_tr(controls) style "px_label" size 22 color "#a9c3d4" xmaximum 1192
            textbutton _("COMMENCER  →"):
                xalign 1.0
                text_style "px_button_text"
                text_size 34
                text_color PX_CYAN
                text_hover_color PX_WHITE
                background Frame(PX_RF + "frag_idle.png", 30, 26)
                hover_background Frame(PX_RF + "frag_selected.png", 30, 26)
                padding (52, 16, 40, 16)
                action Return(True)


# Bilan d'une phase.
screen px_result_panel(title, rows, footer, color=PX_CYAN, ret=True):
    frame at px_pop_in():
        background Frame(PX_RF + "panel.png", 26, 26)
        xalign 0.5
        yalign 0.47
        xsize 900
        padding (56, 40)
        vbox:
            spacing 14
            text title style "px_title" size 64 color color xalign 0.5 outlines [(2, "#02050c", 0, 0)]
            add Solid("#2a4a62", xysize=(788, 2))
            for i, (label, value, vcolor) in enumerate(rows):
                hbox at px_reveal_line(0.2 + i * 0.1):
                    xfill True
                    text label style "px_label" size 26 color "#b9c9d6"
                    text value style "px_title" size 30 color vcolor xalign 1.0
            add Solid("#2a4a62", xysize=(788, 2))
            if footer:
                text footer style "px_body" size 24 color PX_AMBER xmaximum 788
            textbutton _("CONTINUER  →"):
                xalign 1.0
                text_style "px_button_text"
                text_size 32
                background Frame(PX_RF + "frag_idle.png", 30, 26)
                hover_background Frame(PX_RF + "frag_selected.png", 30, 26)
                padding (52, 14, 40, 14)
                action Return(ret)


# ============================================================
# PHASE 1 — COLLISION
# ============================================================
screen px1_screen():
    modal True
    zorder 305
    default st = PX1State()
    $ t = st.t

    timer 0.03 repeat True action Function(st.tick)
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()

    use px_backdrop()
    use px_hud(1, _("COLLISION"))

    # --- PARADOX : noyau, halo, réplique.
    add PX_ASSETS + "core_glow.png" xalign 0.5 ypos -40 zoom 0.9 at px_glow_breath
    add PX_ASSETS + "core.png" xalign 0.5 ypos 6 at px_core_breath(0.34)
    if t > 0 and not st.finished:
        frame:
            background Frame(PX_RF + "panel.png", 26, 26)
            xalign 0.5
            ypos 206
            padding (30, 8)
            text st.taunt() style "px_title" size 26 color "#f2e6ff"

    # --- Statistiques à gauche.
    frame:
        background Frame(PX_RF + "panel.png", 26, 26)
        xpos 36
        ypos 160
        xsize 300
        padding (26, 14)
        vbox:
            spacing 2
            text _("SCORE") style "px_label" size 18
            text ("%06d" % st.score) style "px_title" size 44
            null height 4
            text _("COMBO") style "px_label" size 18
            text ("×%d" % st.combo) style "px_title" size 44 color (PX_AMBER if st.combo >= 5 else PX_CYAN)
    frame:
        background Frame(PX_RF + "panel.png", 26, 26)
        xpos 1584
        ypos 160
        xsize 300
        padding (26, 14)
        vbox:
            spacing 4
            text _("DÉFENDUS") style "px_label" size 18
            hbox:
                spacing 18
                text ("%d" % st.defended["lib"]) style "px_title" size 40 color PX_CYAN
                text ("%d" % st.defended["sec"]) style "px_title" size 40 color PX_AMBER
            text _("PENSÉES BRISÉES") style "px_label" size 18
            text ("%d" % st.parasite_cleared) style "px_title" size 36 color "#f4c2ff"

    # --- Progression temporelle.
    $ progress = max(0.0, min(1.0, t / max(1.0, st.end_time)))
    fixed:
        xpos 580
        ypos 960
        xysize (760, 6)
        add Solid("#16283a", xysize=(760, 6))
        add Solid(PX_CYAN, xysize=(max(1, int(760 * progress)), 6))
    text ("%02d s" % max(0, int(st.end_time - max(0.0, t) + 0.99))) style "px_label" size 20 color PX_CYAN xpos 1360 ypos 950

    use px_gauge()

    # --- Cadres d'approche (cibles fixes) puis cartes en mouvement.
    for card in st.cards:
        if card.done is None:
            $ u = card.approach(t)
            $ s = 1.0 + 0.9 * (1.0 - u)
            $ ring_alpha = min(1.0, u * 1.6) * (0.55 if u < 1.0 else 1.0)
            $ ring_color = "#77ffbb" if abs(t - card.t_hit) <= 0.16 else PX_AMBER if abs(t - card.t_hit) <= 0.40 else px_side_color(card.side)
            add Frame(PX_ASSETS + "card_hl.png", 30, 30, xysize=(int(PX1_CARD_W * s), int(PX1_CARD_H * s))):
                xpos card.target[0]
                ypos card.target[1]
                anchor (0.5, 0.5)
                at px_fx(ring_alpha)
                matrixcolor TintMatrix(ring_color)

    for card in st.cards:
        $ side_color = px_side_color(card.side)
        if card.done is None:
            $ x, y = card.pos(t)
            button:
                id ("px1_card_%d" % card.serial)
                xpos int(x)
                ypos int(y)
                anchor (0.5, 0.5)
                xysize (PX1_CARD_W, PX1_CARD_H)
                background Frame(PX_ASSETS + ("card_lib.png" if card.side == "lib" else "card_sec.png"), 30, 30)
                hover_background Fixed(Frame(PX_ASSETS + ("card_lib.png" if card.side == "lib" else "card_sec.png"), 30, 30), Frame(PX_ASSETS + "card_hl.png", 30, 30))
                padding (34, 10, 24, 10)
                action Function(st.act, card.serial, "defend")
                alternate Function(st.act, card.serial, "reject")
                vbox:
                    yalign 0.5
                    spacing 2
                    hbox:
                        spacing 14
                        text (_("LIBERTÉ") if card.side == "lib" else _("SÉCURITÉ")) style "px_label" size 16 color side_color
                        if abs(t - card.t_hit) <= 0.40:
                            text _("MAINTENANT") style "px_label" size 16 color ("#77ffbb" if abs(t - card.t_hit) <= 0.16 else PX_AMBER)
                    text kd_tr(card.text) style "px_title" size 30 xmaximum 370 substitute False
        else:
            $ age = t - card.t_done
            $ k = min(1.0, age / 0.45)
            if card.done == "defend":
                $ gx = 600 if card.side == "lib" else 1320
                $ x = px_lerp(card.done_pos[0], gx, k * k)
                $ y = px_lerp(card.done_pos[1], 1020, k * k)
                frame at px_fx(1.0 - k, 1.0 - 0.7 * k):
                    xpos int(x)
                    ypos int(y)
                    anchor (0.5, 0.5)
                    xysize (PX1_CARD_W, PX1_CARD_H)
                    background Frame(PX_ASSETS + ("card_lib.png" if card.side == "lib" else "card_sec.png"), 30, 30)
                    padding (34, 10, 24, 10)
                    text kd_tr(card.text) style "px_title" size 30 xmaximum 370 yalign 0.5 substitute False
            elif card.done == "reject":
                frame at px_fx(1.0 - k, 1.0 + 0.35 * k, -6 * k):
                    xpos int(card.done_pos[0])
                    ypos int(card.done_pos[1])
                    anchor (0.5, 0.5)
                    xysize (PX1_CARD_W, PX1_CARD_H)
                    background Frame(PX_ASSETS + "card_hl.png", 30, 30)
                    padding (34, 10, 24, 10)
                    text kd_tr(card.text) style "px_title" size 30 xmaximum 370 yalign 0.5 color "#ffffff" substitute False
                for sa, sx, sy in ((-30, -190, -90), (20, 200, -70), (150, -170, 80), (-150, 190, 90), (75, 20, -120), (-80, -20, 120)):
                    add PX_ASSETS + "shard.png":
                        xpos int(card.done_pos[0] + sx * k)
                        ypos int(card.done_pos[1] + sy * k)
                        anchor (0.5, 0.5)
                        at px_fx(1.0 - k, 1.0, sa + 240 * k)
            else:
                $ x, y = card.pos(t)
                frame at px_fx(max(0.0, 0.5 - age)):
                    xpos int(x)
                    ypos int(y)
                    anchor (0.5, 0.5)
                    xysize (PX1_CARD_W, PX1_CARD_H)
                    background Frame(PX_ASSETS + "card_hl.png", 30, 30)
                    padding (34, 10, 24, 10)
                    text kd_tr(card.text) style "px_title" size 30 xmaximum 370 yalign 0.5 color "#7d8c99" substitute False

    # --- Pensées parasites.
    for p in st.parasites:
        if p.done is None:
            $ left = max(0.0, p.t_end - t) / p.life
            button at px_fx(1.0, 1.0, p.angle):
                id ("px1_parasite_%d" % p.serial)
                xpos p.x
                ypos p.y
                anchor (0.5, 0.5)
                background Solid("#220c35e8")
                hover_background Solid("#702c79ef")
                padding (16, 10)
                action Function(st.break_parasite, p.serial)
                alternate Function(st.break_parasite, p.serial)
                vbox:
                    spacing 5
                    text kd_tr(p.text) style "px_title" size 32 color "#f4c2ff" outlines [(2, "#170720", 0, 0)] substitute False
                    fixed:
                        xysize (300, 4)
                        add Solid("#503052", xysize=(300, 4))
                        add Solid("#e6a4ff", xysize=(max(1, int(300 * left)), 4))
        elif p.done == "broken":
            $ k = min(1.0, (t - p.t_done) / 0.35)
            text kd_tr(p.text) style "px_title" size 32 color "#ffffff" outlines [(3, PX_KAMI, 0, 0)] substitute False:
                xpos p.x
                ypos p.y
                anchor (0.5, 0.5)
                at px_fx(1.0 - k, 1.0 + 0.3 * k, p.angle)

    # --- Retours de précision.
    for fx in st.fx:
        $ k = min(1.0, (t - fx[4]) / 0.8)
        text fx[2] style "px_title" size 34 color fx[3] outlines [(3, "#02050c", 0, 0)]:
            xpos int(fx[0])
            ypos int(fx[1] - 40 * k)
            anchor (0.5, 0.5)
            at px_fx(1.0 - k * k, 1.0 + 0.15 * (1.0 - k))

    if t - st.flash < 0.35:
        add Solid(PX_KAMI) at px_fx(0.22 * (1.0 - (t - st.flash) / 0.35))

    hbox:
        xalign 0.5
        ypos 908
        spacing 18
        for caption, accent in ((_("CLIC GAUCHE : DÉFENDRE"), PX_CYAN), (_("CADRE VERT : TIMING PARFAIT"), "#77ffbb"), (_("CLIC DROIT : REJETER"), PX_AMBER)):
            frame:
                background Solid("#091a2bea")
                padding (22, 8)
                text caption style "px_label" size 20 color accent

    # --- Compte à rebours d'ouverture.
    if t < 0:
        $ n = int(-t) + 1
        text (str(n) if n <= 3 else "") style "px_title" size 180 color PX_WHITE outlines [(4, PX_CYAN, 0, 0)] xalign 0.5 yalign 0.5

    if st.finished:
        add Solid("#02050cb0")
        $ perf = st.performance()
        use px_result_panel(_("COLLISION TERMINÉE"), [
            (_("Rang"), st.rank(), PX_AMBER),
            (_("Précision"), "%d %%" % int(perf * 100), PX_WHITE),
            (_("Combo maximal"), "×%d" % st.combo_max, PX_WHITE),
            (_("Arguments défendus — liberté"), "%d" % st.defended["lib"], PX_CYAN),
            (_("Arguments défendus — sécurité"), "%d" % st.defended["sec"], PX_AMBER),
            (_("Pensées parasites brisées"), "%d / %d" % (st.parasite_cleared, len(PX1_PARASITES)), "#f4c2ff"),
        ], (_("Indice débloqué pour l'enquête : SURVEILLANCE DU VOISINAGE.") if perf >= PX1_CLUE_THRESHOLD else _("Précision insuffisante : aucun indice supplémentaire.")), PX_CYAN, st)


# ============================================================
# PHASE 2 — BATTLEFIELD
# ============================================================
init python:
    PX2_CELL = 60
    PX2_STEP = 62
    PX2_ME_X = 170
    PX2_ENEMY_X = 1256
    PX2_GRID_Y = 300

screen px2_grid(st, mine):
    $ ox = PX2_ME_X if mine else PX2_ENEMY_X
    $ board = st.me if mine else st.enemy
    $ occ = board.occupancy()
    $ deploying = mine and st.phase == "place"
    $ preview = (st.deploy_preview(st.hover[1]) if deploying else st.cell_preview(st.hover[1])) if (st.hover and st.hover[0] == ("me" if mine else "enemy")) else []
    $ valid_preview = st.deploy_valid(preview) if deploying else True
    $ now = px_now()

    # Coordonnées.
    for i in range(PX2_N):
        text ("ABCDEFGH"[i]) style "px_label" size 20 xpos (ox + i * PX2_STEP + PX2_CELL // 2) ypos (PX2_GRID_Y - 30) xanchor 0.5
        text str(i + 1) style "px_label" size 20 xpos (ox - 14) ypos (PX2_GRID_Y + i * PX2_STEP + PX2_CELL // 2) anchor (1.0, 0.5)

    for r in range(PX2_N):
        for c in range(PX2_N):
            $ cell = (r, c)
            $ shot = cell in board.shots
            $ ship = occ.get(cell)
            if mine:
                $ base = "bs_ship.png" if ship is not None else "bs_cell.png"
                $ can_click = deploying or (st.phase == "player" and st.mode == "fleet" and ship is not None)
            else:
                $ sunk = ship is not None and board.sunk(ship)
                $ base = "bs_ship_enemy.png" if sunk else ("bs_reveal_ship.png" if (cell in st.revealed and ship is not None and not shot) else ("bs_reveal_empty.png" if (cell in st.revealed and not shot) else "bs_cell.png"))
                $ can_click = st.phase == "player" and st.mode != "fleet" and (not shot or st.mode == "camera")
            $ hot = cell in preview and can_click
            button:
                xpos (ox + c * PX2_STEP)
                ypos (PX2_GRID_Y + r * PX2_STEP)
                xysize (PX2_CELL, PX2_CELL)
                padding (0, 0)
                background (PX_ASSETS + ("bs_cell_target.png" if (hot and st.mode in ("hshot", "vshot")) else "bs_cell_hover.png" if hot else base))
                hovered SetField(st, "hover", ("me" if mine else "enemy", cell))
                unhovered SetField(st, "hover", None)
                action (Function(st.click_mine, cell) if mine else Function(st.click_enemy, cell))
                sensitive can_click
                insensitive_background (PX_ASSETS + base)
                hover_background (Fixed(PX_ASSETS + ("bs_cell_target.png" if hot and st.mode in ("hshot", "vshot") else "bs_cell_hover.png" if hot else base), Frame(PX_ASSETS + "card_hl.png", 20, 20, xysize=(PX2_CELL, PX2_CELL))) if can_click and not shot else PX_ASSETS + base)
                if deploying and ship is not None:
                    text str(ship + 1) style "px_label" size 21 color (PX_CYAN if ship == st.deploy_index else PX_WHITE) xalign 0.5 yalign 0.5
                if deploying and cell in preview:
                    add Solid("#41e59a88" if valid_preview else "#ff466e99", xysize=(PX2_CELL, PX2_CELL))
                if mine and not deploying and cell in st.enemy_last_scan and now - st.enemy_scan_t < 2.0:
                    add Solid("#ff2e8a45", xysize=(PX2_CELL, PX2_CELL))
                    add Frame(PX_ASSETS + "card_hl.png", 20, 20, xysize=(PX2_CELL, PX2_CELL)) matrixcolor TintMatrix(PX_KAMI)
                if shot:
                    add PX_ASSETS + ("bs_hit.png" if ship is not None else "bs_miss.png") xalign 0.5 yalign 0.5 zoom 0.9
                if mine and cell in st.intercepted:
                    add PX_ASSETS + "bs_intercept.png" xalign 0.5 yalign 0.5 zoom 0.8

    # Impact le plus récent (anneau qui s'ouvre).
    if mine and st.last_enemy is not None and now - st.enemy_t < 0.7:
        $ k = (now - st.enemy_t) / 0.7
        $ lc = st.last_enemy[0]
        add PX_ASSETS + "ring.png":
            xpos (ox + lc[1] * PX2_STEP + PX2_CELL // 2)
            ypos (PX2_GRID_Y + lc[0] * PX2_STEP + PX2_CELL // 2)
            anchor (0.5, 0.5)
            at px_fx(1.0 - k, 0.3 + 0.7 * k)
            matrixcolor TintMatrix(PX_KAMI if st.last_enemy[1] else PX_CYAN)
    if not mine and now - st.shot_t < 0.7:
        $ k = (now - st.shot_t) / 0.7
        for lc, lhit in st.last_player:
            add PX_ASSETS + "ring.png":
                xpos (ox + lc[1] * PX2_STEP + PX2_CELL // 2)
                ypos (PX2_GRID_Y + lc[0] * PX2_STEP + PX2_CELL // 2)
                anchor (0.5, 0.5)
                at px_fx(1.0 - k, 0.3 + 0.7 * k)
                matrixcolor TintMatrix(PX_AMBER if lhit else PX_CYAN)


screen px2_screen():
    modal True
    zorder 305
    default st = PX2State()
    $ now = px_now()

    timer 0.05 repeat True action Function(st.tick)
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    key "mouseup_3" action Function(st.deploy_cancel)
    key "K_r" action Function(st.deploy_rotate)

    use px_backdrop()
    use px_hud(2, _("BATTLEFIELD"))
    use px_gauge()

    add PX_ASSETS + "core.png" xalign 0.5 ypos 14 at px_core_breath(0.24)

    # --- Titres des grilles.
    frame:
        background Frame(PX_RF + "tablet_header.png", 30, 20)
        xpos PX2_ME_X
        ypos 196
        xsize 494
        padding (26, 8)
        hbox:
            xfill True
            text _("TA FLOTTE") style "px_title" size 30 color PX_CYAN
            text ((kd_tr(_("%d / 4 placés")) % sum(1 for ship in st.me.ships if ship)) if st.phase == "place" else (kd_tr(_("%d / %d coulés")) % (st.me.sunk_count(), len(PX2_FLEET)))) style "px_label" size 20 xalign 1.0 yalign 0.5
    frame:
        background Frame(PX_RF + "tablet_header.png", 30, 20)
        xpos PX2_ENEMY_X
        ypos 196
        xsize 494
        padding (26, 8)
        hbox:
            xfill True
            text _("FLOTTE DE PARADOX") style "px_title" size 30 color PX_AMBER
            text (kd_tr(_("%d / %d coulés")) % (st.enemy.sunk_count(), len(PX2_FLEET))) style "px_label" size 20 xalign 1.0 yalign 0.5

    for board_x, board_state, accent in ((PX2_ME_X, st.me, PX_CYAN), (PX2_ENEMY_X, st.enemy, PX_AMBER)):
        hbox:
            xpos board_x
            ypos 251
            spacing 6
            for i in range(len(PX2_FLEET)):
                add Solid(accent if i < len(PX2_FLEET) - board_state.sunk_count() else "#29394a", xysize=(119, 5))
    use px2_grid(st, True)
    use px2_grid(st, False)
    hbox:
        xpos PX2_ME_X
        ypos 812
        spacing 18
        add PX_ASSETS + "bs_hit.png" zoom 0.50 yalign 0.5
        text _("Touché") style "px_label" size 20 yalign 0.5
        add PX_ASSETS + "bs_miss.png" zoom 0.50 yalign 0.5
        text _("À l’eau") style "px_label" size 20 yalign 0.5
    text (_("GRILLE ADVERSE MASQUÉE") if st.phase == "place" else kd_tr(_("CAMÉRAS DE PARADOX : %d / 2")) % st.enemy_camera_left) style "px_label" size 23 color PX_KAMI xpos PX2_ENEMY_X ypos 818

    # Rayon de surveillance : PARADOX regarde ta grille.
    if now - st.enemy_scan_t < 2.0:
        $ k = (now - st.enemy_scan_t) / 2.0
        add Solid(PX_KAMI) at px_fx(0.16 * (1.0 - k))
        text _("ACCÈS CAMÉRAS — PARADOX") style "px_title" size 30 color PX_KAMI outlines [(3, "#02050c", 0, 0)] xpos (PX2_ME_X + 247) ypos 860 xanchor 0.5 at px_fx(1.0 - k)

    # --- Colonne centrale : état et journal.
    frame:
        background Frame(PX_RF + "panel.png", 26, 26)
        xpos 700
        ypos 200
        xsize 520
        padding (26, 14)
        vbox:
            spacing 6
            hbox:
                xfill True
                text (kd_tr(_("TOUR %d")) % st.turn) style "px_title" size 34
                text ({"place": _("DÉPLOIEMENT"), "player": _("À TOI"), "enemy_wait": _("PARADOX VISE..."), "player_wait": _("..."), "end": _("FIN")}.get(st.phase, "")) style "px_title" size 26 color (PX_CYAN if st.phase == "player" else PX_KAMI) xalign 1.0 yalign 0.5
            add Solid("#2a4a62", xysize=(468, 2))
            for color, line in st.log:
                text kd_tr(line) style "px_body" size 22 color color

    if st.phase == "place":
        vbox:
            xpos 700
            ypos 405
            spacing 8
            text _("Choisis un navire, puis clique sur sa première case. R pour pivoter. Les navires peuvent se toucher.") style "px_body" size 21 xmaximum 520
            for i, length in enumerate(PX2_FLEET):
                button:
                    xysize (520, 56)
                    background Frame(PX_RF + ("frag_selected.png" if st.deploy_index == i else "frag_idle.png"), 30, 26)
                    hover_background Frame(PX_RF + "frag_selected.png", 30, 26)
                    padding (44, 5, 18, 5)
                    action Function(st.deploy_select, i)
                    hbox:
                        spacing 8
                        yalign 0.5
                        text (kd_tr(_("NAVIRE %d")) % (i + 1)) style "px_label" size 20 color PX_WHITE
                        for j in range(length):
                            add Solid(PX_CYAN if st.me.ships[i] else "#476072", xysize=(20, 20)) yalign 0.5
                        text (_("PLACÉ") if st.me.ships[i] else _("À PLACER")) style "px_label" size 18 color ("#77ffbb" if st.me.ships[i] else PX_AMBER)
            hbox:
                spacing 8
                textbutton (_("HORIZONTAL (R)") if st.deploy_horizontal else _("VERTICAL (R)")):
                    xsize 256
                    text_style "px_button_text"
                    text_size 20
                    background Solid("#12324a")
                    hover_background Solid("#245472")
                    sensitive (st.deploy_index is not None)
                    action Function(st.deploy_rotate)
                textbutton _("RETIRER"):
                    xsize 256
                    text_style "px_button_text"
                    text_size 20
                    background Solid("#12324a")
                    hover_background Solid("#245472")
                    sensitive (st.deploy_index is not None and bool(st.me.ships[st.deploy_index]))
                    action Function(st.deploy_remove)
            hbox:
                spacing 8
                textbutton _("ALÉATOIRE"):
                    xsize 256
                    text_style "px_button_text"
                    text_size 20
                    background Solid("#12324a")
                    hover_background Solid("#245472")
                    action Function(st.reshuffle)
                textbutton _("VIDER"):
                    xsize 256
                    text_style "px_button_text"
                    text_size 20
                    background Solid("#12324a")
                    hover_background Solid("#245472")
                    action Function(st.deploy_clear)
            textbutton _("LANCER LA BATAILLE  →"):
                xsize 520
                text_style "px_button_text"
                text_size 25
                text_color PX_CYAN
                text_insensitive_color "#617586"
                background Frame(PX_RF + "frag_idle.png", 30, 26)
                hover_background Frame(PX_RF + "frag_selected.png", 30, 26)
                padding (52, 10, 30, 10)
                sensitive st.deploy_ready()
                action Function(st.start)
    else:
        text _("AVANTAGES  //  CHAQUE ACTIVATION RENFORCE LA SÉCURITÉ") style "px_label" size 18 color PX_AMBER xpos 700 ypos 412
        vbox:
            xpos 700
            ypos 442
            spacing 8
            for adv, name, desc, charges, icon in PX2_ADVANTAGES:
                $ left = st.charges[adv]
                $ armed = (st.mode == adv) or (adv == "intercept" and st.intercept_armed)
                button:
                    xysize (520, 80)
                    background Frame(PX_RF + ("frag_selected.png" if armed else "frag_idle.png"), 30, 26)
                    hover_background Frame(PX_RF + "frag_selected.png", 30, 26)
                    insensitive_background Frame(PX_RF + "frag_idle.png", 30, 26)
                    padding (40, 6, 20, 6)
                    sensitive (st.phase == "player" and left > 0 and not (adv == "intercept" and st.intercept_armed))
                    action Function(st.arm, adv)
                    hbox:
                        yalign 0.5
                        spacing 14
                        add Transform(PX_ASSETS + icon, zoom=0.62, matrixcolor=TintMatrix(PX_AMBER if armed else (PX_CYAN if left else "#3a5468"))) yalign 0.5
                        vbox:
                            yalign 0.5
                            xsize 330
                            text kd_tr(name) style "px_title" size 24 color (PX_WHITE if left else "#5c6e80")
                            text kd_tr(desc) style "px_body" size 18 color ("#9fb6c6" if left else "#4c5e70")
                        text ("×%d" % left) style "px_title" size 30 color (PX_AMBER if armed else PX_MUTED) yalign 0.5

    if st.phase == "place":
        text _("VERT : PLACEMENT VALIDE   •   ROUGE : CASES BLOQUÉES   •   R : PIVOTER   •   CLIC DROIT : DÉSÉLECTIONNER") style "px_label" size 20 xalign 0.5 ypos 918
    elif st.mode is not None:
        text ({"camera": _("CHOISIS UNE ZONE ENNEMIE À SURVEILLER"), "hshot": _("CHOISIS LA LIGNE À FRAPPER"), "vshot": _("CHOISIS LA COLONNE À FRAPPER"), "fleet": _("CHOISIS UN DE TES NAVIRES INTACTS")}.get(st.mode, "")) style "px_title" size 26 color PX_AMBER xalign 0.5 ypos 912 at px_pulse
    else:
        text _("CLIC SUR LA GRILLE DE PARADOX : TIRER   •   CLIC DROIT : ANNULER UN AVANTAGE") style "px_label" size 20 xalign 0.5 ypos 918

    if st.phase == "end" and now >= st.wait_until:
        add Solid("#02050cb0")
        $ hits, shots = st.accuracy()
        use px_result_panel((_("VICTOIRE") if st.result == "win" else _("FLOTTE DÉTRUITE")), [
            (_("Tours"), "%d" % st.turn, PX_WHITE),
            (_("Tirs réussis"), "%d / %d" % (hits, shots), PX_WHITE),
            (_("Avantages activés"), "%d" % st.advantage_used(), PX_AMBER),
            (_("Caméras utilisées par PARADOX"), "%d / 2" % (PX2_ENEMY_CAMERAS - st.enemy_camera_left), PX_KAMI),
            (_("Touches après reconnaissance"), "%d" % st.surveillance_hits, PX_KAMI),
        ], (_("Historique des déplacements obtenu pour l'enquête.") if st.result == "win" else _("PARADOX garde l’historique des déplacements. Tu conserves tes trois cœurs.")), (PX_CYAN if st.result == "win" else PX_KAMI), st)


# ============================================================
# PHASE 3 — THE SILENT MURDER
# ============================================================
init python:
    def px3_token(sid, size=104):
        face = kd_face(sid, "neutre", size - 14)
        return Fixed(
            Solid("#08101c", xysize=(size, size)),
            Transform(face, xalign=0.5, yalign=0.5),
            Transform(PX_ASSETS + "token_frame.png", xysize=(size, size), matrixcolor=TintMatrix(kd_char_color(sid))),
            xysize=(size, size),
        )

    def px3_token_xy(sid):
        st = store._px3_state
        cell = st.place.get(sid) if st is not None else None
        if cell is not None:
            x, y = px3_cell_xy(cell)
            return (x + 3, y + 3)
        return px3_tray_xy(sid)

    def px3_resnap(delay=0.14):
        for sid in PX3_SUSPECTS:
            drag = renpy.get_widget("px3_screen", "px3_tok_" + sid)
            if drag is not None:
                x, y = px3_token_xy(sid)
                try:
                    drag.snap(int(x), int(y), delay)
                except Exception:
                    pass
        renpy.restart_interaction()

    def px3_dragged(drags, drop):
        st = store._px3_state
        if st is None or not drags:
            return None
        sid = drags[0].drag_name[len("tok_"):]
        if drop is not None:
            name = drop.drag_name or ""
            if name.startswith("cell_"):
                r, c = [int(v) for v in name[5:].split("_")]
                st.put(sid, (r, c))
            elif name == "tray":
                st.remove(sid)
        px3_resnap()
        return None

    def px3_click_cell(cell):
        st = store._px3_state
        st.click_cell(cell)
        px3_resnap()

    def px3_click_token(sid):
        st = store._px3_state
        if st.stage == "board" and not st.popup:
            if st.validated:
                st.accuse(sid)
            else:
                st.select(sid)
        renpy.restart_interaction()

    def px3_right_click():
        st = store._px3_state
        if st is None:
            return
        if st.popup is not None:
            st.popup = None
            renpy.restart_interaction()
            return
        if st.selected is not None and st.selected in st.place and not st.validated:
            st.remove(st.selected)
        st.selected = None
        px3_resnap()

default _px3_state = None
default j12_paradox = None

screen px3_screen(st):
    modal True
    zorder 305
    $ now = px_now()
    $ conflicts = st.conflicts()

    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    key "mouseup_3" action Function(px3_right_click)

    use px_backdrop()
    use px_hud(3, _("THE SILENT MURDER"))
    use px_gauge()

    add PX_ASSETS + "core.png" xalign 0.5 ypos 14 at px_core_breath(0.22)
    hbox:
        xalign 0.5
        ypos 108
        spacing 6
        for i in range(st.hearts_max):
            add PX_ASSETS + ("heart_on.png" if i < st.hearts else "heart_off.png")

    # --------------------------------------------------------
    # Dossier : indices et constatations.
    # --------------------------------------------------------
    frame:
        background Frame(PX_RF + "panel.png", 26, 26)
        xpos 36
        ypos 176
        xysize (556, 792)
        padding (24, 18)
        vbox:
            spacing 10
            hbox:
                spacing 10
                for tab, tab_label in (("clues", _("INDICES")), ("notes", _("CONSTATATIONS"))):
                    textbutton tab_label:
                        text_style "px_button_text"
                        text_size 22
                        text_color (PX_CYAN if st.tab == tab else "#7e95a8")
                        background (Solid("#12324a") if st.tab == tab else Solid("#0b1826"))
                        hover_background Solid("#1a4664")
                        padding (18, 6)
                        action SetField(st, "tab", tab)
            viewport:
                xysize (508, 706)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    xsize 488
                    if st.tab == "clues":
                        for number in (1, 2, 3, 4, 5):
                            $ title, body, source = PX3_CLUES[number]
                            $ opened = number in st.opened
                            $ available = number in st.available
                            frame:
                                xsize 488
                                padding (18, 12)
                                background (Solid("#0e2236") if opened else Solid("#1b1608") if available else Solid("#0b121b"))
                                vbox:
                                    spacing 4
                                    hbox:
                                        spacing 10
                                        text ("%d." % number) style "px_title" size 22 color (PX_CYAN if opened else PX_AMBER if available else "#4c5e70")
                                        text title style "px_title" size 22 color (PX_WHITE if opened else PX_AMBER if available else "#4c5e70")
                                    if opened:
                                        text body style "px_body" size 21
                                    elif available:
                                        hbox:
                                            spacing 10
                                            add PX_ASSETS + "seal.png" zoom 0.6 yalign 0.5
                                            text _("Indice issu de la surveillance. Le consulter renforce la sécurité.") style "px_body" size 19 color "#d9c39a" xmaximum 400
                                        textbutton _("CONSULTER  (+1 SÉCURITÉ)"):
                                            text_style "px_button_text"
                                            text_size 20
                                            text_color PX_AMBER
                                            background Solid("#2a1f08")
                                            hover_background Solid("#4a3810")
                                            padding (14, 6)
                                            action Function(st.open_clue, number)
                                    else:
                                        text (kd_tr(_("Non obtenu — ")) + kd_tr(source)) style "px_body" size 19 color "#4c5e70"
                    else:
                        if not st.notes:
                            text _("Clique sur les meubles et objets de la grille pour les inspecter.") style "px_body" size 21 color "#7e95a8"
                        for title, body in st.notes:
                            frame:
                                xsize 488
                                padding (18, 12)
                                background Solid("#0e1c2b")
                                vbox:
                                    spacing 4
                                    text title style "px_title" size 21 color PX_CYAN
                                    text body style "px_body" size 20

    # --------------------------------------------------------
    # Plateau.
    # --------------------------------------------------------
    add PX_ASSETS + "board.png" xpos PX3_BOARD_X ypos PX3_BOARD_Y

    # Coordonnées explicites (A-F / 1-6) pour lire les témoignages.
    for i in range(6):
        $ lx, ly = px3_cell_xy((0, i))
        text ("ABCDEF"[i]) style "px_label" size 19 color PX_WHITE xpos (lx + PX3_CELL // 2) ypos 156 xanchor 0.5
        $ lx, ly = px3_cell_xy((i, 0))
        text str(i + 1) style "px_label" size 19 color PX_WHITE xpos 614 ypos (ly + PX3_CELL // 2) anchor (1.0, 0.5)

    # Surbrillance de la ligne / colonne / salle survolée pendant un placement.
    if st.hover is not None and st.selected is not None:
        for r in range(6):
            for c in range(6):
                if r == st.hover[0] or c == st.hover[1] or px3_room((r, c)) == px3_room(st.hover):
                    $ hx, hy = px3_cell_xy((r, c))
                    add Solid("#5cd3ff14", xysize=(PX3_CELL, PX3_CELL)) xpos hx ypos hy

    for r in range(6):
        for c in range(6):
            $ cell = (r, c)
            $ cx, cy = px3_cell_xy(cell)
            $ obj = PX3_OBJECTS.get(cell)
            $ placing = st.selected is not None and px3_standable(cell) and st.at(cell) != "ryn"
            button:
                xpos cx
                ypos cy
                xysize (PX3_CELL, PX3_CELL)
                padding (0, 0)
                background None
                hover_background Frame(PX_ASSETS + "card_hl.png", 20, 20)
                hovered SetField(st, "hover", cell)
                unhovered SetField(st, "hover", None)
                action Function(px3_click_cell, cell)
                sensitive (st.stage in ("board", "proof") and st.popup is None and (obj is not None or placing or st.at(cell) is not None))
                if placing:
                    add Solid("#5cd3ff19", xysize=(PX3_CELL, PX3_CELL))
                if obj is not None and not obj[1]:
                    add Solid("#02050c80", xysize=(PX3_CELL, PX3_CELL))
                if obj is not None:
                    add Transform(PX_ASSETS + "fur_" + obj[0] + ".png", zoom=0.78, matrixcolor=TintMatrix("#9fc3d8" if cell in st.inspected else "#ffffff")):
                        xalign 0.5
                        yalign 0.5
                        alpha (0.55 if cell in st.inspected else 0.95)
                    if cell in st.inspected:
                        add Solid(PX_CYAN, xysize=(10, 10)) xalign 0.92 yalign 0.08
                    elif cell in ((0, 4), (5, 4), (4, 2)):
                        text "!" style "px_title" size 25 color PX_AMBER xalign 0.92 yalign 0.02 outlines [(2, "#02050c", 0, 0)]

    # Noms des salles (case la plus haute puis la plus à gauche).
    for rkey, room_label in PX3_ROOMS.items():
        $ first = min((r, c) for r in range(6) for c in range(6) if PX3_GRID[r][c] == rkey)
        $ fx, fy = px3_cell_xy(first)
        text kd_tr(room_label) style "px_label" size 14 color "#e8f2fa" xpos (fx + 6) ypos (fy + 4) outlines [(2, "#02050c", 0, 0)]

    $ vx, vy = px3_cell_xy(PX3_VICTIM)
    add PX_ASSETS + "victim.png" xpos (vx + 3) ypos (vy + 3) at px_pulse

    frame:
        background Frame(PX_RF + "panel.png", 26, 26)
        xpos 1336
        ypos 176
        xysize (548, 792)
        padding (24, 16)
        vbox:
            spacing 8
            text (_("REPRÉSENTANTS") if st.stage == "board" and not st.validated else _("DÉSIGNE L'ASSASSIN") if st.stage == "board" else _("PRÉSENTE LA PREUVE")) style "px_title" size 26 color (PX_CYAN if not st.validated else PX_KAMI)
    # Jetons déplaçables.
    draggroup:
        for r in range(6):
            for c in range(6):
                if px3_standable((r, c)) and st.at((r, c)) != "ryn":
                    $ cx, cy = px3_cell_xy((r, c))
                    drag:
                        drag_name ("cell_%d_%d" % (r, c))
                        draggable False
                        droppable True
                        xpos cx
                        ypos cy
                        null width PX3_CELL height PX3_CELL
        drag:
            drag_name "tray"
            draggable False
            droppable True
            xpos 1352
            ypos 214
            null width 532 height 350
        for sid in PX3_SUSPECTS:
            $ tx, ty = px3_token_xy(sid)
            drag:
                id ("px3_tok_" + sid)
                drag_name ("tok_" + sid)
                draggable (sid != "ryn" and st.stage == "board" and not st.validated and st.popup is None)
                droppable False
                drag_raise True
                dragged px3_dragged
                clicked Function(px3_click_token, sid)
                xpos tx
                ypos ty
                add px3_token(sid)

    # Conflits et sélection, par-dessus les jetons.
    for sid, cell in st.place.items():
        $ cx, cy = px3_cell_xy(cell)
        text kd_display_name(sid).upper() style "px_label" size 15 color PX_WHITE xpos (cx + PX3_CELL // 2) ypos (cy + 5) xanchor 0.5 outlines [(3, "#02050c", 0, 0)]
        if sid in conflicts:
            add Frame(PX_ASSETS + "card_hl.png", 20, 20, xysize=(PX3_CELL, PX3_CELL)) xpos cx ypos cy at px_pulse:
                matrixcolor TintMatrix(PX_RED)
        elif st.validated or sid == "ryn" or sid in st.checked:
            $ confirmed = st.validated or sid == "ryn" or st.checked.get(sid, False)
            add Frame(PX_ASSETS + "card_hl.png", 20, 20, xysize=(PX3_CELL, PX3_CELL)) xpos cx ypos cy:
                matrixcolor TintMatrix("#77ffbb" if confirmed else PX_RED)
            text ("OK" if confirmed else "?") style "px_label" size 18 color ("#77ffbb" if confirmed else PX_RED) xpos (cx + 8) ypos (cy + 84) outlines [(2, "#02050c", 0, 0)]
    if st.selected is not None:
        $ sx, sy = px3_token_xy(st.selected)
        add Frame(PX_ASSETS + "card_hl.png", 20, 20, xysize=(110, 110)) xpos (sx - 3) ypos (sy - 3) at px_pulse:
            matrixcolor TintMatrix(PX_AMBER)

    # --------------------------------------------------------
    # Colonne droite : représentants, preuves, actions.
    # --------------------------------------------------------
    for sid in PX3_SUSPECTS:
        $ tx, ty = px3_tray_xy(sid)
        text kd_display_name(sid).upper() style "px_label" size 16 color kd_char_color(sid) xpos (tx + 52) ypos (ty + 108) xanchor 0.5
        if sid in st.place and not st.validated:
            add Transform(PX_ASSETS + "token_frame.png", xysize=(104, 104), matrixcolor=TintMatrix("#2a3e52")) xpos tx ypos ty

    if st.validated and st.stage == "board":
        for sid in PX3_SUSPECTS:
            $ tx, ty = px3_tray_xy(sid)
            button:
                xpos tx
                ypos ty
                xysize (104, 104)
                background Transform(px3_token(sid), matrixcolor=SaturationMatrix(0.6))
                hover_background Fixed(px3_token(sid), Frame(PX_ASSETS + "card_hl.png", 20, 20, xysize=(104, 104)))
                action Function(st.accuse, sid)

    vbox:
        xpos 1360
        ypos 590
        spacing 8
        text _("PREUVES TROUVÉES") style "px_label" size 18 color PX_AMBER
        if not st.evidence:
            text _("Aucune. Inspecte les meubles.") style "px_body" size 20 color "#6f8396"
        hbox:
            spacing 10
            for ev in st.evidence:
                button:
                    xysize (118, 118)
                    background Solid("#0d1a28")
                    hover_background Solid("#1a3a52")
                    insensitive_background Solid("#0d1a28")
                    sensitive (st.stage == "proof")
                    action Function(st.present, ev)
                    tooltip PX3_EVIDENCE[ev]
                    vbox:
                        xalign 0.5
                        yalign 0.5
                        spacing 2
                        add Transform(PX_ASSETS + "ev_" + ev + ".png", zoom=0.60, matrixcolor=TintMatrix(PX_AMBER if st.stage == "proof" else "#cfe2ee")) xalign 0.5
                        text kd_tr(PX3_EVIDENCE[ev]) style "px_body" size 15 xmaximum 110 text_align 0.5 xalign 0.5
        $ tip = GetTooltip()
        text (tip or "") style "px_body" size 20 color "#cfe2ee"

    if not st.validated:
        text (kd_tr(_("%d / %d positions renseignées")) % (len(st.place), len(PX3_SUSPECTS))) style "px_label" size 20 color PX_CYAN xpos 1360 ypos 768
        textbutton _("AIDE : CONFIRMER UNE POSITION"):
            xpos 1360
            ypos 800
            xsize 500
            text_style "px_button_text"
            text_size 22
            text_color PX_AMBER
            background Frame(PX_RF + "frag_idle.png", 30, 26)
            hover_background Frame(PX_RF + "frag_selected.png", 30, 26)
            padding (52, 10, 20, 10)
            sensitive (st.stage == "board" and st.popup is None)
            action [Function(st.assist), Function(px3_resnap)]
        textbutton _("VALIDER LA RECONSTITUTION"):
            xpos 1360
            ypos 880
            xsize 500
            text_style "px_button_text"
            text_color PX_CYAN
            background Frame(PX_RF + "frag_idle.png", 30, 26)
            hover_background Frame(PX_RF + "frag_selected.png", 30, 26)
            insensitive_background Frame(PX_RF + "frag_idle.png", 30, 26)
            padding (52, 14, 20, 14)
            sensitive (len(st.place) == len(PX3_SUSPECTS) and st.popup is None)
            action Function(st.validate)

    text (_("CLIC OU GLISSER : PLACER   •   CLIC DROIT : RETIRER   •   ! : OBJET UTILE   •   VERT : CONFIRMÉ") if not st.validated else _("CLIQUE SUR UN REPRÉSENTANT POUR L'ACCUSER") if st.stage == "board" else _("CLIQUE SUR LA PREUVE DÉTERMINANTE")):
        style "px_label"
        size 18
        xalign 0.5
        ypos 972

    # Retour d'erreur / validation.
    if st.feedback is not None and now - st.feedback[2] < 4.0:
        $ k = (now - st.feedback[2]) / 4.0
        frame at px_fx(1.0 if k < 0.8 else (1.0 - k) * 5.0):
            background Frame(PX_RF + "panel.png", 26, 26)
            xalign 0.5
            ypos 860
            xsize 692
            padding (20, 10)
            text st.feedback[1] style "px_body" size 22 color st.feedback[0] xmaximum 652 text_align 0.5
        timer 0.1 repeat True action Function(renpy.restart_interaction)

    # Constat d'inspection.
    if st.popup is not None:
        button:
            xfill True
            yfill True
            background Solid("#02050c99")
            action SetField(st, "popup", None)
        frame at px_pop_in():
            background Frame(PX_RF + "holo_frame.png", 44, 44)
            xalign 0.5
            yalign 0.5
            xsize 880
            padding (52, 38)
            vbox:
                spacing 14
                text _("CONSTATATION") style "px_label" size 20 color PX_CYAN
                text st.popup[0] style "px_title" size 40
                text st.popup[1] style "px_body" size 28
                if st.popup[2]:
                    hbox:
                        spacing 16
                        add Transform(PX_ASSETS + "ev_" + st.popup[2] + ".png", zoom=0.7, matrixcolor=TintMatrix(PX_AMBER)) yalign 0.5
                        text (kd_tr(_("Pièce ajoutée aux preuves : ")) + kd_tr(PX3_EVIDENCE[st.popup[2]])) style "px_body" size 24 color PX_AMBER yalign 0.5
                textbutton _("FERMER"):
                    xalign 1.0
                    text_style "px_button_text"
                    action SetField(st, "popup", None)

    if st.stage == "lost":
        add Solid("#02050cc8")
        frame at px_pop_in():
            background Frame(PX_RF + "panel.png", 26, 26)
            xalign 0.5
            yalign 0.5
            xsize 820
            padding (56, 40)
            vbox:
                spacing 18
                text _("PARADOX RÉSISTE") style "px_title" size 66 color PX_KAMI xalign 0.5
                text _("Tes cœurs sont épuisés. Tu récupères trois cœurs et conserves tes positions, tes indices et tes preuves.") style "px_body" size 26 xalign 0.5 text_align 0.5
                textbutton _("REPRENDRE L'ENQUÊTE"):
                    xalign 0.5
                    text_style "px_button_text"
                    text_color PX_CYAN
                    background Frame(PX_RF + "frag_idle.png", 30, 26)
                    hover_background Frame(PX_RF + "frag_selected.png", 30, 26)
                    padding (52, 14, 40, 14)
                    action Return("retry")

    if st.stage == "won":
        timer 0.6 action Return("won")


# Reconstitution animée de l'accusation finale.
screen px3_reconstruction(st):
    modal True
    zorder 306
    key "rollback" action NullAction()
    key "rollforward" action NullAction()

    use px_backdrop("#040914e6")
    add PX_ASSETS + "board.png" xpos PX3_BOARD_X ypos PX3_BOARD_Y alpha 0.55

    $ mx, my = px3_cell_xy(PX3_SOLUTION[PX3_MURDERER])
    $ vx, vy = px3_cell_xy(PX3_VICTIM)
    for sid, cell in PX3_SOLUTION.items():
        if sid != PX3_MURDERER:
            $ cx, cy = px3_cell_xy(cell)
            add Transform(px3_token(sid), matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.35)) xpos (cx + 3) ypos (cy + 3)
    $ tx, ty = px3_cell_xy((4, 2))
    add Transform(PX_ASSETS + "ev_ceinture.png", matrixcolor=TintMatrix(PX_AMBER)) xpos (tx + 7) ypos (ty + 7) at px_pop_in(1.6)
    for i in range(1, 9):
        add Solid(PX_KAMI, xysize=(12, 12)) at px_pop_in(2.4 + i * 0.07):
            xpos int(px_lerp(mx + 55, vx + 55, i / 9.0))
            ypos int(px_lerp(my + 55, vy + 55, i / 9.0))
            anchor (0.5, 0.5)
    add PX_ASSETS + "victim.png" xpos (vx + 3) ypos (vy + 3) at px_pulse
    add px3_token(PX3_MURDERER) xpos (mx + 3) ypos (my + 3) at px_pop_in(0.4)

    vbox:
        xpos 1340
        ypos 220
        spacing 18
        xmaximum 540
        text _("RECONSTITUTION") style "px_title" size 46 color PX_CYAN at px_reveal_line(0.1)
        text _("Julian entre en maintenance peu avant le meurtre.") style "px_body" size 26 at px_reveal_line(0.6)
        text _("Il ressort la ceinture du tiroir, puis la range en vitesse après les faits.") style "px_body" size 26 at px_reveal_line(1.6)
        text _("Depuis la case voisine en diagonale, il atteint la victime dans l'angle mort de la caméra.") style "px_body" size 26 at px_reveal_line(2.6)
        text _("La boucle gravée correspond à la marque relevée par le constat médical.") style "px_body" size 26 color PX_AMBER at px_reveal_line(3.6)

    # Destruction du noyau.
    fixed at px_reveal_line(4.6):
        add PX_ASSETS + "core.png" xalign 0.5 ypos 0 at px_core_death
        for dx, dy, rr in ((-420, -60, -200), (380, -90, 160), (-300, 260, 120), (340, 300, -150), (-80, 380, 220), (120, -260, -260)):
            add Transform(PX_ASSETS + "shard.png", zoom=2.2, matrixcolor=TintMatrix(PX_KAMI)) xalign 0.5 ypos 160 at px_shatter(dx, dy, rr)
        text _("PARADOX NEUTRALISÉ") style "px_title" size 92 color PX_WHITE outlines [(4, PX_KAMI, 0, 0)] xalign 0.5 ypos 460 at px_pop_in(0.6)

    timer 6.6 action Return(True)
    button:
        xfill True
        yfill True
        background None
        action Return(True)


# Verdict final : la balance tranche.
screen px_verdict():
    modal True
    zorder 306
    key "rollback" action NullAction()
    $ run = px_run()
    $ result = run.result()
    $ final_x = 960 + int(run.balance() * 560)
    use px_backdrop("#040914ee")

    text _("VERDICT DE PARADOX") style "px_title" size 30 color PX_MUTED xalign 0.5 ypos 120 at px_reveal_line(0.0)
    add Transform(PX_ASSETS + "gauge.png", xysize=(1140, 54)) xalign 0.5 ypos 250
    add Transform(PX_ASSETS + "knob.png", zoom=1.6) ypos 277 yanchor 0.5 xanchor 0.5 at px_knob_slide(960, final_x)
    text _("LIBERTÉ") style "px_title" size 40 color PX_CYAN xpos 390 ypos 330
    text _("SÉCURITÉ") style "px_title" size 40 color PX_AMBER xpos 1530 ypos 330 xanchor 1.0
    text ("%.1f" % run.lib) style "px_title" size 64 color PX_CYAN xpos 390 ypos 380
    text ("%.1f" % run.sec) style "px_title" size 64 color PX_AMBER xpos 1530 ypos 380 xanchor 1.0

    vbox:
        xalign 0.5
        ypos 500
        spacing 10
        $ p1, p2, p3 = run.p1 or {}, run.p2 or {}, run.p3 or {}
        text (kd_tr(_("COLLISION — rang %s, %d arguments défendus")) % (p1.get("rank", "-"), sum((p1.get("defended") or {}).values()))) style "px_body" size 26 xalign 0.5 at px_reveal_line(0.6)
        text ((kd_tr(_("BATTLEFIELD — victoire, %d avantage(s) activé(s)")) if p2.get("win") else kd_tr(_("BATTLEFIELD — défaite, %d avantage(s) activé(s)"))) % p2.get("used", 0)) style "px_body" size 26 xalign 0.5 at px_reveal_line(0.8)
        text (kd_tr(_("THE SILENT MURDER — %d indice(s) de surveillance consulté(s)")) % len([n for n in p3.get("opened", []) if n > 2])) style "px_body" size 26 xalign 0.5 at px_reveal_line(1.0)

    frame at px_pop_in(2.1):
        background Frame(PX_RF + "holo_frame.png", 44, 44)
        xalign 0.5
        ypos 690
        padding (70, 30)
        vbox:
            spacing 6
            text (_("SÉCURITÉ COLLECTIVE") if result == "security" else _("LIBERTÉ INDIVIDUELLE")) style "px_title" size 72 color (PX_AMBER if result == "security" else PX_CYAN) xalign 0.5 outlines [(3, "#02050c", 0, 0)]
            text (_("La position de Noam maintient l'interdiction des brouilleurs.") if result == "security" else _("La position de Noam soutient la libre utilisation des brouilleurs.")) style "px_body" size 28 xalign 0.5

    textbutton _("CONTINUER  →") at px_pop_in(2.8):
        xalign 0.5
        ypos 930
        text_style "px_button_text"
        background Frame(PX_RF + "frag_idle.png", 30, 26)
        hover_background Frame(PX_RF + "frag_selected.png", 30, 26)
        padding (52, 14, 40, 14)
        action Return(True)


# ============================================================
# Labels publics
# ============================================================
label j12_paradox_begin:
    $ j12_paradox = ParadoxRun()
    $ _px3_state = None
    return

label j12_paradox_phase1(_skipping=False):
    $ renpy.stop_skipping()
    window hide
    show screen px_phase_card(1, _("COLLISION"), _("Affrontement argumentatif"))
    play kd_fx "audio/trailer/trl_riser_short.wav"
    $ renpy.pause(2.3, hard=True)
    hide screen px_phase_card
    call screen px_howto(1, _("COLLISION"), [
        _("PARADOX projette des arguments pour la {color=#5cd3ff}liberté{/color} et pour la {color=#ffb84d}sécurité{/color}."),
        _("Clic gauche pour {b}défendre{/b} un argument, clic droit pour le {b}rejeter{/b}. Tu peux défendre les deux camps."),
        _("Agis quand la carte entre dans son cadre : PARFAIT ou BIEN font monter le combo."),
        _("Brise les pensées parasites violettes avant qu'elles s'éteignent."),
    ], _("Aucune réponse n'est mauvaise : tes choix fixent l'orientation de Noam. Ta précision peut débloquer un indice pour la phase 3."))
    play kd_fx "audio/sfx_minigame_start.mp3"
    call screen px1_screen
    $ px1_finish(_return)
    $ renpy.block_rollback()
    return j12_paradox.p1

label j12_paradox_phase2(_skipping=False):
    $ renpy.stop_skipping()
    window hide
    show screen px_phase_card(2, _("BATTLEFIELD"), _("Bataille navale tactique"))
    play kd_fx "audio/trailer/trl_riser_short.wav"
    $ renpy.pause(2.3, hard=True)
    hide screen px_phase_card
    call screen px_howto(2, _("BATTLEFIELD"), [
        _("Coule les quatre navires de PARADOX avant qu'il coule les tiens."),
        _("Place tes navires où tu veux, en horizontal ou vertical. PARADOX ignore leur position au départ et dispose de deux caméras de 3 × 3."),
        _("PARADOX recherche tes navires et poursuit les touches. Tu peux activer tes propres avantages : chaque utilisation fait pencher Noam vers la sécurité."),
        _("Tu peux refuser les avantages et jouer normalement. Les caméras adverses ne révèlent que les zones effectivement scannées."),
    ], _("Victoire : avantage considérable pour l'enquête. Caméras utilisées : indice vidéo. Défaite : aucun historique des déplacements, mais toujours trois cœurs."))
    call screen px2_screen
    $ px2_finish(_return)
    $ renpy.block_rollback()
    return j12_paradox.p2

label j12_paradox_phase3(_skipping=False):
    $ renpy.stop_skipping()
    window hide
    show screen px_phase_card(3, _("THE SILENT MURDER"), _("Enquête criminelle et reconstitution"))
    play kd_fx "audio/trailer/trl_riser_short.wav"
    $ renpy.pause(2.3, hard=True)
    hide screen px_phase_card
    call screen px_howto(3, _("THE SILENT MURDER"), [
        _("Ryn et le corps sont déjà placés. Retrouve les quatre autres représentants."),
        _("Une seule personne par ligne, par colonne et par salle, victime comprise."),
        _("On peut se tenir sur un lit, une chaise ou un canapé. Les autres meubles, assombris, bloquent leur case."),
        _("Inspecte les meubles et objets : constats, fausses pistes et armes possibles."),
        _("Valide, accuse, puis présente la preuve. Une erreur coûte un cœur, sauf les conflits de grille. Le bouton AIDE confirme gratuitement une position."),
    ], _("Les objets marqués ! contiennent les indices utiles. Les indices de surveillance restent facultatifs."))
    $ _px3_hearts = 3
    $ _px3_state = PX3State(hearts=_px3_hearts)
    $ _px3_outcome = "retry"
    while _px3_outcome == "retry":
        call screen px3_screen(_px3_state)
        $ _px3_outcome = _return
        if _px3_outcome == "retry":
            python:
                _px3_old = _px3_state
                _px3_state = PX3State(hearts=_px3_hearts)
                _px3_state.place = dict(_px3_old.place)
                _px3_state.validated = _px3_old.validated
                _px3_state.accused = _px3_old.accused
                _px3_state.stage = "proof" if _px3_old.validated and _px3_old.accused is not None else "board"
                _px3_state.checked = dict(_px3_old.checked)
                _px3_state.hints = _px3_old.hints
                _px3_state.errors = _px3_old.errors
                _px3_state.opened = set(_px3_old.opened)
                _px3_state.inspected = set(_px3_old.inspected)
                _px3_state.notes = list(_px3_old.notes)
                _px3_state.evidence = list(_px3_old.evidence)
                _px3_old = None
    play kd_fx "audio/trailer/trl_braam.wav"
    call screen px3_reconstruction(_px3_state)
    $ px3_finish(_px3_state)
    $ _px3_state = None
    $ renpy.block_rollback()
    return j12_paradox.p3

label j12_paradox_verdict:
    window hide
    play kd_fx "audio/trailer/trl_riser.wav"
    call screen px_verdict
    $ px_finalize()
    $ renpy.block_rollback()
    return j12011_wire_result
