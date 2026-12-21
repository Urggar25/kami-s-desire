# -----------------------------------------------------------------------
# NAVIGATION MANUELLE — Couloirs du Conclave
# -----------------------------------------------------------------------

default corridor_current = "dortoir"
default corridor_ui_target = None
default current_scene_active = None
default scripted_room_current = None

init python:
    CORRIDOR_FOR_ROOM = {
        "archive": "dortoir",
        "cafeteria": "cafeteria",
        "canon": "cafeteria",
        "conclave": "dortoir",
        "dortoir": "dortoir",
        "gymnase": "infirmerie",
        "infirmerie": "infirmerie",
        "livraison": "sas",
        "maintenance": "maintenance",
        "observation": "cafeteria",
        "repos": "cafeteria",
        "stockage": "sas",
    }

    CORRIDOR_LABELS = {
        "cafeteria": "Couloir de la cafétéria",
        "dortoir": "Couloir du dortoir",
        "infirmerie": "Couloir de l'infirmerie",
        "maintenance": "Couloir de maintenance",
        "sas": "Couloir du SAS",
    }

    MAP_ROOM_LABELS = {
        "archive": "Salle d'archive",
        "cafeteria": "Cafétéria",
        "canon": "Salle du canon",
        "conclave": "Conclave",
        "dortoir": "Dortoir",
        "gymnase": "Gymnase",
        "infirmerie": "Infirmerie",
        "livraison": "SAS de livraison",
        "maintenance": "Maintenance",
        "observation": "Observatoire",
        "repos": "Salle de repos",
        "stockage": "Stockage",
    }

    # (type, destination, texture interactive, libellé)
    CORRIDOR_INTERACTIONS = {
        "cafeteria": [
            ("room", "cafeteria", "porte_cafeteria.png", "Entrer dans la cafétéria"),
            ("room", "canon", "porte_canon.png", "Entrer dans la salle du canon"),
            ("room", "observation", "porte_observation.png", "Entrer dans l'observatoire"),
            ("room", "repos", "porte_repos.png", "Entrer dans la salle de repos"),
            ("corridor", "dortoir", "vers_couloir_dortoir.png", "Aller vers le dortoir"),
            ("corridor", "maintenance", "vers_couloir_maintenance.png", "Aller vers la maintenance"),
        ],
        "dortoir": [
            ("room", "archive", "porte_archive.png", "Entrer dans la salle d'archive"),
            ("room", "conclave", "porte_conclave.png", "Entrer dans le Conclave"),
            ("room", "dortoir", "porte_dortoir.png", "Entrer dans le dortoir"),
            ("corridor", "cafeteria", "vers_couloir_cafeteria.png", "Aller vers la cafétéria"),
            ("corridor", "infirmerie", "vers_couloir_infirmerie.png", "Aller vers l'infirmerie"),
        ],
        "infirmerie": [
            ("room", "gymnase", "porte_gymnase.png", "Entrer dans le gymnase"),
            ("room", "infirmerie", "porte_infirmerie.png", "Entrer dans l'infirmerie"),
            ("corridor", "dortoir", "vers_couloir_dortoir.png", "Aller vers le dortoir"),
            ("corridor", "maintenance", "vers_couloir_maintenance.png", "Aller vers la maintenance"),
            ("corridor", "sas", "vers_couloir_sas.png", "Aller vers le SAS"),
        ],
        "maintenance": [
            ("room", "maintenance", "porte_maintenance.png", "Entrer dans la maintenance"),
            ("corridor", "cafeteria", "vers_couloir_cafeteria.png", "Aller vers la cafétéria"),
            ("corridor", "infirmerie", "vers_couloir_infirmerie.png", "Aller vers l'infirmerie"),
        ],
        "sas": [
            ("room", "livraison", "porte_sas.png", "Entrer dans le SAS de livraison"),
            ("room", "stockage", "porte_stockage.png", "Entrer dans la salle de stockage"),
            ("corridor", "infirmerie", "vers_couloir_infirmerie.png", "Aller vers l'infirmerie"),
        ],
    }

    CORRIDOR_ROOM_LABELS = {
        "archive": "ARCHIVE_TP",
        "cafeteria": "CAFETERIA_TP",
        "canon": "CANON_TP",
        "conclave": "CONCLAVE_TP",
        "dortoir": "DORTOIR_TP",
        "gymnase": "GYMNASE_TP",
        "infirmerie": "INFIRMERIE_TP",
        "livraison": "LIVRAISON_TP",
        "maintenance": "MAINTENANCE_TP",
        "observation": "OBSERVATION_TP",
        "repos": "REPOS_TP",
        "stockage": "STOCKAGE_TP",
    }

    DOOR_ROOM_BACKGROUNDS = {
        "archive": "bg_archive",
        "cafeteria": "bg_cafeteria",
        "canon": "bg_canon",
        "conclave": "bg_conclave",
        "dortoir": "bg_dortoir",
        "gymnase": "bg_gymnase",
        "infirmerie": "bg_infirmerie",
        "livraison": "bg_sas",
        "maintenance": "bg_maintenance",
        "observation": "bg_observation",
        "repos": "bg_repos",
        "stockage": "bg_stockage",
        "chambre": "bg_chambre",
    }

    def corridor_for_room(room_key):
        if room_key and room_key.startswith("pnc_"):
            room_key = room_key[4:]
        if room_key == "chambre":
            room_key = "dortoir"
        return CORRIDOR_FOR_ROOM.get(room_key, "dortoir")

    def room_key_from_pnc_room(pnc_room_name):
        if isinstance(pnc_room_name, str) and pnc_room_name.startswith("pnc_"):
            room_key = pnc_room_name[4:]
            if room_key in CORRIDOR_ROOM_LABELS:
                return room_key
        return None

    def corridor_background(corridor_key):
        return "images/background/scene/couloir_{}.png".format(corridor_key)

    def corridor_interaction_path(corridor_key, filename):
        return "images/background/interact/couloir/{}/{}".format(corridor_key, filename)

    def map_room_selectable(room_key):
        if getattr(store, "exploration_libre_active", False):
            return exploration_libre_room_allowed(room_key)
        return True

    DEV16_ROUTE_DESTINATIONS = {
        "_DEV16_STOCKAGE": ("stockage", _("Rejoindre Nyra au stockage"), "bg_devoures_stockage"),
        "_DEV16_CONCLAVE": ("conclave", _("Rejoindre la réunion de crise au Conclave"), "bg_conclave"),
        "_DEV17_CAFE": ("cafeteria", _("Rejoindre la cafétéria"), "bg_devoures_cafeteria_table"),
        "_DEV17_RETURN_CAFE": ("cafeteria", _("Revenir à la cafétéria avec Elias"), "bg_devoures_cafeteria_table"),
        "_DEV18_CAFE": ("cafeteria", _("Rejoindre la cafétéria"), "bg_devoures_cafeteria_locked"),
        "_DEV18_CONCLAVE": ("conclave", _("Rejoindre le scrutin de 14 h au Conclave"), "bg_conclave"),
        "_DEV18_IRIS": ("dortoir", _("Prendre des nouvelles d’Iris dans sa chambre"), "bg_chambre_iris"),
        "_DEV18_PARTAGE": ("cafeteria", _("Rejoindre la cafétéria pour le partage du soir"), "bg_devoures_cafeteria_locked"),
        "_DEV19_IRIS": ("dortoir", _("Apporter le repas à Iris"), "bg_dortoir"),
        "_DEV19_IRIS_SANS_REPAS": ("dortoir", _("Prendre des nouvelles d’Iris"), "bg_dortoir"),
        "_DEV19_MAINTENANCE": ("maintenance", _("Demander conseil à Kael et Elias"), "bg_maintenance"),
        "_DEV19_DORTOIR": ("dortoir", _("Revenir dans sa chambre"), "couloir_dortoir"),
        "_DEV17_ATELIER": ("maintenance", _("Rejoindre Elias à la maintenance"), "bg_maintenance"),
        "_DEV16_CHAMBRE": ("dortoir", _("Retourner dans sa chambre"), "bg_dortoir"),
    }

    def corridor_target_enabled(corridor_key, target_type, target_key):
        stage = getattr(store, "current_scene_active", None)
        if stage in DEV16_ROUTE_DESTINATIONS:
            return target_type == "corridor" or (target_type == "room" and target_key == DEV16_ROUTE_DESTINATIONS[stage][0])
        if stage == "_19_ROUTE_CHAMBRE":
            return target_type == "corridor" or (target_type == "room" and target_key in ("repos", "dortoir"))
        if stage in ("_18_ROUTE_MAINTENANCE", "_18_ROUTE_OBSERVATION"):
            destination = {"_18_ROUTE_MAINTENANCE": "maintenance", "_18_ROUTE_OBSERVATION": "observation"}[stage]
            return target_type == "corridor" or (target_type == "room" and target_key == destination)
        if stage == "_17_ROUTE_CAFETERIA":
            return target_type == "corridor" or (target_type == "room" and target_key == "cafeteria")
        if stage in ("_16_ROUTE_CAFETERIA", "_16_ROUTE_STOCKAGE", "_16_ROUTE_KAEL", "_16_ROUTE_ARCHIVES"):
            destination = {"_16_ROUTE_CAFETERIA": "cafeteria", "_16_ROUTE_STOCKAGE": "stockage", "_16_ROUTE_KAEL": None, "_16_ROUTE_ARCHIVES": "archive"}[stage]
            return target_type == "corridor" or (target_type == "room" and target_key == destination)

        if getattr(store, "current_scene_active", None) == "_15_0_1_1_0_ROUTE_CAFETERIA":
            return corridor_key == "dortoir" and (target_type, target_key) == ("corridor", "cafeteria")

        if getattr(store, "current_scene_active", None) == "_15_0_1_1_0_ROUTE_OBSERVATION":
            return corridor_key == "cafeteria" and (target_type, target_key) == ("room", "observation")

        if getattr(store, "current_scene_active", None) == "_9_0_1_ROUTE_CONCLAVE":
            return corridor_key == "dortoir" and (target_type, target_key) == ("room", "conclave")

        if getattr(store, "current_scene_active", None) == "_6_0_1_ROUTE_CAFETERIA":
            if corridor_key == "dortoir":
                return (target_type, target_key) == ("corridor", "cafeteria")
            if corridor_key == "cafeteria":
                return (target_type, target_key) == ("room", "cafeteria")
            return False

        if getattr(store, "current_scene_active", None) == "_4_0_ROUTE_CHAMBRE_SOIR":
            if corridor_key == "cafeteria":
                return (target_type, target_key) == ("corridor", "dortoir")
            if corridor_key == "dortoir":
                return (target_type, target_key) in (
                    ("room", "dortoir"),
                    ("corridor", "cafeteria"),
                )
            return False

        if getattr(store, "current_scene_active", None) == "_4_0_ROUTE_CAFETERIA":
            if corridor_key == "dortoir":
                return (target_type, target_key) == ("corridor", "cafeteria")
            if corridor_key == "cafeteria":
                return (target_type, target_key) in (
                    ("room", "cafeteria"),
                    ("corridor", "dortoir"),
                )
            return False

        # J2 : tous les liens physiques du plan sont autorisés. Les pièces
        # restent filtrées par étape pour ne pas court-circuiter les scènes.
        day2_destinations = {
            "_2_ROUTE_CAFETERIA": ("cafeteria", "dortoir"),
            "_2_ROUTE_OBSERVATION": ("cafeteria", "observation"),
            "_2_ROUTE_GYMNASE": ("gymnase",),
            "_2_ROUTE_CAFETERIA_SOIR": ("cafeteria",),
            "_2_ROUTE_CHAMBRE_SOIR": ("dortoir",),
        }
        if stage in day2_destinations:
            return target_type == "corridor" or (target_type == "room" and target_key in day2_destinations[stage])

        if stage == "_3_ROUTE_CAFETERIA":
            if corridor_key == "dortoir":
                return (target_type, target_key) in (
                    ("room", "dortoir"),
                    ("corridor", "cafeteria"),
                )
            if corridor_key == "cafeteria":
                return (target_type, target_key) in (
                    ("room", "cafeteria"),
                    ("corridor", "dortoir"),
                )
            return False

        return target_type == "corridor" or map_room_selectable(target_key)

    def corridor_room_label(room_key):
        return CORRIDOR_ROOM_LABELS.get(room_key)

    def door_room_background(room_key):
        stage = DEV16_ROUTE_DESTINATIONS.get(getattr(store, "current_scene_active", None))
        image_name = stage[2] if stage and room_key == stage[0] else DOOR_ROOM_BACKGROUNDS.get(room_key)
        if image_name:
            return renpy.displayable(image_name)
        return Solid("#000")

    def door_corridor_background(corridor_key):
        return automatic_scene_lighting(Image(corridor_background(corridor_key)))


screen conclave_corridor(corridor_key=None, ambient_encounter=None):
    modal True
    zorder 200

    $ shown_corridor = corridor_key if corridor_key in CORRIDOR_INTERACTIONS else "dortoir"
    $ corridor_title = CORRIDOR_LABELS[shown_corridor]

    add Solid("#000")
    $ corridor_heat = j10_heat_cafeteria if shown_corridor == "cafeteria" else j10_heat
    if current_day == 10:
        add automatic_scene_lighting(corridor_background(shown_corridor)) at cover_screen, corridor_heat
    elif current_scene_active == "_16_ROUTE_CAFETERIA":
        add automatic_scene_lighting(corridor_background(shown_corridor)) at cover_screen, j16_headache_pulse
    else:
        add automatic_scene_lighting(corridor_background(shown_corridor)) at cover_screen

    $ day1_room_visited = {"archive": decouverte_salle_archive, "cafeteria": decouverte_cafeteria, "canon": decouverte_salle_canon, "gymnase": decouverte_gymnase, "infirmerie": decouverte_infirmerie, "maintenance": decouverte_salle_maintenance, "observation": decouverte_salle_observation, "repos": decouverte_salle_repos, "livraison": decouverte_sas, "stockage": decouverte_stockage} if current_day == 1 else {}
    for target_type, target_key, texture_name, target_text in CORRIDOR_INTERACTIONS[shown_corridor]:
        $ target_enabled = corridor_target_enabled(shown_corridor, target_type, target_key)
        $ interaction_path = corridor_interaction_path(shown_corridor, texture_name)
        $ day1_target_text = target_text + (_(" — déjà visité") if day1_room_visited[target_key] else _(" — à découvrir")) if target_type == "room" and target_key in day1_room_visited else target_text

        imagebutton:
            idle automatic_scene_lighting(interaction_path)
            hover automatic_scene_lighting(Transform(interaction_path, matrixcolor=BrightnessMatrix(0.25)))
            # Les calques de couloir couvrent parfois une grande partie du décor.
            # Les teinter lorsqu'ils sont désactivés crée alors des bandes visibles.
            insensitive automatic_scene_lighting(interaction_path)
            # Le shader ne modifie pas la géométrie des zones cliquables.
            focus_mask (interaction_path if current_day == 10 or current_scene_active == "_16_ROUTE_CAFETERIA" else True)
            xpos 0
            ypos 0
            at ([cover_screen, corridor_heat] if current_day == 10 else [cover_screen, j16_headache_pulse] if current_scene_active == "_16_ROUTE_CAFETERIA" else [cover_screen])
            sensitive target_enabled
            hovered SetVariable("corridor_ui_target", day1_target_text if target_enabled else "Accès indisponible")
            unhovered SetVariable("corridor_ui_target", None)
            action Return((target_type, target_key))

    if current_day == 1:
        $ day1_visited_count = sum((decouverte_salle_archive, decouverte_cafeteria, decouverte_salle_canon, decouverte_gymnase, decouverte_infirmerie, decouverte_salle_maintenance, decouverte_salle_observation, decouverte_salle_repos, decouverte_sas, decouverte_stockage))
        if day1_visited_count < 10:
            frame:
                xalign 0.98
                yalign 0.04
                padding (14, 8)
                background Solid("#101c29dd")
                text (_("Salles découvertes : %d / 10") % day1_visited_count) size 23 color "#d9edf5"

    # Ambient sprite is a non-interactive layer. Navigation stays available.
    default ambient_visible = ambient_encounter is not None
    if ambient_visible and ambient_encounter is not None and current_scene_active != "_9_0_1_ROUTE_CONCLAVE" and not kd_j78_corridor_encounters(shown_corridor):
        use kd_corridor_ambient_actor(ambient_encounter)
        timer 2.45 action SetScreenVariable("ambient_visible", False)

    use kd_j78_corridor_actors(shown_corridor)

    # Elen est visible dans le couloir. Le clic sur elle ou sur la porte
    # lance la rencontre une seule fois, sans menu de dialogue.
    if shown_corridor == "dortoir" and current_scene_active == "_9_0_1_ROUTE_CONCLAVE" and not j901_elen_route_seen:
        imagebutton:
            idle Transform(character_image("elen", "inquiet"), zoom=1.0)
            hover Transform(character_image("elen", "sourire"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Elen")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J9_ELEN")

    # J10 : les représentants sont cliquables, mais les portes restent accessibles.
    if shown_corridor == "dortoir" and current_scene_active == "_10_0_1_1_ROUTE_CAFETERIA" and not j10011_lysa_route_seen:
        imagebutton:
            idle Transform(character_image("lysa", "blase"), zoom=1.0)
            hover Transform(character_image("lysa", "neutre"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Lysa")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J10_LYSA")

    if shown_corridor == "dortoir" and current_scene_active == "_DEV17_CAFE" and not devoures_j17_lysa_seen:
        imagebutton:
            idle Transform(character_image("lysa", "blase"), zoom=1.0)
            hover Transform(character_image("lysa", "neutre"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", _("Parler à Lysa"))
            unhovered SetVariable("corridor_ui_target", None)
            action Return("_devoures_j17_lysa_couloir")

    if shown_corridor == "cafeteria" and current_scene_active == "_10_0_1_1_ROUTE_MAINTENANCE" and not j10011_julian_route_seen:
        imagebutton:
            idle Transform(character_image("julian", "sourire"), zoom=1.0)
            hover Transform(character_image("julian", "neutre"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Julian")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J10_JULIAN")

    if shown_corridor == "dortoir" and current_scene_active == "_11_0_1_1_ROUTE_OBSERVATION" and not j11011_nyra_route_seen:
        imagebutton:
            idle Transform(character_image("nyra", "raison"), zoom=1.0)
            hover Transform(character_image("nyra", "reflechit"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Nyra")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J11_NYRA")

    if shown_corridor == "dortoir" and current_scene_active == "_12_0_1_1_ROUTE_CAFETERIA" and not j12011_sael_route_seen:
        imagebutton:
            idle Transform(character_image("sael", "neutre"), zoom=1.0)
            hover Transform(character_image("sael", "sourire"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Sael")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J12_SAEL")

    if shown_corridor == "dortoir" and current_scene_active == "_12_0_1_1_ROUTE_VOTE" and not j12011_julian_route_seen:
        imagebutton:
            idle Transform(character_image("julian", "sourire"), zoom=1.0)
            hover Transform(character_image("julian", "taquin"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Julian")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J12_JULIAN")

    # J19 : Elen peut être interpellée lors des retours vers la chambre.
    if shown_corridor == "cafeteria" and current_scene_active == "_19_ROUTE_CHAMBRE" and not j19_elen_seen:
        imagebutton:
            idle Transform(character_image("elen", "inquiet"), zoom=1.0)
            hover Transform(character_image("elen", "sourire"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Elen")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J19_ELEN")

    # J18 : Julian est facultatif à la sortie de la cafétéria.
    if shown_corridor == "cafeteria" and current_scene_active == "_18_ROUTE_MAINTENANCE" and not j18_julian_seen:
        imagebutton:
            idle Transform(character_image("julian", "neutre"), zoom=1.0)
            hover Transform(character_image("julian", "sourire"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Julian")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J18_JULIAN")

    # J17 : Noam peut solliciter Lysa en chemin, sans imposer la rencontre.
    if shown_corridor == "dortoir" and current_scene_active == "_17_ROUTE_CAFETERIA" and not j17_lysa_seen:
        imagebutton:
            idle Transform(character_image("lysa", "blase"), zoom=1.0)
            hover Transform(character_image("lysa", "neutre"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Lysa")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J17_LYSA")

    # J16 : Julian reste facultatif, visible sur le chemin.
    if shown_corridor == "dortoir" and current_scene_active == "_16_ROUTE_CAFETERIA" and not j16_julian_seen:
        imagebutton:
            idle Transform(character_image("julian", "sourire"), zoom=1.0)
            hover Transform(character_image("julian", "inquiet"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Julian")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J16_JULIAN_WALK")

    # J15 : Elen est facultative avant l'arrivée au couloir de la cafétéria.
    if shown_corridor == "dortoir" and current_scene_active == "_15_0_1_1_0_ROUTE_CAFETERIA" and not j15_elen_route_seen:
        imagebutton:
            idle Transform(character_image("elen", "inquiet"), zoom=1.0)
            hover Transform(character_image("elen", "sourire"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Elen")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J15_ELEN")

    # J14 : conversations facultatives, déclenchées par un clic sur le personnage.
    if shown_corridor == "cafeteria" and current_scene_active == "_14_0_1_1_0_ROUTE_CAFETERIA" and not j14_tomas_route_seen:
        imagebutton:
            idle Transform(character_image("tomas", "raison"), zoom=1.0)
            hover Transform(character_image("tomas", "neutre"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Tomas")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J14_TOMAS")

    if shown_corridor == "cafeteria" and current_scene_active == "_14_0_1_1_0_ROUTE_SAEL" and not j14_lysa_route_seen:
        imagebutton:
            idle Transform(character_image("lysa", "blase"), zoom=1.0)
            hover Transform(character_image("lysa", "neutre"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            hovered SetVariable("corridor_ui_target", "Parler à Lysa")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("KD_ROUTE_J14_LYSA")

    # Rencontre du jour 4 réellement facultative : le joueur clique sur Nyra
    # avant d'entrer en cafétéria, comme les rencontres du jour 2 et du jour 3.
    if shown_corridor == "cafeteria" and current_scene_active == "_4_0_ROUTE_CAFETERIA" and not j4_route_optional_met:
        imagebutton:
            idle Transform(character_image("nyra", "neutre"), zoom=1.00)
            hover Transform(character_image("nyra", "reflechit"), zoom=1.00)
            focus_mask True
            xalign 0.53
            yalign 1.00
            hovered SetVariable("corridor_ui_target", "Aider Nyra avec les provisions")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("_4_0_ROUTE_MATIN_NYRA")

    if shown_corridor == "dortoir" and current_scene_active == "FIRST_CONCLAVE_ELEN_INTERACT":
        imagebutton:
            idle Transform(character_image("elen", "joie"), zoom=1.00)
            hover Transform(character_image("elen", "content"), zoom=1.00)
            focus_mask True
            xalign 0.50
            yalign 1.00
            hovered SetVariable("corridor_ui_target", "Parler à Elen")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("FIRST_CONCLAVE_ELEN_INTERACT")

    if shown_corridor == "cafeteria" and current_scene_active == "_2_ROUTE_CAFETERIA" and not day2_cafeteria_route_tomas_seen:
        imagebutton:
            idle Transform(character_image("tomas", "neutre"), zoom=1.00)
            hover Transform(character_image("tomas", "hesitation"), zoom=1.00)
            focus_mask True
            xalign 0.62
            yalign 1.00
            hovered SetVariable("corridor_ui_target", "Parler à Tomas")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("_2_ROUTE_CAFETERIA_TOMAS")

    if shown_corridor == "cafeteria" and current_scene_active == "_3_ROUTE_CAFETERIA" and not day3_cafeteria_route_julian_seen:
        imagebutton:
            idle Transform(character_image("julian", "joie"), zoom=1.00)
            hover Transform(character_image("julian", "sourire"), zoom=1.00)
            focus_mask True
            xalign 0.62
            yalign 1.00
            hovered SetVariable("corridor_ui_target", "Parler à Julian")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("_3_OPT_JULIAN_DIAL")

    if shown_corridor == "dortoir" and current_scene_active == "_2_ROUTE_OBSERVATION":
        if not day2_observation_route_mara_seen:
            imagebutton:
                idle Transform(character_image("mara", "mefiant"), zoom=1.00)
                hover Transform(character_image("mara", "taquin"), zoom=1.00)
                focus_mask True
                xalign 0.18
                yalign 1.00
                hovered SetVariable("corridor_ui_target", "Parler à Mara et Sael")
                unhovered SetVariable("corridor_ui_target", None)
                action Return("_2_APRES_MIDI_MARA_SAEL")

        if not day2_observation_route_lysa_seen:
            imagebutton:
                idle Transform(character_image("lysa", "triste"), zoom=1.00)
                hover Transform(character_image("lysa", "reflexion"), zoom=1.00)
                focus_mask True
                xalign 0.82
                yalign 1.00
                hovered SetVariable("corridor_ui_target", "Parler à Lysa et Elias")
                unhovered SetVariable("corridor_ui_target", None)
                action Return("_2_APRES_MIDI_LYSA_ELIAS")

    if shown_corridor == "infirmerie" and current_scene_active == "_2_ROUTE_OBSERVATION":
        if not day2_observation_route_sael_seen:
            imagebutton:
                idle Transform(character_image("sael", "neutre"), zoom=1.00)
                hover Transform(character_image("sael", "raison"), zoom=1.00)
                focus_mask True
                xalign 0.50
                yalign 1.00
                hovered SetVariable("corridor_ui_target", "Parler à Sael")
                unhovered SetVariable("corridor_ui_target", None)
                action Return("_2_APRES_MIDI_SAEL")

    if shown_corridor == "dortoir" and current_scene_active == "_2_ROUTE_GYMNASE" and not day2_route_gym_mara_tomas_seen:
        imagebutton:
            idle Transform(character_image("mara", "neutre"), zoom=1.00)
            hover Transform(character_image("mara", "taquin"), zoom=1.00)
            focus_mask True
            xalign 0.48
            yalign 1.00
            hovered SetVariable("corridor_ui_target", "Écouter Mara et Tomas")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("_2_ROUTE_GYMNASE_MARA_TOMAS")

    if shown_corridor == "infirmerie" and current_scene_active == "_2_ROUTE_GYMNASE" and not day2_route_gym_elen_sael_seen:
        imagebutton:
            idle Transform(character_image("elen", "joie"), zoom=1.00)
            hover Transform(character_image("elen", "content"), zoom=1.00)
            focus_mask True
            xalign 0.48
            yalign 1.00
            hovered SetVariable("corridor_ui_target", "Écouter Elen et Sael")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("_2_ROUTE_GYMNASE_ELEN_SAEL")

    if shown_corridor == "cafeteria" and current_scene_active == "_2_ROUTE_CAFETERIA_SOIR" and not day2_route_dinner_lysa_seen:
        imagebutton:
            idle Transform(character_image("lysa", "neutre"), zoom=1.00)
            hover Transform(character_image("lysa", "taquin"), zoom=1.00)
            focus_mask True
            xalign 0.55
            yalign 1.00
            hovered SetVariable("corridor_ui_target", "Parler à Lysa")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("_2_ROUTE_CAFETERIA_SOIR_LYSA")

    if shown_corridor == "cafeteria" and current_scene_active == "_4_0_ROUTE_CHAMBRE_SOIR" and not j4_soir_lysa_discussion:
        imagebutton:
            idle Transform(character_image("lysa", "neutre"), zoom=1.00)
            hover Transform(character_image("lysa", "sourire"), zoom=1.00)
            focus_mask True
            xalign 0.55
            yalign 1.00
            hovered SetVariable("corridor_ui_target", "Discuter avec Lysa")
            unhovered SetVariable("corridor_ui_target", None)
            action Return("_4_0_ROUTE_SOIR_LYSA")

    frame:
        xalign 0.02
        yalign 0.03
        xmaximum 500
        background Solid("#090d14dd")
        padding (18, 12)

        vbox:
            spacing 4
            text kd_tr(corridor_title):
                color "#E8F4FF"
                size 32
                xalign 0.0
                text_align 0.0
                outlines [(2, "#02060ccc", 0, 0)]

            if corridor_ui_target:
                text kd_tr(corridor_ui_target):
                    color "#A6D8FF"
                    size 22
                    xalign 0.0
                    text_align 0.0

    if exploration_libre_active:
        frame:
            xalign 0.03
            yalign 0.97
            background Solid("#0b1118d0")
            padding (16, 12)

            vbox:
                spacing 5
                text kd_tr(exploration_libre_title):
                    size 26
                    color "#A6D8FF"

                if exploration_libre_destination_room is not None:
                    text "Destination : [exploration_libre_destination_name()]":
                        size 20
                        color "#DCE8F7"
                    text "Les autres salles restent accessibles sur le chemin.":
                        size 15
                        color "#8FA8B8"
                elif exploration_libre_required_visits > 0:
                    text "Zones visitées : [len(exploration_libre_seen_rooms)]/[exploration_libre_required_visits]":
                        size 20
                        color "#DCE8F7"

    elif current_scene_active in DEV16_ROUTE_DESTINATIONS:
        frame:
            xalign 0.03
            yalign 0.97
            background Solid("#0b1118d0")
            padding (16, 12)
            vbox:
                spacing 5
                text _("OBJECTIF") size 18 color "#6FA6C6"
                text kd_tr(DEV16_ROUTE_DESTINATIONS[current_scene_active][1]) size 26 color "#A6D8FF"

    elif current_scene_active == "_19_ROUTE_CHAMBRE":
        frame:
            xalign 0.03
            yalign 0.97
            background Solid("#0b1118d0")
            padding (16, 12)
            vbox:
                spacing 5
                text "OBJECTIF" size 18 color "#6FA6C6"
                text "Rejoindre sa chambre" size 26 color "#A6D8FF"

    elif current_scene_active in ("_18_ROUTE_MAINTENANCE", "_18_ROUTE_OBSERVATION"):
        frame:
            xalign 0.03
            yalign 0.97
            background Solid("#0b1118d0")
            padding (16, 12)
            vbox:
                spacing 5
                text "OBJECTIF" size 18 color "#6FA6C6"
                text ("Retrouver Elias à la maintenance" if current_scene_active == "_18_ROUTE_MAINTENANCE" else "Rejoindre la salle d'observation") size 26 color "#A6D8FF"

    elif current_scene_active == "_17_ROUTE_CAFETERIA":
        frame:
            xalign 0.03
            yalign 0.97
            background Solid("#0b1118d0")
            padding (16, 12)
            vbox:
                spacing 5
                text "OBJECTIF" size 18 color "#6FA6C6"
                text "Rejoindre la cafétéria" size 26 color "#A6D8FF"

    elif current_scene_active in ("_16_ROUTE_CAFETERIA", "_16_ROUTE_STOCKAGE", "_16_ROUTE_KAEL", "_16_ROUTE_ARCHIVES"):
        frame:
            xalign 0.03
            yalign 0.97
            background Solid("#0b1118d0")
            padding (16, 12)
            vbox:
                spacing 5
                text "OBJECTIF" size 18 color "#6FA6C6"
                text ({"_16_ROUTE_CAFETERIA": "Chercher Kael à la cafétéria", "_16_ROUTE_STOCKAGE": "Rejoindre Nyra au stockage", "_16_ROUTE_KAEL": "Retourner dans la chambre", "_16_ROUTE_ARCHIVES": "Consulter son dossier aux archives"}[current_scene_active]) size 26 color "#A6D8FF"

    elif current_scene_active in ("_2_ROUTE_CHAMBRE_SOIR", "_4_0_ROUTE_CHAMBRE_SOIR"):
        frame:
            xalign 0.03
            yalign 0.97
            background Solid("#0b1118d0")
            padding (16, 12)
            vbox:
                spacing 5
                text "OBJECTIF" size 18 color "#6FA6C6"
                text "Rejoindre sa chambre" size 26 color "#A6D8FF"

    elif current_scene_active in ("_2_ROUTE_CAFETERIA", "_4_0_ROUTE_CAFETERIA", "_6_0_1_ROUTE_CAFETERIA"):
        frame:
            xalign 0.03
            yalign 0.97
            background Solid("#0b1118d0")
            padding (16, 12)

            vbox:
                spacing 5
                text "OBJECTIF":
                    size 18
                    color "#6FA6C6"
                text "Rejoindre la cafétéria":
                    size 26
                    color "#A6D8FF"

    elif current_scene_active in ("_2_ROUTE_GYMNASE", "_2_ROUTE_CAFETERIA_SOIR", "_2_ROUTE_OBSERVATION"):
        frame:
            xalign 0.03
            yalign 0.97
            background Solid("#0b1118d0")
            padding (16, 12)

            vbox:
                spacing 5
                text "OBJECTIF":
                    size 18
                    color "#6FA6C6"
                text ("Rejoindre le gymnase" if current_scene_active == "_2_ROUTE_GYMNASE" else "Rejoindre la cafétéria" if current_scene_active == "_2_ROUTE_CAFETERIA_SOIR" else "Rejoindre la salle d'observation"):
                    size 26
                    color "#A6D8FF"


label _2_ROUTE_CAFETERIA_TOMAS:
    scene expression Image(corridor_background("cafeteria")) at adaptive_fullscreen
    $ day2_cafeteria_route_tomas_seen = True

    $ showGroup([
        ("noam", "neutre", 0.30),
        ("tomas", "hesitation", 0.68),
    ])

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("noam", "tomas", duration=.4)
    noam "Salut Tomas. Tu vas à la cafétéria ?"
    tomas hesitation "O-Oui. Enfin, j'essaie surtout de ne pas arriver le dernier."
    $ kd_direct.shot("medium", "tomas", duration=.4, hold=2)
    tomas inquiet "Tu crois que Kami va vraiment annoncer le vote dès ce matin ?"
    noam reflexion "Si elle l'a dit, je pense que oui..."
    tomas raison "O-Ouais on devrait y aller alors."

    $ kd_direct.end()
    $ hideGroup()
    return


label CORRIDOR_NAVIGATION(start_corridor=None):
    if start_corridor is not None:
        $ corridor_current = start_corridor
        $ kd_corridor_visit_pending = True

    if current_scene_active == "_16_ROUTE_KAEL" and corridor_current == "dortoir":
        $ scripted_room_current = "couloir_dortoir"
        return "j16_kael_arrival"

    $ corridor_ui_target = None
    $ _kd_corridor_encounter = kd_corridor_roll(corridor_current) if kd_corridor_visit_pending else None
    $ kd_corridor_visit_pending = False
    call screen conclave_corridor(corridor_current, ambient_encounter=_kd_corridor_encounter)
    $ _corridor_action = _return

    if _corridor_action is None:
        jump CORRIDOR_NAVIGATION

    if isinstance(_corridor_action, str):
        call expression _corridor_action from _call_expression_2
        jump CORRIDOR_NAVIGATION

    if _corridor_action[0] == "corridor":
        $ kd_corridor_visit_pending = _corridor_action[1] != corridor_current
        $ corridor_current = _corridor_action[1]
        if current_scene_active == "_15_0_1_1_0_ROUTE_CAFETERIA" and corridor_current == "cafeteria":
            return "j15_cafeteria_arrival"
        jump CORRIDOR_NAVIGATION

    $ kd_corridor_visit_pending = True
    $ _corridor_room = _corridor_action[1]
    if current_scene_active == "_9_0_1_ROUTE_CONCLAVE" and _corridor_room == "conclave" and not j901_elen_route_seen:
        call KD_ROUTE_J9_ELEN from _call_optional_kd_route_j9_elen
    $ corridor_current = corridor_for_room(_corridor_room)
    $ scripted_room_current = _corridor_room
    call PLAY_DOOR_OPEN(door_room_background(_corridor_room)) from _call_PLAY_DOOR_OPEN
    return _corridor_room


label PLAY_DOOR_OPEN(next_background=None, heat_cafeteria_corridor=False):
    window hide

    # Une porte marque une vraie transition de lieu : aucun verrou de dialogue
    # ou gros plan ne doit survivre à la nouvelle pièce.
    if kd_direction_active:
        $ kd_direct.end(restore=False)
    $ _cinema_manual_override = False
    $ _cinema_manual_speaker_focus = False
    $ _kd_closeup_tag = None
    $ _focus_last_params = None
    $ _cinema_last_scene_signature = None

    if next_background is not None:
        if current_day == 10 and heat_cafeteria_corridor:
            scene expression next_background as door_destination_bg at adaptive_fullscreen, j10_heat_cafeteria
        elif current_day == 10:
            scene expression next_background as door_destination_bg at adaptive_fullscreen, j10_heat
        else:
            scene expression next_background as door_destination_bg at adaptive_fullscreen
    else:
        scene black

    # Destination et trois frames de porte doivent partager un plan fixe.
    # Le zoom du dialogue précédent ne doit pas survivre au changement de salle.
    $ cam_reset(t=0.0)

    $ _kd_door_a, _kd_door_b, _kd_door_c, _kd_door_volume = kd_door_timing()
    if _kd_door_volume > 0:
        play sound "audio/sfx_door.mp3" volume _kd_door_volume

    show expression automatic_scene_lighting(kd_native_cover_image("images/background/interact/animation/door_open/porte1.png")) as door_open_fg at adaptive_fullscreen
    with None
    if _kd_door_a > 0:
        $ renpy.pause(_kd_door_a, hard=True)

    show expression automatic_scene_lighting(kd_native_cover_image("images/background/interact/animation/door_open/porte2.png")) as door_open_fg at adaptive_fullscreen
    if _kd_door_b > 0:
        $ renpy.pause(_kd_door_b, hard=True)

    show expression automatic_scene_lighting(kd_native_cover_image("images/background/interact/animation/door_open/porte3.png")) as door_open_fg at adaptive_fullscreen
    if _kd_door_c > 0:
        $ renpy.pause(_kd_door_c, hard=True)

    hide door_open_fg with Dissolve(0.14)
    return


label MAYBE_PLAY_SCRIPTED_DOOR(room_key, next_background_name):
    # Les scripts passent par ce point avant d'afficher un décor de salle.
    # Un rafraîchissement dans la même salle ne rejoue pas la porte.
    if scripted_room_current is not None and scripted_room_current != room_key:
        call PLAY_DOOR_OPEN(renpy.displayable(next_background_name), heat_cafeteria_corridor=(next_background_name == "couloir_cafeteria")) from _call_PLAY_DOOR_OPEN_4

    $ scripted_room_current = room_key
    return


label EXIT_ROOM_TO_CORRIDOR:
    $ kd_corridor_visit_pending = True
    $ scripted_room_current = "couloir_" + corridor_current
    call PLAY_DOOR_OPEN(door_corridor_background(corridor_current), heat_cafeteria_corridor=(corridor_current == "cafeteria")) from _call_PLAY_DOOR_OPEN_1

    if exploration_libre_active or social_free_time_active():
        return

    jump OPEN_CONCLAVE_MAP


label OPEN_CONCLAVE_MAP:
    call CORRIDOR_NAVIGATION(corridor_current) from _call_CORRIDOR_NAVIGATION_2
    $ _open_room_label = corridor_room_label(_return)

    if current_scene_active == "_2_ROUTE_GYMNASE" and _return == "gymnase":
        $ current_scene_active = None
        jump _2_GYMNASE

    if current_scene_active == "_2_ROUTE_CAFETERIA_SOIR" and _return == "cafeteria":
        $ current_scene_active = None
        jump _2_CAFETERIA_SOIR

    if _open_room_label is not None:
        jump expression _open_room_label

    jump OPEN_CONCLAVE_MAP


label MAP_NOTHING_HERE:
    think "Je n'ai rien à faire ici pour le moment."
    pause 0.3
    jump OPEN_CONCLAVE_MAP
