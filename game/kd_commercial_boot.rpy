# Introduction cinématographique, après le presplash natif.
# Les images optionnelles sont des cartons complets ; les autres langues
# conservent une composition native, sans texte incrusté ni ressource manquante.
default persistent.kd_cinematic_boot_seen = False

transform kd_boot_card:
    alpha 0.0
    ease 0.65 alpha 1.0

transform kd_boot_text(delay=0.0):
    alpha 0.0
    yoffset 8
    pause delay
    ease 0.65 alpha 1.0 yoffset 0

transform kd_boot_orbit:
    xalign 0.5
    yalign 0.5
    zoom 1.01
    linear 9.0 zoom 1.045

transform kd_boot_blackout(duration):
    alpha 1.0
    ease 0.55 alpha 0.0
    pause max(0.0, duration - 1.10)
    ease 0.55 alpha 1.0

init python:
    KD_BOOT_COPY = {
        None: (
            "ŒUVRE DE FICTION",
            "Les personnages, lieux, organisations et événements de cette œuvre sont fictifs. Toute ressemblance avec des personnes ou des faits réels serait purement fortuite.",
            "Cette œuvre aborde des thèmes susceptibles de heurter la sensibilité de certains joueurs.",
            "Une histoire qui continue de s’écrire.",
            "Kami’s Desires continue d’évoluer. De nouvelles chronologies, scènes et fins enrichiront progressivement votre expérience.",
            "Merci de faire partie de l’expérience.",
            "Appuyez pour continuer",
        ),
        "english": (
            "A WORK OF FICTION",
            "The characters, locations, organisations and events depicted in this work are fictional. Any resemblance to real persons or events is purely coincidental.",
            "This work explores themes that some players may find distressing.",
            "A story still being written.",
            "Kami’s Desires continues to evolve. New timelines, scenes and endings will gradually enrich your experience.",
            "Thank you for being part of the experience.",
            "Press to continue",
        ),
        "chinese": (
            "虚构作品",
            "本作品中的人物、地点、组织及事件均为虚构。如与真实人物或事件相似，纯属巧合。",
            "本作品涉及可能令部分玩家感到不适的主题。",
            "故事仍在继续。",
            "Kami’s Desires 将持续更新。新的故事路线、场景和结局将逐步丰富您的体验。",
            "感谢您参与这段旅程。",
            "按键继续",
        ),
        "portuguese": (
            "OBRA DE FICÇÃO",
            "Os personagens, locais, organizações e acontecimentos desta obra são fictícios. Qualquer semelhança com pessoas ou fatos reais é mera coincidência.",
            "Esta obra aborda temas que podem causar desconforto a alguns jogadores.",
            "Uma história que continua a ser escrita.",
            "Kami’s Desires continua evoluindo. Novas linhas narrativas, cenas e finais enriquecerão sua experiência aos poucos.",
            "Obrigado por fazer parte desta experiência.",
            "Pressione para continuar",
        ),
    }

    def kd_boot_font(display=False):
        if preferences.language == "chinese":
            return "fonts/SourceHanSansLite.ttf"
        return "fonts/Barlow-Light.ttf" if display else "fonts/Barlow-Regular.ttf"

    def kd_boot_copy(index):
        return KD_BOOT_COPY.get(preferences.language, KD_BOOT_COPY[None])[index]

    def kd_boot_art(stage):
        paths = (
            "gui/kd_boot/infinara.png",
            "gui/kd_boot/fiction_fr.png",
            "gui/kd_boot/evolution_fr.png",
        )
        if stage != 0 and preferences.language not in (None, "french"):
            return None
        return paths[stage] if renpy.loadable(paths[stage]) else None

    def kd_boot_mark_seen():
        if not persistent.kd_cinematic_boot_seen:
            persistent.kd_cinematic_boot_seen = True
            renpy.save_persistent()

screen kd_commercial_boot():
    modal True
    zorder 290
    default stage = 0
    default first_view = not persistent.kd_cinematic_boot_seen
    $ duration = ((3.4, 8.0, 7.0) if first_view else (2.0, 4.5, 4.0))[stage]
    $ art = kd_boot_art(stage)

    add Solid("#030507")

    if stage == 0:
        timer duration action SetScreenVariable("stage", 1)
        if renpy.loadable("audio/infinara_signature.wav"):
            timer 0.05 action Play("sound", "audio/infinara_signature.wav")
        if art:
            add Transform(art, fit="cover", xysize=(1920, 1080))
        else:
            add Transform("gui/main_menu_kami/bg_orbit.png", fit="cover", xysize=(1920, 1080)) at kd_boot_orbit
            add Solid("#02060C95")
            add "gui/kd_boot/infinara_emblem.svg" xalign 0.5 ypos 245 xysize (360, 250) at kd_boot_text(0.1)
            text "INFINARA":
                font "fonts/Barlow-Light.ttf"
                size 104
                kerning 25
                color "#F1F6FA"
                xalign 0.5 ypos 515
                at kd_boot_text(0.35)
            text "I N T E R A C T I V E":
                font "fonts/Barlow-Light.ttf"
                size 28
                color "#B9D2DF"
                xalign 0.5 ypos 650
                at kd_boot_text(0.55)

    elif stage == 1:
        timer duration action SetScreenVariable("stage", 2)
        if art:
            add Transform(art, fit="cover", xysize=(1920, 1080))
        else:
            add "gui/kd_boot/infinara_emblem.svg" xalign 0.5 ypos 105 xysize (150, 104) alpha 0.65
            text kd_boot_copy(0):
                font kd_boot_font(True)
                size 58
                kerning (2 if preferences.language == "chinese" else 6)
                color "#F2F4F6"
                text_align 0.5
                xalign 0.5 ypos 255
                xmaximum 1600
                at kd_boot_text(0.05)
            add Solid("#9BB4C0") xalign 0.5 ypos 345 xysize (64, 1)
            text kd_boot_copy(1):
                font kd_boot_font()
                size 36
                color "#D1D8DE"
                text_align 0.5
                xalign 0.5 ypos 410
                xmaximum 1320
                line_spacing 12
                at kd_boot_text(0.22)
            text kd_boot_copy(2):
                font kd_boot_font()
                size 29
                color "#AAB5BF"
                text_align 0.5
                xalign 0.5 ypos 670
                xmaximum 1300
                at kd_boot_text(0.42)
            text kd_boot_copy(6):
                font kd_boot_font()
                size 24
                color "#93A3AE"
                xalign 0.5 ypos 930
                at kd_boot_text(0.7)

    else:
        timer duration action [Function(kd_boot_mark_seen), Return("complete")]
        if art:
            add Transform(art, fit="cover", xysize=(1920, 1080))
        else:
            add Transform("gui/main_menu_kami/bg_orbit.png", fit="cover", xysize=(1920, 1080)) at kd_boot_orbit
            add Solid("#02070D88")
            add Solid("#A0CADB") xpos 145 ypos 245 xysize (75, 2)
            text "KAMI'S DESIRES":
                font "fonts/Barlow-Light.ttf"
                size 28
                kerning 5
                color "#C2DAE6"
                xpos 145 ypos 165
                at kd_boot_text(0.05)
            text kd_boot_copy(3):
                font kd_boot_font(True)
                size 72
                color "#F3F6F9"
                xpos 145 ypos 290
                xmaximum 1250
                at kd_boot_text(0.18)
            text kd_boot_copy(4):
                font kd_boot_font()
                size 34
                color "#DFE7EC"
                xpos 145 ypos 495
                xmaximum 1000
                line_spacing 9
                at kd_boot_text(0.4)
            text kd_boot_copy(5):
                font kd_boot_font(True)
                size 30
                color "#D2E1E9"
                xpos 145 ypos 800
                xmaximum 1200
                at kd_boot_text(0.6)
            text "INFINARA":
                font "fonts/Barlow-Light.ttf"
                size 25
                kerning 7
                color "#BACDD7"
                xalign 0.92 ypos 980

    # L'obturateur n'intercepte aucun clic. Chaque branche dispose de son
    # propre transform afin que le fondu redémarre au changement de carton.
    if stage == 0:
        add Solid("#000000") at kd_boot_blackout(duration)
    elif stage == 1:
        add Solid("#000000") at kd_boot_blackout(duration)
    else:
        add Solid("#000000") at kd_boot_blackout(duration)

    # Clic / Entrée / Espace : avancer. Échap : passer l'introduction.
    # L'accusé de lecture de l'édition évolutive reste géré par splashscreen.
    if stage < 2:
        key "dismiss" action SetScreenVariable("stage", stage + 1)
    else:
        key "dismiss" action [Function(kd_boot_mark_seen), Return("complete")]
    key "game_menu" action [Function(kd_boot_mark_seen), Return("skip")]
    key "K_ESCAPE" action [Function(kd_boot_mark_seen), Return("skip")]
