# Information publique. Les découvertes sont distinctes des variables de scénario.
default persistent.kd_evolution_ack = False
default persistent.kd_evolution_divergences = []
default persistent.kd_evolution_seen_nodes = []
default persistent.kd_evolution_catalog_seen = None
default persistent.kd_evolution_new_nodes = []

init python:
    KD_EVOLUTION_TEXT = {
        "title": ("UNE HISTOIRE EN CONSTANTE ÉVOLUTION", "A STORY THAT KEEPS EVOLVING", "不断发展的故事", "UMA HISTÓRIA EM CONSTANTE EVOLUÇÃO"),
        "intro": ("Kami’s Desires est un visual novel évolutif. De nouvelles chronologies, décisions et fins enrichiront son univers au fil des mises à jour.", "Kami’s Desires is an evolving visual novel. New timelines, decisions and endings will expand its universe through updates.", "Kami’s Desires 是一款持续发展的视觉小说。后续更新将带来新的时间线、选择和结局。", "Kami’s Desires é uma visual novel em evolução. Novas cronologias, decisões e finais ampliarão seu universo com as atualizações."),
        "free": ("UNE PREMIÈRE HISTOIRE GRATUITE", "A FIRST FREE STORY", "首个免费故事", "UMA PRIMEIRA HISTÓRIA GRATUITA"),
        "free_body": ("Explorez le Conclave et atteignez une première conclusion sans achat.", "Explore the Conclave and reach a first conclusion without a purchase.", "探索议会，无需购买即可到达首个结局。", "Explore o Conclave e chegue a uma primeira conclusão sem comprar nada."),
        "future": ("CHRONOLOGIES À VENIR", "FUTURE TIMELINES", "未来时间线", "CRONOLOGIAS FUTURAS"),
        "future_body": ("Certains choix sont encore indisponibles. Si un vote ouvre une branche non publiée, vous pourrez poursuivre une autre chronologie ; votre résultat sera conservé dans le registre.", "Some choices are not available yet. If a vote opens an unreleased branch, you can continue another timeline; your result will be kept in the register.", "部分选择尚未开放。如果投票开启尚未发布的分支，你可以继续另一条时间线；你的结果将保存在记录中。", "Algumas escolhas ainda não estão disponíveis. Se uma votação abrir um ramo não publicado, você poderá continuar outra cronologia; seu resultado ficará no registro."),
        "updates": ("MISES À JOUR ET EXTENSIONS", "UPDATES AND EXPANSIONS", "更新与扩展", "ATUALIZAÇÕES E EXPANSÕES"),
        "updates_body": ("Le contenu évoluera par des mises à jour gratuites et des extensions payantes. Une branche à venir n’est pas nécessairement payante.", "Content will evolve through free updates and paid expansions. An upcoming branch is not necessarily paid.", "内容将通过免费更新和付费扩展持续增加。未来分支不一定需要付费。", "O conteúdo evoluirá por meio de atualizações gratuitas e expansões pagas. Um ramo futuro não é necessariamente pago."),
        "ack": ("J’ai compris le fonctionnement évolutif de Kami’s Desires.", "I understand how Kami’s Desires evolves over time.", "我已了解 Kami’s Desires 的持续更新机制。", "Entendi como Kami’s Desires evolui ao longo do tempo."),
        "enter": ("ENTRER DANS LE CONCLAVE", "ENTER THE CONCLAVE", "进入议会", "ENTRAR NO CONCLAVE"),
        "close": ("FERMER", "CLOSE", "关闭", "FECHAR"),
        "edition": ("ÉDITION ÉVOLUTIVE", "EVOLVING EDITION", "持续更新版", "EDIÇÃO EVOLUTIVA"),
        "about": ("À propos du développement", "About development", "关于开发", "Sobre o desenvolvimento"),
        "content": ("Histoire gratuite + extensions", "Free story + expansions", "免费故事与扩展", "História gratuita + expansões"),
        "evolving": ("EN ÉVOLUTION", "EVOLVING", "持续发展中", "EM EVOLUÇÃO"),
        "register": ("REGISTRE DES DIVERGENCES", "DIVERGENCE REGISTER", "分歧记录", "REGISTRO DE DIVERGÊNCIAS"),
        "empty": ("Aucune divergence enregistrée pour le moment.", "No divergence recorded yet.", "暂时没有分歧记录。", "Nenhuma divergência registrada até agora."),
        "discovered": ("NOUVELLE CHRONOLOGIE DÉCOUVERTE", "NEW TIMELINE DISCOVERED", "发现新时间线", "NOVA CRONOLOGIA DESCOBERTA"),
        "recorded": ("Votre résultat a été enregistré. La suite de cette chronologie n’est pas encore publiée.", "Your result has been recorded. The continuation of this timeline has not been released yet.", "你的结果已记录。这条时间线的后续内容尚未发布。", "Seu resultado foi registrado. A continuação desta cronologia ainda não foi publicada."),
        "redirect": ("En poursuivant, vous rejoindrez la chronologie actuellement disponible : les événements suivants correspondront à un autre résultat. Votre découverte reste dans le registre.", "Continuing will take you to the currently available timeline: the next events will reflect a different result. Your discovery remains in the register.", "继续后将进入当前开放的时间线：接下来的事件对应另一种结果。你的发现仍保存在记录中。", "Ao continuar, você seguirá a cronologia disponível: os próximos eventos corresponderão a outro resultado. Sua descoberta permanecerá no registro."),
        "proceed": ("POURSUIVRE LA CHRONOLOGIE DISPONIBLE", "CONTINUE THE AVAILABLE TIMELINE", "继续可用时间线", "CONTINUAR A CRONOLOGIA DISPONÍVEL"),
        "menu": ("RETOURNER AU MENU PRINCIPAL", "RETURN TO MAIN MENU", "返回主菜单", "VOLTAR AO MENU PRINCIPAL"),
        "j03_trade": ("J03 — Commerce : amendement adopté", "D03 — Trade: amendment adopted", "第03天 — 贸易：修正案通过", "D03 — Comércio: emenda aprovada"),
        "j09_gatherings": ("J09 — Regroupements : amendement adopté", "D09 — Gatherings: amendment adopted", "第09天 — 集会：修正案通过", "D09 — Agrupamentos: emenda aprovada"),
        "j12_debate": ("J12 — Débat : issue Liberté", "D12 — Debate: Freedom outcome", "第12天 — 辩论：自由结果", "D12 — Debate: resultado Liberdade"),
        "upcoming": ("CHRONOLOGIE À VENIR", "UPCOMING TIMELINE", "未来时间线", "CRONOLOGIA FUTURA"),
        "dlc": ("EXTENSION REQUISE", "EXPANSION REQUIRED", "需要扩展", "EXPANSÃO NECESSÁRIA"),
        "available": ("DISPONIBLE", "AVAILABLE", "可用", "DISPONÍVEL"),
        "installed": ("EXTENSION INSTALLÉE", "EXPANSION INSTALLED", "已安装扩展", "EXPANSÃO INSTALADA"),
        "unreleased": ("Cette chronologie n’est pas encore publiée.", "This timeline has not been released yet.", "这条时间线尚未发布。", "Esta cronologia ainda não foi publicada."),
        "paid": ("Cette branche est réservée à une extension.", "This branch is reserved for an expansion.", "此分支属于扩展内容。", "Este ramo é reservado a uma expansão."),
        "sequences": ("Séquences découvertes", "Sequences discovered", "已发现片段", "Sequências descobertas"),
        "endings": ("Fins découvertes", "Endings discovered", "已发现结局", "Finais descobertos"),
        "news": ("NOUVEAUX CONTENUS DISPONIBLES", "NEW CONTENT AVAILABLE", "新内容已开放", "NOVOS CONTEÚDOS DISPONÍVEIS"),
        "news_body": ("Des séquences ont été ajoutées depuis votre dernière visite. Consultez la roadmap pour les découvrir.", "Sequences have been added since your last visit. Check the roadmap to discover them.", "自你上次访问后已添加新片段。请查看路线图。", "Novas sequências foram adicionadas desde sua última visita. Consulte o mapa para descobri-las."),
        "view": ("CONSULTER LA ROADMAP", "VIEW ROADMAP", "查看路线图", "CONSULTAR O MAPA"),
        "no_date": ("Aucune date de publication annoncée.", "No release date announced.", "尚未公布发布日期。", "Nenhuma data de lançamento anunciada."),
        "retry_title": ("UNE AUTRE ISSUE EXISTE", "ANOTHER OUTCOME EXISTS", "存在另一种结果", "EXISTE OUTRO RESULTADO"),
        "retry_body": ("Cette issue mène à une branche de l’extension « L’Origine ». Dans l’édition gratuite, recommencez la séquence pour atteindre la conclusion disponible.", "This outcome leads to a branch of the expansion “L’Origine”. In the free edition, retry the sequence to reach the available conclusion.", "该结果通向扩展《L’Origine》的分支。免费版中，请重试此片段以到达当前可用的结局。", "Este resultado leva a um ramo da expansão « L’Origine ». Na edição gratuita, tente a sequência novamente para chegar à conclusão disponível."),
        "retry": ("RECOMMENCER LA SÉQUENCE", "RETRY SEQUENCE", "重试片段", "TENTAR A SEQUÊNCIA NOVAMENTE"),
        "divergences_count": ("Divergences enregistrées", "Recorded divergences", "已记录分歧", "Divergências registradas"),
        "recorded_short": ("Résultat enregistré dans le registre.", "Outcome saved in the register.", "结果已保存至记录。", "Resultado salvo no registro."),
        "register_note": ("Ce registre conserve vos résultats, pas un point de reprise. Les nouvelles chronologies seront accessibles lorsque leur publication et leur reprise auront été préparées.", "This register saves your outcomes, not a resume point. New timelines will be accessible once their release and replay have been prepared.", "此记录保存你的结果，而非存档点。新时间线将在发布和重玩入口准备完成后开放。", "Este registro salva seus resultados, não um ponto de retomada. Novas cronologias ficarão acessíveis quando sua publicação e retomada estiverem preparadas."),
        "about_intro": ("Visual novel de tension, de votes et de survie sociale dans le Conclave orbital.", "A visual novel of tension, voting and social survival in the orbital Conclave.", "一部关于轨道议会中的紧张局势、投票与社会生存的视觉小说。", "Visual novel de tensão, votações e sobrevivência social no Conclave orbital."),
        "unknown": ("INCONNUE", "UNKNOWN", "未知", "DESCONHECIDA"),
        "about_body": ("Édition évolutive. Découvrez une première histoire gratuite et de nouvelles chronologies au fil des mises à jour.", "Evolving edition. Discover a first free story and new timelines through updates.", "持续更新版。体验首个免费故事，并通过更新探索新的时间线。", "Edição evolutiva. Descubra uma primeira história gratuita e novas cronologias com as atualizações."),
    }
    KD_EVOLUTION_DIVERGENCES = ("j03_trade", "j09_gatherings", "j12_debate")
    # Retirer un id uniquement quand la branche est prête à être publiée.
    KD_EVOLUTION_PENDING_NODES = {
        "day_4_trade", "day_5_trade", "day_5_choice_julian",
        "day_6_price_of_yes", "day_7_1_0", "day_7_1_0_0",
        "day_7_1_0_1", "day_8_1_0_0", "day_9_1_0_0",
        "day_10_1_0_0", "day_10_0_1_0",
    }

    def kd_evo(key):
        index = {"english": 1, "chinese": 2, "portuguese": 3}.get(preferences.language, 0)
        return KD_EVOLUTION_TEXT[key][index]

    def kd_evolution_acknowledge():
        persistent.kd_evolution_ack = True
        renpy.save_persistent()

    def kd_evolution_record(key):
        if key in KD_EVOLUTION_DIVERGENCES and key not in (persistent.kd_evolution_divergences or []):
            persistent.kd_evolution_divergences = list(persistent.kd_evolution_divergences or []) + [key]
            renpy.save_persistent()

    def kd_evolution_pending(node):
        return bool(node and (node["id"] in KD_EVOLUTION_PENDING_NODES
            or node.get("label") in CC_UNFINISHED_LABELS
            or not renpy.has_label(node.get("label") or "")))

    def kd_evolution_catalog():
        return [n for n in ROADMAP_NODES if roadmap_is_timeline_node(n)
            and not n.get("dev_only") and not kd_evolution_pending(n) and roadmap_should_show(n)]

    def kd_evolution_remember_node(node_id):
        node = ROADMAP_NODE_BY_ID.get(node_id)
        if store.roadmap_dev_mode or not node or node.get("dev_only") or kd_evolution_pending(node):
            return
        values = list(persistent.kd_evolution_seen_nodes or [])
        if node_id not in values:
            persistent.kd_evolution_seen_nodes = values + [node_id]
            renpy.save_persistent()

    def kd_evolution_stats():
        nodes = kd_evolution_catalog()
        seen = set(persistent.kd_evolution_seen_nodes or [])
        discovered = [n for n in nodes if n["id"] in seen or roadmap_label_seen(n)]
        ends = [n for n in nodes if roadmap_is_ending(n)]
        return (len(discovered), len(nodes), sum(1 for n in ends if n in discovered), len(ends))

    def kd_evolution_refresh_catalog():
        ids = sorted(n["id"] for n in kd_evolution_catalog() if not n.get("hidden_until_discovered"))
        old = persistent.kd_evolution_catalog_seen
        if old is not None:
            additions = set(ids) - set(old)
            pending = set(persistent.kd_evolution_new_nodes or [])
            persistent.kd_evolution_new_nodes = sorted((pending | additions) & set(ids))
        persistent.kd_evolution_catalog_seen = ids
        renpy.save_persistent()

    def kd_evolution_clear_news():
        persistent.kd_evolution_new_nodes = []
        renpy.save_persistent()

style kd_evolution_button is button:
    background Solid("#123447")
    hover_background Solid("#23566C")
    insensitive_background Solid("#15222D")
    padding (24, 13)
style kd_evolution_button_text is button_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 29
    color "#B9EBFA"
    insensitive_color "#687E8C"
    text_align 0.5
    xalign 0.5

# Appel initial : Return() ; relecture depuis le menu : Hide().
screen kd_evolution_information(first_launch=False):
    modal True
    zorder 290
    default accepted = False
    add Solid("#040B14")
    add "gui/main_menu_kami/bg_orbit.png" at cover_screen
    add Solid("#040B14DF")
    add "gui/main_menu_kami/scanlines.png" alpha 0.15
    frame:
        xalign 0.5 yalign 0.5
        xsize 1380 ysize 980
        background Solid("#0A1928F5")
        padding (56, 32)
        vbox:
            spacing 14
            hbox:
                xfill True
                spacing 12
                text "KAMI.CORE // INITIALISATION" size 20 color "#76A5B9" yalign 0.5
                null width 420
                for code, lang in [("FR", None), ("EN", "english"), ("中文", "chinese"), ("PT", "portuguese")]:
                    textbutton code:
                        style "kd_evolution_button"
                        padding (10, 5)
                        text_font "fonts/SourceHanSansLite.ttf"
                        text_size 20
                        xsize 92
                        action Language(lang)
                        selected preferences.language == lang
            add Solid("#528FA7") xsize 1268 ysize 2
            text kd_evo("title") font "fonts/Rajdhani-SemiBold.ttf" size 48 color "#B4E8F7"
            text kd_evo("intro") size 27 color "#E1EDF5" xmaximum 1250
            fixed:
                xsize 1268 ysize 68
                add Solid("#3B697D") xpos 80 ypos 32 xsize 1100 ysize 2
                for i in range(8):
                    add Solid("#8EDFF5") xpos (80 + i * 155) ypos 28 xysize (10, 10)
                for i in range(3):
                    add Solid("#345365") xpos (235 + i * 310) ypos 5 xysize (2, 28)
                    add Solid("#345365") xpos (235 + i * 310) ypos 5 xysize (108, 2)
                    add Solid("#345365") xpos (343 + i * 310) ypos 2 xysize (8, 8)
            for title, detail in [("free", "free_body"), ("future", "future_body"), ("updates", "updates_body")]:
                hbox:
                    spacing 18
                    add Solid("#5CBCD4") xsize 4 ysize 60
                    vbox:
                        spacing 3
                        text kd_evo(title) font "fonts/Rajdhani-SemiBold.ttf" size 29 color "#A7E4F4"
                        text kd_evo(detail) size 25 color "#B7CBD9" xmaximum 1200
            add Solid("#31536A") xsize 1268 ysize 1
            if first_launch:
                button:
                    action ToggleScreenVariable("accepted")
                    background Solid("#122B3B")
                    hover_background Solid("#1B3C4D")
                    padding (16, 12)
                    hbox:
                        spacing 16
                        frame:
                            xysize (32, 32)
                            background Solid("#376679")
                            padding (4, 4)
                            if accepted:
                                add Solid("#9EE4F6") xysize (24, 24)
                        text kd_evo("ack") size 25 color "#E4F0F6" yalign 0.5
                textbutton kd_evo("enter") style "kd_evolution_button" sensitive accepted action [Function(kd_evolution_acknowledge), Return()] xalign 0.5
            else:
                textbutton kd_evo("close") style "kd_evolution_button" action Hide("kd_evolution_information") xalign 0.5
    if first_launch:
        key "game_menu" action NullAction()
    else:
        key "game_menu" action Hide("kd_evolution_information")

screen kd_evolution_menu_panel():
    frame:
        xpos 65 ypos 354 xsize 490
        background Frame("gui/main_menu_kami/evolution_shell.svg", 24, 24)
        at kd_mm_reveal(0.38, -18, 0)
        padding (28, 27)
        vbox:
            spacing 12
            text kd_evo("edition") font "fonts/Rajdhani-SemiBold.ttf" size 30 color "#A3DFF0"
            add Solid("#376779") xsize 434 ysize 1
            text kd_evo("content") size 25 color "#B9CDDA"
            hbox:
                spacing 10
                add Solid("#83D7AD") xysize (6, 6) yalign 0.5 at kd_mm_beacon
                text kd_evo("evolving") size 21 color "#83D7AD"
            if persistent.kd_evolution_new_nodes:
                text kd_evo("news") size 23 color "#9EE4F6"
                text kd_evo("news_body") size 22 color "#B9CDDA"
                textbutton kd_evo("view") style "kd_evolution_button" text_size 23 action [Function(kd_evolution_clear_news), ShowMenu("roadmap_menu")]
            textbutton kd_evo("about") style "kd_evolution_button" text_size 23 action Show("kd_evolution_information")
            text (kd_evo("divergences_count") + " : %d" % len(persistent.kd_evolution_divergences or [])) size 21 color "#B9CDDA"
            textbutton kd_evo("register") style "kd_evolution_button" text_size 23 action Show("kd_evolution_register")

screen kd_evolution_register():
    modal True
    zorder 290
    add Solid("#030914E8")
    frame:
        xalign 0.5 yalign 0.5 xsize 1060
        padding (42, 38)
        background Solid("#102336")
        vbox:
            spacing 18
            text kd_evo("register") size 40 color "#91DDF3"
            text kd_evo("register_note") size 24 color "#B7CBD9" xmaximum 950
            viewport:
                xsize 950 ysize 260
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    if persistent.kd_evolution_divergences:
                        for key in persistent.kd_evolution_divergences:
                            if key in KD_EVOLUTION_DIVERGENCES:
                                frame:
                                    xsize 900
                                    padding (16, 10)
                                    background Solid("#15384A")
                                    text kd_evo(key) size 27 color "#D6F2FF"
                    else:
                        text kd_evo("empty") size 26 color "#B7CBD9"
            textbutton kd_evo("close") style "kd_evolution_button" action Hide("kd_evolution_register") xalign 0.5
    key "game_menu" action Hide("kd_evolution_register")
