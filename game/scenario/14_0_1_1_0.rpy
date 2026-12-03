label _14_0_1_1_0_REVEIL_CHAMBRE:

    $ cafeteria_food_level = "high"
    $ current_period = "Matin"
    $ current_day = 14
    $ noam_has_juliette_drawing = False
    $ kd_polish_reset()
    $ kd_set_sensory("fatigue")

    scene bg_cg012 at adaptive_fullscreen, kd_sensory_focus(3.0,1.1) with fade

    "La nuit a été mauvaise, encore une fois. J'ai dormi par morceaux, sans réussir à décrocher complètement."
    "Quand l'annonce de Kami retentit dans les couloirs, je l'entends très bien, mais je reste couché."
    "Je n'ai aucune envie de croiser les autres, et encore moins de faire semblant que tout va bien."

    pause 1.0

    play music "music/bgm_introspective_atmosphere.mp3" fadein 3.0

    "Je finis par me rendormir quelques minutes avant que des coups légers contre ma porte me tirent à nouveau du sommeil."

    play sound "audio/sfx_knock.mp3" volume .45
    nyra inquiet "Noam ? C'est moi, Nyra."
    nyra hesitation "Ouvre-moi quand tu peux. J'ai deux choses à te dire."

    "Je garde les yeux fermés en espérant qu'elle comprenne le message toute seule."

    play sound sfx_knock volume 0.9

    nyra raison "Je t'ai entendu bouger. Je ne vais pas rentrer sans ton accord, mais j'aimerais que tu m'écoutes."

    "Je souffle dans mon oreiller avant de me redresser difficilement."

    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(2.0,.8) with fade

    noam fatigue "Entre."

    play sound "audio/sfx_door.mp3" volume .35
    "Je déverrouille la porte et retourne m'asseoir sur le lit pendant qu'elle entre."

    $ showGroup([
        ("noam", "fatigue", 0.25),
        ("nyra", "raison", 0.75),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "nyra", duration=.32)

    nyra neutre "Tu as manqué l'annonce de ce matin. Il s'est passé quelque chose à la livraison."
    noam fatigue "J'avais compris."
    nyra raison "Tu as entendu de quoi il s'agissait, au moins ?"

    $ kd_direct.shot("medium", "nyra", hold=0)
    noam reflexion "Pourquoi ?"

    nyra sourire "Les provisions sont arrivées."
    $ investigation_add("livraison_j14")

    $ kd_direct.shot("reaction", "noam", hold=0)
    "Je relève enfin les yeux vers elle."

    noam surpris "La nourriture ?"
    nyra sourire "Oui, et pas seulement les rations habituelles."
    nyra neutre "Goumi a rentré les caisses ce matin. Elen était tellement contente de retrouver du pain qu'elle a failli lui sauter dessus."

    "Malgré moi, un début de sourire me vient."

    noam fatigue "Je peux la comprendre."
    nyra raison "J'ai déjà demandé qu'on garde une portion pour ceux qui n'étaient pas là. Tu pourras manger quand tu sortiras."

    noam sourire "T'as pensé à tout, même au petit-déjeuner des gens qui dorment ?"
    nyra taquin "J'avais surtout pas envie qu'Elen distribue tout avant midi. Elle était très enthousiaste."

    $ kd_direct.shot("close", "nyra", hold=0)
    "Le sourire disparaît presque aussitôt. Nyra aussi redevient plus sérieuse."

    nyra raison "Bon, prends ta tablette. Je veux te montrer le texte de demain avant que tu descendes."
    noam fatigue "On peut pas faire ça après avoir mangé ?"
    nyra raison "Ça prendra deux minutes si tu m'écoutes."

    $ kd_direct.two_shot("nyra", "noam", duration=.32)
    nyra reflexion "Demain, on vote sur [codex_dialogue_link('archive', 'ARCHIVE')]. La proposition, c'est que n'importe quel citoyen puisse consulter toutes les informations qu'ARCHIVE détient."
    $ unlock_dossier_chapter(5)
    $ unlock_dossier_prop("p5_vote_archive")
    $ unlock_dossier_arg("p5_transparence")

    noam reflexion "Attends, même les rapports sur ce qui se passe à l'extérieur ? Les décisions de Kami, les anciennes données... Tout ça ?"
    nyra raison "En principe, oui. J'ai relu le texte trois fois ce matin. Il n'y a aucune exception prévue."
    noam reflexion "Bah, c'est une bonne nouvelle, non ? On passe notre temps à se plaindre qu'on nous cache des choses."

    nyra raison "Ne te précipite pas. Regarde la formulation, là. Toutes les informations. Ça inclut potentiellement ton dossier médical, tes renseignements personnels, ceux de ta famille. Tu veux que n'importe qui puisse les consulter ?"
    $ unlock_dossier_arg("p5_donnees_privees")
    noam inquiet "Ah... Non. Enfin, c'est pas à ça que je pensais."

(pad="    ")=>py("kd_direct.end()",pad)
    call play_stat_dialogue("j14") from _call_play_stat_dialogue_13
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.two_shot("nyra", "noam", duration=.32)

    nyra raison "Moi non plus, au départ. Je veux accéder aux rapports autant que toi, mais il faut savoir exactement ce qu'on vote. Je vais demander aux autres de relire le texte aujourd'hui. Si tu repères quelque chose, envoie-le-moi."
    noam fatigue "Tu fais déjà le tour des chambres pour ça ?"
    nyra neutre "Non, tu es le seul que j'ai dû venir chercher dans son lit."

    nyra raison "On en reparlera avec les autres. Ce qui m'amène ici, surtout, c'est Ryn."
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra inquiet "Il pose des questions sur toi depuis le dernier vote."

    $ kd_direct.shot("medium", "noam", hold=0)
    noam inquiet "Quel genre de questions ?"
    nyra raison "Il cherche à savoir si tu avais déjà des absences avant d'arriver ici, si tu entendais des voix ou si tu avais déjà eu des changements de comportement comme ceux de ces derniers jours."

    noam colere "Il fait mon diagnostic maintenant ?"
    nyra neutre "Il essaie de comprendre ce qui s'est passé. Je ne sais pas ce qu'il compte faire de ses réponses, et ça ne me plaît pas beaucoup."

    "Sa réponse me coupe un peu dans mon élan."

    $ kd_direct.shot("close", "nyra", hold=0)
    $ kd_listen("nyra", "noam", "hesitate")
    nyra raison "Tu vas te lever, manger quelque chose et venir parler aux autres. Tu n'as pas à leur raconter ta vie, mais si tu restes ici, Ryn va continuer à interroger tout le monde."
    noam agace "Tu me donnes des ordres, maintenant ?"
    nyra neutre "Je te demande de venir manger. Si tu as une meilleure idée pour empêcher Ryn de raconter n'importe quoi sur toi, je t'écoute."
    noam desaccord "Tu pourrais aussi dire à Ryn de venir me parler. J'ai pas envie que vous discutiez tous de ma santé derrière mon dos."
    nyra neutre "D'accord. Je lui dirai de venir te voir. Mais tu n'es pas obligé de lui répondre si tu n'en as pas envie."

    "Elle se relève."

    $ kd_direct.two_shot("nyra", "noam", duration=.32)
    nyra raison "Allez, habille-toi. J’ai fait garder une portion pour toi, mais je ne vais pas surveiller ton assiette toute la matinée."
    noam fatigue "Tu parles comme Goumi."
    nyra sourire "Ah, oui ? Lui, au moins, il ne passe pas dix minutes à essayer de te faire sortir de ton lit."

    $ kd_direct.shot("medium", "nyra", hold=0)
    "Elle ouvre la porte puis s'arrête une seconde."

    nyra raison "Et demain, tu viens au vote. Même si tu n’es pas d’accord avec moi. J’ai besoin de savoir ce que tu comptes faire, pas de le deviner."
    noam reflexion "Compris."

    "Elle sort."
    $ kd_direct.leave("nyra", fast=True)
    $ kd_direct.end()
    $ hideGroup()

    "Je reste assis quelques secondes avant que mon ventre décide à ma place que la conversation est terminée."

    think "De la nourriture. Enfin. Pour une fois, j'ai une raison simple de sortir de cette chambre."

    pause 1.5

    $ kd_set_sensory()
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir")
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ current_scene_active = "_14_0_1_1_0_ROUTE_CAFETERIA"
    $ free_time_active = False
    $ free_time_next_label = None
    $ exploration_libre_active = True
    $ exploration_libre_next_label = "_14_0_1_1_0_CAFETERIA_REJET"
    $ exploration_libre_seen_rooms = []
    $ exploration_libre_required_visits = 0
    $ exploration_libre_allowed_rooms = ["cafeteria"]
    $ exploration_libre_title = _("Rejoindre la cafétéria")
    $ exploration_libre_destination_room = "cafeteria"
    $ exploration_libre_last_room = None
    $ corridor_current = "dortoir"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ sync_character_links_from_persistent()
    jump START_EXPLORATION_LIBRE_MAP


label _14_0_1_1_0_CAFETERIA_REJET:
    $ current_scene_active = None

    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_73
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music "audio/music/bgm_quiet_routine.mp3" fadein 1.5 volume 0.85

    "J'entends les bruits de la cafétéria avant même d'ouvrir la porte."
    "Des couverts claquent, des chaises bougent, quelqu'un rit beaucoup trop fort. Après le silence des derniers jours, ça paraît presque anormal."
    "Quand j'entre, je comprends immédiatement pourquoi."
    "Les tables sont enfin remplies de nourriture. Rien de luxueux, mais il y a du pain, des plats chauds, des fruits et assez de portions pour que personne ne compte les miettes."

    $ showGroup([
        ("mara", "neutre", 0.15),
        ("elen", "sourire", 0.35),
        ("iris", "inquiet", 0.55),
        ("julian", "sourire", 0.75),
        ("sael", "mefiant", 0.90),
    ])
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.shot("medium", "elen", hold=0)

    elen joie "Noam !! REGARDE !!"
(pad="    ")=>py("kd_direct.end()",pad)
    call kd_vn_reaction("elen", "joie", "#ff9c55")
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.two_shot("elen", "julian", duration=.32)

    "Elen me fait signe avec une tranche de pain à moitié mangée. Elle a l'air absurdement heureuse."

    elen joie "Il y a du pain ! Et des pommes ! Et Goumi a fait un truc chaud avec des patates !"
    julian sourire "Faites la taire. Elle fait l'inventaire depuis vingt minutes."
    elen colere "Mais c'est trooop bon les patates !!"
    $ kd_direct.two_shot("mara", "elen", duration=.32)
    mara sourire "Elle en a déjà mangé trois portions."
    elen joie "J'ai FAIM !"
    $ kd_direct.two_shot("julian", "elen", duration=.32)
    julian taquin "Nous aussi. On ne fait juste pas une déclaration d'amour à chaque bouchée."
    elen taquin "Tu n'as donc aucune sensibilité."

    "Même Mara laisse échapper un petit rire."

    $ kd_direct.shot("wide", hold=0)
    stop music fadeout .8
    "Puis plusieurs regards se posent sur moi, et l'ambiance retombe juste assez pour que je le remarque."
    "Je vais jusqu'au comptoir."

(pad="    ")=>py("kd_direct.end()",pad)
    $ hideGroup()
    scene cafeteria2 at adaptive_fullscreen with dissolve
    goumi "Bonjour Noam."
    noam fatigue "Salut. Il reste quoi ?"
    goumi "Aujourd'hui ? Tout ce que tu veux."
    goumi "La livraison est arrivée peu après l'annonce de Kami. J'ai rarement vu douze personnes aussi heureuses devant des caisses de légumes."

    noam sourire "Elen a l'air au bord des larmes."
    goumi "Le monde entier a dû apprécier quand elle a commencé à embrasser une tomate..."

    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue"),("mara","neutre"),("elen","sourire"),("iris","inquiet"),("julian","sourire"),("sael","mefiant")])
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.two_shot("elen", "julian", duration=.32)
    elen joie "Elle était très belle ! Et très bonne aussi !"

    "Je tourne la tête vers elle, surpris qu'elle ait entendu."

    julian rire "Je confirme. Il y a eu un moment très intime entre elles."
    elen colere "Ah ! Jaloux ! Mange et tais-toi."

    $ kd_direct.shot("medium", "noam", hold=0)
    "Goumi pose devant moi une assiette fumante."

    goumi "Tu devrais manger pendant que c'est chaud."
    noam fatigue "Ouais. Pas besoin de me convaincre aujourd'hui."

    "L'odeur suffit à me rappeler à quel point j'avais faim."
    "Je prends le plateau et cherche une place."

    $ kd_direct.two_shot("mara", "noam", duration=.32)
    mara mefiant "Tu peux t'asseoir là."

    "Je m'arrête. Mara désigne le bout de leur table sans sourire."

    noam surpris "Sérieusement ?"
    mara agace "Ne me fais pas regretter d'avoir été civilisée pendant deux secondes."

    noam sourire "Tu me factures combien, les deux secondes ?"
    mara rire "Je t'enverrai la facture."

    $ kd_direct.shot("medium", "iris", hold=0)
    iris fatigue "Assieds-toi avant qu'elle change d'avis."

    $ kd_direct.shot("wide", hold=0)
    play music "audio/music/bgm_quiet_routine.mp3" fadein 1 volume 0.6
    "Je m'installe à distance raisonnable. Personne ne me souhaite la bienvenue, mais personne ne se lève non plus."
    "Pendant quelques minutes, la faim gagne sur tout le reste."
    "On mange presque en silence, et pour la première fois depuis longtemps ce silence n'a rien de politique."

    $ kd_direct.shot("medium", "elen", hold=0)
    elen joie "C'est vraiment trop trop trop bon. Il manque juste un tout petit peu de sel."

    "Elen commence à prendre un pot avec du sel fin et à en verser de grosses cuillères."

    sael mefiant "Tu pourrais me le passer après ?"

    mara agace "Je vais quand même te dire un truc, Noam."
    iris fatigue "Évidemment."

    mara mefiant "L'autre coup, tu nous as traités comme si on était tous prêts à te trahir."

    $ kd_direct.profile("intimate")
    $ kd_direct.shot("medium", "noam", hold=0)
    "Je repose ma fourchette."

    $ kd_direct.two_shot("mara", "noam", duration=.32)
    mara agace "Je dis pas ça pour revenir là-dessus. Personne n'a rien compris à ce qui t'est arrivé."
    mara colere "Je veux savoir si demain tu vas encore décider que tout le monde est ton ennemi en plein milieu du vote."

    noam hesitation "Je ne sais pas ce qui va se passer demain."

    $ kd_direct.shot("medium", "elen", hold=0)
    elen hesitation "Mara... Tu as toute la journée pour parler des trucs chiants !"
    elen joie "Laisse-nous manger tranquillement !"

    "Mara la regarde. Elen serre son morceau de pain contre elle comme si quelqu'un risquait de lui reprendre."

    mara fatigue "Mouais... On va d'abord attendre d'avoir mangé tout ça."

    "Un vrai rire circule cette fois. Court, mais réel."
    $ kd_direct.shot("reaction", "sael", hold=0)
    stop music fadeout .6
    "Je souris à peine avant de croiser le regard de Sael. Elle n'a pas ri."

    $ kd_direct.shot("close", "sael", hold=0)
    $ kd_listen("sael", "iris", "hesitate")
    sael mefiant "Noam. Quand tu auras fini, viens dans ma chambre."
    noam inquiet "Quoi ?"

    $ kd_direct.two_shot("iris", "sael", duration=.32)
    iris inquiet "Hein ? Pourquoi ?"
    sael raison "Je veux discuter tranquillement avec toi. Sur... Ce que tu dis avoir vu."

    think "Elle est au courant de quelque chose ?!"

    $ kd_direct.two_shot("noam", "sael", duration=.32)
    noam inquiet "Tu-Tu sais quelque chose ?"

    sael determine "Ne me fais pas répêter. On en parlera dans ma chambre."

    $ kd_direct.shot("medium", "mara", hold=0)
    mara agace "Sael qui se met à inviter les garçons dans sa chambre ? C'était pas dans mon bingo ça."

    "Sael se lève avec son assiette presque intacte."

    elen surpris "Tu ne finis pas ? Me dis pas que t'as pas faim ?!"

    $ kd_direct.two_shot("sael", "elen", duration=.32)
    sael neutre "Tu la veux ?"
    elen joie "Ouaiiiis ! Je veux plus jamais devoir attendre pour manger !"
    elen sourire "Faut faire des réserves !"

    "Sael lui tend son assiette. Elen se jette littéralement dessus."

    $ kd_direct.leave("sael", fast=True)

    "Sael quitte la cafétéria sans rien ajouter."

    iris inquiet "Je n'aime pas vraiment ça."
    iris hesitation "Elle m'a posé plein de questions bizarres sur toi hier."

    $ kd_direct.shot("medium", "mara", hold=0)
    mara rire "Dis surtout que t'es jalouse, ouais !"

    iris blase "Hein ?! Mais d'où tu sors ça toi !"
    iris colere "Pourquoi je serais jalouse ? J'en ai rien à faire de Noam !"

    iris gene "Euh... Enfin... C'est-C'est pas vraiment ce que je voulais dire."

    iris inquiet "Mais sinon, je suis sérieuse pour le reste. Si elle commence à devenir étrange, pars."
    $ kd_direct.two_shot("noam", "iris", duration=.32)
    noam fatigue "Je ferai attention."
    iris colere "Non, ça c'est ce que tu dis quand tu comptes faire exactement l'inverse."
    noam sourire "Je ferai très attention ?"
    iris blase "Tu m'épuises."

    "Elle retourne à son assiette en levant les yeux au ciel. Je profite du calme retrouvé pour manger, et pendant quelques minutes personne ne parle de vote, de brouilleurs ou de ce que j'ai pu voir dans les couloirs."
    "Elen, elle, continue de récupérer tout ce qui passe à portée de main avec une efficacité assez terrifiante."

    $ kd_direct.shot("medium", "elen", hold=0)
    elen joie "Quelqu'un veut sa pomme ?"
    julian sourire "Tu viens d'en manger deux."
    mara sourire "Donnez-lui la pomme avant qu'elle commence à nous regarder comme hier."
    elen colere "J'allais pas vous manger !"
    julian taquin "C'est exactement ce que dirait quelqu'un qui allait nous manger."

    "Elen lui lance un morceau de pain. Julian l'évite de justesse avant de le ramasser sur la table."

    $ kd_direct.two_shot("julian", "elen", duration=.32)
    julian rire "Gaspillage ! Crime contre l'humanité après vingt-quatre heures de famine !"
    goumi "Je confirme."
    elen sourire "Mange-le alors."

    $ kd_direct.profile("intimate")
    $ kd_direct.shot("medium", "noam", hold=0)
    "Je termine mon assiette beaucoup plus vite que prévu. Mon ventre est plein pour la première fois depuis deux jours, mais la demande de Sael reste coincée quelque part au fond de ma tête."

    iris inquiet "Tu vas vraiment y aller ?"
    noam reflexion "Elle dit qu'elle sait quelque chose sur ce que j'ai vu."
    $ kd_direct.two_shot("iris", "noam", duration=.32)
    iris hesitation "Elle a surtout dit qu'elle voulait en parler. C'est pas pareil."
    noam fatigue "Je sais."
    iris inquiet "Alors si ça devient bizarre, tu pars."
    noam sourire "Tu me l'as déjà dit."
    iris colere "Et visiblement il faut répéter avec toi."

    "Je me lève avec mon plateau. Mara me regarde faire, puis pousse un léger soupir."

    $ kd_direct.two_shot("mara", "noam", duration=.32)
    mara agace "Noam."
    noam reflexion "Quoi ?"
    mara mefiant "Je pensais ce que j'ai dit. Mais... évite juste de refaire n'importe quoi demain."
    noam fatigue "Je vais essayer."
    mara agace "C'est déjà mieux que 'je sais pas'."

    elen joie "Et reviens manger ce soir !"
    elen sourire "Y'a encore plein de trucs !"
    noam sourire "Je note surtout que c'est ça qui t'inquiète."
    $ kd_direct.shot("medium", "elen", hold=0)
    elen joie "Oui !"

    "Au moins, elle ne fait pas semblant."

(pad="    ")=>py("kd_direct.end()",pad)
    $ hideGroup()
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_74
    scene couloir_cafeteria at adaptive_fullscreen with dissolve

    play music "audio/music/bgm_low_tension.mp3" fadein 1.8 volume 0.55
    "La porte se referme derrière moi et le bruit de la cafétéria disparaît presque d'un coup."
    "Je reste une seconde dans le couloir, hésitant encore à aller jusqu'à la chambre de Sael."

    think "Elle a peut-être vraiment vu quelque chose. Et si ce n'est pas le cas... Iris avait raison, je pars."

    $ current_scene_active = "_14_0_1_1_0_ROUTE_SAEL"
    $ free_time_active = False
    $ free_time_next_label = None
    $ exploration_libre_active = True
    $ exploration_libre_next_label = "_14_0_1_1_0_CHAMBRE_SAEL"
    $ exploration_libre_seen_rooms = []
    $ exploration_libre_required_visits = 0
    $ exploration_libre_allowed_rooms = ["dortoir"]
    $ exploration_libre_title = _("Rejoindre la chambre de Sael")
    $ exploration_libre_destination_room = "dortoir"
    $ exploration_libre_last_room = None
    $ corridor_current = "cafeteria"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ sync_character_links_from_persistent()
    jump START_EXPLORATION_LIBRE_MAP

# Points de retour historiques conservés pour les anciennes sauvegardes.
label _call_optional_kd_route_j14_lysa:
    jump _14_0_1_1_0_CHAMBRE_SAEL

label _call_offer_exploration_j14:
    jump _14_0_1_1_0_CHAMBRE_SAEL


label _14_0_1_1_0_CHAMBRE_SAEL:
    $ current_scene_active = None

    $ current_period = "Après-midi"

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "bg_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_27
    scene bg_dortoir at adaptive_fullscreen with dissolve
    play music "audio/music/bgm_low_tension.mp3" fadein 1.6 volume 0.65

    "Je rejoins le dortoir quelques minutes plus tard. Plus j'approche de la chambre de Sael, moins son invitation me paraît être une bonne idée, mais si elle sait quelque chose sur ce que j'ai vu, je ne peux pas simplement l'ignorer."

    play sound sfx_knock volume 0.8

    "Je toque deux fois et la porte s'ouvre presque immédiatement."

    $ showGroup([
        ("noam", "inquiet", 0.35),
        ("sael", "mefiant", 0.70),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "sael", duration=.32)

    sael mefiant "Tu es venu."
    noam reflexion "Tu m'as pas vraiment laissé penser que c'était facultatif."
    sael raison "Entre."
    noam inquiet "Tu voulais parler de ce que j'ai vu, alors parle."
    $ kd_direct.shot("medium", "sael", hold=0)
    sael mefiant "Pas dans le couloir."

    "Je jette un coup d'œil derrière elle avant d'entrer à contrecœur."

(pad="    ")=>py("kd_direct.end()",pad)
    $ hideGroup()
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre_sael") from _call_MAYBE_PLAY_SCRIPTED_DOOR_77
    scene bg_chambre_sael at adaptive_fullscreen with dissolve
    play sound sfx_door volume 0.8

    "La porte se referme derrière moi."

    $ showGroup([
        ("noam", "inquiet", 0.25),
        ("sael", "mefiant", 0.62),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "sael", duration=.32)

    noam reflexion "Bon. Qu'est-ce que tu sais ?"
    $ kd_direct.shot("medium", "sael", hold=0)
    sael raison "Avant ça, j'ai besoin que tu répondes à quelques questions."
    noam fatigue "Non. Tu m'as fait venir parce que tu savais quelque chose, alors soit tu parles, soit je pars."

    sael mefiant "Tu entends parfois des voix quand personne ne parle ?"
    noam colere "Sael..."
    sael raison "Réponds."
    noam colere "Non."
    sael mefiant "Des sons que personne d'autre n'entend ? Des moments dont tu ne te souviens pas ?"
    noam agace "J'ai dit non."

    $ kd_direct.shot("reaction", "noam", hold=0)
    "Je commence à comprendre où elle veut en venir."

    $ kd_direct.two_shot("noam", "sael", duration=.32)
    noam inquiet "C'est Ryn qui t'a demandé ça ?"

    "Sael ne répond pas tout de suite et son regard glisse brièvement vers la porte."

    noam colere "Putain..."

    "Je me retourne aussitôt et attrape la poignée."

(pad="    ")=>py("kd_direct.end()",pad)
    play sound sfx_door volume 0.8

    "La porte s'ouvre avant que je puisse la toucher."

    $ showGroup([
        ("noam", "surpris", 0.50),
        ("sael", "mefiant", 0.84),
        ("ryn", "colere", 0.16),
    ])
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.two_shot("ryn", "noam", duration=.32)
    $ kd_direct.react("noam", "recoil")
    stop music fadeout .25
    play music "audio/music/bgm_tense_meeting.mp3" fadein 0.65 volume 0.85

    ryn colere "Bouge pas."
    noam panique "Ryn ?!"
    noam colere "Vous vous foutez de moi ?!"

    $ kd_direct.shot("medium", "ryn", hold=0)
    "Je tente immédiatement de passer, mais Ryn se place devant moi."

    $ kd_direct.two_shot("ryn", "noam", duration=.32)
    ryn colere "Tu restes deux minutes. Après, si elle a tort, tu repars."
    noam colere "Dégage."
    ryn colere "Noam..."
    noam colere "J'ai dit dégage."

    $ kd_direct.shot("reaction", "noam", hold=0)
    "Je pousse son épaule pour forcer le passage."

    play sound sfx_thud volume 1.0
    with hpunch

    $ kd_direct.react("noam", "recoil")
    "Ryn réagit immédiatement. Il m'attrape par le haut du torse, me retourne brutalement et me plaque dos contre le mur."

    $ kd_direct.shot("close", "noam", hold=0)
    noam panique "LÂCHE-MOI !"
    ryn colere "Arrête de bouger !"
    noam colere "Va te faire foutre !"

    "Je tente de repousser son bras mais il se colle contre moi pour m'empêcher de prendre appui, une main sur mon épaule et l'avant-bras appuyé sous ma clavicule."

    noam peur "Ryn, lâche-moi !"
    ryn colere "Tu te calmes deux minutes et je te lâche."
    noam colere "Je vais pas me calmer pendant que vous me retenez de force !"

    $ kd_direct.two_shot("ryn", "sael", duration=.32)
    sael colere "Ryn, ne l'étrangle pas."
    ryn agace "Je l'étrangle pas."
    noam colere "Ah oui ? C'est super confortable !"

    $ kd_direct.shot("medium", "sael", hold=0)
    "Sael s'approche de son bureau et récupère un petit sachet en tissu."

    noam inquiet "C'est quoi ?"
    $ kd_direct.two_shot("noam", "sael", duration=.32)
    sael neutre "Du sel."
    noam blase "... Vous êtes sérieux là ?!"

    sael colere "Chez moi, on faisait ça quand quelqu'un revenait des zones mortes. Je veux juste être sûre."
    noam colere "J'en ai rien à foutre de tes histoires de fantômes."
    sael mefiant "Je sais que tu trouves ça idiot. Mais chez moi, ça servait à quelque chose."

    "Elle ouvre le sachet et prend une poignée de sel."

    noam inquiet "Sael..."
    sael raison "Écoute, Noam. J'ai besoin de vérifier un truc. Après, je te laisse tranquille."
    noam colere "Alors teste-le sur toi."

    $ kd_direct.shot("close", "sael", hold=0)
    "Elle s'approche."

    $ kd_direct.shot("close", "noam", hold=0)
    noam panique "Ne me touche pas."

    "Je recommence à me débattre, mais Ryn resserre immédiatement sa prise."

    ryn colere "Arrête !"
    noam colere "LÂCHE-MOI !"

(pad="    ")=>py("kd_direct.end()",pad)
    $ hideGroup()
    "Sael me jette le sel directement sur le visage et le haut du torse."

    $ unlock_gallery_image("bg_cg048")
    scene bg_cg048 at adaptive_fullscreen, kd_cg_frame(.50,.43,1.0,1.08,1.8) with vpunch
    $ investigation_add("exorcisme_noam")

    noam panique "PUTAIN !"

    "Je ferme les yeux par réflexe tandis que les grains glissent dans mes cheveux, sous mon col et jusque sur mes lèvres."

    scene bg_chambre_sael at adaptive_fullscreen with dissolve
    $ showGroup([
        ("noam", "colere", 0.50),
        ("sael", "determine", 0.84),
        ("ryn", "colere", 0.16),
    ])
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.two_shot("sael", "noam", duration=.32)

    noam colere "T'es complètement malade !"
    sael determine "Regarde-moi."
    noam colere "Va te faire foutre."
    sael determine "Dis ton nom."
    noam colere "Non."

    $ kd_direct.shot("close", "sael", hold=0)
    sael determine "Noam, dis ton nom."
    noam colere "Tu le connais très bien."
    sael colere "DIS-LE !"
    noam panique "NON !"

    $ kd_direct.shot("reaction", "ryn", hold=0)
    "Ryn souffle entre ses dents."

    ryn agace "Réponds juste et on avance."
(pad="    ")=>py("kd_direct.end()",pad)
    call cutin("noam") from _call_kd_cutin_14_noam
    noam colere "Vous me plaquez contre un mur pour un exorcisme et c'est moi qui vous fais perdre du temps ?!"
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.two_shot("noam", "sael", duration=.32)

    sael mefiant "Qui es-tu ?"
    noam colere "Quelqu'un qui va vous en coller une dès qu'il sera libre."

    "Sael reste parfaitement sérieuse."

    $ kd_direct.shot("close", "sael", hold=0)
    $ kd_listen("sael", "noam", "recoil")
    sael determine "Il faut qu'il boive."

    "Elle prend une petite fiole transparente posée sur son bureau."

    noam inquiet "Non."
    sael raison "C'est de l'eau."
    noam colere "J'ai dit non."
    sael determine "Ryn."

    $ kd_direct.two_shot("ryn", "noam", duration=.32)
    $ kd_listen("noam", "ryn", "hesitate")
    noam panique "Ryn, ne fais pas ça."

    "Il hésite une fraction de seconde, puis déplace sa main jusqu'à ma mâchoire."

    noam peur "Me touche pas !"

    "Je tourne la tête, mais il la bloque contre le mur."

    $ kd_direct.shot("close", "noam", hold=0)
    ryn colere "Ouvre la bouche."
    noam colere "Va te faire foutre."

    "Je serre les dents. Ryn pince alors brutalement mon nez."

    noam panique "Mmh !"

    stop music fadeout .5
    "Je retiens ma respiration en essayant encore de me dégager, mais après quelques secondes mes poumons commencent à brûler."

    noam peur "Mmh..."

    "Je finis par entrouvrir la bouche pour reprendre de l'air."

    $ kd_direct.shot("medium", "sael", hold=0)
    ryn colere "Maintenant."

    "Sael approche aussitôt la fiole et verse de l'eau entre mes lèvres."

    $ kd_direct.shot("close", "noam", hold=0)
    noam panique "MMPH !"

    "J'essaie de recracher, mais Ryn maintient ma mâchoire relevée. Une partie coule sur mon menton tandis que j'avale le reste par réflexe."

    ryn colere "Voilà."

    $ kd_direct.shot("medium", "noam", hold=0)
    "Il libère mon nez et je prends brutalement une grande inspiration."

    play sound sfx_breath volume 1.0

    noam panique "HAA— PUTAIN !"
    noam colere "BANDE DE TARÉS !"

    $ kd_direct.two_shot("sael", "noam", duration=.32)
    sael inquiet "Est-ce que tu sens quelque chose ?"
    noam colere "Oui ! J'ai envie de vous casser la gueule !"

    "Sael m'observe, attentive au moindre mouvement."

    $ kd_direct.shot("close", "sael", hold=0)
    sael raison "Tu entends quelque chose ?"
    noam colere "J'entends surtout vos conneries."

    # Réminiscence subjective : aucune réaction physique de la pièce.
    # Le contact imposé rappelle le premier accès mnésique (J10).
(pad="    ")=>py("kd_direct.end()",pad)
    $ kd_polish_reset()
    stop music fadeout 0.15
    $ hideGroup()
    scene black with Dissolve(0.12)
    play sound "audio/sfx_tinnitus.wav" volume 0.55
    pause 0.25

    "La pression de sa main sur ma mâchoire me revient d'un coup. Sauf que cette fois, je sens aussi quelque chose de froid autour de mes poignets."
    "J'entends quelqu'un hurler. Il dit quelque chose, mais je ne distingue que la fin."

    "{i}Non, attendez !{/i}"

    pause 0.35
    stop sound fadeout 0.15

    scene bg_chambre_sael at adaptive_fullscreen, kd_sensory_focus(7.0,1.5) with dissolve
    $ showGroup([
        ("noam", "peur", 0.50),
        ("sael", "mefiant", 0.84),
        ("ryn", "inquiet", 0.16),
    ])
    $ kd_direct.begin("horror", auto=False)
    $ kd_direct.shot("close", "noam", hold=0)

    noam panique "LÂCHEZ-MOI !"
    $ kd_direct.shot("reaction", "ryn", hold=0)
    ryn inquiet "Hé ! Qu'est-ce qui te prend ?!"
    noam peur "Vous avez entendu ? Quelqu'un vient de crier !"

    $ kd_direct.shot("medium", "ryn", hold=0)
    "Ryn regarde la porte."

    ryn inquiet "Non. Y a que nous."
    $ kd_direct.shot("medium", "sael", hold=0)
    sael mefiant "Tu reconnais sa voix ?"
    noam peur "Je... J'en sais rien. Attendez deux secondes, putain."

    $ kd_direct.shot("close", "noam", hold=0)
    "Je baisse les yeux. Ryn me tient toujours par l'épaule. J'arrive à bouger mes deux mains."

    think "Pourquoi j'ai cru qu'on me tenait les poignets ?"

    $ kd_direct.two_shot("sael", "noam", duration=.32)
    sael determine "Regarde-moi. Essaie de te souvenir de ce que cette voix t'a dit."
    noam colere "Mais je veux pas ! Laisse-moi sortir !"
    $ kd_direct.shot("close", "ryn", hold=0)
    $ kd_listen("ryn", "sael", "hesitate")
    ryn inquiet "Sael, il tremble de partout. On devrait arrêter."

    play music "music/bgm_tense_meeting.mp3" fadein 0.8

    $ kd_direct.profile("confrontation")
    $ kd_direct.two_shot("sael", "noam", duration=.32)
    sael determine "Attends. Noam, dis-moi ton nom."
    noam colere "Noam ! Je m'appelle Noam ! Ça change quoi ?!"

    "Sael attend quelques secondes. Cette fois, je n'entends rien d'autre que notre respiration."

    sael mefiant "Est-ce que tu l'entends encore ?"
    noam colere "Non ! Maintenant lâchez-moi !"

    $ kd_direct.shot("medium", "noam", hold=0)
    "Je recommence à me débattre de toutes mes forces."

    play sound sfx_thud volume 0.9
    with hpunch

    "Mon épaule frappe violemment le mur."

    ryn colere "Arrête, putain !"
    noam panique "LÂCHE-MOI !"
    $ kd_direct.two_shot("sael", "ryn", duration=.32)
    sael determine "Ryn, tiens-le encore une seconde."
    $ kd_direct.shot("close", "ryn", hold=0)
    ryn inquiet "Ça suffit, Sael."
    sael colere "Tu n'as pas vu sa réaction !"
    $ kd_direct.two_shot("ryn", "sael", duration=.32)
    ryn colere "Il panique parce qu'on le tient contre un mur depuis cinq minutes !"

    noam colere "ENFIN !"

    $ kd_direct.shot("reaction", "noam", hold=0)
    "Ryn tourne brièvement la tête vers elle."

    "Sa prise se relâche juste assez."

    think "Maintenant."

    $ kd_direct.two_shot("ryn", "noam", duration=.32)
    "Je ramène brutalement mon genou et l'enfonce de toutes mes forces dans son abdomen."

    play sound sfx_thud volume 1.0
    with hpunch

    $ kd_direct.shot("reaction", "ryn", hold=0)
    ryn surpris "GH—!"

    "Ryn se plie en deux et sa prise disparaît."

    noam colere "DÉGAGE !"

    $ kd_direct.shot("wide", hold=0)
    "Je le repousse et fonce immédiatement vers la porte."

    sael surpris "Noam !"
    ryn colere "Putain... arrête-le !"
    noam panique "RESTEZ LOIN DE MOI !"

(pad="    ")=>py("kd_direct.end()",pad)
    $ hideGroup()
    $ kd_set_sensory("pain")
    play sound sfx_door volume 1.0

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_79
    scene couloir_dortoir at adaptive_fullscreen, kd_sensory_focus(6.0,1.4) with hpunch

    play sound "audio/sfx_heartbeat.mp3" volume .48
    "Je sors en courant et claque la porte derrière moi sans même vérifier s'ils me suivent."

    sael inquiet "Noam !"

    "Je continue."

    sael raison "Si tu entends encore le cri..."

    stop music fadeout .35
    "Je ralentis malgré moi."

    sael triste "Ne lui réponds pas."

    noam panique "VA TE FAIRE FOUTRE !"

    "Je repars aussitôt vers ma chambre, la gorge douloureuse, encore couvert de sel et avec le goût de l'eau forcée dans la bouche."

    stop sound fadeout .5
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_80
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(4.0,1.5) with fade
    stop music fadeout 2.0

    play sound "audio/sfx_breath.mp3" volume .40
    "Je ferme la porte à clé et reste appuyé contre elle plusieurs secondes, incapable de ralentir ma respiration."

    "Quand je passe une main dans mes cheveux, quelques grains de sel tombent encore sur le sol."

    think "Ils sont complètement fous."

    pause 0.5

    stop sound fadeout .5
    "Je regarde mes poignets. Je les frotte sans trop savoir pourquoi. Il n'y a aucune marque."

    think "Cette voix... J'avais presque l'impression que c'était la mienne."

    pause 2.0

    $ kd_polish_reset()
    call show_custom_title("Plus tard dans l'après-midi") from _call_show_custom_title_3

    jump _14_0_1_1_0_MESSAGES_KAEL


label _14_0_1_1_0_MESSAGES_KAEL:

    scene bg_chambre at adaptive_fullscreen with fade
    play music "music/bgm_introspective_atmosphere.mp3" fadein 2.5

    "Je suis toujours dans ma chambre quand ma tablette vibre sur le bureau."
    "Pendant une seconde, je pense l'ignorer. Puis je vois le nom de Kael."

    play sound "audio/sfx_beep.mp3" volume .25
    call messenger_play("kael", "kael", [
        ("kael", "Noam ? T'es là ?"),
        ("noam", "Ouais."),
        ("kael", "Question bizarre : Ryn t'a parlé aujourd'hui ?"),
        ("noam", "On peut dire ça."),
        ("kael", "Il vient encore de m'engueuler dans le couloir. Apparemment je suis toujours officiellement responsable de la fin du monde parce que j'ai voté contre."),
        ("noam", "Bienvenue au club."),
        ("kael", "Toi c'est différent. Toi t'as une secte maintenant."),
        ("noam", "Comment tu sais ?"),
        ("kael", "Mara t'a vu sortir en courant de la chambre de Sael. Il parait qu'elle te courait après les mains pleines de sel..."),
        ("kael", "J'imagine que tout le monde est déjà au courant maintenant..."),
        ("noam", "Génial."),
        ("kael", "C'est vrai ? Sael t'a vraiment sorti du sel ?"),
        ("noam", "T'as vraiment pas envie de savoir..."),
        ("kael", "Putain."),
        ("noam", "Ryn était là aussi."),
        ("kael", "PUTAIN."),
        ("kael", "Ils t'ont fait quoi ?"),
        ("noam", "J'ai pas vraiment envie d'en parler."),
        ("kael", "Je voulais surtout te parler de demain."),
        ("noam", "Le vote sur ARCHIVE ?"),
        ("kael", "Ouais."),
        ("kael", "Je vais profiter du vote pour aller voir les terminaux d'archives pendant que tout le monde sera à la Salle du Conclave."),
        ("noam", "Tu peux déjà accéder aux images ?"),
        ("kael", "Pas normalement. Mais demain, pendant la synchronisation liée au vote, les terminaux vont devoir charger les index complets d'ARCHIVE."),
        ("kael", "Je veux essayer de récupérer ce qui concerne ma chambre avant que les droits se referment ou que quelqu'un décide encore de supprimer quelque chose."),
        ("noam", "Les images du jour 8."),
        ("kael", "Exactement."),
        ("noam", "Celles du vol de la photo de Léa."),
        ("kael", "Oui."),
        ("noam", "Je viens avec toi."),
        ("kael", "T'es vraiment sûr ?"),
        ("noam", "Oui."),
        ("kael", "Je pensais que tu voudrais assister au vote."),
        ("noam", "J'ai surtout envie de savoir qui entre dans nos chambres."),
        ("kael", "... Je peux difficilement te contredire là-dessus."),
        ("noam", "On se retrouve où ?"),
        ("kael", "Près de la salle d'observation. 13h30."),
        ("kael", "Je t'envoie un message avant pour vérifier que le couloir est vide."),
        ("noam", "Ça marche."),
        ("kael", "Au fait, pour ce que Ryn m'a dit..."),
        ("noam", "Quoi ?"),
        ("kael", "Il pense vraiment que j'ai sacrifié les brouilleurs juste pour ma sœur."),
        ("noam", "C'est pas complètement faux, non ?"),
        ("kael", "Merci pour le soutien."),
        ("noam", "Je veux dire que je comprends pourquoi tu l'as fait."),
        ("kael", "Ouais. Je sais pas si toi t'as raison sur tout ce qui se passe ici. Mais je sais ce que ça fait quand les autres décident que ton problème compte moins que le leur."),
        ("kael", "En tout cas j'ai eu une idée pour me racheter. Peut-être que le groupe m'en voudra un peu moins."),
        ("noam", "Ah ouais ? Qu'est-ce que tu as en tête ?"),
        ("kael", "Haha ! Tu verras bien, c'est une petite surprise ! Tu en sauras plus un peu plus tard."),
        ("kael", "Bon, alors demain on fait notre petite sortie entre parias ?"),
        ("noam", "Dit comme ça, ça donne presque envie."),
        ("kael", "Presque."),
    ]) from _call_messenger_j14_kael

    $ unlock_dossier_arg("p5_index_complet")

    "La conversation s'arrête là. Je repose la tablette sur le lit."
    "Je ne sais pas si Kael me croit réellement. Je ne suis même pas sûr d'avoir besoin qu'il me croie. Pour l'instant, il veut les mêmes réponses que moi, et c'est déjà beaucoup."

    # Le HUD annonce le changement de période sans carton supplémentaire.

    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve

    play sound sfx_knock volume 0.8

    "Trois coups rapides frappent à ma porte."

    noam fatigue "Quoi encore..."

    stop music fadeout .4
    "Quand j'ouvre, Kael est dans le couloir avec Elias. Elias tient une petite boîte de pièces noires découpées à la main."

    scene bg_dortoir at adaptive_fullscreen with fade

    $ showGroup([
        ("noam", "neutre"),
        ("elias", "neutre"),
        ("kael", "neutre"),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.shot("wide", hold=0)

    noam reflexion "Vous faites quoi ?"

    $ kd_direct.shot("medium", "elias", hold=0)
    elias sourire "Salut ! On te dérange pas ? On a fabriqué un truc pour les chambres, regarde."
    kael calme "Depuis qu'ils ont retiré les brouilleurs, Elias voulait un moyen simple de bloquer au moins l'image."

    $ kd_direct.two_shot("elias", "kael", duration=.32)
    "Kael prend une petite plaque noire dans la boîte. Une charnière minuscule et deux aimants ont été fixés au dos."

    $ kd_direct.shot("medium", "elias", hold=0)
    elias reflechit "Ça se pose devant l'objectif. Ça coupe pas le son, par contre, donc évite de raconter des trucs compromettants en pensant que t'es tranquille."
    noam surpris "Vous avez fabriqué ça aujourd'hui ?"
    kael "J'ai fait les supports. Elias a découpé les plaques et fixé les aimants."
    elias sourire "On en a fait un pour chaque chambre. Tout le monde a droit au sien, au moins Kami pourra plus nous regarder à cet endroit quand on voudra se changer."

    $ kd_direct.two_shot("elias", "noam", duration=.32)
    play music "audio/music/bgm_calm_not_peace.mp3" fadein 1.5 volume 0.65
    "Il m'en tend un."

    $ kd_direct.shot("medium", "noam", hold=0)
    noam reflexion "Attends, c'est conforme aux règles, ça ?"
    $ kd_direct.shot("medium", "kael", hold=0)
    kael calme "On a relu le règlement du Conclave sous tous les angles. Rien ne l'interdit. On ne modifie pas le système de surveillance, on place juste quelque chose devant la caméra."
    elias sourire "Et si tu veux qu'on t'aide à le mettre, passe nous voir. Le premier que j'ai installé est tombé deux fois, mais les aimants tiennent bien maintenant."
    $ kd_direct.shot("close", "noam", hold=0)
    noam sourire "Merci, les gars. Ça va faire du bien."
    kael sourire "De rien."

    $ kd_direct.shot("wide", hold=0)
    "Je retourne le petit cache entre mes doigts avant de le poser sur mon bureau."

    $ kd_direct.leave("elias", fast=True)
    $ kd_direct.leave("kael", fast=True)
(pad="    ")=>py("kd_direct.end()",pad)
    $ hideGroup()
    "Ils repartent vers la chambre suivante avec leur boîte."

    pause .45

    jump _14_0_1_1_0_FIN_JOURNEE


label _14_0_1_1_0_FIN_JOURNEE:

    $ current_period = "Nuit"
    $ kd_set_light("night")
    scene bg_chambre at adaptive_fullscreen with fade
    play music "music/bgm_introspective_atmosphere.mp3" fadein 3.0

    "La journée se termine sans que je ressorte de ma chambre. J'ai largement assez vu de monde pour aujourd'hui."
    "Je reste un moment assis au bureau à relire mes notes, puis je finis par tout ranger."

    scene bg_cg012 at adaptive_fullscreen, kd_night_cg, kd_cg_frame(.50,.45,1.0,1.05,2.5) with fade

    "Je me couche sans me changer et tire la couverture jusqu'au menton. Demain, Kael et moi devons aller voir les images d'ARCHIVE."
    "Pour la première fois depuis plusieurs jours, j'ai au moins quelque chose de concret à faire."

    think "Demain, je veux une preuve. N'importe laquelle."

    "Je ferme les yeux."

    pause 1.0

    think "Parce que si je n'en trouve pas... je vais finir par croire Sael."

    pause 1.2

    $ kd_polish_reset()
    scene black with fade
    stop music fadeout 4.0

    call end_day("15", sleeping=True) from _call_end_day_15
    jump _15_0_1_1_0_REVEIL_CHAMBRE
