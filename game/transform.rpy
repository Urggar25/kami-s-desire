# transform.rpy

transform char_active(xpos):
    xalign xpos yalign 1.0
    linear 0.15 zoom 1.15 alpha 1.0

transform char_inactive(xpos):
    xalign xpos yalign 1.0
    linear 0.15 zoom 1.0 alpha 0.4

transform char_idle(xpos):
    xalign xpos yalign 1.0
    zoom 1.0 alpha 1.0

transform char_group_fade_in(xpos):
    xalign xpos yalign 1.0
    zoom 1.0 alpha 0.0
    linear 0.35 alpha 1.0

# Entrée : glissé latéral depuis le bord le plus proche + fondu court.
transform char_group_enter(xpos, ypos=1.0, scale=1.0):
    subpixel True
    xalign xpos
    ypos ypos
    yanchor min(1.0, ypos)
    zoom scale
    yoffset 0
    matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(0.0) * SaturationMatrix(1.0)
    alpha 0.0
    xoffset (-80 if xpos < 0.5 else 80)
    easeout 0.15 alpha 1.0 xoffset 0

# Personnage déjà présent : déplacement vers sa nouvelle place, sans fondu.
transform char_group_move(xpos, ypos=1.0, from_x=None, scale=1.0, from_scale=None):
    subpixel True
    xalign (xpos if from_x is None else from_x)
    alpha 1.0
    zoom (scale if from_scale is None else from_scale)
    yoffset 0
    xoffset 0
    ypos ypos
    yanchor min(1.0, ypos)
    matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(0.0) * SaturationMatrix(1.0)
    easeout 0.17 xalign xpos zoom scale

transform char_group_exit(xpos, ypos=1.0, scale=1.0):
    subpixel True
    xalign xpos
    ypos ypos
    yanchor min(1.0, ypos)
    alpha 1.0
    zoom scale
    yoffset 0
    easein 0.14 alpha 0.0 xoffset (-60 if xpos < 0.5 else 60)


transform char_group_place(xpos, ypos=1.0, scale=1.0):
    subpixel True
    xalign xpos
    ypos ypos
    yanchor min(1.0, ypos)
    alpha 1.0
    zoom scale
    yoffset 0
    xoffset 0
    matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(0.0) * SaturationMatrix(1.0)

init python:

    GROUP_MAX_MEMBERS = 12
    # Temps bloquants des entrées/sorties de groupe (avant : 0.5 s chacun).
    GROUP_ENTER_TIME = 0.15
    GROUP_EXIT_TIME = 0.14
    GROUP_AUTO_X_MIN = -0.11
    GROUP_AUTO_X_MAX = 1.20
    GROUP_AUTO_X_MAX_SMALL = 1.10
    GROUP_AUTO_SMALL_MAX_MEMBERS = 5

    KD_GROUP_FORMATIONS = {
        1: ((0.5, 1, 0),),
        2: ((0.18, 1, 0), (0.82, 1, 1),),
        3: ((0.08, 0.98, 0), (0.5, 1, 2), (0.92, 0.98, 1),),
        4: ((0.04, 0.98, 2), (0.34, 0.94, 0), (0.66, 0.94, 1), (0.96, 0.98, 3),),
        5: ((0.02, 0.98, 3), (0.25, 0.94, 0), (0.5, 1, 4), (0.75, 0.94, 1), (0.98, 0.98, 2),),
        6: ((0.01, 0.96, 3), (0.19, 0.92, 0), (0.39, 0.97, 4), (0.61, 0.97, 5), (0.81, 0.92, 1), (0.99, 0.96, 2),),
        7: ((0.01, 0.96, 4), (0.16, 0.92, 0), (0.32, 0.96, 5), (0.5, 0.93, 1), (0.68, 0.96, 6), (0.84, 0.92, 2), (0.99, 0.96, 3),),
        8: ((0.01, 0.96, 4), (0.14, 0.92, 0), (0.28, 0.96, 5), (0.43, 0.93, 1), (0.57, 0.96, 6), (0.72, 0.93, 2), (0.86, 0.96, 7), (0.99, 0.92, 3),),
        9: ((0.01, 0.96, 5), (0.12, 0.93, 0), (0.25, 0.96, 6), (0.37, 0.93, 1), (0.5, 0.96, 7), (0.63, 0.93, 2), (0.75, 0.96, 8), (0.88, 0.93, 3), (0.99, 0.96, 4),),
        10: ((0.01, 0.96, 5), (0.11, 0.93, 0), (0.23, 0.96, 6), (0.34, 0.93, 1), (0.45, 0.96, 7), (0.55, 0.93, 2), (0.66, 0.96, 8), (0.77, 0.93, 3), (0.89, 0.96, 9), (0.99, 0.93, 4),),
        11: ((0.01, 0.96, 6), (0.1, 0.93, 0), (0.2, 0.96, 7), (0.3, 0.93, 1), (0.4, 0.96, 8), (0.5, 0.93, 2), (0.6, 0.96, 9), (0.7, 0.93, 3), (0.8, 0.96, 10), (0.9, 0.93, 4), (0.99, 0.96, 5),),
        12: ((0.01, 0.96, 6), (0.1, 0.93, 0), (0.19, 0.96, 7), (0.28, 0.93, 1), (0.37, 0.96, 8), (0.46, 0.93, 2), (0.54, 0.96, 9), (0.63, 0.93, 3), (0.72, 0.96, 10), (0.81, 0.93, 4), (0.9, 0.96, 11), (0.99, 0.93, 5),),
    }

    def kd_group_formation(count, index):
        return KD_GROUP_FORMATIONS[max(1,min(12,count))][index]

    def _group_auto_x(count, index):
        return kd_group_formation(count,index)[0]

    def kd_group_slots(members):
        # Assign only unspecified positions; reserve nearest slots for authored positions.
        slots = list(KD_GROUP_FORMATIONS[max(1,len(members))])
        available = list(range(len(slots)))
        assigned = {}
        for i,m in enumerate(members):
            if len(m)>2:
                nearest = min(available,key=lambda k:abs(slots[k][0]-float(m[2])))
                available.remove(nearest)
                assigned[i] = (m[2],1.0,i)
        for i,m in enumerate(members):
            if i not in assigned:
                k = available.pop(0)
                assigned[i] = slots[k]
        return assigned

    def _group_member_tuple(member, count, index):
        tag = member[0]
        expr = member[1] if len(member) > 1 else "neutre"
        x = member[2] if len(member) > 2 else _group_auto_x(count, index)
        return tag, expr, x

    # Composition ARCHIVE : trois ensembles, Nyra et Noam au centre.
    # Calibrage sur les visages du rendu J15, pas sur la seule hauteur
    # théorique du canevas (les personnages ont des marges alpha différentes).
    # Valeurs : centre écran, échelle, bas du sprite, profondeur.
    KD_CONCLAVE_SEAT_VERSION = 3
    KD_CONCLAVE_SEATS = (
        (.105,1.03,1.19,20), # Mara
        (.170,1.10,1.00,0),  # Elias
        (.250,1.04,1.21,20), # Elen
        (.305,1.10,1.015,0),# Tomas
        (.490,1.11,1.00,0),  # Iris
        (.895,1.02,1.20,20), # Julian
        (.570,1.05,1.20,20), # Noam
        (.680,1.12,1.00,0),  # Ryn
        (.745,1.04,1.21,20), # Sael
        (.835,1.12,1.005,0), # Lysa
        (.415,1.08,1.15,20), # Nyra
    )

    def kd_conclave_seat(index):
        center, scale, bottom, depth = KD_CONCLAVE_SEATS[index]
        width_ratio = (1024.0 * .60 * scale) / config.screen_width
        # xalign n'est pas le centre du sprite : il dépend de sa largeur.
        x = (center - width_ratio / 2.0) / max(.01, 1.0 - width_ratio)
        return x, bottom, scale, depth

    def kd_conclave_restore_geometry(tag):
        # Reprise d'une sauvegarde créée avant le changement de composition.
        st = store.char_state[tag]
        if st.get("group_conclave") and st.get("conclave_seat_version") != KD_CONCLAVE_SEAT_VERSION:
            members = list(store.group_members)
            if len(members) == 11 and tag in members:
                index = members.index(tag)
                x, y, scale, depth = kd_conclave_seat(index)
                # Les versions antérieures utilisaient la parité de l'index.
                base_z = st.get("zorder", 0) - (0 if index % 2 else 20)
                st.update(x=x, y=y, group_scale=scale, zorder=base_z+depth,
                          conclave_seat_version=KD_CONCLAVE_SEAT_VERSION)
                store.char_pos[tag] = x
                original = getattr(store, "kd_direction_original", {}).get(tag)
                if original is not None:
                    original.update(st)
                poses = getattr(store, "kd_direction_poses", {})
                if tag in poses:
                    _, facing, extra_depth = poses[tag]
                    store.kd_direction_poses = dict(poses, **{tag:(scale,facing,extra_depth)})
        return st

    def showGroup(members, y=1.0, layer="master", zorder=0, instant=False, layout=None):
        """
        members : liste de tuples (tag, expr) ou (tag, expr, x)
        ex: showGroup([("lysa","neutre",0.15), ("julian","sourire",0.5)])
        """
        if getattr(store, "kd_direction_active", False):
            kd_direct.end()
        if len(members) > GROUP_MAX_MEMBERS:
            raise Exception("showGroup accepte au maximum 12 personnages.")

        slots = kd_group_slots(members)
        safe_positions = kd_safe_group_positions(slots[i][0] for i in range(len(members)))
        # Grands groupes : étendre les centres jusqu’aux bords sans réduire les sprites.
        if len(members) >= 8:
            safe_positions = tuple(max(0.0, min(1.0, 0.5 + (x - 0.5) * 1.12)) for x in safe_positions)
        # Séance : les onze représentants restent à leurs places.
        conclave_layout = layout == "conclave" and len(members) == 11
        if conclave_layout:
            safe_positions = tuple(kd_conclave_seat(i)[0] for i in range(len(members)))
        normalized = [(m[0],m[1] if len(m)>1 else "neutre",safe_positions[i]) for i,m in enumerate(members)]
        # Un nouveau groupe doit entrer dans un plan large, et non dans le
        # gros plan hérité d\'un seul personnage.
        if len(members) >= 4 and not getattr(store, "_cinema_manual_override", False):
            cam_reset(t=0.0)

        next_tags = [tag for tag, expr, x in normalized]
        old_tags = list(getattr(store, "group_members", []))

        for tag in old_tags:
            if tag in next_tags:
                continue
            state = store.char_state.get(tag, {})
            old_layer = state.get("layer", layer)
            if not renpy.showing(tag, layer=old_layer):
                continue
            if instant:
                renpy.hide(tag, layer=old_layer)
                continue
            x = state.get("x", store.char_pos.get(tag, 0.5))
            expr = state.get("expr", "neutre")
            old_y = state.get("y", y)
            renpy.show(f"{tag} {expr}", tag=tag, at_list=[char_group_exit(x, old_y, state.get('group_scale',1.0))], layer=old_layer)

        if any(tag not in next_tags for tag in old_tags):
            if not instant:
                renpy.pause(GROUP_EXIT_TIME, hard=True)
            for tag in old_tags:
                if tag not in next_tags:
                    old_layer = store.char_state.get(tag, {}).get("layer", layer)
                    renpy.hide(tag, layer=old_layer)
                    store.char_pos.pop(tag, None)
                    store.char_state.pop(tag, None)

        entered = False
        for idx, (tag, expr, x) in enumerate(normalized):
            # Un personnage déjà présent ne refait pas de fondu d'entrée :
            # il glisse vers sa nouvelle place et change d'expression.
            already = tag in old_tags and renpy.showing(tag, layer=layer)
            from_x = store.char_state.get(tag, {}).get("x", x)
            store.char_pos[tag] = x
            scale, depth = slots[idx][1:]
            scale = kd_group_scale_cap(len(members))
            member_y = y
            if conclave_layout:
                _, member_y, scale, depth = kd_conclave_seat(idx)
            old_scale = store.char_state.get(tag, {}).get("group_scale", 1.0)
            store.char_state[tag] = dict(expr=expr, x=x, y=member_y, layer=layer, zorder=zorder + depth, group_scale=scale, group_manual=len(members[idx])>2, group_conclave=conclave_layout)
            if conclave_layout:
                store.char_state[tag]["conclave_seat_version"] = KD_CONCLAVE_SEAT_VERSION
            if instant:
                at = char_group_place(x, member_y, scale)
            elif already:
                at = char_group_move(x, member_y, from_x, scale, old_scale)
            else:
                at = char_group_enter(x, member_y, scale)
                entered = True
            renpy.show(f"{tag} {expr}", tag=tag, at_list=[at], layer=layer, zorder=zorder + depth)

        if entered and not instant:
            renpy.pause(GROUP_ENTER_TIME, hard=True)
        store.group_members = next_tags
        # Force l'autofocus à recadrer au prochain locuteur / à la prochaine narration.
        store._focus_last_params = dict(tag="__REGROUP__")

    def _group_single_allowed():
        # Ces entrées/sorties n'ont pas la main sur les plateaux spéciaux.
        return not (getattr(store, "kd_trial_active", False)
                    or getattr(store, "kd_direction_active", False))

    def group_enter(tag, expr="neutre", x=None, y=None, zorder=0, layer="master", animated=False):
        """Ajoute un seul acteur sans redisposer ni refilmer le groupe."""
        if not _group_single_allowed():
            return False
        members = list(store.group_members)
        if tag in members or renpy.showing(tag, layer=layer):
            return False
        if len(members) >= GROUP_MAX_MEMBERS:
            raise ValueError("group_enter accepte un maximum de 12 personnages.")
        if x is None:
            raise ValueError("group_enter attend un placement x explicite.")
        peers = [store.char_state[m] for m in members
                 if m in store.char_state and store.char_state[m].get("layer", "master") == layer
                 and renpy.showing(m, layer=layer)]
        if any(st.get("group_conclave") for st in peers):
            return False
        peer = min(peers, key=lambda st: abs(st.get("x", .5) - x)) if peers else {}
        y = peer.get("y", 1.0) if y is None else y
        scale = peer.get("group_scale", 1.0)
        at = char_group_enter(x, y, scale) if animated else char_group_place(x, y, scale)
        renpy.show("{} {}".format(tag, expr), tag=tag, at_list=[at], layer=layer, zorder=zorder)
        state = dict(store.char_state)
        state[tag] = dict(expr=expr, x=x, y=y, layer=layer, zorder=zorder,
                          group_scale=scale, group_manual=True, group_conclave=False)
        store.char_state = state
        store.char_pos = dict(store.char_pos, **{tag: x})
        store.group_members = members + [tag]
        # Ne pas changer le plan ni le locuteur actuel : le prochain say
        # utilisera naturellement la nouvelle liste de sprites visibles.
        if animated:
            renpy.pause(GROUP_ENTER_TIME)
        return True

    def group_exit(tag, animated=False):
        """Retire un seul acteur et libère son plan s'il le tenait."""
        if not _group_single_allowed() or tag not in store.group_members:
            return False
        state = store.char_state.get(tag, {})
        if state.get("group_conclave"):
            return False
        layer = state.get("layer", "master")
        if renpy.showing(tag, layer=layer):
            if animated:
                x = state.get("x", store.char_pos.get(tag, .5))
                y = state.get("y", 1.0)
                scale = state.get("group_scale", 1.0)
                attrs = renpy.get_attributes(tag, layer=layer) or ()
                image_name = " ".join((tag,) + tuple(attrs)) if attrs else "{} {}".format(tag, state.get("expr", "neutre"))
                renpy.show(image_name, tag=tag, at_list=[char_group_exit(x, y, scale)],
                           layer=layer, zorder=state.get("zorder", 0))
                renpy.pause(GROUP_EXIT_TIME)
            renpy.hide(tag, layer=layer)
        states = dict(store.char_state)
        positions = dict(store.char_pos)
        states.pop(tag, None)
        positions.pop(tag, None)
        store.char_state = states
        store.char_pos = positions
        store.group_members = [member for member in store.group_members if member != tag]
        if getattr(store, "_kd_closeup_tag", None) == tag:
            release_cam(t=0.0)
        elif (not getattr(store, "_cinema_manual_override", False)
              and (getattr(store, "_focus_last_params", None) or {}).get("tag") == tag):
            cinematic_reset(t=0.0)
        return True

    def hideGroup():
        """Cache tous les personnages du groupe actuel avec fade out"""
        if getattr(store, "kd_direction_active", False):
            kd_direct.end()
        members = list(store.group_members)
        for tag in members:
            state = store.char_state.get(tag, {})
            layer = state.get("layer", "master")
            if renpy.showing(tag, layer=layer):
                x = state.get("x", store.char_pos.get(tag, 0.5))
                y = state.get("y", 1.0)
                expr = state.get("expr", "neutre")
                renpy.show(f"{tag} {expr}", tag=tag, at_list=[char_group_exit(x, y, state.get('group_scale',1.0))], layer=layer)
        if members:
            renpy.pause(GROUP_EXIT_TIME, hard=True)
        for tag in members:
            layer = store.char_state.get(tag, {}).get("layer", "master")
            renpy.hide(tag, layer=layer)
            store.char_pos.pop(tag, None)
            store.char_state.pop(tag, None)
        store.group_members = []

    def on_speaking(event, interact, **kwargs):
        if event != "begin":
            return

        speaker = renpy.get_say_image_tag()
        members = getattr(store, "group_members", [])

        if not members:
            return

        if speaker is None:
            for tag in members:
                if tag in store.char_pos:
                    x = store.char_pos[tag]
                    renpy.show(tag, at_list=[char_idle(x)])
            return

        if speaker not in members:
            return

        for tag in members:
            if tag not in store.char_pos:
                continue
            x = store.char_pos[tag]
            if tag == speaker:
                renpy.show(tag, at_list=[char_active(x)])
            else:
                renpy.show(tag, at_list=[char_inactive(x)])

    # NOTE: système legacy remplacé par l'autofocus de script.rpy.
    # Ne PAS enregistrer on_speaking dans config.all_character_callbacks
    # (l'ancien code s'auto-réappendait à chaque ligne -> fuite).

transform eyelid_top_once(close=0.11, hold=0.04, open=0.16, overlap=80, amount=0.62):
    xpos 0
    ypos 0
    xanchor 0
    yanchor 0
    xsize config.screen_width
    ysize 0

    easein close ysize int(config.screen_height * amount) + overlap
    pause hold
    easeout open ysize 0


transform eyelid_bottom_once(close=0.11, hold=0.04, open=0.16, overlap=80, amount=0.38):
    xpos 0
    ypos config.screen_height
    xanchor 0
    yanchor 1.0
    xsize config.screen_width
    ysize 0

    easein close ysize int(config.screen_height * amount) + overlap
    pause hold
    easeout open ysize 0


screen blink_overlay_loop():
    zorder 999

    default seq = 0
    default seq2 = 0
    default next_delay = 3.5
    default next_delay2 = None   # None = pas de second blink programmé

    # IMPORTANT : pas de repeat ici.
    # On recrée le timer via un id qui dépend de seq.
    timer next_delay action [
        SetScreenVariable("seq", seq + 1),
        SetScreenVariable("next_delay", renpy.random.uniform(2.2, 5.6)),
        # 12% de chance de double blink
        SetScreenVariable("next_delay2", 0.11 if (renpy.random.random() < 0.12) else None),
    ] id ("blink_timer_%d" % seq)

    # Timer du double blink, recréé via seq2
    if next_delay2 is not None:
        timer next_delay2 action [
            SetScreenVariable("seq2", seq2 + 1),
            SetScreenVariable("next_delay2", None),
        ] id ("blink_timer2_%d" % seq2)

    # Blink principal (top + bottom synchrones)
    add Solid("#000") at eyelid_top_once()    id ("blink_top_%d" % seq)
    add Solid("#000") at eyelid_bottom_once() id ("blink_bot_%d" % seq)

    # Second blink (synchronisé aussi)
    add Solid("#000") at eyelid_top_once(close=0.09, hold=0.03, open=0.13)    id ("blink2_top_%d" % seq2)
    add Solid("#000") at eyelid_bottom_once(close=0.09, hold=0.03, open=0.13) id ("blink2_bot_%d" % seq2)

init python:
    blink_seq = 0

    def blink():
        global blink_seq
        blink_seq += 1
        renpy.show_screen("blink_once", seq=blink_seq)


# transform.rpy ou screens.rpy

screen blink_once(seq=0, close=0.11, hold=0.04, open=0.16):
    zorder 999

    # durée totale estimée (fermeture + hold + ouverture) + marge
    timer (close + hold + open + 0.02) action Hide("blink_once")

    add Solid("#000") at eyelid_top_once(close=close, hold=hold, open=open) id ("once_top_%d" % seq)
    add Solid("#000") at eyelid_bottom_once(close=close, hold=hold, open=open) id ("once_bot_%d" % seq)

# -----------------------------------
# Transition de jour :

transform day_card_slam:
    alpha 0.0
    zoom 1.6
    easein 0.30 alpha 1.0 zoom 1.0
    easeout 0.08 zoom 1.05
    easein 0.10 zoom 1.0

transform day_card_line_grow:
    xzoom 0.0
    pause 0.35
    easeout 0.45 xzoom 1.0

screen day_transition_card(day_label):
    zorder 100

    add Solid("#000")

    vbox:
        align (0.5, 0.5)
        spacing 16

        text "— CONCLAVE —" at day_card_line_grow:
            xalign 0.5
            size 26
            color "#5cd3ff"
            font "fonts/Rajdhani-SemiBold.ttf"
            kerning 10

        text _("Jour [day_label]") at day_card_slam:
            xalign 0.5
            size 110
            color "#FFFFFF"
            font "fonts/day_font.ttf"
            outlines [(4, "#0a1626", 0, 0)]

        add Solid("#5cd3ff", xysize=(600, 2)) xalign 0.5 at day_card_line_grow

screen chapter_transition_card(chapter_status, chapter_title):
    zorder 120
    modal True

    add Solid("#000")
    timer 5.0 action Return()

    vbox:
        align (0.5, 0.5)
        spacing 18

        text "— CONCLAVE —" at day_card_line_grow:
            xalign 0.5
            size 26
            color "#5cd3ff"
            font "fonts/Rajdhani-SemiBold.ttf"
            kerning 10

        text kd_tr(chapter_status) at day_card_slam:
            xalign 0.5
            size 48
            color "#9FE7FF"
            font "fonts/Rajdhani-SemiBold.ttf"
            kerning 4
            outlines [(2, "#0a1626", 0, 0)]

        add Solid("#5cd3ff", xysize=(720, 2)) xalign 0.5 at day_card_line_grow

        text kd_tr(chapter_title):
            xalign 0.5
            size 64
            color "#FFFFFF"
            font "fonts/day_font.ttf"
            outlines [(4, "#0a1626", 0, 0)]
            text_align 0.5

label show_chapter_title(chapter_status, chapter_title):

    scene black with fade
    play sound "audio/sfx_day_transition.wav"

    call screen chapter_transition_card(chapter_status, chapter_title)
    with Dissolve(0.4)

    return

label end_day(next_day, sleeping=False):

    stop music fadeout 1.0
    play sound "audio/sfx_day_transition.wav"

    $ previous_day = day_number(current_day)
    $ upcoming_day = day_number(next_day)

    if sleeping:
        # Un endormissement conserve le carton historique, comme une ellipse
        # franche entre la fermeture des yeux et le réveil suivant.
        $ day_counter_transition_active = True
        scene black with fade
        $ renpy.show_screen("day_transition_card", day_label=str(upcoming_day))
        $ renpy.pause(4.0, hard=True)
        $ renpy.hide_screen("day_transition_card")
        with Dissolve(0.4)
        $ current_day = upcoming_day
        $ day_counter_transition_active = False
    else:
        # Quand Noam est encore conscient, le cycle se met à jour directement
        # dans le HUD sans arracher le joueur à la scène en cours.
        $ day_counter_transition_active = True
        $ renpy.show_screen("day_counter_transition", old_day=previous_day, new_day=upcoming_day)
        $ renpy.pause(2.25, hard=True)
        $ current_day = upcoming_day
        $ renpy.hide_screen("day_counter_transition")
        $ day_counter_transition_active = False
    return

transform custom_title_card_anim:
    alpha 0.0
    yoffset 24
    zoom 0.96
    easeout 0.65 alpha 1.0 yoffset 0 zoom 1.0
    pause 3.2
    easein 0.75 alpha 0.0 yoffset -18 zoom 1.03


label show_custom_title(title_text="Temps libre"):

    play sound "audio/sfx_kami_alert.wav"
    scene black with Dissolve(0.35)
    $ translated_title_text = kd_tr(title_text)
    show expression Text(translated_title_text, size=84, color="#FFFFFF", font="fonts/day_font.ttf", outlines=[(2, "#5CD3FF55", 0, 0)]) as custom_title_card at truecenter, custom_title_card_anim
    pause 4.6
    hide custom_title_card
    return

transform day_fade_5s:
    alpha 0.0
    linear 0.8 alpha 1.0
    pause 3.4
    linear 0.8 alpha 0.0

screen day_transition(day_label):

    modal True
    zorder 100

    add Solid("#000")

    timer 5.0 action Hide("day_transition")

    frame:
        background None
        xalign 0.5
        yalign 0.5

        vbox at day_fade_5s:
            spacing 12
            xalign 0.5

            text _("Jour [day_label]"):
                size 84
                color "#FFFFFF"
                font "fonts/day_font.ttf"
                xalign 0.5

            add Solid("#FFFFFF", xysize=(600, 2)):
                xalign 0.5


# -----------------------------------
# Ecran pour Kami quand il parle :

# --- State ---
default broadcast_char = None
default broadcast_expr = "neutre"
default broadcast_on = False
# Sauvegarde temporaire des portraits automatiques : les mises en scène
# explicites avec bc_show/bc_hide restent prioritaires.
default kd_auto_broadcast_state = None

# Les modèles de personnages partagent un canevas proche de 1024x1536 et
# incluent déjà leur échelle dans images.rpy. Ce cadrage commun évite donc
# que les anciens réglages prévus pour les PNG coupent la tête du portrait.
default broadcast_px = -130
default broadcast_py = -10
default broadcast_pz = 1.18

# --- Transforms ---
transform broadcast_frame:
    xpos 40
    ypos 40
    anchor (0.0, 0.0)

transform broadcast_portrait:
    xpos 24
    ypos 32
    anchor (0.0, 0.0)
    zoom 0.9

transform broadcast_glass:
    alpha 0.10


# Ouverture / fermeture des diffusions de Kami.
# Le voile noir est au-dessus de la CG : contrairement à un HUD seul,
# l'image ne peut donc pas apparaître brutalement à la première frame.
transform kd_kami_black_reveal:
    alpha 1.0
    pause 0.16
    linear 0.18 alpha 0.91
    linear 0.18 alpha 0.72
    linear 0.23 alpha 0.37
    easeout 0.25 alpha 0.0

transform kd_kami_boot_label:
    alpha 0.0
    yoffset 14
    pause 0.09
    easeout 0.26 alpha 1.0 yoffset 0
    pause 0.35
    easeout 0.24 alpha 0.0 yoffset -8

transform kd_kami_hud_appear:
    alpha 0.0
    xoffset 24
    pause 0.35
    easeout 0.42 alpha 1.0 xoffset 0

transform kd_kami_live_pulse:
    alpha 0.45
    linear 0.7 alpha 1.0
    linear 0.7 alpha 0.45
    repeat

transform kd_kami_black_close:
    alpha 0.0
    linear 0.12 alpha 0.26
    linear 0.16 alpha 0.63
    easein 0.22 alpha 1.0

screen kd_kami_broadcast_closing():
    zorder 230
    add Solid("#000000") at kd_kami_black_close

screen kami_broadcast_ui(portrait_only=False):
    zorder 200

    if not portrait_only:
        # Recouvre *réellement* le décor de diffusion avant de le révéler en 1 s.
        add Solid("#000000") at kd_kami_black_reveal

        text "ÉTABLISSEMENT DE LA CONNEXION...":
            xpos 0.64
            ypos 0.075
            size 21
            color "#DEF5FF"
            outlines [(2, "#05131acc", 0, 0)]
            at kd_kami_boot_label

        fixed:
            xalign 0.97
            yalign 0.045
            xsize 245
            ysize 42
            at kd_kami_hud_appear

            add Solid("#061520ce")
            add Solid("#6CDCF5") xpos 9 ypos 10 xsize 5 ysize 22
            add Solid("#0DECC1") xpos 23 ypos 15 xsize 12 ysize 12 at kd_kami_live_pulse
            text "KAMI // EN DIRECT":
                xpos 45
                ypos 9
                size 19
                color "#D0F4FF"
                outlines [(1, "#07121f", 0, 0)]

        add Solid("#45c8e040") xpos 0.12 ypos 0.946 xsize 0.76 ysize 2 at kd_kami_hud_appear

    # Tout l'UI Kami n'apparaît QUE s'il y a un personnage en diffusion
    if broadcast_char is not None:
        text "DIFFUSION" xpos 0.90 ypos 0.03 size 18 color "#BFE8FF" outlines [(2, "#00000088", 0, 0)]

        fixed:
            xpos 40
            ypos 40
            anchor (0.0, 0.0)

            $ bw = 460
            $ bh = 600
            $ tilt = -8
            $ center_x = bw // 2
            $ center_y = bh // 2

            # Fond du cadre incliné
            add Solid("#E9F6FF22", xsize=bw, ysize=bh) at Transform(rotate=tilt, anchor=(0.5, 0.5), xpos=center_x, ypos=center_y)

            # Portrait avec marge + crop (ta version finale qui marche bien)
            add DynamicDisplayable(bc_portrait_dd) at Transform(
                rotate=tilt,
                anchor=(0.5, 0.5),
                xpos=center_x,
                ypos=center_y
            )

            # Nom du personnage
            text "[broadcast_char]":
                size 18
                color "#BFE8FF"
                outlines [(2, "#000000AA", 0, 0)]
                xpos 70
                ypos (bh - 40)
                at Transform(rotate=tilt, anchor=(0.0, 1.0))


# Le portrait reste disponible même dans les anciennes diffusions qui
# n'ouvrent pas explicitement l'interface d'annonce.
screen kd_auto_broadcast_ui():
    zorder 200
    use kami_broadcast_ui(portrait_only=True)

# À appeler après avoir affiché la première bg_diffusion.
# Le son d'annonce doit être joué AVANT, comme dans les scripts existants.
label KAMI_BROADCAST_WAIT_OPEN:
    $ renpy.pause(1.0, hard=True)
    return

# La fermeture prend 0,5 s et masque le BG jusqu'au dernier instant.
# On prépare une scène noire avant de retirer le voile pour empêcher le flash.
label KAMI_BROADCAST_CLOSE:
    show screen kd_kami_broadcast_closing
    $ renpy.pause(0.5, hard=True)
    scene black
    hide screen kami_broadcast_ui
    hide screen kd_kami_broadcast_closing
    return

init python:
    def bc_portrait_dd(st, at):
        """
        DynamicDisplayable avec marge pour rotation + crop final pour garder la taille exacte du cadre
        """
        if not store.broadcast_char:
            return Null(), 0

        bw = 460
        bh = 600

        # Marge pour absorber la rotation sans clipping (150 est parfait pour tilt -8°)
        margin = 150

        viewport_w = bw + 2 * margin
        viewport_h = bh + 2 * margin

        portrait = character_image(store.broadcast_char, store.broadcast_expr)
        dx, dy, dz = kd_bc_offset()

        d = Viewport(
            child=Transform(
                portrait,
                xpos=store.broadcast_px + margin + dx,   # offset pour centrer dans le grand viewport
                ypos=store.broadcast_py + margin + dy,
                zoom=store.broadcast_pz + dz
            ),
            xmaximum=viewport_w,
            ymaximum=viewport_h,
            draggable=False,
            mousewheel=False
        )

        # On ne garde que la zone centrale → cadre exact 460x600
        d = Crop((margin, margin, bw, bh), d)

        return d, 0.04

# --- Python helpers ---
init python:
    def bc_show(char_name, expr="neutre", px=None, py=None, pz=None, reaction=None):
        store.kd_bc_motion = None
        store.broadcast_on = True
        store.broadcast_char = char_name
        store.broadcast_expr = expr

        # px/py/pz restent acceptés pour ne pas casser les anciens appels,
        # mais les portraits composés ont désormais tous le même gros plan.
        # Le cadrage centre le visage et le haut du buste dans la diffusion.
        store.broadcast_px = -130
        store.broadcast_py = -10
        store.broadcast_pz = 1.18
        if reaction is None:
            reaction = {"colere":"anger", "colere2":"anger", "peur":"recoil", "panique":"shock", "surpris":"surprise", "choque":"shock", "gene":"hesitate"}.get(expr)
        if reaction:
            kd_bc_react(reaction)

        renpy.restart_interaction()

    def bc_hide():
        # On garde l'écran Kami, on enlève juste le portrait.
        store.broadcast_char = None
        store.kd_bc_motion = None
        renpy.restart_interaction()

    def bc_off():
        store.broadcast_on = False
        store.broadcast_char = None
        store.kd_bc_motion = None
        renpy.restart_interaction()

    def kd_auto_broadcast_begin(tag):
        # Détection de l'image réellement affichée, sur toutes les routes
        # (y compris les scripts du DLC), sans modifier les scripts traduits.
        if tag not in ("noam", "lysa", "elias", "mara", "julian", "iris",
                       "tomas", "elen", "kael", "nyra", "ryn", "sael"):
            return
        if not any(name.startswith("bg_diffusion_")
                   for layer in ("master", "bgcam")
                   for name in renpy.get_showing_tags(layer=layer)):
            return
        if store.kd_auto_broadcast_state is not None:
            kd_auto_broadcast_end(store.kd_auto_broadcast_state[0])
        has_ui = renpy.get_screen("kami_broadcast_ui") is not None
        if has_ui and store.broadcast_char == tag:
            # Un bc_show explicite a déjà posé le portrait : ne pas l'altérer.
            return
        state = (tag, store.broadcast_char, store.broadcast_expr,
                 store.broadcast_on, store.broadcast_px, store.broadcast_py,
                 store.broadcast_pz, not has_ui)
        store.kd_auto_broadcast_state = state
        if store.broadcast_char == tag:
            expr = store.broadcast_expr
        else:
            attrs = getattr(renpy, "get_say_attributes", lambda: ())() or ()
            expr = next(iter(attrs), "neutre")
        bc_show(tag, expr)
        if not has_ui:
            renpy.show_screen("kd_auto_broadcast_ui")

    def kd_auto_broadcast_end(tag):
        state = store.kd_auto_broadcast_state
        if state is None or state[0] != tag:
            return
        store.kd_auto_broadcast_state = None
        if state[7]:
            renpy.hide_screen("kd_auto_broadcast_ui")
        bc_hide()
        store.broadcast_char = state[1]
        store.broadcast_expr = state[2]
        store.broadcast_on = state[3]
        store.broadcast_px = state[4]
        store.broadcast_py = state[5]
        store.broadcast_pz = state[6]

label reset:
    $ broadcast_px = -130
    $ broadcast_py = -10
    $ broadcast_pz = 1.18

transform screen_shake:
    xoffset 0 yoffset 0
    linear 0.04 xoffset -20
    linear 0.04 xoffset 20
    linear 0.04 xoffset -15
    linear 0.04 xoffset 15
    linear 0.04 xoffset -8
    linear 0.04 xoffset 8
    linear 0.04 xoffset 0

transform heavy_shake:
    xoffset 0 yoffset 0
    linear 0.03 xoffset -15 yoffset -10
    linear 0.03 xoffset 15 yoffset 10
    linear 0.03 xoffset -10 yoffset 5
    linear 0.03 xoffset 10 yoffset -5
    linear 0.03 xoffset -5 yoffset 5
    linear 0.03 xoffset 5 yoffset -5
    linear 0.03 xoffset 0 yoffset 0
