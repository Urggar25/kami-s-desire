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

    KDTS_DIR = "images/trial/"
    KDTS_SPRITE_BASE = 0.60          # zoom intégré aux images "<perso> <expr>"
    KDTS_BG_ZOOM = 1.46              # marge de panoramique, sans surzoom
    KDTS_BG_Y = -30
    KDTS_BG_PAN = 110                # déplacement modéré entre sièges
    KDTS_DIALOGUE_HEIGHT = 280
    KDTS_ART_VERSION = 2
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
        "medium":   (.88,  960,  100, 565, .78, "both", 0),
        "medium_l": (.88,  680,  100, 565, .78, "right", 0),
        "medium_r": (.88, 1240,  100, 565, .78, "left",  0),
        "close":    (1.10, 960,   70, 680, 1.00, None,    0),
        "low":      (.98,  960,  115, 575, .92, None,   45),
        "dutch":    (.98,  960,   95, 610, .90, "both", 0),
        "impact":   (1.18, 960,   55, 705, 1.05, None,    0),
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

    def _kdts_has_sprite(tag, expr=None):
        if not tag or tag.startswith("__"):
            return False
        if expr and renpy.has_image("%s %s" % (tag, expr)):
            return True
        return renpy.has_image("%s neutre" % tag)

    def _kdts_expr(tag):
        """Expression de la réplique : attributs du say, puis sprite master, puis mémoire."""
        try:
            attrs = renpy.get_say_attributes() or ()
        except Exception:
            attrs = ()
        for a in attrs:
            if isinstance(a, str) and not a.startswith("-") and renpy.has_image("%s %s" % (tag, a)):
                store.kd_trial_exprs[tag] = a
                return a
        if renpy.showing(tag, layer="master"):
            for a in (renpy.get_attributes(tag, layer="master") or ()):
                if renpy.has_image("%s %s" % (tag, a)):
                    store.kd_trial_exprs[tag] = a
                    return a
        a = store.kd_trial_exprs.get(tag)
        if a and renpy.has_image("%s %s" % (tag, a)):
            return a
        return "neutre"

    def _kdts_sprite(tag, expr, s, dim=0.0, sat=1.0):
        img = ImageReference("%s %s" % (tag, expr))
        if dim:
            return Transform(img, zoom=s / KDTS_SPRITE_BASE,
                             matrixcolor=BrightnessMatrix(dim) * SaturationMatrix(sat))
        return Transform(img, zoom=s / KDTS_SPRITE_BASE)

    def _kdts_ring():
        # Douze sièges permanents. Anya ne crée un siège supplémentaire que
        # dans les chronologies où elle participe réellement à la séance.
        present = _kdts_present()
        extra = tuple(sorted(getattr(store, "kd_trial_extra_seats", [])))
        return KDTS_RING[:12] + (("anya",) if "anya" in present else ()) + extra

    def _kdts_ring_index(tag):
        ring = _kdts_ring()
        return ring.index(tag) if tag in ring else 0

    def _kdts_ring_size():
        return len(_kdts_ring())

    def _kdts_view(tag):
        """Vue du décor derrière un siège : (index 1..3, panoramique px)."""
        n = _kdts_ring_size()
        u = (_kdts_ring_index(tag) + 0.5) / float(n)
        view = min(2, int(u * 3))
        sub = u * 3 - view
        return view + 1, int((0.5 - sub) * 2 * KDTS_BG_PAN)

    def _kdts_orbit_dir(prev, tag):
        if prev is None or prev == tag or prev not in _kdts_ring() or tag not in _kdts_ring():
            return 1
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

    def _kdts_adjacent(tag):
        ring = _kdts_ring()
        if tag not in ring:
            return None, None
        i = ring.index(tag)
        return ring[(i - 1) % len(ring)], ring[(i + 1) % len(ring)]

    def _kdts_neighbors(tag):
        # Un siège vide reste vide : ne pas rapprocher fictivement les voisins.
        present = _kdts_present()
        return tuple(a if a in present and _kdts_has_sprite(a) else None for a in _kdts_adjacent(tag))

    def _kdts_gap(prev, tag):
        ring = _kdts_ring()
        if prev not in ring or tag not in ring:
            return len(ring)
        delta = abs(ring.index(prev) - ring.index(tag))
        return min(delta, len(ring) - delta)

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
                z += 0.055 * k * k
            elif kind == "punch":
                z += 0.035 * k * k
        z += 2.0 * max(abs(xo) / config.screen_width, abs(yo) / config.screen_height)
        if roll:
            trans.rotate = roll
            trans.rotate_pad = False
            z *= 1.08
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
    def _kdts_show(name, what, at, z):
        renpy.show(name, what=what, at_list=at, layer="kdtrial", zorder=z)

    def _kdts_hide(*names):
        for n in names:
            if renpy.showing(n, layer="kdtrial"):
                renpy.hide(n, layer="kdtrial")

    def _kdts_motion(whip, d, skip, axis="x"):
        # 0 = coupe stable, 1 = mouvement de voisinage, 2 = impact rare.
        if skip or not whip:
            return 0.0, 0.0, 0.0
        if whip == 2:
            return .24, .65 * d, .35
        return .18, .32 * d, 0.0

    def _kdts_bg_path(view):
        # Sources originales, sans étalonnage violet cuit ni flou permanent.
        path = "images/background/scene/conclave%d.png" % view
        return path if renpy.loadable(path) else KDTS_DIR + "bg_conclave%d.png" % view

    def _kdts_bg(view, pan, whip, d, skip, zoom=KDTS_BG_ZOOM, y=KDTS_BG_Y, drift=10.0, vertical=False):
        child = Transform(_kdts_bg_path(view), zoom=zoom,
                          matrixcolor=BrightnessMatrix(-.12) * SaturationMatrix(.90))
        t, k, b = _kdts_motion(whip, d, skip)
        _kdts_show("kdt_bg", child, [kdt_cam(960 + pan, 540 + y, .5, .5, 1.0,
                   0 if vertical else int(90*k), int(100*abs(k)) if vertical else 0,
                   1.0, 6.0*b, 0.0, t)], 0)

    def _kdts_bands(d, whip, skip, y_center=420):
        # Compatibilité avec les anciens appels/sauvegardes. Aucun texte mobile.
        _kdts_hide("kdt_band0", "kdt_band1")

    def kd_trial_terminal(active=False, scale=1.0):
        """Mobilier commun au plateau et à la réfutation ; surface, façade et écran."""
        asset = KDTS_DIR + ("terminal_active.svg" if active else "terminal.svg")
        return Transform(asset, zoom=scale)

    def _kdts_podium(x, y, scale, whip, d, skip, vertical=False, name="kdt_podium", active=True, z=20):
        t, k, b = _kdts_motion(whip, d, skip)
        _kdts_show(name, kd_trial_terminal(active, scale),
                   [kdt_cam(int(x), int(y), .5, 0.0, 1.0,
                            0 if vertical else int(220*k), int(120*abs(k)) if vertical else 0,
                            1.0, 4.0*b, 0.0, t)], z)

    def _kdts_actor(name, tag, expr, s, fx, top, z, whip, d, skip, dim=0.0, blur=0.0, push=0.0, par=180, dz=None):
        cx, ctop = _kdts_face(tag)
        child = _kdts_sprite(tag, expr, s, dim=dim, sat=.96 if dim else 1.0)
        t, k, b = _kdts_motion(whip, d, skip)
        _kdts_show(name, child, [kdt_cam(int(fx), int(top), int(cx*s), int(ctop*s), 1.0,
                    int(min(par, 180)*k), 0, 1.0, 5.0*b, blur, t,
                    0, 0, 0.0, 9.0)], z)

    def _kdts_chroma(tag, expr, s, fx, top):
        cx, ctop = _kdts_face(tag)
        for name, tint, dx in (("kdt_chroma_r", "#ff2e8a", 26), ("kdt_chroma_c", "#5cd3ff", -26)):
            ghost = Transform(ImageReference("%s %s" % (tag, expr)), zoom=s / KDTS_SPRITE_BASE,
                              matrixcolor=TintMatrix(tint), blend="add")
            _kdts_show(name, ghost, [kdt_cam(int(fx), int(top), int(cx * s), int(ctop * s), 1.0),
                                     kdt_ghost(dx)], 9)

    def _kdts_show_card(tag, expr, kami=False, skip=False):
        # L'identification du locuteur appartient exclusivement au screen say.
        # Aucun portrait géant sur le calque caméra (compatibilité anciennes saves).
        _kdts_hide("kdt_card")
        store.kd_trial_card_tag = tag

    def _kdts_hide_card():
        _kdts_hide("kdt_card")
        store.kd_trial_card_tag = None

    def _kdts_overlays(skip):
        # Le décor et les visages portent la scène, sans cadres néon ni grille.
        _kdts_hide("kdt_leaks", "kdt_vignette", "kdt_frame_a", "kdt_frame_b",
                   "kdt_emblem", "kdt_band0", "kdt_band1", "kdt_card")

    def _kdts_clear_actors():
        _kdts_hide("kdt_actor", "kdt_nb_l", "kdt_nb_r", "kdt_trio_l", "kdt_trio_r",
                   "kdt_chroma_r", "kdt_chroma_c", "kdt_kami", "kdt_kami_glow",
                   "kdt_monitor_frame", "kdt_scan", "kdt_burst", "kdt_flash", "kdt_whip",
                   "kdt_podium", "kdt_podium_l", "kdt_podium_r")
        for name in renpy.get_showing_tags(layer="kdtrial"):
            if name.startswith(("kdt_room_actor", "kdt_room_desk", "kdt_room_id")):
                renpy.hide(name, layer="kdtrial")

    def _kdts_whip_fx(d, vertical=False):
        if vertical:
            _kdts_show("kdt_whip", Transform(KDTS_DIR + "whip.png", rotate=90, alpha=.28), [kdt_whip_v(d)], 40)
        else:
            _kdts_show("kdt_whip", Transform(KDTS_DIR + "whip.png", alpha=.28), [kdt_whip(d)], 40)

    # ---------------------------------------------------------- plans
    def _kdts_shot_actor(tag, expr, kind, whip, d, skip, fx_profile):
        s, fx, top, py, ps, nb, bgy = KDTS_FRAMES[kind]
        view, pan = _kdts_view(tag)
        _kdts_clear_actors()
        _kdts_bg(view, pan, whip, d, skip, y=KDTS_BG_Y + bgy)
        if nb:
            left, right = _kdts_neighbors(tag)
            if nb in ("both", "left"):
                lx = fx - 640
                if left:
                    _kdts_actor("kdt_nb_l", left, _kdts_expr_soft(left), .77, lx, 145, 5, whip, d, skip, dim=-.12)
                _kdts_podium(lx, 575, .62, whip, d, skip, name="kdt_podium_l", active=False, z=7)
            if nb in ("both", "right"):
                rx = fx + 640
                if right:
                    _kdts_actor("kdt_nb_r", right, _kdts_expr_soft(right), .77, rx, 145, 6, whip, d, skip, dim=-.12)
                _kdts_podium(rx, 575, .62, whip, d, skip, name="kdt_podium_r", active=False, z=7)
        _kdts_actor("kdt_actor", tag, expr, s, fx, top, 10, whip, d, skip)
        _kdts_podium(fx, py, ps, whip, d, skip)
        if kind == "impact" and not skip:
            _kdts_show("kdt_burst", Transform(KDTS_DIR + "burst.png", alpha=.28), [kdt_burst], 8)
            _kdts_chroma(tag, expr, s, fx, top)
            # Un flash bref, moins violent et réservé à la rupture.
            _kdts_show("kdt_flash", Solid("#ffffff"), [kdt_impact_flash], 60)

    def _kdts_shot_trio(tag, expr, whip, d, skip):
        left, right = _kdts_neighbors(tag)
        view, pan = _kdts_view(tag)
        _kdts_clear_actors()
        _kdts_bg(view, pan, whip, d, skip)
        if left:
            _kdts_actor("kdt_trio_l", left, _kdts_expr_soft(left), .64, 340, 175, 6, whip, d, skip, dim=-.10)
        if right:
            _kdts_actor("kdt_trio_r", right, _kdts_expr_soft(right), .64, 1580, 175, 6, whip, d, skip, dim=-.10)
        _kdts_podium(340, 550, .66, whip, d, skip, name="kdt_podium_l", active=False, z=8)
        _kdts_podium(1580, 550, .66, whip, d, skip, name="kdt_podium_r", active=False, z=8)
        _kdts_actor("kdt_actor", tag, expr, .75, 960, 145, 10, whip, d, skip)
        _kdts_podium(960, 560, .76, whip, d, skip)

    def _kdts_room_layout():
        # Vue de situation 2.5D : deux arcs projetés de l'anneau, dans
        # l'ordre horaire. Les sièges vides ne sont pas redistribués.
        ring = _kdts_ring()
        half = (len(ring) + 1) // 2
        for i, tag in enumerate(ring):
            near = i >= half
            count = len(ring) - half if near else half
            j = len(ring) - 1 - i if near else i
            u = (j + .5) / float(max(1, count))
            x = int(80 + 1760*u)
            bow = int(42 * (1.0 - (2*u-1.0)**2))
            top = 365 + bow if near else 135 - bow
            yield i, tag, x, top, (.34 if near else .30), (635 + bow if near else 355 - bow), (.35 if near else .32), (20 if near else 0)

    def _kdts_shot_room(whip, d, skip, drift=14.0):
        _kdts_clear_actors()
        _kdts_bg(2, 0, False, d, True, zoom=1.28, y=0)
        # Hors J15, trial_intro peut précéder showGroup : ne pas inventer
        # une assemblée vide tant que le casting n'est pas renseigné.
        if not (store.kd_trial_cast or store.group_members or store.kd_trial_seen):
            _kdts_hide_card()
            return
        present = _kdts_present()
        for i, tag, x, top, scale, desk_y, desk_scale, depth in _kdts_room_layout():
            occupied = tag in present and _kdts_has_sprite(tag)
            if occupied:
                _kdts_actor("kdt_room_actor%d" % i, tag, _kdts_expr_soft(tag), scale,
                            x, top, 4+depth, False, d, True)
            _kdts_podium(x, desk_y, desk_scale, False, d, True,
                         name="kdt_room_desk%d" % i, active=False, z=8+depth)
            label = (kd_display_name(tag) or "").upper() if occupied else "—"
            _kdts_show("kdt_room_id%d" % i,
                       Text(("%02d  ·  " % (i+1)) + label, font="fonts/Rajdhani-SemiBold.ttf",
                            size=23, color="#c9e4ed" if occupied else "#71838d", substitute=False),
                       [kdt_cam(x, desk_y+int(145*desk_scale), .5, 0.0, 1.0)], 9+depth)
        _kdts_hide_card()

    def _kdts_shot_monitor(whip, d, skip):
        _kdts_clear_actors()
        expr = kami_diffusion_normalize(store.kd_trial_kami_expr)
        zb = 1.54
        mx, my = KDTS_MONITOR_CENTER
        bg = Transform(_kdts_bg_path(2), zoom=zb,
                       matrixcolor=BrightnessMatrix(-.18) * SaturationMatrix(.82))
        _kdts_show("kdt_bg", bg, [kdt_cam(960, 423, int(mx*zb), int(my*zb), 1.0)], 0)
        # L'écran et sa bordure partagent exactement le même centre.
        _kdts_show("kdt_monitor_frame", Image(KDTS_DIR + "monitor_frame.svg"),
                   [kdt_cam(960, 423, .5, .5, 1.0)], 4)
        screen_img = Transform(ImageReference("bg_diffusion_" + expr), xysize=(1200,675),
                               matrixcolor=SaturationMatrix(.72) * BrightnessMatrix(-.06))
        _kdts_show("kdt_kami", screen_img, [kdt_cam(960, 423, .5, .5, 1.0)], 10)
        _kdts_show("kdt_scan", Transform(KDTS_DIR + "scanlines.png", xysize=(1200,675), alpha=.15),
                   [kdt_cam(960, 423, .5, .5, 1.0)], 11)
        _kdts_show_card("kami", None, kami=True, skip=skip)

    def kd_trial_refutation_scene(tag, expr):
        """Composition du même plateau pour la réfutation, sans modifier la caméra narrative."""
        view, pan = _kdts_view(tag)
        bg = Transform(_kdts_bg_path(view), zoom=KDTS_BG_ZOOM,
                       matrixcolor=BrightnessMatrix(-.20)*SaturationMatrix(.85),
                       xalign=.5, yalign=.5, xoffset=pan)
        cx, top = _kdts_face(tag)
        s = .80
        actor = Transform(_kdts_sprite(tag, expr, s), xpos=1480-int(cx*s), ypos=250-int(top*s))
        desk = Transform(kd_trial_terminal(True, .78), xpos=1480-int(900*.78/2), ypos=695)
        return Fixed(bg, actor, desk, xysize=(1920,1080))

    def _kdts_expr_soft(tag):
        """Expression d'écoute d'un voisin (on ne fige pas un cri sur un figurant)."""
        e = store.kd_trial_exprs.get(tag, "neutre")
        if e in ("colere", "colere_noire", "colere2", "rire", "rire_profond") or not renpy.has_image("%s %s" % (tag, e)):
            e = "neutre"
        return e

    # ---------------------------------------------------------- choix du plan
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
        raw = what or ""
        last = store.kd_trial_last_shot
        line = getattr(store, "kd_trial_line_count", 0)
        last_impact = getattr(store, "kd_trial_last_impact", -100)
        if ("{shout}" in raw or profile == "exclaim_strong") and line-last_impact >= 8:
            return "impact"
        if not changed and last in KDTS_FRAMES and last not in ("impact", "dutch"):
            # Une seconde phrase ne justifie pas un changement d'axe.
            return last
        if profile == "exclaim_medium" and last != "close":
            return "close"
        if profile == "question_strong" and changed:
            return "medium"
        # Les plans inclinés, contre-plongées et trios sont réservés aux
        # intentions écrites, et non à un tirage aléatoire.
        return "medium"

    # ---------------------------------------------------------- moteur
    def kd_trial_on_line(tag, what=""):
        """Appelé par les callbacks de personnages. True = plan géré ici."""
        if not getattr(store, "kd_trial_active", False):
            return False
        if getattr(store, "current_day", None) != getattr(store, "kd_trial_day", None):
            trial_end()
            return False
        if not kd_trial_live():
            return False
        skip = _kdts_skip()
        migrated = getattr(store, "kd_trial_art_version", 0) != KDTS_ART_VERSION
        if migrated:
            _kdts_overlays(skip)
            _kdts_clear_actors()
            store.kd_trial_art_version = KDTS_ART_VERSION
            store.kd_trial_last_tag = None
            store.kd_trial_last_shot = None
            store.kd_trial_render_key = None
        if tag == "__NARRATOR__":
            if migrated:
                _kdts_shot_room(False, 1, True)
                _kdts_set_layer()
            return True
        store.kd_trial_line_count = getattr(store, "kd_trial_line_count", 0) + 1
        prev = store.kd_trial_last_tag
        changed = prev != tag
        if tag != "kami" and tag not in KDTS_RING and _kdts_has_sprite(tag) and tag not in store.kd_trial_extra_seats:
            store.kd_trial_extra_seats = list(store.kd_trial_extra_seats) + [tag]
        d = _kdts_orbit_dir(prev, tag)
        kind = "monitor" if tag == "kami" else "room" if not _kdts_has_sprite(tag) else _kdts_pick(tag, what, changed)
        if kind not in KDTS_SHOTS or (kind == "monitor" and tag != "kami"):
            kind = "medium"
        expr = store.kd_trial_kami_expr if tag == "kami" else _kdts_expr(tag) if _kdts_has_sprite(tag) else None
        key = (tag, kind, expr)
        pending = store.kd_trial_pending_punch
        # Même axe, même expression : ne pas recréer les transforms à chaque clic.
        if key == getattr(store, "kd_trial_render_key", None) and not pending and kind != "impact":
            store.kd_trial_card_tag = tag
            return True
        whip = 0
        if changed and prev and not skip:
            if kind == "impact":
                whip = 2
            elif _kdts_gap(prev, tag) == 1:
                whip = 1
        store.kd_trial_roll = 0.0 if skip or tag == "kami" else (-3.0*d if kind == "dutch" else store.kd_trial_user_roll)
        if tag == "kami":
            _kdts_shot_monitor(whip, d, skip)
        elif kind == "room":
            _kdts_shot_room(False, d, skip)
        else:
            if tag not in store.kd_trial_seen:
                store.kd_trial_seen = list(store.kd_trial_seen) + [tag]
            if kind == "trio":
                _kdts_shot_trio(tag, expr, whip, d, skip)
            else:
                _kdts_shot_actor(tag, expr, kind, whip, d, skip, None)
            _kdts_show_card(tag, expr, skip=skip)
            if whip == 2:
                _kdts_whip_fx(d)
        if kind == "impact":
            store.kd_trial_last_impact = store.kd_trial_line_count
            _kdts_set_layer("impact", 9.0, .30)
        elif pending:
            _kdts_set_layer("punch", 0.0, .22)
        else:
            _kdts_set_layer()
        store.kd_trial_pending_punch = False
        store.kd_trial_last_tag = tag
        store.kd_trial_last_shot = kind
        store.kd_trial_render_key = key
        return True

    # ---------------------------------------------------------- API publique
    def trial_begin(cast=None, establish=True, expressions=None):
        """Active le plateau ; cast = tags présents, expressions = poses initiales."""
        if not _kdts_enabled():
            return
        store.kd_trial_active = True
        store.kd_trial_art_version = KDTS_ART_VERSION
        store.kd_trial_render_key = None
        store.kd_trial_line_count = 0
        store.kd_trial_last_impact = -100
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
        renpy.start_predict(KDTS_DIR + "*.png")
        skip = _kdts_skip()
        _kdts_overlays(skip)
        if establish:
            _kdts_shot_room(False, 1, skip, drift=16.0)
        _kdts_set_layer()

    def trial_end():
        """Désactive le plateau et rend la main à la mise en scène classique."""
        if not getattr(store, "kd_trial_active", False):
            return
        store.kd_trial_active = False
        store.kd_trial_render_key = None
        store.kd_trial_next_shot = None
        store.kd_trial_card_tag = None
        store.kd_trial_pending_punch = False
        store.kd_trial_roll = 0.0
        store.kd_trial_user_roll = 0.0
        renpy.scene(layer="kdtrial")
        renpy.show_layer_at([], layer="kdtrial")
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
        elif kind != "room" and (not tag or not _kdts_has_sprite(tag)):
            return False
        skip = _kdts_skip()
        prev = store.kd_trial_last_tag
        d = _kdts_orbit_dir(prev, tag) if tag else 1
        whip = 1 if tag and prev and prev != tag and not skip and _kdts_gap(prev, tag) == 1 else 0
        store.kd_trial_next_shot = None
        store.kd_trial_render_key = None
        store.kd_trial_roll = -3.0 if kind == "dutch" and not skip else 0.0
        if kind == "room":
            _kdts_shot_room(False, d, skip, drift=12.0)
        elif kind == "monitor":
            if expression:
                trial_kami(expression)
            _kdts_shot_monitor(whip, d, skip)
        else:
            expr = expression if expression and renpy.has_image("%s %s" % (tag, expression)) else _kdts_expr_soft(tag)
            store.kd_trial_exprs[tag] = expr
            if kind == "trio":
                _kdts_shot_trio(tag, expr, whip, d, skip)
            else:
                _kdts_shot_actor(tag, expr, kind, whip, d, skip, None)
        _kdts_hide_card()
        if kind == "impact" and not skip:
            _kdts_whip_fx(d, vertical=(kind == "monitor"))
        if kind == "impact":
            _kdts_set_layer("impact", 9.0, .30)
        else:
            _kdts_set_layer()
        store.kd_trial_last_tag = tag
        store.kd_trial_last_shot = kind
        return True

    def trial_leave(tag):
        """Retire un représentant qui quitte réellement son siège."""
        if not getattr(store, "kd_trial_active", False):
            return
        store.kd_trial_cast = [a for a in store.kd_trial_cast if a != tag]
        store.kd_trial_seen = [a for a in store.kd_trial_seen if a != tag]
        if store.kd_trial_last_tag == tag:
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
default kd_trial_art_version = 0
default kd_trial_render_key = None
default kd_trial_line_count = 0
default kd_trial_last_impact = -100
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

transform kdt_whip(d=1):
    xalign 0.5
    yalign 0.5
    xoffset (1500 * d)
    alpha 0.0
    parallel:
        linear 0.34 xoffset (-1500 * d)
    parallel:
        linear 0.07 alpha 0.9
        linear 0.27 alpha 0.0

transform kdt_whip_v(d=1):
    xalign 0.5
    yalign 0.5
    yoffset 1300
    alpha 0.0
    parallel:
        linear 0.38 yoffset -1300
    parallel:
        linear 0.08 alpha 0.85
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

transform kdt_impact_flash:
    alpha .20
    linear .16 alpha 0.0

transform kdt_ghost(dx=20):
    alpha 0.22
    xoffset dx
    easeout 0.20 xoffset 0 alpha 0.0

transform kdt_card_in(t=0.24):
    xpos 46
    ypos 150
    xoffset -520
    alpha 0.0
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
    xalign .5
    yalign 1.0
    xysize (1920, 280)
    padding (0, 0)
    background Solid("#081523")

style kd_trial_what is default:
    font gui.text_font
    size 38
    color "#edf4fa"
    outlines [(1, "#07101b", 0, 0)]
    xpos 240
    ypos 74
    xsize 1560
    line_spacing 5

style kd_trial_who is default:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 34
    color "#8fd3ff"
    kerning 2
    xpos 240
    ypos 24


# ------------------------------------------------------------
# Banc d'essai (console : jump kd_trial_demo) — passe en revue tous les plans.
# ------------------------------------------------------------
label kd_trial_demo:
    scene bg_conclave at adaptive_fullscreen
    call trial_intro(subtitle="DEMO") from _call_kd_trial_demo_intro
    "Plan d'ensemble d'ouverture."
    $ trial_shot("medium")
    lysa "Plan medium."
    $ trial_shot("medium_l")
    mara "Plan décalé avec voisin."
    $ trial_shot("close")
    mara "Gros plan, même locuteur."
    $ trial_shot("low")
    kael "Contre-plongée."
    $ trial_shot("trio")
    iris "Trio avec les voisins."
    $ trial_shot("dutch")
    ryn "Plan incliné ?"
    ryn colere "{shout}IMPACT !{/shout}"
    $ trial_kami("taquin")
    kami "Écran géant."
    noam "Retour sur l'anneau : la caméra tourne dans le sens le plus court."
    julian "Coupe automatique."
    nyra "Coupe automatique."
    $ punch_in()
    tomas "Coup de zoom manuel."
    $ trial_end()
    return
