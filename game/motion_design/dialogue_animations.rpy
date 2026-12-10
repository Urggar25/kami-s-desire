# ============================================================
# Animations automatiques de dialogue
#
# Les effets sont derives du texte affiche, apres retrait des balises Ren'Py.
# Ils restent purement visuels et n'ajoutent aucune pause au dialogue.
# ============================================================

default persistent.dialogue_animations = True


init -2 python:
    import re as _dialogue_re
    import random as _dialogue_random
    from functools import partial as _dialogue_partial

    # Effets réservés aux vrais éclats : un simple « ! » ou « ? » ne déclenche
    # plus rien (avant : ~3 100 secousses et ~6 100 sons sur le jeu entier,
    # ce qui vidait l'effet de son sens). Seuls ?!, !! et !!! réagissent.
    _DIALOGUE_SHAKE_PROFILES = {
        "exclaim_medium": (7, 0.20, 0.45),
        "exclaim_strong": (14, 0.28, 0.60),
    }

    _DIALOGUE_EDGE_PROFILES = ("exclaim_medium", "exclaim_strong", "question_strong")

    _DIALOGUE_SFX_PROFILES = {
        "question_strong": ("audio/sfx_question.mp3", 0.90),
        "exclaim_medium": ("audio/sfx_exclamation.mp3", 0.85),
        "exclaim_strong": ("audio/sfx_exclamation.mp3", 1.00),
    }

    def dialogue_effect_profile(text):
        """Retourne l'effet de ponctuation le plus expressif de la replique."""
        if not getattr(persistent, "dialogue_animations", True):
            return "none"

        clean = _dialogue_re.sub(r"\{[^{}]*\}", "", text or "")
        bang_runs = _dialogue_re.findall(r"!+", clean)
        question_runs = _dialogue_re.findall(r"\?+", clean)
        max_bangs = max([len(run) for run in bang_runs] or [0])
        max_questions = max([len(run) for run in question_runs] or [0])

        if max_bangs >= 3:
            return "exclaim_strong"
        # Réplique criée en MAJUSCULES : traitée comme un éclat fort.
        letters = [ch for ch in clean if ch.isalpha()]
        if len(letters) >= 6 and (max_bangs or max_questions):
            caps_ratio = sum(1 for ch in letters if ch.isupper()) / float(len(letters))
            if caps_ratio >= 0.7:
                return "exclaim_strong"
        if "?!" in clean or "!?" in clean or (max_bangs and max_questions):
            return "exclaim_medium"
        if max_bangs >= 2:
            return "exclaim_medium"
        if max_bangs == 1:
            return "exclaim_soft"
        if max_questions >= 2:
            return "question_strong"
        if max_questions == 1:
            return "question"
        if "..." in clean or "…" in clean:
            return "suspense"
        return "none"

    def dialogue_effect_color(profile):
        if profile == "exclaim_strong":
            return "#ff405c"
        if profile in ("exclaim_medium", "exclaim_soft"):
            return "#ffb84d"
        if profile in ("question", "question_strong"):
            return "#5cd3ff"
        return "#a98cff"

    def dialogue_edge_transform(profile):
        return getattr(store, "dialogue_edge_" + profile, store.dialogue_edge_none)

    def _dialogue_layer_shake(trans, st, at, intensity, duration, vertical):
        if st >= duration:
            trans.xoffset = 0
            trans.yoffset = 0
            trans.zoom = 1.0
            return None

        damp = 1.0 - (st / duration)
        # Même oscillation sur le décor et les sprites ; marge calculée
        # depuis le déplacement réel plutôt qu\'un overscan fixe insuffisant.
        trans.xoffset = int(_kd_geometry_math.sin(st * 97.0) * intensity * damp)
        trans.yoffset = int(_kd_geometry_math.sin(st * 131.0) * intensity * damp * vertical)
        trans.zoom = 1.0 + 2.0 * max(abs(trans.xoffset) / float(config.screen_width),
                                     abs(trans.yoffset) / float(config.screen_height))
        return 0.0

    def _dialogue_camera_base(layer):
        """Recompose la camera courante avant d'y superposer une secousse."""
        x, y, z = cam_current(layer)
        x, y, z = kd_camera_pose(x, y, z)
        dx, dy = kd_camera_offsets(x, y, z, config.screen_width, config.screen_height)
        return cam_runtime(dx0=dx, dy0=dy, z0=z, dx1=dx, dy1=dy, z1=z, t=0.0,
                           speaker_mode=(z >= CINEMA_SPEAKER_ZOOM_MIN))

    def start_dialogue_animation(text, speaker=None):
        """Déclenche les effets de ponctuation, sans secouer la caméra pour Kami."""
        profile = dialogue_effect_profile(text)
        if profile == "none" or renpy.is_skipping():
            return

        sound_settings = _DIALOGUE_SFX_PROFILES.get(profile)
        if sound_settings is not None:
            sound_path, sound_volume = sound_settings
            if renpy.loadable(sound_path):
                renpy.sound.play(sound_path, relative_volume=sound_volume)

        # Kami parle via les écrans de diffusion : ses exclamations ne doivent
        # pas provoquer de secousse automatique de la caméra. Les effets sonores
        # et le reste de l'interface de dialogue restent inchangés.
        kami_name = character_display_name("kami")
        if speaker is not None and str(speaker) in (str(kami_name), "Kami"):
            return

        shake_settings = _DIALOGUE_SHAKE_PROFILES.get(profile)
        if shake_settings is None:
            return

        intensity, duration, vertical = shake_settings
        for layer in ("bgcam", "master"):
            motion = Transform(function=_dialogue_partial(
                _dialogue_layer_shake, intensity=intensity, duration=duration, vertical=vertical,
            ), xalign=0.5, yalign=0.5, subpixel=True)
            base = _dialogue_camera_base(layer)
            renpy.show_layer_at([base, motion], layer=layer)


transform dialogue_edge_none:
    alpha 0.0

transform dialogue_edge_exclaim_strong:
    alpha 0.0
    linear 0.05 alpha 0.52
    easeout 0.38 alpha 0.0

transform dialogue_edge_exclaim_medium:
    alpha 0.0
    linear 0.06 alpha 0.34
    easeout 0.30 alpha 0.0

transform dialogue_edge_exclaim_soft:
    alpha 0.0
    linear 0.06 alpha 0.20
    easeout 0.24 alpha 0.0

transform dialogue_edge_question:
    alpha 0.0
    easeout 0.16 alpha 0.26
    easein 0.34 alpha 0.0

transform dialogue_edge_question_strong:
    alpha 0.0
    easeout 0.16 alpha 0.30
    easein 0.40 alpha 0.0

transform dialogue_edge_suspense:
    alpha 0.0
    easeout 0.35 alpha 0.18
    easein 0.55 alpha 0.0


transform dialogue_strong_flash:
    alpha 0.0
    linear 0.035 alpha 0.13
    easeout 0.16 alpha 0.0


screen dialogue_punctuation_overlay(what):
    $ profile = dialogue_effect_profile(what)

    if profile in _DIALOGUE_EDGE_PROFILES:
        $ effect_color = dialogue_effect_color(profile)
        $ edge_motion = dialogue_edge_transform(profile)
        fixed:
            xfill True
            yfill True
            at edge_motion

            add Solid(effect_color) xpos 0 ypos 0 xsize config.screen_width ysize 7
            add Solid(effect_color) xpos 0 ypos (config.screen_height - 7) xsize config.screen_width ysize 7
            add Solid(effect_color) xpos 0 ypos 0 xsize 7 ysize config.screen_height
            add Solid(effect_color) xpos (config.screen_width - 7) ypos 0 xsize 7 ysize config.screen_height

        if profile == "exclaim_strong":
            add Solid(effect_color) at dialogue_strong_flash
