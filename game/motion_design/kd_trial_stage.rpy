# ============================================================
# kd_trial_stage.rpy — Moteur de mise en scène des débats du Conclave
# (grammaire « procès » inspirée de Danganronpa V3, habillage Kami's Desires)
#
# Principe : pendant un débat, un plateau dédié (calque `kdtrial`, au-dessus
# des sprites et sous l'interface) remplace le mur de sprites. Chaque
# réplique est filmée comme dans une salle circulaire :
#   - un siège par représentant sur l'anneau du Conclave ; changer de
#     locuteur fait pivoter la caméra (whip pan + traînées + flou de vitesse),
#     dans le sens le plus court autour de l'anneau ;
#   - plans : medium (centré / décalé avec voisin), close, low (contre-plongée),
#     dutch (incliné), trio (locuteur + voisins), impact (cri), monitor (Kami
#     sur l'écran géant), room (plan d'ensemble) ;
#   - travelling lent permanent pendant la réplique (parallaxe décor /
#     typographie / personnage / pupitre) ;
#   - cadre néon, typographie défilante « CONCLAVE », carte du locuteur,
#     boîte de dialogue dédiée ;
#   - cris : burst radial, aberration chromatique, coup de zoom, secousse.
#
# Activation : automatique à la fin de `call trial_intro(...)` (kd_staging).
# API publique : trial_begin, trial_end, trial_shot, trial_impact, trial_kami.
# Les plans manuels existants (close_up, punch_in, dutch, wide_shot) sont
# routés vers ce moteur quand il est actif.
# Assets : game/images/trial/ (régénérables via tools/gen_trial_assets.py).
# ============================================================

init -1 python:
    import math as _kdts_math
    from functools import partial as _kdts_partial

    if "kdtrial" not in config.layers:
        renpy.add_layer("kdtrial", above="master")

    # Les cartes restent spectaculaires, mais ne subissent plus le roulis
    # de la caméra. Le calque screens conserve sa priorité historique.
    if "kdtrialhud" not in config.layers:
        renpy.add_layer("kdtrialhud", above="kdtrial")

    KDTS_DIR = "images/trial/"
    KDTS_ART_REVISION = 1

    # Les PNG d'origine sont conservés. Une palette et des coefficients
    # d'intensité indépendants du cadrage pilotent leur rendu.
    # (accent, accent secondaire, cadres A/B, halo, bandes, vitesse,
    #  déplacement, flou, roulis, luminosité des voisins)
    KDTS_ART_PROFILES = {
        0: ("#81d9ff", "#7395c4", .72, .42, .38, .38, 42.0, .66, .40, 1.5, -.12),
        1: ("#5cd3ff", "#b4c8f2", .86, .58, .50, .54, 35.0, .82, .58, 2.5, -.14),
        2: ("#80cfff", "#ff76ba", .95, .82, .66, .72, 29.0, 1.00, .80, 4.0, -.16),
        3: ("#ff8297", "#ff3b9b", 1.0, 1.0, .84, .92, 23.0, 1.10, 1.00, 5.5, -.18),
        4: ("#ff71b9", "#d67efc", .90, .90, .72, .70, 27.0, .90, .70, 3.0, -.15),
    }

    def _kdts_level():
        return max(0, min(3, int(getattr(store, "kd_trial_tension", 0))))

    def _kdts_art():
        return KDTS_ART_PROFILES.get(getattr(store, "kd_trial_art_level", 0), KDTS_ART_PROFILES[0])

    def _kdts_grade(color):
        # Désaturer avant de recolorer : multiplier le PNG rose par du
        # cyan ne restituerait pas une véritable gamme cyan.
        return TintMatrix(color) * SaturationMatrix(0.0)

    def kd_trial_dialogue_background():
        # Même silhouette, même transparence et même texture que le bandeau.
        # Aucun changement de styles, de coordonnées ou de taille du texte.
        return Transform(KDTS_DIR + "say_band.png", matrixcolor=_kdts_grade(_kdts_art()[0]),
                         xalign=.5, yalign=1.0)

    def trial_tension(level):
        """0 discussion, 1 désaccord, 2 confrontation, 3 rupture.
        Le changement est appliqué au prochain plan, sans nouvelle pause."""
        if level not in (0, 1, 2, 3):
            raise ValueError("trial_tension expects 0..3")
        if getattr(store, "kd_trial_active", False):
            store.kd_trial_tension = level
            store.kd_trial_tension_authored = True

    def _kdts_pressure(what, tag):
        # Les scènes non encore dirigées bénéficient d'une montée / retombée
        # automatique. Les choix explicites de l'auteur restent prioritaires.
        if getattr(store, "kd_trial_tension_authored", False) or tag == "kami":
            return
        try:
            profile = dialogue_effect_profile(what)
        except Exception:
            profile = "none"
        p = getattr(store, "kd_trial_pressure", 0)
        if "{shout}" in (what or "") or profile == "exclaim_strong":
            p = min(12, p + 4)
        elif profile in ("exclaim_medium", "question_strong"):
            p = min(12, p + 2)
        else:
            p = max(0, p - 1)
        store.kd_trial_pressure = p
        store.kd_trial_tension = 3 if p >= 11 else 2 if p >= 7 else 1 if p >= 3 else 0

    KDTS_SPRITE_BASE = 0.60          # zoom intégré aux images "<perso> <expr>"
    KDTS_BG_ZOOM = 1.75 * 1.0        # décor 1536x1024 -> 2688x1792
    KDTS_BG_Y = -30
    KDTS_BG_PAN = 220                # amplitude du panoramique entre sièges
    KDTS_DEFAULT_FACE = (512, 150)

    # Anneau du Conclave : ordre fixe des sièges (géométrie stable même si
    # des représentants sont absents ou morts).
    KDTS_RING = ("noam", "lysa", "mara", "julian", "iris", "elias", "elen",
                 "kael", "nyra", "ryn", "sael", "tomas", "anya")

    # Rectangle de l'écran géant dans conclave2.png (pixels source).
    KDTS_MONITOR_CENTER = (780, 372)
    KDTS_MONITOR_WIDTH = 840

    # Cadrages : (échelle source, x du visage, y du haut du crâne,
    #             y du pupitre, échelle du pupitre, voisins, décalage y décor)
    KDTS_FRAMES = {
        "medium":   (1.00,  960,  95, 610, 1.00, "both",  0),
        "medium_l": (1.00,  740,  95, 610, 1.00, "right", 0),
        "medium_r": (1.00, 1180,  95, 610, 1.00, "left",  0),
        "close":    (1.34,  960, -10, 770, 1.25, None,    0),
        "low":      (1.10,  960, 135, 560, 1.18, None,  140),
        "dutch":    (1.08,  930,  70, 640, 1.10, "both",  0),
        "impact":   (1.42,  960, -30, 800, 1.30, None,    0),
    }

    # Exposé pour l'auteur : plans forçables par trial_shot().
    KDTS_SHOTS = tuple(KDTS_FRAMES.keys()) + ("trio", "room", "monitor")

    # ---------------------------------------------------------- utilitaires
    def _kdts_enabled():
        return bool(getattr(persistent, "kd_trial_stage", True))

    def _kdts_skip():
        return renpy.is_skipping() or not _kdts_enabled()

    def _kdts_face(tag):
        try:
            return KD_FACE_BOX.get(tag, KDTS_DEFAULT_FACE)
        except Exception:
            return KDTS_DEFAULT_FACE

    def _kdts_has_expression(tag, expr):
        # Une correspondance partielle peut désigner une image simple qui
        # refuse les attributs au rendu (goumi.png ne permet pas « neutre »).
        return bool(tag and expr and renpy.has_image((tag, expr), exact=True))

    def _kdts_has_sprite(tag, expr=None):
        if not tag or tag.startswith("__"):
            return False
        return _kdts_has_expression(tag, expr) or _kdts_has_expression(tag, "neutre")

    def _kdts_expr(tag):
        """Expression de la réplique : attributs du say, puis sprite master, puis mémoire."""
        try:
            attrs = renpy.get_say_attributes() or ()
        except Exception:
            attrs = ()
        for a in attrs:
            if isinstance(a, str) and not a.startswith("-") and _kdts_has_expression(tag, a):
                store.kd_trial_exprs[tag] = a
                return a
        if renpy.showing(tag, layer="master"):
            for a in (renpy.get_attributes(tag, layer="master") or ()):
                if _kdts_has_expression(tag, a):
                    store.kd_trial_exprs[tag] = a
                    return a
        a = store.kd_trial_exprs.get(tag)
        if a and _kdts_has_expression(tag, a):
            return a
        return "neutre"

    def _kdts_sprite(tag, expr, s, dim=0.0, sat=1.0):
        img = ImageReference("%s %s" % (tag, expr))
        if dim:
            return Transform(img, zoom=s / KDTS_SPRITE_BASE,
                             matrixcolor=TintMatrix("#f0f3ff") * BrightnessMatrix(dim) * SaturationMatrix(sat))
        return Transform(img, zoom=s / KDTS_SPRITE_BASE)

    def _kdts_ring_index(tag):
        if tag in KDTS_RING:
            return KDTS_RING.index(tag)
        return len(KDTS_RING) + sorted(store.kd_trial_extra_seats).index(tag) if tag in store.kd_trial_extra_seats else 0

    def _kdts_ring_size():
        return len(KDTS_RING) + len(store.kd_trial_extra_seats)

    def _kdts_view(tag):
        """Vue du décor derrière un siège : (index 1..3, panoramique px)."""
        n = _kdts_ring_size()
        u = (_kdts_ring_index(tag) + 0.5) / float(n)
        view = min(2, int(u * 3))
        sub = u * 3 - view
        return view + 1, int((0.5 - sub) * 2 * KDTS_BG_PAN)

    def _kdts_orbit_dir(prev, tag):
        if prev is None or prev == tag or prev not in KDTS_RING + tuple(store.kd_trial_extra_seats):
            return 1 if renpy.random.random() < 0.5 else -1
        n = _kdts_ring_size()
        delta = (_kdts_ring_index(tag) - _kdts_ring_index(prev)) % n
        return 1 if delta <= n // 2 else -1

    def _kdts_present():
        if store.kd_trial_cast:
            return set(store.kd_trial_cast)
        found = set(store.kd_trial_seen)
        found.update(store.group_members or ())
        found.add("noam")
        return found

    def _kdts_neighbors(tag):
        """Voisins présents les plus proches sur l'anneau (≤ 2 sièges)."""
        if tag not in KDTS_RING:
            return None, None
        present = _kdts_present()
        n = len(KDTS_RING)
        i = KDTS_RING.index(tag)
        left = right = None
        for k in (1, 2):
            c = KDTS_RING[(i - k) % n]
            if left is None and c in present and c != tag and _kdts_has_sprite(c):
                left = c
            c = KDTS_RING[(i + k) % n]
            if right is None and c in present and c != tag and _kdts_has_sprite(c):
                right = c
        if left == right:
            right = None
        return left, right

    def kd_trial_conclave_visible():
        if renpy.get_screen("kami_broadcast_ui") or renpy.get_screen("kd_news_broadcast"):
            return False
        for layer in ("master", "bgcam"):
            if renpy.showing("bg_conclave", layer=layer):
                return True
        if renpy.showing("BG", layer="bgcam") and "conclave" in str(getattr(store, "current_bg_name", "") or ""):
            return True
        return False

    def kd_trial_say_active():
        return kd_trial_live()

    # ---------------------------------------------------------- calque : porte + secousses + roulis
    def _kdts_layer_fx(trans, st, at, kind="none", amp=0.0, dur=0.0, roll=0.0):
        visible = kd_trial_live()
        trans.alpha = 1.0 if visible else 0.0
        trans.xpos = 0.5
        trans.ypos = 0.5
        trans.xanchor = 0.5
        trans.yanchor = 0.5
        xo = yo = 0.0
        z = 1.0
        live = st < dur and visible
        if live:
            k = 1.0 - st / dur
            if kind in ("shake", "impact"):
                xo = _kdts_math.sin(st * 97.0) * amp * k
                yo = _kdts_math.sin(st * 131.0) * amp * 0.65 * k
            if kind == "impact":
                z += 0.10 * k * k
            elif kind == "punch":
                z += 0.07 * k * k
        z += 2.0 * max(abs(xo) / config.screen_width, abs(yo) / config.screen_height)
        if roll:
            trans.rotate = roll
            trans.rotate_pad = False
            z *= 1.13
        else:
            trans.rotate = None
        trans.xoffset = int(xo)
        trans.yoffset = int(yo)
        trans.zoom = z
        return 0.0 if live else 0.08

    def _kdts_set_layer(kind="none", amp=0.0, dur=0.0):
        if _kdts_skip():
            kind, amp, dur = "none", 0.0, 0.0
        fn = _kdts_partial(_kdts_layer_fx, kind=kind, amp=amp, dur=dur, roll=store.kd_trial_roll)
        renpy.show_layer_at([Transform(function=fn)], layer="kdtrial")

    # ---------------------------------------------------------- éléments du plateau
    def _kdts_hud_gate(trans, st, at):
        trans.alpha = 1.0 if kd_trial_live() else 0.0
        return .08

    def _kdts_prepare_hud():
        renpy.scene(layer="kdtrialhud")
        renpy.show_layer_at([Transform(function=_kdts_hud_gate)], layer="kdtrialhud")

    def _kdts_show(name, what, at, z):
        layer = "kdtrialhud" if name in ("kdt_card", "kdt_emblem") else "kdtrial"
        renpy.show(name, what=what, at_list=at, layer=layer, zorder=z)

    def _kdts_hide(*names):
        for n in names:
            # Anciennes sauvegardes : la carte pouvait être sur kdtrial.
            for layer in ("kdtrial", "kdtrialhud") if n in ("kdt_card", "kdt_emblem") else ("kdtrial",):
                if renpy.showing(n, layer=layer):
                    renpy.hide(n, layer=layer)

    def _kdts_motion(whip, d, skip, axis="x"):
        """Paramètres d'entrée d'un plan : (t, facteur d'offset, flou initial)."""
        if skip:
            return 0.0, 0.0, 0.0
        if whip:
            art = _kdts_art()
            return .34, float(d) * art[7], art[8]
        return .16, 0.0, 0.0

    def _kdts_bg(view, pan, whip, d, skip, zoom=KDTS_BG_ZOOM, y=KDTS_BG_Y, drift=10.0, vertical=False):
        path = KDTS_DIR + "bg_conclave%d.png" % view
        child = Transform(path, zoom=zoom) if renpy.loadable(path) else Transform("bg_conclave", zoom=zoom * 0.8)
        t, k, b = _kdts_motion(whip, d, skip)
        xo0 = 0 if vertical else int(170 * k)
        yo0 = int(220 * abs(k)) if vertical else 0
        _kdts_show("kdt_bg", child, [kdt_cam(960 + pan, 540 + y, 0.5, 0.5, 1.0,
                   xo0, yo0, 1.0 + 0.08 * abs(k), 22.0 * b, 0.0, t,
                   int(-d * 26), 0, 0.022, drift)], 0)

    def _kdts_bands(d, whip, skip, y_center=420):
        t, k, b = _kdts_motion(whip, d, skip)
        r = renpy.random
        # Trois tuiles : la fenêtre de 5070 px reste couverte pendant tout le défilement.
        tile = Fixed(Image(KDTS_DIR + "type_band.png"),
                     Transform(KDTS_DIR + "type_band.png", xpos=2535),
                     Transform(KDTS_DIR + "type_band.png", xpos=5070),
                     xysize=(5070, 220))
        art = _kdts_art()
        specs = ((y_center - 150 + r.randint(-25, 25), r.uniform(-10, -5), .85*art[5], 1),
                 (y_center + 140 + r.randint(-25, 25), r.uniform(3, 8), .45*art[5], -1))
        for i, (y, ang, al, direction) in enumerate(specs):
            color = art[0] if i == 0 else art[1]
            band = Transform(At(tile, kdt_scroll(2535, art[6] + 6*i, direction * (1 if d >= 0 else -1))),
                             rotate=ang, alpha=al, matrixcolor=_kdts_grade(color))
            _kdts_show("kdt_band%d" % i, band,
                       [kdt_cam(960, y, 0.5, 0.5, 1.0, int(520 * k), 0, 1.0, 10.0 * b, 0.0, t,
                                int(-d * 40), 0, 0.0, 10.0)], 2 + i)

    def _kdts_podium(x, y, scale, whip, d, skip, vertical=False):
        t, k, b = _kdts_motion(whip, d, skip)
        # Le mobilier courbe, ses textures et ses animations sont intacts.
        _kdts_show("kdt_podium", Transform(KDTS_DIR + "podium.png", matrixcolor=TintMatrix("#e0efff")),
                   [kdt_cam(x, y, 0.5, 0.0, scale,
                            0 if vertical else int(1100 * k), int(260 * abs(k)) if vertical else 0,
                            1.0, 14.0 * b, 0.0, t, int(-d * 40), 0, 0.0, 10.0)], 20)

    def _kdts_actor(name, tag, expr, s, fx, top, z, whip, d, skip, dim=0.0, blur=0.0, push=0.028, par=620, dz=None):
        cx, ctop = _kdts_face(tag)
        child = _kdts_sprite(tag, expr, s, dim=dim, sat=.94 if dim else 1.0)
        t, k, b = _kdts_motion(whip, d, skip)
        _kdts_show(name, child,
                   [kdt_cam(int(fx), int(top), int(cx * s), int(ctop * s), 1.0,
                            int(par * k), 0, 1.0 + (0.0 if whip else -0.025), 12.0 * b, blur, t,
                            int(-d * 18), 0, push if dz is None else dz, 9.0)], z)

    def _kdts_chroma(tag, expr, s, fx, top):
        cx, ctop = _kdts_face(tag)
        for name, tint, dx in (("kdt_chroma_r", "#ff2e8a", 26), ("kdt_chroma_c", "#5cd3ff", -26)):
            ghost = Transform(ImageReference("%s %s" % (tag, expr)), zoom=s / KDTS_SPRITE_BASE,
                              matrixcolor=TintMatrix(tint), blend="add")
            _kdts_show(name, ghost, [kdt_cam(int(fx), int(top), int(cx * s), int(ctop * s), 1.0),
                                     kdt_ghost(dx)], 9)

    def _kdts_card(tag, expr, kami=False):
        color = kd_char_color(tag)
        inner = [Transform(KDTS_DIR + "card_base.png", matrixcolor=TintMatrix("#a9d8ff"))]
        if kami:
            pose = KAMI_DIFFUSION_DIR + kami_diffusion_normalize(store.kd_trial_kami_expr) + ".png"
            if not renpy.loadable(pose):
                pose = KAMI_DIFFUSION_DIR + "professeur.png"
            if renpy.loadable(pose):
                inner.append(Transform(pose, zoom=0.62, xpos=210 - int(780 * 0.62), ypos=150 - int(330 * 0.62)))
        elif _kdts_has_expression(tag, expr):
            cx, ctop = _kdts_face(tag)
            fs = 1.05
            inner.append(Transform(ImageReference("%s %s" % (tag, expr)), zoom=fs / KDTS_SPRITE_BASE,
                                   xpos=230 - int(cx * fs), ypos=62 - int(ctop * fs)))
        inner.append(Transform(KDTS_DIR + "card_shade.png", matrixcolor=TintMatrix("#b2dcff")))
        face = AlphaMask(Fixed(*inner, xysize=(420, 620)), Image(KDTS_DIR + "card_mask.png"))
        frame = Transform(KDTS_DIR + "card_frame.png", matrixcolor=TintMatrix(color), xpos=-40, ypos=-40)
        name = kd_display_name(tag) or ""
        name = name.replace("{", "{{")
        if name and name[0].isalpha():
            label = "{size=+56}{color=%s}%s{/color}{/size}%s" % (color, name[0].upper(), name[1:].upper())
        else:
            label = name.upper()
        text = Text(label, font="fonts/Rajdhani-SemiBold.ttf", size=60, color="#ffffff", kerning=3,
                    outlines=[(3, "#05030a", 0, 0)], xpos=52, ypos=455, substitute=False)
        return Fixed(face, frame, text, xysize=(420, 620))

    def _kdts_show_card(tag, expr, kami=False, skip=False):
        # Même carte, initiale et diagonale, 16 % plus compacte.
        # Ne rejouer son entrée que si le locuteur change.
        animate = store.kd_trial_card_tag != tag
        card = Transform(_kdts_card(tag, expr, kami), zoom=.84)
        _kdts_show("kdt_card", card, [kdt_card_in(0.0 if skip or not animate else .24)], 50)
        store.kd_trial_card_tag = tag
        store.kd_trial_card_expr = store.kd_trial_kami_expr if kami else expr

    def _kdts_hide_card():
        _kdts_hide("kdt_card")
        store.kd_trial_card_tag = None
        store.kd_trial_card_expr = None

    def _kdts_overlays(skip, previous=None):
        """Même habillage, variation de la lumière plutôt que suppression."""
        art = _kdts_art()
        old = KDTS_ART_PROFILES.get(previous, art)
        duration = 0.0 if skip or previous is None else .30
        halo = At(Transform(KDTS_DIR + "light_leaks.png", blend="add"),
                  kdt_art_fade(old[1], art[1], old[4], art[4], duration))
        _kdts_show("kdt_leaks", halo, [], 1)
        _kdts_show("kdt_vignette", Image(KDTS_DIR + "vignette.png"), [], 30)
        for i, name in enumerate(("a", "b")):
            frame = At(Image(KDTS_DIR + "frame_" + name + ".png"),
                       kdt_art_fade(old[i], art[i], old[2+i], art[2+i], duration))
            _kdts_show("kdt_frame_" + name, frame, [kdt_frame_breathe(i*3.2)], 31+i)
        # L'emblème garde son animation d'entrée, sans la rejouer à
        # chaque changement de couleur du plateau.
        if previous is None:
            emblem = Fixed(Transform(KDTS_DIR + "emblem.png", zoom=.42,
                                     matrixcolor=_kdts_grade("#81d9ff")),
                           Text(_("SÉANCE DU CONCLAVE"), font="fonts/Rajdhani-SemiBold.ttf", size=30,
                                color="#81d9ff", kerning=4,
                                outlines=[(2, "#05030a", 0, 0)], xpos=132, ypos=26),
                           xysize=(620,90))
            _kdts_show("kdt_emblem", emblem, [kdt_emblem_in], 51)

    def _kdts_sync_art(tag=None):
        target = 4 if tag == "kami" else _kdts_level()
        previous = getattr(store, "kd_trial_art_level", 0)
        if target != previous:
            store.kd_trial_art_level = target
            _kdts_overlays(_kdts_skip(), previous=previous)

    def _kdts_clear_legacy_mobilier():
        # Les sauvegardes et Shift+R peuvent conserver les displayables
        # de la refonte annulée, même après suppression de leurs assets.
        # Ne toucher ni au pupitre courbe actuel, ni aux personnages.
        for tag in tuple(renpy.get_showing_tags(layer="kdtrial")):
            if tag in ("kdt_podium_l", "kdt_podium_r", "kdt_monitor_frame") or tag.startswith(("kdt_room_actor", "kdt_room_desk", "kdt_room_id")):
                renpy.hide(tag, layer="kdtrial")

    def _kdts_after_load():
        if getattr(store, "kd_trial_active", False):
            _kdts_clear_legacy_mobilier()

    if hasattr(config, "after_load_callbacks"):
        config.after_load_callbacks.append(_kdts_after_load)

    def _kdts_migrate_art():
        # Nettoyer aussi les parties déjà marquées comme migrées : les
        # anciens pupitres latéraux peuvent survivre à plusieurs répliques.
        _kdts_clear_legacy_mobilier()
        if getattr(store, "kd_trial_art_revision", 0) == KDTS_ART_REVISION:
            return
        store.kd_trial_art_revision = KDTS_ART_REVISION
        _kdts_hide("kdt_card", "kdt_emblem")
        store.kd_trial_card_tag = None
        store.kd_trial_card_expr = None
        _kdts_prepare_hud()
        _kdts_overlays(_kdts_skip())

    def _kdts_clear_actors():
        _kdts_hide("kdt_actor", "kdt_nb_l", "kdt_nb_r", "kdt_trio_l", "kdt_trio_r",
                   "kdt_chroma_r", "kdt_chroma_c", "kdt_kami", "kdt_kami_glow", "kdt_scan", "kdt_burst")

    def _kdts_whip_fx(d, vertical=False):
        if vertical:
            _kdts_show("kdt_whip", Transform(KDTS_DIR + "whip.png", rotate=90, alpha=.9, matrixcolor=_kdts_grade(_kdts_art()[0])), [kdt_whip_v(d, _kdts_art()[5])], 40)
        else:
            _kdts_show("kdt_whip", Transform(KDTS_DIR + "whip.png", matrixcolor=_kdts_grade(_kdts_art()[0])), [kdt_whip(d, _kdts_art()[5])], 40)

    # ---------------------------------------------------------- plans
    def _kdts_shot_actor(tag, expr, kind, whip, d, skip, fx_profile):
        s, fx, top, py, ps, nb, bgy = KDTS_FRAMES[kind]
        # Le locuteur conserve son axe d'une expression à la suivante.
        jitter = 0
        fx += jitter
        view, pan = _kdts_view(tag)
        _kdts_clear_actors()
        _kdts_bg(view, pan, whip, d, skip, y=KDTS_BG_Y + bgy)
        _kdts_bands(d, whip, skip, y_center=380 if kind != "low" else 330)
        if nb:
            left, right = _kdts_neighbors(tag)
            if left and nb in ("both", "left"):
                lx = 210 if nb == "left" else -70
                _kdts_actor("kdt_nb_l", left, _kdts_expr_soft(left), 1.12, lx, 45, 5, whip, d, skip,
                            dim=_kdts_art()[10], blur=1.5, push=0.012, par=900)
            if right and nb in ("both", "right"):
                rx = 1710 if nb == "right" else 1990
                _kdts_actor("kdt_nb_r", right, _kdts_expr_soft(right), 1.12, rx, 45, 6, whip, d, skip,
                            dim=_kdts_art()[10], blur=1.5, push=0.012, par=900)
        push = {"close": 0.05, "low": 0.035, "impact": 0.02}.get(kind, 0.028)
        _kdts_actor("kdt_actor", tag, expr, s, fx, top, 10, whip, d, skip, push=push)
        _kdts_podium(fx + 40, py, ps, whip, d, skip)
        if kind == "impact" and not skip:
            _kdts_show("kdt_burst", Image(KDTS_DIR + "burst.png"), [kdt_burst], 8)
            _kdts_chroma(tag, expr, s, fx, top)
            _kdts_show("kdt_flash", Solid("#ffffff"), [kd_flash_once], 60)

    def _kdts_shot_trio(tag, expr, whip, d, skip):
        left, right = _kdts_neighbors(tag)
        if not left and not right:
            return _kdts_shot_actor(tag, expr, "medium", whip, d, skip, None)
        view, pan = _kdts_view(tag)
        _kdts_clear_actors()
        _kdts_bg(view, pan, whip, d, skip, zoom=KDTS_BG_ZOOM * 0.92)
        _kdts_bands(d, whip, skip, y_center=420)
        if left:
            _kdts_actor("kdt_trio_l", left, _kdts_expr_soft(left), 0.70, 480, 240, 6, whip, d, skip,
                        dim=_kdts_art()[10], push=0.015, par=700)
        if right:
            _kdts_actor("kdt_trio_r", right, _kdts_expr_soft(right), 0.70, 1440, 240, 7, whip, d, skip,
                        dim=_kdts_art()[10], push=0.015, par=700)
        _kdts_actor("kdt_actor", tag, expr, 0.76, 960, 215, 10, whip, d, skip, push=0.018)
        _kdts_podium(960, 650, 0.95, whip, d, skip)

    def _kdts_shot_room(whip, d, skip, drift=14.0):
        _kdts_clear_actors()
        _kdts_hide("kdt_podium", "kdt_band0", "kdt_band1")
        view = 2
        t, k, b = _kdts_motion(whip, d, skip)
        child = Transform(KDTS_DIR + "bg_conclave%d.png" % view, zoom=1.32)
        _kdts_show("kdt_bg", child, [kdt_cam(960, 540, 0.5, 0.5, 1.0, int(170 * k), 0, 1.06, 16.0 * b, 0.0,
                                             t, int(-d * 160), 0, 0.03, drift)], 0)
        _kdts_hide_card()

    def _kdts_shot_monitor(whip, d, skip):
        _kdts_clear_actors()
        _kdts_hide("kdt_podium", "kdt_band0", "kdt_band1")
        expr = kami_diffusion_normalize(store.kd_trial_kami_expr)
        zb = 1500.0 / KDTS_MONITOR_WIDTH
        mx, my = KDTS_MONITOR_CENTER
        t, k, b = _kdts_motion(whip, d, skip)
        vk = abs(k)
        bg = Transform(KDTS_DIR + "bg_conclave2.png", zoom=zb)
        _kdts_show("kdt_bg", bg, [kdt_cam(960, 455, int(mx * zb), int(my * zb), 1.0,
                                          0, int(320 * vk), 1.0 + 0.06 * vk, 18.0 * b, 0.0, t, 0, 0, 0.03, 10.0)], 0)
        screen_img = ImageReference("bg_diffusion_" + expr)
        _kdts_show("kdt_kami_glow", Transform(screen_img, zoom=0.80, blur=28, alpha=0.55, blend="add"),
                   [kdt_cam(960, 455, 0.5, 0.5, 1.04, 0, int(320 * vk), 1.10, 0.0, 0.0, t, 0, 0, 0.03, 10.0)], 4)
        _kdts_show("kdt_kami", Transform(screen_img, zoom=0.80),
                   [kdt_cam(960, 455, 0.5, 0.5, 1.0, 0, int(320 * vk), 1.06, 10.0 * b, 0.0, t, 0, 0, 0.03, 10.0)], 10)
        _kdts_show("kdt_scan", Transform(KDTS_DIR + "scanlines.png", zoom=0.80, alpha=0.5),
                   [kdt_cam(960, 455, 0.5, 0.5, 1.0, 0, int(320 * vk), 1.06, 0.0, 0.0, t, 0, 0, 0.03, 10.0)], 11)
        if store.kd_trial_card_tag != "kami" or getattr(store, "kd_trial_card_expr", None) != store.kd_trial_kami_expr:
            _kdts_show_card("kami", None, kami=True, skip=skip)

    def _kdts_expr_soft(tag):
        """Expression d'écoute d'un voisin (on ne fige pas un cri sur un figurant)."""
        e = store.kd_trial_exprs.get(tag, "neutre")
        if e in ("colere", "colere_noire", "colere2", "rire", "rire_profond") or not _kdts_has_expression(tag, e):
            e = "neutre"
        return e

    # ---------------------------------------------------------- choix du plan
    # Les types de plan restent tous disponibles. Les signatures sont des
    # préférences de cadrage, jamais des contraintes sur un plan manuel.
    KDTS_SIGNATURES = {
        "julian": "low", "nyra": "medium", "noam": "close",
        "ryn": "dutch", "mara": "close", "iris": "close",
        "elen": "trio", "tomas": "medium", "elias": "medium_l",
        "lysa": "medium_r", "sael": "trio", "kael": "medium",
    }

    def _kdts_pick(tag, what, changed):
        forced = store.kd_trial_next_shot
        if forced:
            kind, target = forced
            if target in (None, tag):
                store.kd_trial_next_shot = None
                return kind
        try:
            profile = dialogue_effect_profile(what)
        except Exception:
            profile = "none"
        level = _kdts_level()
        last = store.kd_trial_last_shot
        count = getattr(store, "kd_trial_line_count", 0)
        last_impact = getattr(store, "kd_trial_last_impact", -100)
        strong = "{shout}" in (what or "") or profile == "exclaim_strong"
        if strong and count-last_impact >= 8:
            return "impact"
        if not changed and last in KDTS_FRAMES and last not in ("impact", "dutch"):
            if getattr(store, "kd_trial_shot_age", 0) < 3 and not strong:
                return last
        if profile == "exclaim_medium" or strong:
            return "close"
        if profile == "question_strong" and level >= 2:
            return "dutch" if tag == "ryn" and last != "dutch" else "medium_r"
        if profile == "suspense" and not changed:
            return "close"
        # Variété maintenue, mais les contre-plongées et plans inclinés
        # deviennent moins fréquents pendant une conversation tranquille.
        r = renpy.random.random()
        signature = KDTS_SIGNATURES.get(tag, "medium")
        if changed and r < .18 and (signature != "dutch" or level >= 2):
            return signature
        if r < .48:
            return "medium"
        if r < .72:
            return "medium_l" if _kdts_ring_index(tag) % 2 else "medium_r"
        if r < .86:
            return "trio"
        if r < .94:
            return "close"
        if r < .98 or level < 2:
            return "low"
        return "dutch"

    # ---------------------------------------------------------- moteur
    def kd_trial_on_line(tag, what=""):
        """Appelé par les callbacks de personnages. True = plan géré ici."""
        if not getattr(store, "kd_trial_active", False):
            return False
        if getattr(store, "current_day", None) != getattr(store, "kd_trial_day", None):
            trial_end()
            return False
        if not _kdts_enabled() or not kd_trial_conclave_visible():
            return False
        skip = _kdts_skip()
        _kdts_migrate_art()
        if tag == "__NARRATOR__":
            return True
        store.kd_trial_line_count = getattr(store, "kd_trial_line_count", 0) + 1
        _kdts_pressure(what, tag)
        _kdts_sync_art(tag)
        prev = store.kd_trial_last_tag
        changed = prev != tag
        d = _kdts_orbit_dir(prev, tag)
        whip = changed and prev is not None and not skip
        if tag != "kami" and tag not in KDTS_RING and _kdts_has_sprite(tag) and tag not in store.kd_trial_extra_seats:
            store.kd_trial_extra_seats = list(store.kd_trial_extra_seats) + [tag]
        try:
            profile = dialogue_effect_profile(what)
        except Exception:
            profile = "none"
        if tag == "kami":
            kind = "monitor"
            store.kd_trial_roll = 0.0
            _kdts_shot_monitor(whip, d, skip)
            if whip:
                _kdts_whip_fx(d, vertical=True)
        elif not _kdts_has_sprite(tag):
            kind = "room"
            store.kd_trial_roll = 0.0
            _kdts_shot_room(whip, d, skip)
        else:
            if tag not in store.kd_trial_seen:
                store.kd_trial_seen = list(store.kd_trial_seen) + [tag]
            expr = _kdts_expr(tag)
            kind = _kdts_pick(tag, what, changed)
            if kind not in KDTS_SHOTS:
                kind = "medium"
            if kind == "monitor":
                kind = "medium"
            store.kd_trial_roll = 0.0 if skip else (d*_kdts_art()[9] if kind == "dutch" else store.kd_trial_user_roll)
            if kind == "trio":
                _kdts_shot_trio(tag, expr, whip, d, skip)
            elif kind == "room":
                _kdts_shot_room(whip, d, skip)
            else:
                _kdts_shot_actor(tag, expr, kind, whip, d, skip, profile)
            if kind != "room" and (changed or store.kd_trial_card_tag != tag or getattr(store, "kd_trial_card_expr", None) != expr or kind == "impact"):
                _kdts_show_card(tag, expr, skip=skip)
            if whip:
                _kdts_whip_fx(d)
        # Secousse / coup de zoom du calque.
        if kind == "impact":
            store.kd_trial_last_impact = store.kd_trial_line_count
            _kdts_set_layer("impact", 18.0, .42)
        elif profile == "exclaim_medium" and _kdts_level() >= 1:
            _kdts_set_layer("shake", 4.0 + 1.3*_kdts_level(), .26)
        elif store.kd_trial_pending_punch:
            _kdts_set_layer("punch", 0.0, 0.22)
        else:
            _kdts_set_layer()
        store.kd_trial_pending_punch = False
        store.kd_trial_shot_age = getattr(store, "kd_trial_shot_age", 0) + 1 if not changed and kind == store.kd_trial_last_shot else 1
        store.kd_trial_last_tag = tag
        store.kd_trial_last_shot = kind
        return True

    # ---------------------------------------------------------- API publique
    def trial_begin(cast=None, establish=True, expressions=None):
        """Active le plateau ; cast = tags présents, expressions = poses initiales."""
        if not _kdts_enabled():
            return
        store.kd_trial_active = True
        store.kd_trial_art_revision = KDTS_ART_REVISION
        store.kd_trial_tension = 0
        store.kd_trial_tension_authored = False
        store.kd_trial_pressure = 0
        store.kd_trial_art_level = 0
        store.kd_trial_line_count = 0
        store.kd_trial_last_impact = -100
        store.kd_trial_shot_age = 0
        store.kd_trial_card_expr = None
        store.kd_trial_day = getattr(store, "current_day", None)
        store.kd_trial_cast = list(dict.fromkeys(cast)) if cast else []
        store.kd_trial_exprs = dict(expressions or {})
        store.kd_trial_kami_expr = "professeur"
        store.kd_trial_seen = []
        store.kd_trial_extra_seats = []
        store.kd_trial_last_tag = None
        store.kd_trial_last_shot = None
        store.kd_trial_next_shot = None
        store.kd_trial_card_tag = None
        store.kd_trial_roll = 0.0
        store.kd_trial_user_roll = 0.0
        store.kd_trial_pending_punch = False
        renpy.scene(layer="kdtrial")
        _kdts_prepare_hud()
        renpy.start_predict(KDTS_DIR + "*.png")
        skip = _kdts_skip()
        _kdts_overlays(skip)
        if establish:
            _kdts_shot_room(False, 1, skip, drift=16.0)
        _kdts_set_layer()

    def trial_session_resume(cast=None):
        """Entrée/reprise explicite d'une séance, y compris depuis la roadmap.
        Ne change pas le décor, les choix, ni le résultat d'un minijeu."""
        if not _kdts_enabled():
            return
        same_day = getattr(store, "kd_trial_day", None) == getattr(store, "current_day", None)
        previous = dict(getattr(store, "kd_trial_exprs", {}) or {}) if same_day else {}
        members = list(cast) if cast is not None else (list(getattr(store, "kd_trial_cast", []) or []) if same_day else [])
        if getattr(store, "kd_trial_active", False) and same_day:
            if cast is not None:
                store.kd_trial_cast = members
            return
        previous_tag = getattr(store, "kd_trial_last_tag", None) if same_day else None
        trial_begin(cast=members, establish=True, expressions={tag: expr for tag, expr in previous.items() if not members or tag in members})
        if kd_trial_live() and previous_tag in members and _kdts_has_sprite(previous_tag):
            trial_view("medium", previous_tag)

    def trial_session_group(members, *args, **kwargs):
        """Conserve la mise en scène historique comme secours, synchronise
        les expressions sans confondre un sous-plan avec le casting réel."""
        showGroup(members, *args, **kwargs)
        if not kd_trial_live():
            return
        for member in members:
            tag, expr = member[:2]
            if _kdts_has_expression(tag, expr):
                store.kd_trial_exprs[tag] = expr
        # Dès la composition initiale, ne pas laisser une salle vide ou
        # l'écran de Kami pendant une narration sur les représentants.
        if store.kd_trial_last_tag in (None, "kami"):
            present = _kdts_present()
            anchor = "noam" if "noam" in present and _kdts_has_sprite("noam") else next((a for a in store.kd_trial_cast if _kdts_has_sprite(a)), None)
            if anchor:
                trial_view("trio", anchor)

    def trial_session_shot(kind, target=None, *args, **kwargs):
        """Adapte les indications de caméra anciennes au plateau actif."""
        if not kd_trial_live():
            return kd_direct.shot(kind, target, *args, **kwargs)
        tag = target if isinstance(target, str) else None
        # Un plan large ancien est un rappel du contexte, pas une salle vide.
        if kind in ("wide", "retreat"):
            trial_shot("trio")
        elif tag and kind == "reaction":
            trial_view("close", tag)
        elif tag and kind in ("close", "isolate"):
            trial_shot("close", tag)
        elif tag and kind in ("medium", "field", "reverse"):
            trial_shot("medium", tag)
        elif kind in KDTS_SHOTS and kind not in ("room", "monitor"):
            trial_shot(kind, tag)

    def trial_session_two_shot(first, second, *args, **kwargs):
        if not kd_trial_live():
            return kd_direct.two_shot(first, second, *args, **kwargs)
        # Le moteur choisit les voisins d'après les véritables sièges.
        trial_shot("medium")

    def trial_end():
        """Désactive le plateau et rend la main à la mise en scène classique."""
        if not getattr(store, "kd_trial_active", False):
            return
        store.kd_trial_active = False
        store.kd_trial_next_shot = None
        store.kd_trial_card_tag = None
        store.kd_trial_pending_punch = False
        store.kd_trial_roll = 0.0
        store.kd_trial_user_roll = 0.0
        store.kd_trial_tension = 0
        store.kd_trial_tension_authored = False
        store.kd_trial_art_level = 0
        store.kd_trial_card_expr = None
        renpy.scene(layer="kdtrial")
        renpy.scene(layer="kdtrialhud")
        renpy.show_layer_at([], layer="kdtrial")
        renpy.show_layer_at([], layer="kdtrialhud")
        renpy.stop_predict(KDTS_DIR + "*.png")

    def trial_shot(kind, tag=None):
        """Force le plan de la prochaine réplique (de `tag` si précisé)."""
        if kind not in KDTS_SHOTS:
            raise ValueError("Plan de procès inconnu : %r (attendu : %s)" % (kind, ", ".join(KDTS_SHOTS)))
        store.kd_trial_next_shot = (kind, tag)

    def trial_impact(tag=None):
        """Prochaine réplique traitée comme un cri (burst, aberration, secousse)."""
        trial_shot("impact", tag)

    def trial_kami(expression="professeur"):
        """Pose de Kami sur l'écran géant pour ses prochaines répliques."""
        store.kd_trial_kami_expr = kami_diffusion_normalize(expression)

    def trial_view(kind="room", tag=None, expression=None):
        """Plan immédiat sans réplique : regard, silence, réaction."""
        if not kd_trial_live():
            return False
        if kind not in KDTS_SHOTS:
            raise ValueError("Plan de procès inconnu : %r" % kind)
        if kind == "monitor":
            tag = "kami"
        elif kind != "room" and (not tag or not _kdts_has_sprite(tag, expression)):
            return False
        skip = _kdts_skip()
        _kdts_migrate_art()
        _kdts_sync_art(tag)
        prev = store.kd_trial_last_tag
        d = _kdts_orbit_dir(prev, tag) if tag else 1
        whip = bool(tag and prev and prev != tag and not skip)
        store.kd_trial_next_shot = None
        store.kd_trial_roll = -_kdts_art()[9] if kind == "dutch" and not skip else 0.0
        if kind == "room":
            _kdts_shot_room(False, d, skip, drift=12.0)
        elif kind == "monitor":
            if expression:
                trial_kami(expression)
            _kdts_shot_monitor(whip, d, skip)
        else:
            expr = expression if _kdts_has_expression(tag, expression) else _kdts_expr_soft(tag)
            store.kd_trial_exprs[tag] = expr
            if kind == "trio":
                _kdts_shot_trio(tag, expr, whip, d, skip)
            else:
                _kdts_shot_actor(tag, expr, kind, whip, d, skip, None)
        _kdts_hide_card()
        if whip:
            _kdts_whip_fx(d, vertical=(kind == "monitor"))
        if kind == "impact":
            _kdts_set_layer("impact", 18.0, .42)
        else:
            _kdts_set_layer()
        store.kd_trial_last_tag = tag
        store.kd_trial_last_shot = kind
        return True

    def trial_leave(tag, animated=False):
        """Retire un représentant qui quitte réellement son siège."""
        if not getattr(store, "kd_trial_active", False):
            return
        animated_actor = False
        if animated and kd_trial_live() and not _kdts_skip() and store.kd_trial_last_tag == tag:
            kind = store.kd_trial_last_shot
            at_list = renpy.get_at_list("kdt_actor", layer="kdtrial") or []
            if (kind in KDTS_FRAMES or kind == "trio") and at_list and renpy.showing("kdt_actor", layer="kdtrial"):
                expr = _kdts_expr_soft(tag)
                scale = .76 if kind == "trio" else KDTS_FRAMES[kind][0]
                actor = _kdts_sprite(tag, expr, scale)
                _kdts_show("kdt_actor", actor, at_list + [kdt_actor_walk_out], 10)
                _kdts_hide("kdt_chroma_r", "kdt_chroma_c")
                renpy.pause(.25)
                _kdts_hide("kdt_actor")
                animated_actor = True
        if animated and tag in store.group_members:
            # Nettoyer également le sprite de secours sans toucher aux autres.
            state = store.char_state.get(tag, {})
            layer = state.get("layer", "master")
            if renpy.showing(tag, layer=layer):
                renpy.hide(tag, layer=layer)
            states, positions = dict(store.char_state), dict(store.char_pos)
            states.pop(tag, None)
            positions.pop(tag, None)
            store.char_state, store.char_pos = states, positions
            store.group_members = [a for a in store.group_members if a != tag]
        store.kd_trial_cast = [a for a in store.kd_trial_cast if a != tag]
        store.kd_trial_seen = [a for a in store.kd_trial_seen if a != tag]
        if store.kd_trial_last_tag == tag:
            if animated_actor:
                _kdts_hide_card()
                store.kd_trial_last_tag = None
                store.kd_trial_last_shot = None
            else:
                trial_view("room")

    def kd_trial_live():
        return bool(getattr(store, "kd_trial_active", False) and _kdts_enabled() and kd_trial_conclave_visible())

    def _kdts_label_cb(name, abnormal):
        # Ren'Py peut appeler les label_callbacks avant les variables default,
        # notamment dans _errorhandling. Ne jamais masquer l'erreur initiale.
        if not getattr(store, "kd_trial_active", False) or not name:
            return
        if str(name).startswith(KDTS_END_LABEL_PREFIXES):
            trial_end()

    KDTS_END_LABEL_PREFIXES = ("temps_libre", "free_time", "map_")
    if hasattr(config, "label_callbacks"):
        config.label_callbacks.append(_kdts_label_cb)


default persistent.kd_trial_stage = True
default kd_trial_active = False
default kd_trial_art_revision = 0
default kd_trial_art_level = 0
default kd_trial_tension = 0
default kd_trial_tension_authored = False
default kd_trial_pressure = 0
default kd_trial_line_count = 0
default kd_trial_last_impact = -100
default kd_trial_shot_age = 0
default kd_trial_card_expr = None
default kd_trial_day = None
default kd_trial_cast = []
default kd_trial_seen = []
default kd_trial_extra_seats = []
default kd_trial_exprs = {}
default kd_trial_last_tag = None
default kd_trial_last_shot = None
default kd_trial_next_shot = None
default kd_trial_card_tag = None
default kd_trial_roll = 0.0
default kd_trial_user_roll = 0.0
default kd_trial_pending_punch = False
default kd_trial_kami_expr = "professeur"


# ------------------------------------------------------------
# Transforms
# ------------------------------------------------------------

# Caméra d'un élément : entrée (whip / coupe) puis travelling lent.
transform kdt_actor_walk_out:
    subpixel True
    alpha 1.0
    xoffset 0
    easein .25 xoffset 100 alpha 0.0

transform kdt_cam(xp, yp, xa, ya, z, xo0=0, yo0=0, z0=1.0, b0=0.0, b1=0.0, t=0.0, dx=0, dy=0, dz=0.0, drift=10.0):
    subpixel True
    xpos xp
    ypos yp
    xanchor xa
    yanchor ya
    xoffset xo0
    yoffset yo0
    zoom (z * z0)
    blur b0
    easeout_quart t xoffset 0 yoffset 0 zoom z blur b1
    linear drift xoffset dx yoffset dy zoom (z + dz)

transform kdt_scroll(period=2535, speed=30.0, direction=1):
    xoffset (0 if direction > 0 else -period)
    linear speed xoffset (-period if direction > 0 else 0)
    repeat

# ATL interpole les matrices de même structure et l'opacité sans
# modifier les textures ni introduire un écran de transition.
transform kdt_art_fade(old_color, new_color, old_alpha, new_alpha, duration=.30):
    matrixcolor _kdts_grade(old_color)
    alpha old_alpha
    linear duration matrixcolor _kdts_grade(new_color) alpha new_alpha

transform kdt_whip(d=1, strength=1.0):
    xalign 0.5
    yalign 0.5
    xoffset (1500 * d)
    alpha 0.0
    parallel:
        linear 0.34 xoffset (-1500 * d)
    parallel:
        linear 0.07 alpha (.9*strength)
        linear 0.27 alpha 0.0

transform kdt_whip_v(d=1, strength=1.0):
    xalign 0.5
    yalign 0.5
    yoffset 1300
    alpha 0.0
    parallel:
        linear 0.38 yoffset -1300
    parallel:
        linear 0.08 alpha (.85*strength)
        linear 0.30 alpha 0.0

transform kdt_burst:
    xalign 0.5
    yalign 0.5
    alpha 0.0
    zoom 1.35
    parallel:
        easeout 0.22 zoom 1.0
        linear 2.5 zoom 1.06
    parallel:
        linear 0.05 alpha 1.0
        pause 0.45
        linear 0.5 alpha 0.35

transform kdt_ghost(dx=20):
    alpha 0.55
    xoffset dx
    easeout 0.32 xoffset 0 alpha 0.0

transform kdt_card_in(t=0.24):
    xpos 58
    ypos 172
    xoffset (-440 if t > 0 else 0)
    alpha (0.0 if t > 0 else 1.0)
    easeout_quart t xoffset 0 alpha 1.0
    linear 9.0 yoffset -6

transform kdt_emblem_in:
    xpos 70
    ypos 52
    alpha 0.0
    xoffset -60
    easeout 0.4 alpha 1.0 xoffset 0

transform kdt_frame_breathe(delay=0.0):
    xalign 0.5
    yalign 0.5
    alpha 0.75
    pause delay
    block:
        ease 3.2 alpha 1.0 zoom 1.012
        ease 3.2 alpha 0.6 zoom 1.0
        repeat


# ------------------------------------------------------------
# Boîte de dialogue du procès (utilisée par screen say)
# ------------------------------------------------------------
style kd_trial_window is default:
    xfill True
    yalign 1.0
    ysize 330
    background Image("images/trial/say_band.png", xalign=0.5, yalign=1.0)

style kd_trial_what is default:
    font gui.text_font
    size 39
    color "#ffffff"
    outlines [(2, "#05030a", 0, 0)]
    xpos 190
    ypos 148
    xsize 1480
    line_spacing 8

style kd_trial_who is default:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 34
    color "#5cd3ff"
    kerning 3
    xpos 190
    ypos 96


# ------------------------------------------------------------
# Banc d'essai (console : jump kd_trial_demo) — passe en revue tous les plans.
# ------------------------------------------------------------
label kd_trial_demo:
    scene bg_conclave at adaptive_fullscreen
    call trial_intro(subtitle="DEMO") from _call_kd_trial_demo_intro
    "Plan d'ensemble d'ouverture."
    $ trial_tension(0)
    $ trial_shot("medium")
    lysa "Plan medium."
    $ trial_tension(1)
    $ trial_shot("medium_l")
    mara "Plan décalé avec voisin."
    $ trial_shot("close")
    mara "Gros plan, même locuteur."
    $ trial_shot("low")
    kael "Contre-plongée."
    $ trial_shot("trio")
    iris "Trio avec les voisins."
    $ trial_tension(2)
    $ trial_shot("dutch")
    ryn "Plan incliné ?"
    $ trial_tension(3)
    ryn colere "{shout}IMPACT !{/shout}"
    $ trial_kami("taquin")
    kami "Écran géant."
    $ trial_tension(0)
    noam "Retour sur l'anneau : la caméra tourne dans le sens le plus court."
    julian "Coupe automatique."
    nyra "Coupe automatique."
    $ punch_in()
    tomas "Coup de zoom manuel."
    $ trial_end()
    return
