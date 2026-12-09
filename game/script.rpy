# ============================================================
# script.rpy — bgcam + autofocus cinéma (FIXED)
# - Zoom/pan décor + sprites (layers bgcam+master)
# - Focus locuteur (zoom sprite + zorder)
# - Autres persos dim (alpha)
# - Flou léger du BG uniquement (bgcam)
# - Reset GARANTI sur narrateur
# ============================================================

# ------------------------------------------------------------
# PARAMÈTRES CENTRAUX DU ZOOM CINÉMA
# Ces valeurs sont réévaluées à CHAQUE lancement et à CHAQUE reload (Shift+R)
# ------------------------------------------------------------

# ------------------------------------------------------------
# Layers
# ------------------------------------------------------------
init -2 python:
    config.layers = [ "kd_backdrop", "bgcam", "master", "lighting", "transient", "screens", "overlay" ]
    # 1.67 = sprites affichés à leur résolution native (0.60 x 1.67 ~ 1.0) :
    # image nette et cadrage buste complet (tête non coupée).
    CINEMA_ZOOM_BG = 1.67
    CINEMA_CAM_Y = 0.38
    # Le plan de dialogue s'adapte au nombre de personnages visibles.
    # Evite les portraits coupés sur les bords dans les groupes nombreux.
    CINEMA_GROUP_SPEAKER_ZOOM = 1.46
    CINEMA_TRIO_SPEAKER_ZOOM = 1.62
    CINEMA_PAIR_SPEAKER_ZOOM = 1.80
    CINEMA_GROUP_WIDE_ZOOM = 1.06
    # Durée du recadrage sur un nouveau locuteur (nerveux, façon DR/THL).
    CINEMA_FOCUS_TIME = 0.24
    # Seuil au-delà duquel la caméra est considérée cadrée sur un locuteur.
    CINEMA_SPEAKER_ZOOM_MIN = 1.30  # Inclut les focus adoucis des groupes
    CINEMA_SPRITE_ZOOM = 1.0
    CINEMA_SPRITE_YPUSH = -80

define config.say_attribute_transition = None
define config.say_attribute_transition_layer = "master"

# ------------------------------------------------------------
# Etat global
# ------------------------------------------------------------
default cam_x_cur = 0.5
default cam_y_cur = 0.5
default cam_z_cur = 1.0
default bg_cam_x_cur = 0.5
default bg_cam_y_cur = 0.5
default bg_cam_z_cur = 1.0

default minor_choice_noam_expression = "reflexion"
default char_pos = {}         # tag -> xalign
default char_state = {}       # tag -> dict(expr,x,y,layer,zorder)
default group_members = []    # tags visibles via showGroup

default current_bg_name = None
default bg_is_blurred = False
default current_day = 0

default _last_autofocus_tag = None
default character_speaking_until = {}

default cam_runtime_dx0 = 0.0
default cam_runtime_dy0 = 0.0
default cam_runtime_z0 = 1.0
default cam_runtime_dx1 = 0.0
default cam_runtime_dy1 = 0.0
default cam_runtime_z1 = 1.0
default cam_runtime_duration = 0.6
default cam_runtime_speaker = False
default _cinema_manual_override = False
default _cinema_manual_speaker_focus = False
default _focus_locked = False
default _focus_last_params = None
default _cinema_last_scene_signature = None
default arguments = []
# Arguments débloqués de façon GLOBALE : conservés entre les sauvegardes et
# même après avoir recommencé une nouvelle partie.
default persistent.unlocked_arguments = []
default persistent.unlocked_vote_argument_ids = []
default persistent.unlocked_dossier_args = []
default persistent.pegi18_prompt_done = False
default persistent.known_character_names = []
# Caméra qui suit la souris : désactivée par défaut, le cadrage reste celui
# de la mise en scène. Activable dans les préférences.
default persistent.cinema_mouse_follow = False

default day_id = 0


# ------------------------------------------------------------
# Transforms génériques
# ------------------------------------------------------------
transform adaptive_fullscreen:
    xysize (config.screen_width, config.screen_height)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.0
    xzoom 1.0
    yzoom 1.0
    xoffset 0
    yoffset 0
    rotate None
    rotate_pad False

init -2:
    transform cover_screen:
        xysize (config.screen_width, config.screen_height)
        fit "cover"
        xalign 0.5
        yalign 0.5
        zoom 1.0
        xzoom 1.0
        yzoom 1.0
        xoffset 0
        yoffset 0
        rotate None
        rotate_pad False


# ------------------------------------------------------------
# Caméra runtime (appliquée aux layers)
# ------------------------------------------------------------
# Camera interactive : après le travelling (0,6 s), le curseur peut explorer
# librement le plan large, ou un rayon réduit autour du locuteur.
init python:
    from functools import partial as _kd_camera_partial

    def kd_camera_safe_offset(offset, dimension, zoom):
        # Reserve one pixel at the exact edge for texture filtering / rounding.
        edge = max(0.0, float(dimension) * (max(1.0, zoom) - 1.0) / 2.0 - 1.0)
        return max(-edge, min(edge, offset))

    def kd_camera_viewport(width, height, zoom, dx, dy):
        """Absolute pixel crop on the logical stage; positive dx moves the scene right."""
        w, h = int(width), int(height)
        z = max(1.0, float(zoom))
        cw = max(1, min(w, int(round(w/z))))
        ch = max(1, min(h, int(round(h/z))))
        left = int(round((w-cw)/2.0 - dx/z))
        top = int(round((h-ch)/2.0 - dy/z))
        return (max(0, min(w-cw, left)), max(0, min(h-ch, top)), cw, ch)

    def cinema_mouse_follow(trans, st, at, params=None, follow_mouse=True, easing="ease"):
        if params is None:
            params = (store.cam_runtime_dx0, store.cam_runtime_dy0, store.cam_runtime_z0,
                      store.cam_runtime_dx1, store.cam_runtime_dy1, store.cam_runtime_z1,
                      store.cam_runtime_duration, store.cam_runtime_speaker)
        dx0, dy0, z0, dx1, dy1, z1, duration, speaker_mode = params
        w, h = config.screen_width, config.screen_height
        progress = 1.0 if duration <= 0.0 else max(0.0, min(1.0, st/duration))
        if easing == "linear":
            q = progress
        elif easing == "easein":
            q = progress*progress
        elif easing == "easeout":
            q = 1.0-(1.0-progress)**2
        else:
            q = progress*progress*(3.0-2.0*progress)
        z = max(1.0, z0+(z1-z0)*q)
        dx, dy = dx0+(dx1-dx0)*q, dy0+(dy1-dy0)*q
        follow = bool(follow_mouse and persistent.cinema_mouse_follow)
        if follow and progress >= 1.0:
            mx, my = renpy.get_mouse_pos()
            mouse_x = (.5-max(0.0,min(1.0,float(mx)/w)))*w*(z-1.0)
            mouse_y = (.5-max(0.0,min(1.0,float(my)/h)))*h*(z-1.0)
            dx, dy = (dx+.55*mouse_x, dy+.55*mouse_y) if speaker_mode else (mouse_x,mouse_y)
        dx = kd_camera_safe_offset(dx,w,z)
        dy = kd_camera_safe_offset(dy,h,z)
        # Crop is evaluated before resizing, using the untransformed stage.
        # Every frame covers the full screen; the camera never translates the layer.
        trans.crop_relative = False
        trans.crop = kd_camera_viewport(w,h,z,dx,dy)
        trans.xysize = (w,h)
        trans.fit = "fill"
        trans.zoom = 1.0
        trans.xzoom = 1.0
        trans.yzoom = 1.0
        trans.xpos = 0
        trans.ypos = 0
        trans.xanchor = 0
        trans.yanchor = 0
        trans.xoffset = 0
        trans.yoffset = 0
        trans.rotate = None
        if progress >= 1.0 and (not follow or z <= 1.0):
            return None
        return .016

    def kd_camera_callback(dx0,dy0,z0,dx1,dy1,z1,duration,speaker_mode,follow_mouse=True,easing="ease"):
        return _kd_camera_partial(cinema_mouse_follow, params=(dx0,dy0,z0,dx1,dy1,z1,duration,speaker_mode), follow_mouse=follow_mouse, easing=easing)

transform cam_runtime(dx0=0, dy0=0, z0=1.0, dx1=0, dy1=0, z1=1.0, t=0.6, speaker_mode=False):
    xpos 0
    ypos 0
    xanchor 0
    yanchor 0
    transform_anchor False
    rotate None
    rotate_pad False
    crop_relative False
    fit "fill"
    xysize (config.screen_width, config.screen_height)
    function kd_camera_callback(dx0,dy0,z0,dx1,dy1,z1,t,speaker_mode)

init python:
    CHARACTER_REAL_NAMES = {
        "noam": "Noam", "lysa": "Lysa", "elias": "Elias",
        "mara": "Mara", "julian": "Julian", "iris": "Iris",
        "tomas": "Tomas", "elen": "Elen", "kael": "Kael",
        "nyra": "Nyra", "ryn": "Ryn", "sael": "Sael",
        "anya": "Anya", "kami": "KAMI", "goumi": "Goumi",
    }

    def character_names_ensure_state():
        known_names = getattr(persistent, "known_character_names", None)
        if not isinstance(known_names, list):
            known_names = []
            persistent.known_character_names = known_names
        return known_names

    def is_character_name_known(character_id):
        return character_id in character_names_ensure_state()

    def character_display_name(character_id):
        if is_character_name_known(character_id):
            return CHARACTER_REAL_NAMES.get(character_id, "???")
        return "???"

    def unlock_character_name(character_id, save=True):
        if character_id not in CHARACTER_REAL_NAMES:
            return False

        known_names = character_names_ensure_state()
        if character_id in known_names:
            return False

        known_names.append(character_id)
        if save:
            renpy.save_persistent()
        return True

    def migrate_known_character_names_from_save():
        """Récupère les découvertes déjà faites dans les anciennes sauvegardes."""
        discovered_rooms = {
            "decouverte_salle_archive": ("tomas",),
            "decouverte_cafeteria": ("elen", "goumi"),
            "decouverte_salle_canon": ("ryn",),
            "decouverte_gymnase": ("elias",),
            "decouverte_infirmerie": ("sael",),
            "decouverte_salle_maintenance": ("kael",),
            "decouverte_salle_observation": ("lysa",),
            "decouverte_salle_repos": ("iris", "julian"),
            "decouverte_sas": ("mara",),
            "decouverte_stockage": ("nyra",),
        }

        changed = False
        for flag_name, character_ids in discovered_rooms.items():
            if getattr(store, flag_name, False):
                for character_id in character_ids:
                    changed = unlock_character_name(character_id, save=False) or changed

        # À partir du jour 1, ces trois identités ont déjà été révélées
        # explicitement pendant le prologue.
        if getattr(store, "day_id", 0) >= 1:
            for character_id in ("noam", "lysa", "kami"):
                changed = unlock_character_name(character_id, save=False) or changed

        if changed:
            renpy.save_persistent()

    import re
    import time

    def dialogue_word_count(text):
        return len(re.findall(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’_-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*", text or ""))

    def start_character_dialogue(tag, text):
        if not tag or tag.startswith("__"):
            return
        duration = 0.2 * dialogue_word_count(text)
        if duration <= 0.0:
            return
        store.character_speaking_until[tag] = time.time() + duration

    def is_character_speaking(tag):
        until = store.character_speaking_until.get(tag, 0.0)
        if until <= time.time():
            if tag in store.character_speaking_until:
                store.character_speaking_until.pop(tag, None)
            return False
        return True

    def nsfw_content_locked():
        return True

    def lock_nsfw_content():
        persistent.pegi18 = False
        persistent.pegi18_prompt_done = True
        renpy.save_persistent()

    def day_number(value=None):
        if value is None:
            value = getattr(store, "current_day", 0)
        try:
            return int(value)
        except (TypeError, ValueError):
            return 0

    def fix_stale_return_label(target_label, source_file="game/scenario/1_canon.rpy"):
        """
        Compatibilite sauvegardes: les anciens `call` sans `from` stockaient
        une position anonyme dans 1_canon.rpy. Apres modification du fichier,
        Ren'Py peut ne plus retrouver ce retour.
        """
        if not target_label:
            return
        ctx = renpy.game.context()
        if not ctx.return_stack:
            return
        top = ctx.return_stack[-1]
        if isinstance(top, tuple) and len(top) >= 1 and str(top[0]).replace("\\", "/") == source_file:
            ctx.return_stack[-1] = target_label

    def day1_trace_return_label(path_type, anchor_y=620):
        if path_type == "vertical_up":
            return "_call_day1_trace_urn"
        if path_type == "arc" and anchor_y == 560:
            return "_call_day1_trace_jammer"
        return "_call_day1_trace_wakeup"

    def cam_apply(x1, y1, z1, t=0.6, layers=("bgcam", "master")):
        x1 = max(0.0, min(1.0, float(x1)))
        y1 = max(0.0, min(1.0, float(y1)))
        z1 = max(1.0, float(z1))
        t = max(0.0, float(t))
        sw = config.screen_width
        sh = config.screen_height

        for ly in layers:
            if ly == "bgcam":
                x0 = store.bg_cam_x_cur
                y0 = store.bg_cam_y_cur
                z0 = store.bg_cam_z_cur
            else:
                x0 = store.cam_x_cur
                y0 = store.cam_y_cur
                z0 = store.cam_z_cur

            z0 = max(1.0, float(z0))
            x0 = max(0.0, min(1.0, float(x0)))
            y0 = max(0.0, min(1.0, float(y0)))
            dx0 = int((0.5 - x0) * (sw * (z0 - 1.0)))
            dy0 = int((0.5 - y0) * (sh * (z0 - 1.0)))
            dx1 = int((0.5 - x1) * (sw * (z1 - 1.0)))
            dy1 = int((0.5 - y1) * (sh * (z1 - 1.0)))
            dx0 = kd_camera_safe_offset(dx0, sw, z0)
            dy0 = kd_camera_safe_offset(dy0, sh, z0)
            dx1 = kd_camera_safe_offset(dx1, sw, z1)
            dy1 = kd_camera_safe_offset(dy1, sh, z1)
            if t == 0.0:
                dx0, dy0, z0 = dx1, dy1, z1
            # Snapshot de la position précédente pour débuter la transition
            # depuis l'ancienne vue, même après changement de locuteur.
            mx, my = renpy.get_mouse_pos()
            prev_edge_x = sw * max(0.0, z0 - 1.0) / 2.0
            prev_edge_y = sh * max(0.0, z0 - 1.0) / 2.0
            prev_pointer_x = (0.5 - max(0.0, min(1.0, float(mx) / sw))) * 2.0 * prev_edge_x
            prev_pointer_y = (0.5 - max(0.0, min(1.0, float(my) / sh))) * 2.0 * prev_edge_y
            store._cinema_previous_mode = (prev_pointer_x, prev_pointer_y, z0, z0 >= CINEMA_SPEAKER_ZOOM_MIN, dx0, dy0)
            store.cam_runtime_dx0 = dx0
            store.cam_runtime_dy0 = dy0
            store.cam_runtime_z0 = z0
            store.cam_runtime_dx1 = dx1
            store.cam_runtime_dy1 = dy1
            store.cam_runtime_z1 = z1
            store.cam_runtime_duration = t
            store.cam_runtime_speaker = z1 >= CINEMA_SPEAKER_ZOOM_MIN
            tr = cam_runtime(
                dx0=dx0, dy0=dy0, z0=z0,
                dx1=dx1, dy1=dy1, z1=z1,
                t=t, speaker_mode=(z1 >= CINEMA_SPEAKER_ZOOM_MIN)
            )
            renpy.show_layer_at([], layer=ly, camera=True)
            renpy.show_layer_at([], layer=ly)
            renpy.show_layer_at([tr], layer=ly)

            if ly == "bgcam":
                store.bg_cam_x_cur = x1
                store.bg_cam_y_cur = y1
                store.bg_cam_z_cur = z1
            else:
                store.cam_x_cur = x1
                store.cam_y_cur = y1
                store.cam_z_cur = z1

    def cam_current(layer="master"):
        if layer == "bgcam":
            return store.bg_cam_x_cur, store.bg_cam_y_cur, store.bg_cam_z_cur
        return store.cam_x_cur, store.cam_y_cur, store.cam_z_cur

    def cam_restore_current(t=0.0, layers=("bgcam", "master")):
        for layer in layers:
            x, y, z = cam_current(layer)
            cam_apply(x, y, z, t=t, layers=(layer,))


    def cam_move(fx=0.5, fy=0.5, z=1.35, t=0.35, layers=("bgcam", "master")):
        cam_apply(fx, fy, z, t, layers)

    def cam_reset(t=0.6, layers=("bgcam", "master")):
        if t <= 0:
            # Clear both the persistent camera and the ordinary layer transform.
            for layer in layers:
                renpy.show_layer_at([], layer=layer, camera=True)
                renpy.show_layer_at([], layer=layer)
                if layer == "bgcam":
                    store.bg_cam_x_cur, store.bg_cam_y_cur, store.bg_cam_z_cur = .5, .5, 1.0
                else:
                    store.cam_x_cur, store.cam_y_cur, store.cam_z_cur = .5, .5, 1.0
            return
        cam_apply(.5, .5, 1.0, t, layers)

    def kd_fixed_scene_reset():
        # A deliberate cut to a full-screen illustration, not a dialogue pan.
        if getattr(store, "kd_direction_active", False):
            kd_direct.end(restore=False)
        store._cinema_manual_override = False
        store._cinema_manual_speaker_focus = False
        store._kd_closeup_tag = None
        store._focus_last_params = None
        store._cinema_last_scene_signature = None
        cam_reset(t=0.0)


# ------------------------------------------------------------
# Sprites : dim / restore / focus
# ------------------------------------------------------------

# Les personnages inactifs sont assombris et désaturés, jamais rendus
# transparents : le décor ne doit pas apparaître à travers les corps.
# Le paramètre `a` est conservé pour compatibilité (0.35 = assombri standard).
transform char_restore:
    alpha 1.0
    zoom 1.0
    yoffset 0
    ease 0.12 matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(0.0) * SaturationMatrix(1.0)

transform char_dim(a=0.35, scale=1.0):
    alpha 1.0
    zoom scale
    yoffset 0
    ease 0.14 matrixcolor TintMatrix("#8d97b8") * BrightnessMatrix(-0.80 * a) * SaturationMatrix(0.55)

# Nouveau locuteur : retour en pleine lumière + petit sursaut vertical.
transform char_restore_scaled(scale=1.0):
    alpha 1.0
    zoom scale
    yoffset 0
    ease 0.12 matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(0.0) * SaturationMatrix(1.0)

transform char_focus(scale=1.0):
    alpha 1.0
    zoom scale
    matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(0.0) * SaturationMatrix(1.0)
    yoffset 14
    easeout 0.13 yoffset 0

# ------------------------------------------------------------
# BG blur — SAFE (Ren'Py 8)
# ------------------------------------------------------------
init python:
    im = renpy.display.im
    ImageReference = renpy.display.image.ImageReference

    def add_argument(name):
        is_new = name not in store.arguments
        if is_new:
            store.arguments.append(name)
        # Persistance globale : l'argument reste débloqué pour toutes les
        # parties futures, y compris après un recommencement complet.
        if persistent.unlocked_arguments is None:
            persistent.unlocked_arguments = []
        if name not in persistent.unlocked_arguments:
            persistent.unlocked_arguments.append(name)
            renpy.save_persistent()
        if is_new:
            aid = next((k for k, entry in DOSSIER_ARGS.items() if entry["title"] == name), None)
            if aid is not None:
                unlock_dossier_arg(aid)
            else:
                kd_argument_enqueue("legacy", name)

    def restore_unlocked_arguments():
        """Réinjecte dans la sauvegarde courante tous les arguments déjà
        débloqués de façon globale (persistent). À appeler au démarrage et
        avant tout écran d'arguments."""
        if persistent.unlocked_arguments is None:
            persistent.unlocked_arguments = []
        for name in persistent.unlocked_arguments:
            if name not in store.arguments:
                store.arguments.append(name)

        if persistent.unlocked_vote_argument_ids is None:
            persistent.unlocked_vote_argument_ids = []
        if hasattr(store, "j2_vote_arguments"):
            for arg_id in persistent.unlocked_vote_argument_ids:
                if arg_id not in store.j2_vote_arguments:
                    store.j2_vote_arguments.append(arg_id)

        if persistent.unlocked_dossier_args is None:
            persistent.unlocked_dossier_args = []
        if hasattr(store, "dossier_unlocked_args"):
            for arg_id in persistent.unlocked_dossier_args:
                if not store.dossier_unlocked_args.get(arg_id, False):
                    store.dossier_unlocked_args[arg_id] = True

    def bg_disp(name, blurred=False, blur_radius=2.0):
        ref = ImageReference(name)
        if blurred:
            return im.Blur(ref, blur_radius)
        return ref

    def character_image(char_name, expr="neutre"):
        """Return the Ren'Py image declared as ``image <char> <expr>``."""
        return ImageReference("%s %s" % (char_name, expr))

    def bg_show(name, at_list=None, layer="bgcam", blurred=False, blur_radius=2.0):
        if at_list is None:
            at_list = []
        at_list = list(at_list)
        if adaptive_fullscreen not in at_list:
            at_list.insert(0, adaptive_fullscreen)

        store.current_bg_name = name
        store.bg_is_blurred = blurred

        renpy.scene(layer=layer)
        renpy.show("BG", what=bg_disp(name, blurred, blur_radius), layer=layer, at_list=at_list)

    def bg_set_blur(blurred, blur_radius=2.0, layer="bgcam"):
        if not store.current_bg_name or not renpy.showing("BG", layer=layer):
            return
        if store.bg_is_blurred == blurred:
            return

        store.bg_is_blurred = blurred
        transforms = list(renpy.get_at_list("BG", layer=layer) or ())
        if adaptive_fullscreen not in transforms and cover_screen not in transforms:
            transforms.insert(0, adaptive_fullscreen)
        renpy.show("BG", what=bg_disp(store.current_bg_name, blurred, blur_radius), layer=layer, at_list=transforms)


# ------------------------------------------------------------
# Persos : show / move / restyle (track)
# ------------------------------------------------------------
init python:
    def showP(tag, expr="neutre", x=0.5, y=1.0, layer="master", zorder=0, extra_at=None):
        """
        Affiche un personnage.
        Si le personnage n'était PAS à l'écran, applique une transition d'entrée animée.
        Si déjà présent, simple repositionnement/changement d'expression.
        """
        if extra_at is None:
            extra_at = []

        already_showing = renpy.showing(tag, layer=layer)

        store.char_pos[tag] = x
        store.char_state[tag] = dict(expr=expr, x=x, y=y, layer=layer, zorder=zorder)

        img = f"{tag} {expr}"

        if already_showing:
            # Repositionnement standard
            at_list = [Position(xalign=x, yalign=y)] + extra_at
        else:
            # Entrée animée selon position horizontale
            if x <= 0.35:
                enter = char_enter_left(xp=x)
            elif x >= 0.65:
                enter = char_enter_right(xp=x)
            else:
                enter = char_enter_center(xp=x)
            at_list = [enter] + extra_at

        renpy.show(img, tag=tag, layer=layer, at_list=at_list, zorder=zorder)


    def hideP(tag, layer="master"):
        """
        Cache un personnage avec une transition de sortie animée.
        Remplace les `hide X` dans les scripts pour plus de dynamisme.
        """
        if not renpy.showing(tag, layer=layer):
            store.char_pos.pop(tag, None)
            store.char_state.pop(tag, None)
            return

        x = store.char_pos.get(tag, 0.5)
        expr = store.char_state.get(tag, {}).get("expr", "neutre")
        img = f"{tag} {expr}"

        # Sortie animée selon position
        if x <= 0.35:
            exit_tr = char_exit_left(xp=x)
        elif x >= 0.65:
            exit_tr = char_exit_right(xp=x)
        else:
            exit_tr = char_exit_center(xp=x)

        renpy.show(img, tag=tag, layer=layer, at_list=[exit_tr])
        renpy.pause(0.24, hard=True)
        renpy.hide(tag, layer=layer)

        store.char_pos.pop(tag, None)
        store.char_state.pop(tag, None)


    def moveP(tag, x, y=1.0, t=0.35):
        if tag not in store.char_state:
            store.char_pos[tag] = x
            return

        store.char_pos[tag] = x
        store.char_state[tag]["x"] = x
        store.char_state[tag]["y"] = y

        expr = store.char_state[tag]["expr"]
        img = f"{tag} {expr}"
        renpy.show(img, tag=tag, layer="master",
                  at_list=[Position(xalign=x, yalign=y), MoveTransition(t)])

init python:
    def restyle_char(tag, mode="restore"):
        if tag not in store.char_state:
            return

        st = store.char_state[tag]
        if st.get("mode") == mode:
            return

        st["mode"] = mode

        expr = st.get("expr", "neutre")
        x = st.get("x", 0.5)
        y = st.get("y", 1.0)
        layer = st.get("layer", "master")  # valeur par défaut si clé absente
        base_z = st.get("zorder", 0)

        img = f"{tag} {expr}"
        at_list = [Position(xalign=x, yalign=y)]
        z = base_z
        scale = st.get("group_scale",1.0)
        if mode == "dim":
            at_list.append(char_dim(0.35, scale))
        elif mode == "focus":
            at_list.append(char_focus(scale))
            z = 500
        else:
            at_list.append(char_restore_scaled(scale))

        renpy.show(img, tag=tag, layer=layer, at_list=at_list, zorder=z)

init python:
    def kd_speaker_center(tag):
        # get_image_bounds measures the image on its layer, not a guessed sprite width.
        try:
            bounds = renpy.get_image_bounds(tag, width=config.screen_width, height=config.screen_height, layer="master")
            if bounds and bounds[2] > 0:
                return max(0.0,min(1.0,(bounds[0]+bounds[2]*.5)/float(config.screen_width)))
        except Exception:
            pass
        return max(0.0,min(1.0,float(store.char_state.get(tag,{}).get("x",store.char_pos.get(tag,.5)))))

    def cam_x_for_edge_safe_char(tag, zoom=None):
        """Cadre le sprite, en limitant le déplacement pour éviter les bandes vides."""
        x = kd_speaker_center(tag)
        try:
            x = max(0.0, min(1.0, float(x)))
        except (ValueError, TypeError):
            x = 0.5
        z = zoom if zoom is not None else CINEMA_ZOOM_BG
        if z <= 1.0:
            return 0.5

        # Le centre idéal demande un décalage de (0.5 - x) * z * largeur.
        # La conversion ci-dessous le ramène à la convention de cam_apply.
        # Aux extrémités, le clamp est inévitable pour ne pas montrer de vide.
        target = 0.5 + (x - 0.5) * z / (z - 1.0)
        return max(0.0, min(1.0, target))


# ------------------------------------------------------------
# Cinéma : zoom BG + zoom sprite + dim autres + blur BG
# ------------------------------------------------------------
init python:
    def cinema_visible_group_count():
        """Compte les vrais sprites visibles, sans inclure les tags obsoletes."""
        return sum(1 for tag in getattr(store, "group_members", [])
                   if renpy.showing(tag, layer="master"))

    def cinema_focus_zoom(tag):
        """Le focus reste lisible sans transformer les plans collectifs en gros plans."""
        n = cinema_visible_group_count()
        if n >= 4:
            return min(CINEMA_ZOOM_BG, CINEMA_GROUP_SPEAKER_ZOOM)
        if n == 3:
            return min(CINEMA_ZOOM_BG, CINEMA_TRIO_SPEAKER_ZOOM)
        if n == 2:
            return min(CINEMA_ZOOM_BG, CINEMA_PAIR_SPEAKER_ZOOM)
        return CINEMA_ZOOM_BG

    def cinema_wide_zoom():
        """Les plans de narration doivent montrer le groupe plutot que le couper."""
        n = cinema_visible_group_count()
        if n >= 3:
            return CINEMA_GROUP_WIDE_ZOOM
        if n == 2:
            return min(1.18, CINEMA_ZOOM_BG * 0.80)
        return min(1.32, CINEMA_ZOOM_BG * 0.80)

    def cinematic_reset(t=0.6, cam_layers=("bgcam", "master"), blur_radius=2.0):
        # Reset garanti : cam + blur OFF + restore tous les persos
        bg_set_blur(False, blur_radius, layer="bgcam")
        cam_move(0.5, 0.5, cinema_wide_zoom(), t=t, layers=cam_layers)

        for c in list(store.char_state.keys()):
            if renpy.showing(c, layer="master"):
                restyle_char(c, "restore")
        
        store._focus_last_params = dict(tag="__NARRATOR__")

init python:
    def cinematic_speaker_lighting(tag):
        """Focus visuel indépendant de la caméra, y compris sur un plan manuel."""
        if tag == "__NARRATOR__" or not cinema_visible_speaker(tag):
            return
        for c in list(store.char_state.keys()):
            if not renpy.showing(c, layer="master"):
                continue
            attrs = renpy.get_attributes(c, layer="master") or ()
            if attrs and attrs[0] != store.char_state[c].get("expr"):
                store.char_state[c]["expr"] = attrs[0]
                store.char_state[c]["mode"] = None
            restyle_char(c, "focus" if c == tag else "dim")

    def cinematic_focus(tag, t=0.6):
        store._focus_last_params = dict(tag=tag)

        if tag == "__NARRATOR__":
            return

        if not cinema_visible_speaker(tag):
            # Voix hors champ : conserver une caméra légèrement rapprochée.
            cinematic_reset(t=t)
            return

        bg_set_blur(False, 2.5, layer="bgcam")
        cinematic_speaker_lighting(tag)
        target_zoom = cinema_focus_zoom(tag)
        safe_tx = cam_x_for_edge_safe_char(tag, target_zoom)
        cam_move(safe_tx, CINEMA_CAM_Y, target_zoom, t, layers=("bgcam", "master"))

init python:
    def cinematic_hold(t=0.0):
        """
        Ré-applique l'état visuel courant (cam + focus/dim + blur) instantanément.
        Empêche le "drop" entre deux lignes du même locuteur.
        """
        p = store._focus_last_params
        if not p:
            return

        tag = p.get("tag")
        if not tag or tag in ("__NARRATOR__", "__NO_AUTOFOCUS__"):
            return

        # On ré-applique strictement ce qui est en cours
        cinematic_focus(tag, t=t)


# ------------------------------------------------------------
# Callback : ne fait rien si même locuteur (anti reset)
# ------------------------------------------------------------
init python:
    if not hasattr(store, "_autofocus_cb_lock"):
        store._autofocus_cb_lock = False

init python:
    def scene_has_no_character_sprites():
        """Pas d'autofocus sur les CG, diffusions ou décors via bg_show.

        On vérifie les images réellement visibles, jamais current_bg_name seul
        qui peut garder la référence d'une scène précédente.
        """
        for layer in ("bgcam", "master"):
            for tag in renpy.get_showing_tags(layer=layer):
                if tag == "BG" or tag.lower().startswith(("bg_cg", "bg_diffusion")) or (tag.lower().startswith("cg") and tag[2:].isdigit()):
                    return True
        return False

    def cinema_lock_static_background():
        """Revient à un plan fixe sans recréer un zoom à chaque réplique."""
        signature = cinema_scene_signature()
        if ((store._focus_last_params or {}).get("tag") != "__STATIC_BACKGROUND__"
                or signature != store._cinema_last_scene_signature
                or abs(store.cam_z_cur - 1.0) > 0.001
                or abs(store.bg_cam_z_cur - 1.0) > 0.001):
            cam_reset(t=0.0)
        store._focus_last_params = dict(tag="__STATIC_BACKGROUND__")
        store._cinema_last_scene_signature = signature

    def cinema_scene_signature():
        """Identifie la scène réellement visible, indépendamment du dernier locuteur."""
        visible = []
        for layer in ("bgcam", "master"):
            for tag in renpy.get_showing_tags(layer=layer):
                lower = tag.lower()
                if kd_is_narrative_background(tag) or lower.startswith("scene_"):
                    visible.append((layer, tag))
        if any(tag == "BG" for _, tag in visible):
            visible.append(("bg_show", store.current_bg_name))
        return tuple(sorted(visible, key=str))

    def cinema_visible_speaker(tag):
        """Répare le suivi si un sprite est affiché sans passer par showP."""
        if tag in store.char_state and renpy.showing(tag, layer="master"):
            return True
        if not renpy.showing(tag, layer="master"):
            return False
        x = store.char_pos.get(tag, 0.5)
        store.char_state[tag] = dict(expr="neutre", x=x, y=1.0, layer="master", zorder=0)
        return True


init python:
    def make_autofocus_cb(tag, doublage_tag=None):
        def _stage_cb(event, interact=True, **kwargs):
            if event != "begin":
                return
            manual_camera = getattr(store, "_cinema_manual_override", False)

            dialogue_text = kwargs.get("what", "")
            # Memorise l'expression de Noam pour les choix mineurs, meme si
            # son sprite est ensuite masque avant l'ouverture du menu.
            if tag == "noam":
                attrs = renpy.get_attributes("noam", layer="master") or ()
                expr = next((a for a in attrs if a in NOAM_EXPRESSIONS), None)
                if not expr:
                    state = getattr(store, "char_state", {}).get("noam", {})
                    expr = state.get("expr") if isinstance(state, dict) else None
                if expr in NOAM_EXPRESSIONS:
                    store.minor_choice_noam_expression = expr
            start_character_dialogue(tag, dialogue_text)
            play_dialogue_doublage(doublage_tag or tag, dialogue_text)

            # The director only owns staging; voice and lip sync above are unchanged.
            if getattr(store, "kd_direction_active", False) and kd_direct.on_line(tag):
                return

            # Les décors via bg_show et les diffusions ne doivent pas être
            # recadrés par les personnages, même si leurs sprites sont présents.
            if scene_has_no_character_sprites():
                if not manual_camera:
                    cinema_lock_static_background()
                return

            # Un gros plan posé par close_up() est relâché dès qu'un autre
            # personnage prend la parole (pas d'oubli de release_cam).
            closeup_tag = getattr(store, "_kd_closeup_tag", None)
            if manual_camera and closeup_tag and tag not in (closeup_tag, "__NARRATOR__"):
                store._cinema_manual_override = False
                store._kd_closeup_tag = None
                manual_camera = False
                store._focus_last_params = dict(tag="__REGROUP__")

            if manual_camera:
                # Les plans manuels J1 verrouillent le cadrage, pas la lumière.
                # Les autres séquences subjectives gardent leur comportement initial.
                if store._cinema_manual_speaker_focus:
                    cinematic_speaker_lighting(tag)
                return

            scene_signature = cinema_scene_signature()
            scene_changed = scene_signature != store._cinema_last_scene_signature
            store._cinema_last_scene_signature = scene_signature

            if tag == "__NARRATOR__":
                # Narration / pensées : on GARDE le plan courant (pas de
                # va-et-vient de zoom entre chaque réplique et chaque pensée).
                # Seul un changement de lieu ou une caméra jamais cadrée
                # impose un plan large, posé en coupe sèche.
                never_framed = not store._focus_last_params
                if scene_changed or never_framed:
                    cinematic_reset(t=0.0)
                    return
                last_tag = store._focus_last_params.get("tag")
                if (last_tag not in (None, "__NARRATOR__", "__STATIC_BACKGROUND__", "__NO_AUTOFOCUS__")
                        and not renpy.showing(last_tag, layer="master")):
                    # Le dernier locuteur a quitté le plan : revenir au large.
                    cinematic_reset(t=CINEMA_FOCUS_TIME)
                return

            last_tag = store._focus_last_params.get("tag") if store._focus_last_params else None
            if last_tag == tag and not scene_changed:
                # Même locuteur : ne pas recréer le transform, car cela
                # relancerait le travelling et réinitialiserait le curseur.
                # Ses animations de bouche et son audio ont déjà été lancés.
                cinematic_speaker_lighting(tag)
                return

            # Coupe sèche à l'arrivée dans un lieu, recadrage nerveux sinon.
            cinematic_focus(tag, t=0.0 if scene_changed else CINEMA_FOCUS_TIME)

        def _cb(event, interact=True, **kwargs):
            _stage_cb(event, interact=interact, **kwargs)
            if event == "begin" and interact:
                kd_auto_broadcast_begin(tag)
                kd_play_queued_character_motion(tag)
                kd_listener_on_line(tag)
            elif event == "end" and interact:
                kd_auto_broadcast_end(tag)

        return _cb

# ------------------------------------------------------------
# Characters
# IMPORTANT: Les lignes "sans nom" utilisent narrator => callback reset
# ------------------------------------------------------------
define narrator = Character(
    None,
    what_prefix="", what_suffix="",
    callback=make_autofocus_cb("__NARRATOR__")
)

define n = Character(
    None,
    what_prefix="“", what_suffix="”",
    callback=make_autofocus_cb("__NARRATOR__")
)

define think = Character(
    None,
    what_color="#4AA3FF",
    italic=True,
    callback=make_autofocus_cb("__NARRATOR__")
)

define voix_off = Character(
    "Voix artificielle",
    what_prefix="“", what_suffix="”",
    callback=make_autofocus_cb("__NARRATOR__")
)

# Persos
define noam = DynamicCharacter("character_display_name('noam')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("noam"), image="noam")
define dg_noam = DynamicCharacter("'Noam ?'", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("dg_noam"), image="dg_noam")
define lysa = DynamicCharacter("character_display_name('lysa')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("lysa"), image="lysa")
define elias = DynamicCharacter("character_display_name('elias')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("elias"), image="elias")
define mara = DynamicCharacter("character_display_name('mara')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("mara"), image="mara")
define julian = DynamicCharacter("character_display_name('julian')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("julian"), image="julian")
define iris = DynamicCharacter("character_display_name('iris')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("iris"), image="iris")
define tomas = DynamicCharacter("character_display_name('tomas')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("tomas"), image="tomas")
define elen = DynamicCharacter("character_display_name('elen')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("elen"), image="elen")
define kael = DynamicCharacter("character_display_name('kael')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("kael"), image="kael")
define nyra = DynamicCharacter("character_display_name('nyra')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("nyra"), image="nyra")
define ryn = DynamicCharacter("character_display_name('ryn')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("ryn"), image="ryn")
define sael = DynamicCharacter("character_display_name('sael')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("sael"), image="sael")
define anya = DynamicCharacter("character_display_name('anya')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("anya"), image="anya")
define anya_inconnue = Character("Inconnue", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("anya"), image="anya")

define med1 = Character("Médiatrice", what_prefix="“", what_suffix="”")
define med2 = Character("Médiateur", what_prefix="“", what_suffix="”")
define cit_a = Character("Citoyenne", what_prefix="“", what_suffix="”")
define cit_b = Character("Citoyen", what_prefix="“", what_suffix="”")
define senior = Character("Médiateur senior", what_prefix="“", what_suffix="”")
define resp = Character("Responsable de séance", what_prefix="“", what_suffix="”")
define voix = Character("Voix du système", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("__NARRATOR__"))
define agent = Character("Agent de sécurité", what_prefix="“", what_suffix="”")
define resp_d = Character("Responsable de District", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("man"), image="man")
define tuto = Character("", what_prefix="(", what_suffix=")", what_color="#008000", callback=make_autofocus_cb("__NARRATOR__"))
define goumi = DynamicCharacter("character_display_name('goumi')", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("goumi"), image="goumi")
define robot = Character("Robot", what_prefix="“", what_suffix="”", callback=make_autofocus_cb("robot"))

define kami = DynamicCharacter(
    "character_display_name('kami')",
    what_prefix="« ", what_suffix=" »",
    who_color="#AFCBFF",
    callback=kami_diffusion_speaker_callback
)

# ---------------------------------------------------------------------------
# Transform
# ---------------------------------------------------------------------------

transform memory_idle:
    alpha 0.97
    zoom 1.02
    linear 6.0 zoom 1.03 xoffset 1 yoffset -1
    linear 6.0 zoom 1.02 xoffset -1 yoffset 1
    repeat

# ------------------------------------------------------------
# START
# ------------------------------------------------------------

label _init_cinema_params:
    $ CINEMA_ZOOM_BG = 1.85          # Gros plan solo; zoom réduit automatiquement en groupe
    $ CINEMA_CAM_Y = 0.41            # Cadrage relevé vers le visage
    $ CINEMA_SPRITE_ZOOM = 1.0       # Évite un double grossissement
    $ CINEMA_SPRITE_YPUSH = -80      # Relevé sprite (négatif = vers le haut)
    return


label splashscreen:
    # Le trailer conserve son chemin rapide. La validation de l'édition
    # évolutive reste obligatoire lors du prochain lancement normal.
    if persistent.trl_skip_splash:
        $ persistent.trl_skip_splash = False
        return

    scene black
    # Le presplash natif est maintenant noir. Un seul logo est présenté.
    $ _kd_boot_durations = (4.6, 8.0, 7.0) if not persistent.kd_cinematic_boot_v2_seen else (3.2, 5.2, 4.6)
    $ _kd_boot_shot = 0
    play sound "audio/infinara_cinematic.wav"
    while _kd_boot_shot < 3:
        call screen kd_commercial_boot(_kd_boot_shot, _kd_boot_durations[_kd_boot_shot])
        if _return == "skip":
            $ _kd_boot_shot = 3
        else:
            $ _kd_boot_shot += 1
    $ kd_boot_mark_seen()
    stop sound fadeout 0.55
    scene black

    if not persistent.kd_evolution_ack:
        call screen kd_evolution_information(first_launch=True)

    return

label patreon_ending:
    scene black
    with Dissolve(0.5)

    scene expression "images/background/cg/bg_patreon.png" at adaptive_fullscreen
    with Dissolve(1.0)
    $ renpy.pause(6.0, hard=True)
    scene black
    with Dissolve(1.0)

    call screen save

    $ renpy.pause(3.0, hard=True)
    $ renpy.full_restart()

label start:
    call _init_cinema_params from _call__init_cinema_params
    $ lock_nsfw_content()
    $ restore_unlocked_arguments()
    # A roadmap teleport restarts the game with all defaults restored.
    # Consume its destination only after the new store is initialized.
    $ _roadmap_clean_label = roadmap_restore_clean_jump()
    if _roadmap_clean_label:
        jump expression _roadmap_clean_label
    if roadmap_target_label:
        $ _target = roadmap_target_label
        $ roadmap_target_label = None
        jump expression _target
    if story_map_target_label:
        $ _target = story_map_target_label
        $ story_map_target_label = None
        jump expression _target
    jump _0_CANON


# ------------------------------------------------------------
# Rappel usage :
# $ bg_show("bg_cg006", at_list=[adaptive_fullscreen], blurred=False)
# $ showGroup([("noam", "neutre", 0.30), ("lysa", "neutre", 0.70)])
# ------------------------------------------------------------

# Central fullscreen rule: applies to narrative background tags, not sprites or UI.
# Explicit at-lists remain in their original order after the cover transform.
init 100 python:
    import re as _kd_fullscreen_re

    def kd_is_narrative_background(name):
        parts = name.split() if isinstance(name, str) else (name if isinstance(name, (tuple, list)) else ())
        if not parts:
            return False
        tag = str(parts[0]).lower()
        return (tag == "bg" or tag.startswith(("bg_", "couloir_"))
                or tag in ("noam_salle_bain", "stockage", "door_destination_bg")
                or bool(_kd_fullscreen_re.fullmatch(r"cg[0-9]+(?:_[0-9]+)?|(?:chambre|cafeteria|archive|canon|conclave|dortoir|gymnase|infirmerie|maintenance|observation|repos|sas)[0-9]+(?:_[0-9]+)?", tag)))

    _kd_previous_config_show = config.show

    def kd_fullscreen_show(name, at_list=None, *args, **kwargs):
        transforms = list(at_list or ())
        tag = kwargs.get("tag")
        layer = kwargs.get("layer")
        if layer in (None, "master", "bgcam") and (kd_is_narrative_background(name) or kd_is_narrative_background(tag)):
            if adaptive_fullscreen not in transforms and cover_screen not in transforms:
                transforms.insert(0, adaptive_fullscreen)
        return _kd_previous_config_show(name, transforms, *args, **kwargs)

    config.show = kd_fullscreen_show
