# Infinara — séquence animée en couches, indépendante du presplash natif.
default persistent.kd_cinematic_boot_v2_seen = False

transform kd_boot_text(delay=0.0, rise=12):
    alpha 0.0
    yoffset rise
    pause delay
    ease 0.75 alpha 1.0 yoffset 0

transform kd_boot_space_pan(duration):
    xalign 0.5
    yalign 0.5
    zoom 1.08
    xoffset -23
    yoffset 12
    linear duration zoom 1.15 xoffset 23 yoffset -12

transform kd_boot_star_drift(duration, dx=28, dy=-12):
    xalign 0.5
    yalign 0.5
    zoom 1.06
    xoffset 0
    yoffset 0
    linear duration xoffset dx yoffset dy

transform kd_boot_ring(duration):
    xalign 0.5
    yalign 0.40
    rotate_pad True
    rotate -32
    alpha 0.0
    zoom 0.87
    parallel:
        ease 1.0 alpha 0.8
    parallel:
        ease duration rotate 9 zoom 1.0

transform kd_boot_symbol:
    xalign 0.5
    yalign 0.40
    alpha 0.0
    zoom 0.87
    pause 0.35
    ease 1.2 alpha 1.0 zoom 1.0

transform kd_boot_flare:
    xalign 0.5
    yalign 0.40
    alpha 0.0
    zoom 0.3
    pause 0.55
    ease 0.65 alpha 0.65 zoom 1.0
    ease 1.2 alpha 0.16 zoom 1.15

transform kd_boot_fade(duration):
    alpha 1.0
    ease 0.55 alpha 0.0
    pause max(0.0, duration - 1.20)
    ease 0.65 alpha 1.0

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

    def kd_boot_mark_seen():
        if not persistent.kd_cinematic_boot_v2_seen:
            persistent.kd_cinematic_boot_v2_seen = True
            renpy.save_persistent()

screen kd_commercial_boot(shot, duration):
    modal True
    zorder 290
    timer duration action Return("next")
    key "dismiss" action Return("next")
    key "game_menu" action Return("skip")
    key "K_ESCAPE" action Return("skip")

    add Solid("#020407")
    if shot == 0:
        # Plan 1 : le ciel dérive indépendamment du mouvement orbital.
        add Transform("gui/main_menu_kami/bg_orbit.png", fit="cover", xysize=(1920, 1080)) at kd_boot_space_pan(duration)
        add Solid("#02050CC8")
        add "gui/kd_boot/stars_far.svg" at kd_boot_star_drift(duration, 16, -8)
        add "gui/kd_boot/stars_near.svg" at kd_boot_star_drift(duration, 52, -24)

        # Le logo est réellement assemblé par trois couches animées.
        add "gui/kd_boot/flare.svg" at kd_boot_flare
        add "gui/kd_boot/ring.svg" at kd_boot_ring(duration)
        add "gui/kd_boot/symbol.svg" at kd_boot_symbol
        text "INFINARA":
            font "fonts/Barlow-Light.ttf"
            size 104
            kerning 26
            color "#F1F6FA"
            xalign 0.5 ypos 600
            at kd_boot_text(0.95, 10)
        text "I N T E R A C T I V E":
            font "fonts/Barlow-Light.ttf"
            size 27
            color "#ABC6D6"
            xalign 0.5 ypos 737
            at kd_boot_text(1.35, 7)

    elif shot == 1:
        # Plan 2 : interruption sobre. Le texte arrive par groupes lisibles.
        add Solid("#050608")
        text kd_boot_copy(0):
            font kd_boot_font(True)
            size 52
            kerning (2 if preferences.language == "chinese" else 5)
            color "#F2F4F6"
            text_align 0.5
            xalign 0.5 ypos 250
            xmaximum 1600
            at kd_boot_text(0.10)
        add Solid("#889BA7") xalign 0.5 ypos 334 xysize (56, 1) at kd_boot_text(0.26, 0)
        text kd_boot_copy(1):
            font kd_boot_font()
            size 36
            color "#D1D8DE"
            text_align 0.5
            xalign 0.5 ypos 400
            xmaximum 1320
            line_spacing 12
            at kd_boot_text(0.35)
        text kd_boot_copy(2):
            font kd_boot_font()
            size 29
            color "#AAB5BF"
            text_align 0.5
            xalign 0.5 ypos 675
            xmaximum 1300
            at kd_boot_text(0.75)
        text kd_boot_copy(6):
            font kd_boot_font()
            size 24
            color "#84929B"
            xalign 0.5 ypos 930
            at kd_boot_text(1.2, 0)

    else:
        # Plan 3 : travelling orbital. Le décor et les étoiles restent
        # mobiles sous les titres, qui sont ancrés à l'écran.
        add Transform("gui/main_menu_kami/bg_orbit.png", fit="cover", xysize=(1920, 1080)) at kd_boot_space_pan(duration)
        add "gui/kd_boot/stars_far.svg" at kd_boot_star_drift(duration, -12, 8)
        add "gui/kd_boot/stars_near.svg" at kd_boot_star_drift(duration, -45, 22)
        add "gui/kd_boot/left_shade.svg"
        text "KAMI'S DESIRES":
            font "fonts/Barlow-Light.ttf"
            size 30
            kerning 6
            color "#B9D2DF"
            xpos 150 ypos 150
            at kd_boot_text(0.15)
        add Solid("#B8D7E4") xpos 150 ypos 233 xysize (65, 2) at kd_boot_text(0.35, 0)
        text kd_boot_copy(3):
            font kd_boot_font(True)
            size 72
            color "#F3F6F9"
            xpos 150 ypos 280
            xmaximum 1200
            at kd_boot_text(0.40)
        text kd_boot_copy(4):
            font kd_boot_font()
            size 35
            color "#DDE7EE"
            xpos 150 ypos 495
            xmaximum 975
            line_spacing 9
            at kd_boot_text(0.85)
        text kd_boot_copy(5):
            font kd_boot_font(True)
            size 29
            color "#D2E1E9"
            xpos 150 ypos 820
            xmaximum 1200
            at kd_boot_text(1.35)
    add Solid("#000000") at kd_boot_fade(duration)
