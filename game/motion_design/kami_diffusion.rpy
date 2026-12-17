# Diffusion Kami : rendu plein écran et composition des PNG indépendants.
# Images : images/background/kami_diffusion/<expression>[_parle|_gene|_anim].png
# Ordre : fond > reflet Kami > Kami > reflet gêne > gêne > reflet anim > anim.
# Les anciennes CG restent un recours pour les expressions sans nouveaux PNG.

default kami_diffusion_effect_kind = None
default kami_diffusion_effect_started = 0.0
default kami_diffusion_mouth_started = 0.0
default kd_kami_dialogue_pose = None

init -3 python:
    import time
    import re as _kami_markup_re

    KAMI_DIFFUSION_DIR = "images/background/kami_diffusion/"
    KAMI_DIFFUSION_EXPRESSIONS = (
        "amour", "champagne", "colere", "gene", "einstein", "fier",
        "meteo", "professeur", "taquin", "triste", "zen", "neutre"
    )
    _kami_diffusion_cache = {}

    # Les anciennes scènes conservent leur nom, mais utilisent les
    # nouvelles textures (y compris _parle, _gene et _anim).
    KAMI_DIFFUSION_ALIASES = {
        "einstein": "professeur",
        "meteo": "professeur",
        "zen": "champagne",
        "triste": "gene",
        "desespoir": "gene",
    }

    def kami_diffusion_normalize(expression):
        expression = KAMI_DIFFUSION_ALIASES.get(expression, expression)
        return expression if expression in KAMI_DIFFUSION_EXPRESSIONS else "neutre"

    def kami_diffusion_asset(filename):
        return KAMI_DIFFUSION_DIR + filename + ".png"

    def kami_diffusion_existing(paths):
        for path in paths:
            if renpy.loadable(path):
                return path
        return None

    def _kami_diffusion_manual_tag():
        for layer in ("master", "bgcam"):
            for tag in renpy.get_showing_tags(layer=layer):
                if tag.startswith("bg_diffusion_") and tag != KAMI_DIALOGUE_TAG:
                    return tag
        return None

    def kami_diffusion_current_expression():
        if _kami_dialogue_visible() and store.kd_kami_dialogue_pose is not None:
            return store.kd_kami_dialogue_pose
        tag = _kami_diffusion_manual_tag()
        return kami_diffusion_normalize(tag[len("bg_diffusion_"):]) if tag else "neutre"

    def kami_diffusion_on_dialogue(text):
        # Nettoyer les balises Ren'Py, afin de ne pas déclencher sur un attribut.
        clean = _kami_markup_re.sub(r"\{[^{}]*\}", "", text or "")
        if "..." in clean or "…" in clean:
            kind = "gene"
        elif "!" in clean:
            kind = "anim"
        else:
            kind = None
        store.kami_diffusion_effect_kind = kind
        store.kami_diffusion_effect_started = time.time()

    def _kami_diffusion_fullscreen(path):
        # Les nouvelles textures sont des images en coordonnées écran.
        # Appliquer la même transformation à TOUS les calques maintient
        # leurs positions exactement alignées, quelle que soit la fenêtre.
        return Transform(Image(path), fit="cover",
                         xysize=(config.screen_width, config.screen_height))

    # Limites de la vitre du fond bg_diffusion_fond (image de référence).
    # Évite d'appliquer les balayages au cadre métallique.
    def _kami_monitor_rect():
        w, h = config.screen_width, config.screen_height
        return (int(w * 0.045), int(h * 0.087),
                int(w * 0.910), int(h * 0.802))

    def _kami_screen_fx():
        # Fines lignes derrière la vitre, sans rectangle cyan uniforme.
        # Leur transparence faible préserve les blancs et le dessin.
        key = ("crt_screen_v2", config.screen_width, config.screen_height)
        cached = _kami_diffusion_cache.get(key)
        if cached is not None:
            return cached
        x, y, w, h = _kami_monitor_rect()
        children = []
        spacing = max(7, int(config.screen_height / 130))
        for i, yy in enumerate(range(y, y + h, spacing)):
            strength = (0.020, 0.040, 0.025, 0.015)[i % 4]
            children.append(Transform(
                Solid("#061d2b"), xpos=x, ypos=yy,
                xysize=(w, 1), alpha=strength))
        result = Fixed(*children,
                       xysize=(config.screen_width, config.screen_height))
        _kami_diffusion_cache[key] = result
        return result

    def _kami_diffusion_ghost(path):
        # Léger halo derrière le personnage, comme sur un écran cathodique.
        return Transform(_kami_diffusion_fullscreen(path),
                         matrixcolor=TintMatrix("#32d6ed"),
                         alpha=0.16, blur=12, xoffset=2, yoffset=1)

    def _kami_diffusion_tinted(path):
        # Équivalent visuel d'une superposition cyan de Paint.NET : la teinte
        # affecte uniquement les pixels opaques du sprite, pas tout le cadre.
        # Le contraste du visage reste lisible, contrairement à un voile uni.
        return Transform(_kami_diffusion_fullscreen(path),
                         matrixcolor=TintMatrix("#6ce8fa"))

    def _kami_diffusion_composite(fond, main, gene=None, anim=None, pose=(0, 0, 1.0)):
        key = ("crt_frame_tinted_v4", fond, main, gene, anim, pose,
               config.screen_width, config.screen_height)
        cached = _kami_diffusion_cache.get(key)
        if cached is not None:
            return cached
        children = [_kami_diffusion_fullscreen(fond)]
        dx, dy, opacity = pose
        for path in (main, gene, anim):
            if path:
                children.append(Transform(_kami_diffusion_ghost(path), xoffset=dx, yoffset=dy, alpha=opacity))
                children.append(Transform(_kami_diffusion_tinted(path), xoffset=dx, yoffset=dy, alpha=opacity))
        # Le traitement de l'écran passe PAR-DESSUS les personnages.
        children.append(_kami_screen_fx())
        result = Fixed(*children,
                       xysize=(config.screen_width, config.screen_height))
        _kami_diffusion_cache[key] = result
        return result

    def _kami_diffusion_scan_sweep(st):
        # Balayage lumineux doux qui se déplace lentement de haut en bas.
        x, y, w, h = _kami_monitor_rect()
        period = 6.2
        phase = (st % period) / period
        sweep_y = y + int(h * phase)
        band_h = max(3, int(h * 0.016))
        return Transform(Solid("#78dbeb"), xpos=x, ypos=sweep_y,
                         xysize=(w, min(band_h, y+h-sweep_y)), alpha=0.035)

    def _kami_diffusion_scale(displayable):
        # Aucun dézoom : bg_diffusion_fond couvre toute la surface de jeu.
        # Le transform adaptive_fullscreen des scènes reste compatible.
        return displayable

    def kami_diffusion_frame(st, at, expression):
        expression = kami_diffusion_normalize(expression)
        fond = kami_diffusion_asset("bg_diffusion_fond")
        idle = kami_diffusion_asset(expression)
        # Ne PAS superposer un ancien fond composite à un nouveau sprite.
        if not renpy.loadable(fond):
            return Solid("#06090e"), 0.10
        if not renpy.loadable(idle):
            # Les anciennes expressions sans sprite dédié restent affichables
            # sur le même fond commun, sans ancienne CG composite.
            idle = kami_diffusion_existing((
                kami_diffusion_asset("professeur"),
                kami_diffusion_asset("gene"),
            ))
            if idle is None:
                return _kami_diffusion_fullscreen(fond), 0.10

        # Même cadence de bouche que les autres sprites : alternance
        # instantanée, sans transition ni dissolve entre les deux textures.
        # Exception Kami : la bouche ne s’anime que pendant les 2 premières
        # secondes de chaque réplique, même si le texte reste à l’écran.
        speaking = (is_character_speaking("kami") and
                    0.0 <= time.time() - store.kami_diffusion_mouth_started < 2.0)
        talk = kami_diffusion_asset(expression + "_parle")
        main = talk if speaking and renpy.loadable(talk) and (st % 0.30) < 0.15 else idle

        gene = anim = None
        # L'effet de ponctuation dure 2 s, indépendamment de la bouche.
        age = time.time() - store.kami_diffusion_effect_started
        if 0.0 <= age < 2.0:
            if store.kami_diffusion_effect_kind == "gene":
                gene = kami_diffusion_existing((
                    kami_diffusion_asset(expression + "_gene"),
                    kami_diffusion_asset("gene_gene"),
                ))
            elif store.kami_diffusion_effect_kind == "anim":
                anim = kami_diffusion_existing((
                    kami_diffusion_asset(expression + "_anim"),
                ))
        # Le balayage est séparé des compositions en cache : animation
        # continue même pendant une pause, sans refaire les 100 scanlines.
        surface = Fixed(_kami_diffusion_composite(fond, main, gene, anim, kd_kami_glitch_pose(st)),
                        _kami_diffusion_scan_sweep(st),
                        xysize=(config.screen_width, config.screen_height))
        return surface, 0.06

    def kami_diffusion_display(expression):
        return DynamicDisplayable(kami_diffusion_frame, expression)

    # Pendant une réplique abrégée, on masque la salle sans effacer ses
    # sprites. L'alias reste un bg_diffusion pour les détecteurs existants.
    KAMI_DIALOGUE_TAG = "bg_diffusion_dialogue"
    KAMI_DIALOGUE_POSES = tuple(p for p in KAMI_DIFFUSION_EXPRESSIONS if p != "neutre") + ("desespoir",)

    # Les anciens textes traduits restent tels quels. Ren'Py exécute leur
    # propre statement say ; reprendre les indications de plateau de la
    # réplique source, pas le texte source ni un tableau indexé par les phrases.
    def _kami_source_direction(identifier):
        if not identifier:
            return None, None
        info = renpy.get_translation_info(identifier, language=None)
        if not info or len(info.source) != 1:
            return None, None
        code = info.source[0]
        pose = _kami_markup_re.match(r'^kami ([a-z_]+) ["\']', code)
        mode = _kami_markup_re.search(r'\(diffusion=["\']([a-z0-9_]+)["\']\)$', code)
        return (pose.group(1) if pose and pose.group(1) in KAMI_DIALOGUE_POSES else None,
                mode.group(1) if mode else None)

    def _kami_legacy_scene(pose, mode="plein_ecran", hud=False):
        # Dans les anciennes scènes plein écran, la diffusion appartient au
        # montage : elle remplace le décor et reste sur les réactions/pauses
        # jusqu'au prochain scene. Ne pas l'assimiler à l'overlay temporaire.
        transforms = [adaptive_fullscreen]
        for prefix, effect in (("memoire", memory_idle), ("chaleur", j10_heat)):
            if mode == prefix or mode.startswith(prefix + "_"):
                transforms.append(effect)
                mode = mode[len(prefix):].lstrip("_") or "plein_ecran"
                break
        if mode == "fondu_10":
            transition = Dissolve(.10)
        elif mode == "fondu_12":
            transition = Dissolve(.12)
        else:
            transition = {"plein_ecran": dissolve, "noir": fade, "secousse": vpunch,
                          "coupe": None, "sans": None}[mode]

        if mode != "sans":
            renpy.with_statement(None, paired=transition)
        kami_diffusion_end()
        renpy.scene(layer="master")
        renpy.show("bg_diffusion_" + pose, at_list=transforms, layer="master")
        if mode != "sans":
            renpy.with_statement(transition)
        if hud:
            renpy.show_screen("kami_broadcast_ui")

    class KDKamiCharacter(renpy.character.ADVCharacter):
        def __call__(self, what, *args, **kwargs):
            # Character.handle_say_attributes consomme les attributs avant
            # le callback "begin". Capturer ce qui est écrit sur CETTE ligne.
            attrs = renpy.get_say_attributes() or ()
            pose = next((a for a in reversed(attrs) if a in KAMI_DIALOGUE_POSES), None)
            mode = kwargs.pop("diffusion", None)
            if _preferences.language is not None and (pose is None or mode is None):
                source_pose, source_mode = _kami_source_direction(renpy.get_translation_identifier())
                pose, mode = pose or source_pose, mode or source_mode

            if pose is not None:
                if mode == "moniteur":
                    # Réglage seul : dans ces anciennes scènes, pas de
                    # diffusion ajoutée si la mise en scène procès est coupée.
                    trial_kami(pose)
                    pose = None
                elif mode in ("conclave", "conclave_memoire"):
                    if mode == "conclave_memoire":
                        trial_kami(pose)
                    if not kd_trial_live():
                        _kami_legacy_scene(pose)
                        pose = None
                elif mode is not None:
                    hud = mode.endswith("_hud")
                    _kami_legacy_scene(pose, mode[:-4] if hud else mode, hud=hud)
                    pose = None
                elif _kami_diffusion_manual_tag() is not None:
                    # Une nouvelle expression peut continuer un écran
                    # installé explicitement sans montrer le lieu au milieu.
                    _kami_legacy_scene(pose)
                    pose = None

            context = renpy.game.context()
            previous = getattr(context, "_kd_kami_say_pose", None)
            context._kd_kami_say_pose = kami_diffusion_normalize(pose) if pose is not None else None
            try:
                return super(KDKamiCharacter, self).__call__(what, *args, **kwargs)
            finally:
                context._kd_kami_say_pose = previous

    def _kami_dialogue_visible():
        return renpy.showing(KAMI_DIALOGUE_TAG, layer="master")

    def kami_diffusion_end(transition=False):
        """Retire seulement le fond automatique, pas une diffusion mise en scène à la main."""
        if _kami_dialogue_visible():
            renpy.hide(KAMI_DIALOGUE_TAG, layer="master")
            if transition and not renpy.is_skipping():
                renpy.transition(dissolve, layer="master")
        if store.kd_kami_dialogue_pose is not None:
            store.kd_kami_dialogue_pose = None

    def _kami_dialogue_show(pose):
        if _kami_dialogue_visible() and store.kd_kami_dialogue_pose == pose:
            return
        renpy.show("bg_diffusion_" + pose, tag=KAMI_DIALOGUE_TAG, layer="master",
                   at_list=[adaptive_fullscreen], zorder=200)
        store.kd_kami_dialogue_pose = pose
        if not renpy.is_skipping():
            renpy.transition(dissolve, layer="master")

    def _kami_dialogue_statement(name):
        # scene (avec ou sans with) reste prioritaire sur une pose de réplique.
        if name == "scene" and (getattr(store, "kd_kami_dialogue_pose", None) or _kami_dialogue_visible()):
            kami_diffusion_end()

    def _kami_dialogue_other_speaker(event, interact=True, kd_kami_speaker=False, kd_kami_keep=False, **kwargs):
        if event != "begin" or kd_kami_speaker or kd_kami_keep or not _kami_dialogue_visible():
            return
        # Un montage avec un ancien fond ou un portrait bc_show explicite
        # peut garder la diffusion pendant la réponse d'un représentant.
        if _kami_diffusion_manual_tag() is not None or (
                renpy.get_screen("kami_broadcast_ui") and store.broadcast_char is not None):
            return
        kami_diffusion_end(transition=True)

    def kami_diffusion_speaker_callback(event, interact=True, **kwargs):
        if event == "begin":
            dialogue = kwargs.get("what", "")
            pose = getattr(renpy.game.context(), "_kd_kami_say_pose", None)
            start_character_dialogue("kami", dialogue)
            play_dialogue_doublage("kami", dialogue)
            store.kami_diffusion_mouth_started = time.time()
            kami_diffusion_on_dialogue(dialogue)
            # En procès, ne pas couvrir le plateau : le même rendu est
            # utilisé dans l'écran géant, avec la pose choisie avant le plan.
            if kd_trial_live():
                if _kami_dialogue_visible():
                    kami_diffusion_end()
                if pose is not None:
                    trial_kami(pose)
            if getattr(store, "kd_trial_active", False) and kd_trial_on_line("kami", dialogue):
                return
            if pose is not None:
                _kami_dialogue_show(pose)
            # Même règle qu'avant pour les anciennes diffusions manuelles.
            cinema_lock_static_background()
        elif event == "end":
            # Au clic, arrêter le mouvement de bouche immédiatement.
            store.character_speaking_until.pop("kami", None)

init -1 python:
    for _kami_expression in KAMI_DIFFUSION_EXPRESSIONS:
        renpy.image("bg_diffusion_" + _kami_expression,
                    kami_diffusion_display(_kami_expression))
    renpy.image("bg_diffusion_desespoir", kami_diffusion_display("gene"))
    # Ces images transparentes donnent une grammaire à "kami pose"; seul
    # bg_diffusion (plein écran ou dans le procès) dessine effectivement Kami.
    for _kami_dialogue_pose in KAMI_DIALOGUE_POSES:
        renpy.image("kami " + _kami_dialogue_pose, Null())
    config.statement_callbacks.append(_kami_dialogue_statement)
    config.all_character_callbacks.append(_kami_dialogue_other_speaker)

    # Ren'Py 8.3.x sait charger un ancien id de traduction commençant par
    # un chiffre, mais sa grammaire l'interdit après « say … id ». Le
    # préfixe source est un simple échappement : restituer les clés natives
    # avant le jeu et rebrancher les anciennes traductions sans toucher tl/.
    def _kami_restore_numeric_ids():
        from copy import copy
        tr = renpy.game.script.translator
        prefix = "_kd_kami_id_"
        for legal, node in tuple(tr.default_translates.items()):
            if not legal.startswith(prefix):
                continue
            legacy = legal[len(prefix):]
            if not _kami_markup_re.fullmatch(r'[0-9][0-9a-f]{7}(?:_\d+)?', legacy):
                continue
            if legacy not in tr.default_translates:
                node.identifier = legacy
                del tr.default_translates[legal]
                tr.default_translates[legacy] = node
                continue
            # Si une future réplique identique réutilise automatiquement
            # cette clé, ne pas la déloger. La copie de la traduction est
            # reliée à la réplique explicite indépendamment de la première.
            for lang in tr.languages:
                localized = tr.language_translates.get((legacy, lang))
                if isinstance(localized, renpy.ast.TranslateSay):
                    alias = copy(localized)
                    alias.identifier = legal
                    alias.chain(node.after)
                    tr.language_translates[legal, lang] = alias
            if legacy in renpy.game.persistent._seen_translates:
                renpy.game.persistent._seen_translates.add(legal)
        tr.chain_translates()

init 50 python:
    _kami_restore_numeric_ids()
