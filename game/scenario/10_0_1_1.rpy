# --------------------------------------------------------------------------------------------
# JOUR 10_0_1_1 — Matinée lourde
#
# Refonte :
# - suppression complète du minijeu de tension à table
# - enquête active sur trois relais de ventilation précis
# - anomalies progressives sans explication directe
# - retour vers Elias interrompu par l'annonce de Kami
# - l'explication de Kami ne couvre pas les anomalies relevées
# - mini-interrogatoire au Conclave pour vérifier les alibis
# - aucune révélation directe sur ce que Noam a vu
# --------------------------------------------------------------------------------------------

default j10011_waiting_elias = False
default j10011_cafeteria_done = False
default j10011_walk_choice = None
default j10011_lysa_route_seen = False
default j10011_julian_route_seen = False

# Le mirage thermique et les cadrages sont déclarés dans
# motion_design/kd_j10_heat.rpy et partagés avec les écrans interactifs.

default j10011_grille_first = 0
default j10011_relays_checked = []
default j10011_relay_order = []
default j10011_relay_archives_checked = False
default j10011_relay_gym_checked = False
default j10011_relay_infirmary_checked = False

default j10011_alibis_checked = []
default j10011_alibi_done = False


label _10_0_1_1_REVEIL_CHAMBRE:
    call show_chapter_title("Début du chapitre 4", "Chapitre 4 — Quelque chose ne tourne pas rond") from _call_show_chapter_title_17

    scene black
    $ current_day = 10
    $ j10011_cafeteria_done = False
    $ j10011_lysa_route_seen = False
    $ j10011_julian_route_seen = False
    $ j10011_waiting_elias = False
    $ j10011_grille_first = 0
    $ j10011_relays_checked = []
    $ j10011_relay_order = []
    $ j10011_relay_archives_checked = False
    $ j10011_relay_gym_checked = False
    $ j10011_relay_infirmary_checked = False
    $ j10011_alibis_checked = []
    $ j10011_alibi_done = False
    $ cafeteria_food_level = "medium"
    $ current_period = "Matin"
    $ kd_polish_reset()
    $ noam_has_juliette_drawing = False
    $ kd_music_cue(audio.music_anxiety, fadein=1.0, fadeout=0.6)
    $ blink()

    play sound "audio/sfx_laser_canon.mp3" volume .24
    "Je rêve du Conclave. Les sièges sont vides, les pupitres sont allumés et quelqu'un me demande encore de voter alors que le canon tire déjà."
    "Je me réveille en voulant répondre, avec la bouche sèche et le drap collé au dos."
    stop sound fadeout .12
    scene bg_chambre at adaptive_fullscreen, j10_heat, kd_sensory_focus(3.0,1.1) with dissolve
    noam fatigue "Mais il fait combien, là-dedans... ?"
    "La pièce est étouffante. Je repousse la couverture du pied et tends la main vers la bouche d'aération, sans sentir le moindre courant d'air."
    noam desaccord "Super. Deux jours sans Kami, une nuit avec le canon... et maintenant on nous fait cuire."
    "Je regarde l'écran mural. Rien. Pas d'annonce, pas de bulletin triomphal sur les tirs d'hier."
    think "D'habitude, je me serais réjoui de ce silence. Là, je voudrais juste savoir si les tirs se sont arrêtés."
    scene chambre3 at adaptive_fullscreen, j10_heat, kd_cg_frame(.54,.55,1.0,1.065,1.8) with dissolve
    "Je m'approche du bureau. La place du dessin de Juliette est toujours vide."
    noam triste "Je ne t'ai pas oublié."
    play sound "audio/sfx_door.mp3" volume .30
    "Je suis sur le point de fouiller à nouveau sous la tablette lorsque quelque chose résonne dans le couloir : le claquement d'une porte, puis des pas pressés."
    think "Quelqu'un est enfin réveillé. Ça devrait me rassurer."
    "J'enfile ma veste, la retire aussitôt à cause de la chaleur, puis la reprends par habitude. Je dois avoir l'air malin."
    stop music fadeout 1.0
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_25
    scene couloir_dortoir at adaptive_fullscreen, j10_heat with dissolve
    $ kd_music_cue(audio.music_anxiety, fadein=1.0, fadeout=0.6)
    "Le couloir est presque aussi chaud que la chambre. Une silhouette disparaît au coin du mur avant que je puisse reconnaître qui que ce soit."
    noam neutre "Hé !"
    "Les pas ne s'arrêtent pas."
    think "Peut-être qu'on n'a simplement pas envie de se parler aujourd'hui. Moi le premier."
    "Je repense à Ryn, à Sael qui lui barrait la route, et au grondement qui couvrait nos voix. Pour la première fois, je ne sais pas si j'ai envie de croiser quelqu'un du Conclave."
    $ j10011_waiting_elias = True
    $ free_time_active = False
    $ free_time_next_label = None
    $ exploration_libre_active = True
    $ exploration_libre_next_label = None
    $ exploration_libre_seen_rooms = []
    $ exploration_libre_required_visits = 0
    $ exploration_libre_allowed_rooms = ["cafeteria"]
    $ exploration_libre_title = "Rejoindre la cafétéria"
    $ sync_character_links_from_persistent()
    $ conclave_lock = False
    $ dortoir_lock = False
    think "Je vais à la cafétéria. Si quelqu'un a des nouvelles de Limen, c'est là que je les trouverai."
    $ current_scene_active = "_10_0_1_1_ROUTE_CAFETERIA"
    $ corridor_current = "dortoir"
    $ exploration_libre_destination_room = "cafeteria"
    $ exploration_libre_next_label = "_10_0_1_1_CAFETERIA_ELIAS"
    jump START_EXPLORATION_LIBRE_MAP


label _10_0_1_1_CAFETERIA_ELIAS:
    $ j10011_waiting_elias = False
    $ current_scene_active = None
    $ j10011_cafeteria_done = True
    $ free_time_active = False
    $ exploration_libre_active = False
    $ exploration_libre_allowed_rooms = None
    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_26
    scene bg_cafeteria at adaptive_fullscreen, j10_heat with dissolve
    $ kd_music_cue(audio.music_friendship_02, fadein=1.0, fadeout=0.6)
    $ showGroup([
        ("noam", "inquiet"), ("elias", "fatigue"),
        ("mara", "stress"), ("ryn", "colere"), ("nyra", "reflechit"),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("mara", "elias", duration=.32)
    mara agace "Elias, pousse un peu ton plateau. J'ai besoin de place."
    elias fatigue "Attends, je fais tomber des miettes partout."
    mara neutre "Bah laisse, je vais prendre l'autre chaise."
    "Mara s'installe en face de lui. Elias essaie de retirer un morceau de croûte de son pain sans en mettre sur sa chemise."
    $ kd_direct.shot("medium", "noam", hold=0)
    noam fatigue "Salut. Vous avez trouvé de l'eau fraîche quelque part ?"
    nyra neutre "Non, même celle du distributeur est tiède. J'ai demandé à Goumi s'il pouvait mettre des bouteilles au frais, mais il n'a pas accès à la réserve."
    mara stress "Je dors plus. J'ai fini par poser ma serviette humide sur l'oreiller, ça a tenu dix minutes."
    $ kd_direct.shot("medium", "elias", hold=0)
    elias inquiet "C'est pas normal qu'il fasse aussi chaud dans toutes les pièces. Je vais regarder après avoir mangé."
    $ kd_direct.end()
    stop music fadeout .35
    ryn colere "MAIS C'EST LE CANON !"
    call kd_vn_reaction("ryn", "colere", "#ff9c55")
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("close", "ryn", hold=0)
    $ kd_listen("ryn", "elias", "shock")
    ryn colere "Il a pas arrêté de tirer depuis hier ! Vous croyez qu'il fait quoi, exactement ? Il punit les gens qui ont enfreint les Commandements. À chaque fois qu'on entend ce bruit, il y a des gens en bas qui se font tuer !"
    "Elias repose son pain. Ryn a repoussé sa chaise."
    $ kd_direct.two_shot("nyra", "ryn", duration=.32)
    nyra raison "Je sais, Ryn. On n'a toujours pas le détail des sanctions. J'ai reçu un communiqué, mais ils disent seulement que la majorité des campements a été dispersée avant la reprise des tirs."
    ryn colere "Et ceux qui sont restés ? Il y avait des familles entières ! J'ai passé la nuit à attendre que ça s'arrête."
    $ kd_direct.shot("medium", "noam", hold=0)
    noam inquiet "On a essayé de leur donner le temps de partir. Je sais pas ce qu'on aurait pu faire de plus, mais..."
    ryn fatigue "Je te reproche pas ça, Noam. J'en ai juste marre qu'on soit là à attendre les chiffres."
    $ kd_direct.shot("wide", hold=0)
    "Personne ne reprend la conversation. Nyra range sa tablette et se lève."
    nyra neutre "Je vais demander à Tomas s'il a récupéré d'autres données. Je te préviendrai, Ryn."
    ryn fatigue "Je viens avec toi."
    mara stress "Prends ta bouteille, au moins."
    $ kd_direct.leave("nyra", fast=True)
    $ kd_direct.leave("ryn", fast=True)
    $ kd_direct.two_shot("elias", "noam", duration=.32)
    $ kd_music_cue(audio.music_friendship_02, fadein=1.0, fadeout=0.6)
    "Ryn la prend et suit Nyra. Elias attend qu'ils soient partis avant de me tendre sa tasse."
    elias fatigue "Tiens. J'en ai fait un peu trop."
    noam neutre "C'est du café ? Je croyais qu'il n'y en avait presque plus."
    elias gene "J'en avais mis de côté dans ma chambre. J'en prends quand je dois bosser tard. Enfin, j'avais pas prévu d'en boire autant ici."
    mara neutre "Tu m'en avais pas proposé, à moi."
    elias inquiet "Je savais pas que t'en voulais ! Y en a encore si tu veux."
    mara sourire "Non, ça va. Garde-le, tu vas en avoir besoin."
    "Je bois une gorgée. Il est vraiment fort, mais je le termine quand même."
    $ kd_direct.shot("medium", "elias", hold=0)
    elias fatigue "Je vais aller voir le relais de ventilation. Il fait un bruit bizarre depuis ce matin. Si je trouve d'où ça vient, je pourrai peut-être remettre la clim en route."
    noam reflexion "Je peux passer te voir après ?"
    elias sourire "Ouais, viens. Par contre, si je suis sous le tableau, fais pas comme hier, attends que j'aie reposé mes outils avant de me parler."
    $ kd_direct.leave("elias", fast=True)
    $ kd_direct.two_shot("mara", "noam", duration=.32)
    "Elias récupère son plateau et part. Mara repousse son verre vers moi."
    mara stress "Bois aussi de l'eau. T'as vraiment une sale tête."
    noam fatigue "Ça se voit à ce point ?"
    mara neutre "Oui."
    "Je termine le verre avant de me lever."
    $ kd_direct.end()
    $ hideGroup()
    jump _10_0_1_1_MARCHE_APRES_TABLE


label _10_0_1_1_MARCHE_APRES_TABLE:
    $ current_period = "Après-midi"
    stop music fadeout 1.5
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_29
    scene couloir_cafeteria at adaptive_fullscreen, j10_heat_cafeteria with dissolve
    $ kd_music_cue(audio.music_mystery_01, fadein=1.0, fadeout=0.6)
    "Dans le couloir, je tire sur le col de ma chemise. La chaleur s'est aggravée depuis ce matin."
    think "Rester assis à me demander combien de gens sont morts ne va pas me donner la réponse. Et je crois qu'Elias a besoin de parler à quelqu'un, même s'il affirme le contraire."
    $ current_scene_active = "_10_0_1_1_ROUTE_MAINTENANCE"
    $ free_time_active = False
    $ exploration_libre_active = True
    $ exploration_libre_allowed_rooms = ["maintenance"]
    $ exploration_libre_seen_rooms = []
    $ exploration_libre_required_visits = 0
    $ exploration_libre_title = "Rejoindre la maintenance"
    $ exploration_libre_destination_room = "maintenance"
    $ exploration_libre_next_label = "_10_0_1_1_MAINTENANCE_ELIAS"
    $ corridor_current = "cafeteria"
    jump START_EXPLORATION_LIBRE_MAP

label _10_0_1_1_MAINTENANCE_ELIAS:
    $ current_scene_active = None
    call MAYBE_PLAY_SCRIPTED_DOOR("maintenance", "bg_maintenance") from _call_MAYBE_PLAY_SCRIPTED_DOOR_30
    scene bg_maintenance at adaptive_fullscreen, j10_heat with dissolve
    $ showGroup([("noam", "fatigue"), ("elias", "fatigue")])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("elias", "noam", duration=.32)
    "Elias est à genoux devant un coffret ouvert. Il pose son tournevis quand il me voit."
    elias fatigue "Ah, t'es venu. Attends, écoute un peu."
    "Il ouvre le panneau et se tait. Il n'y a qu'un faible ronronnement."
    elias reflechit "Tu vois, au début de notre séjour, la ventilation tournait presque en permanence. Depuis hier, elle fonctionne de moins en moins et je comprends pas pourquoi. Même en forçant le débit ici, j'arrive à peine à sentir de l'air."
    noam reflexion "Ryn pense que c'est à cause du canon."
    elias neutre "C'est possible. Si le refroidissement du canon prend trop de puissance, ça pourrait expliquer la chaleur. Mais regarde les valeurs : alimentation correcte, vannes ouvertes, débit normal. Il devrait au moins y avoir une alerte si le débit baisse."
    play sound "audio/sfx_metal_clank.mp3" volume .23
    $ kd_direct.shot("reaction", "elias", hold=0)
    "Il appuie sur une commande. Le ronronnement s'arrête."
    noam inquiet "C'est toi qui viens de couper ça ?"
    elias inquiet "Non. C'est la quatrième fois que ça me le fait. À chaque fois que j'essaie de trouver d'où ça vient, ça repart ou ça s'arrête tout seul."
    "Il recommence. La diode passe au vert, mais rien ne souffle."
    $ kd_direct.shot("close", "elias", hold=0)
    elias colere "Putain, mais qu'est-ce que tu veux que je fasse avec ça ?"
    "Il retire sa main du tableau et s'assoit par terre."
    noam neutre "Tu veux que je regarde ailleurs ?"
    $ kd_direct.two_shot("elias", "noam", duration=.32)
    elias reflechit "Oui, ce serait bien. Je reste ici pour suivre l'alimentation principale. Il y a trois relais secondaires : aux archives, au gymnase et à l'infirmerie. Regarde l'écran, la grille et le conduit. Ça me dira au moins si les chiffres sont faux partout."
    noam neutre "D'accord. Je te note ce que je vois."
    elias inquiet "Et touche pas aux commandes, s'il te plaît. J'aimerais savoir ce qui se passe avant qu'on change quoi que ce soit."
    noam "Promis."
    $ kd_direct.end()
    $ hideGroup()
    tuto "(Inspecte les trois relais de ventilation. Tu peux les vérifier dans l'ordre de ton choix.)"
    jump _10_0_1_1_ENQUETE_CLIM


label _10_0_1_1_ENQUETE_CLIM:
    if len(j10011_relays_checked) >= 3:
        jump _10_0_1_1_RETOUR_ELIAS
    scene couloir_maintenance at adaptive_fullscreen, j10_heat(0.0022 + 0.00055 * len(j10011_relays_checked)) with dissolve
    if len(j10011_relays_checked) == 0:
        think "Archives, gymnase, infirmerie. Trois endroits à vérifier. Ça devrait être simple."
    elif len(j10011_relays_checked) == 1:
        think "Un relais vérifié. J'aimerais déjà avoir quelque chose de concret à raconter à Elias."
    else:
        think "Plus qu'un relais. J'ai la chemise trempée et l'impression que les couloirs deviennent de plus en plus étroits."
    menu:
        "Quel relais vérifier ?"
        "Relais des Archives" if not j10011_relay_archives_checked:
            jump _10_0_1_1_RELAIS_ARCHIVES
        "Relais du Gymnase" if not j10011_relay_gym_checked:
            jump _10_0_1_1_RELAIS_GYMNASE
        "Relais de l'Infirmerie" if not j10011_relay_infirmary_checked:
            jump _10_0_1_1_RELAIS_INFIRMERIE


label _10_0_1_1_RELAIS_ARCHIVES:
    call MAYBE_PLAY_SCRIPTED_DOOR("archive", "bg_archive") from _call_j10011_archive_relay
    scene bg_archive at adaptive_fullscreen, j10_heat(0.0022 + 0.00055 * len(j10011_relays_checked)) with dissolve
    stop music fadeout .8
    "Les archives sont plus calmes encore que d'habitude. Sans ventilation, je peux entendre le frottement de mes semelles sur le sol."
    "La diode du relais est verte. Rien d'autre ne semble anormal."
    noam neutre "Bon. Elias a dit de regarder trois trucs."
    menu:
        "Qu'est-ce que je vérifie d'abord ?"
        "L'écran":
            "Je lis : « Vannes ouvertes. Pression stable. Flux normal. »"
            noam reflexion "Donc tout marche ?"
            "Je tends aussitôt la main devant la grille, par réflexe. Pas la moindre brise."
            noam desaccord "Ah, bah oui. Parfaitement."
            jump _10_0_1_1_RELAIS_ARCHIVES_SUITE
        "La grille":
            $ j10011_grille_first += 1
            "Je place la paume contre les lamelles. Rien ne bouge. Même la poussière reste sur place."
            noam taquin "C'est pas censé souffler, ce truc ?"
            "Je me rends compte que je parle à une grille. Je retire la main."
            jump _10_0_1_1_RELAIS_ARCHIVES_SUITE
        "Le conduit":
            "La paroi métallique est beaucoup plus chaude que le reste du mur. Je laisse la main dessus un instant."
            play sound "audio/sfx_metal_creak.mp3" volume .18
            "Un petit clic résonne dans la gaine, bien plus loin."
            noam reflexion "Un clapet... ?"
            "Le bruit ne revient pas."
            jump _10_0_1_1_RELAIS_ARCHIVES_SUITE


label _10_0_1_1_RELAIS_ARCHIVES_SUITE:
    "Je vérifie les deux autres éléments. La diode reste obstinément verte, l'écran soutient que tout fonctionne, et aucun air ne sort de la grille."
    noam reflexion "S'il n'y a pas de panne, pourquoi j'étouffe ?"
    play sound "audio/sfx_metal_creak.mp3" volume .15
    "En quittant l'allée, je crois entendre une deuxième fois le clic du conduit."
    "Je m'arrête. Le bruit s'arrête aussi."
    think "Je vais demander à Elias s'il entend la même chose."
    $ j10011_relay_archives_checked = True
    $ j10011_relays_checked.append("archives")
    $ j10011_relay_order.append("archives")
    jump _10_0_1_1_ENQUETE_CLIM


label _10_0_1_1_RELAIS_GYMNASE:
    call MAYBE_PLAY_SCRIPTED_DOOR("gymnase", "bg_gymnase") from _call_j10011_gym_relay
    scene bg_gymnase at adaptive_fullscreen, j10_heat(0.0022 + 0.00055 * len(j10011_relays_checked)) with dissolve
    $ unlock_gallery_image("bg_cg051")
    scene bg_cg051 at adaptive_fullscreen, j10_heat(0.0022 + 0.00055 * len(j10011_relays_checked)), kd_cg_frame(.5,.46,1.0,1.065,2.1) with dissolve
    play sound "audio/sfx_thud.mp3" volume .45
    "Je tombe sur Iris au milieu d'un entraînement. Elle enchaîne deux coups contre un sac, pivote et termine par un mouvement si net que je préfère rester à bonne distance."
    noam surpris "Ah ! Pardon. Je savais pas que tu faisais de la boxe."
    iris fatigue "Tu connais encore beaucoup de choses que je ne fais pas ?"
    noam taquin "Je sais que tu m'engueules souvent."
    iris colere "C'est pas un sport."
    noam sourire "Tu devrais y penser. Tu serais championne."
    iris desaccord "T'es venu pour être drôle ou pour quelque chose d'utile ?"
    noam reflexion "Elias m'a envoyé vérifier la ventilation."
    iris fatigue "Alors dis-lui qu'il m'envoie de l'air avant de m'envoyer un rapport ! J'ai l'impression de m'entraîner dans une boîte de conserve."
    noam neutre "C'est ce qu'on essaie de comprendre."
    iris reflechit "Les voyants sont verts, pourtant. Je les ai regardés en arrivant."
    noam surpris "Tu as vérifié le relais ?"
    iris colere "Non, j'ai posé les yeux dessus. Tu sais, ce truc qu'on fait quand on regarde quelque chose."


    scene bg_cg051 at adaptive_fullscreen, j10_heat(0.0022 + 0.00055 * len(j10011_relays_checked)), kd_cg_frame(.50,.40,1.04,1.09,2.5) with dissolve
    "Elle prend une serviette, s'essuie le front et baisse le ton."
    iris fatigue "J'arrivais pas à dormir. J'ai pensé que ça aiderait."
    noam hesitation "À cause du vote ?"
    iris neutre "À cause de plein de trucs."
    "Elle se tourne vers le sac. Elle pourrait lui donner un dernier coup, mais n'en fait rien."
    iris fatigue "Kael me répond à peine depuis hier. Et Kami est revenue. Et maintenant il fait une chaleur à crever."
    noam neutre "Je peux pas faire grand-chose pour les deux premiers."
    iris taquin "Alors dépêche-toi sur le troisième."
    noam sourire "Bien reçu."
    "Elle récupère ses affaires, puis s'arrête au seuil."
    iris fatigue "Noam ?"
    noam reflexion "Oui ?"
    iris inquiet "Si jamais tu parles à Kael... ne lui demande pas encore s'il est sûr d'avoir bien rangé la photo."
    noam neutre "Je n'allais pas le faire."
    iris reflechit "Tant mieux."
    "Elle quitte le gymnase. Une fois seul, je réalise à quel point le grondement habituel de la ventilation me manque."
    stop music fadeout .7
    scene bg_gymnase at adaptive_fullscreen, j10_heat(0.0022 + 0.00055 * len(j10011_relays_checked)) with dissolve
    menu:
        "Qu'est-ce que je vérifie d'abord ?"
        "L'écran":
            "La valeur de pression est stable. Elle tombe à zéro le temps d'un clignement d'œil, puis revient exactement au même chiffre."
            noam surpris "Hein ?"
            "Je me penche davantage. La valeur ne bouge plus."
            jump _10_0_1_1_RELAIS_GYMNASE_SUITE
        "La grille":
            $ j10011_grille_first += 1
            "La grille est sèche, chaude, immobile. En collant l'oreille à proximité, je perçois pourtant un très léger ronronnement, comme une machine qui tournerait de l'autre côté d'une cloison."
            noam reflexion "Il y a bien quelque chose qui fonctionne..."
            jump _10_0_1_1_RELAIS_GYMNASE_SUITE
        "Le conduit":
            play sound "audio/sfx_metal_creak.mp3" volume .20
            "Une vibration traverse la paroi sous ma paume. Je retire la main, puis la repose aussitôt."
            "Cette fois, rien."
            noam desaccord "C'est pas possible. Je l'ai sentie."
            jump _10_0_1_1_RELAIS_GYMNASE_SUITE


label _10_0_1_1_RELAIS_GYMNASE_SUITE:
    "Je vérifie le reste. Les données paraissent normales, mais rien ne sort du conduit."
    if len(j10011_relays_checked) >= 1:
        think "Deux endroits différents, le même affichage absurde. Elias va adorer."
    else:
        think "Si les deux autres relais font pareil, je ne vais pas pouvoir lui raconter grand-chose d'utile."
    "Je jette un dernier regard à l'endroit où Iris s'entraînait. La chaleur est toujours là, mais sa petite colère avait presque rendu l'endroit agréable."
    $ j10011_relay_gym_checked = True
    $ j10011_relays_checked.append("gymnase")
    $ j10011_relay_order.append("gymnase")
    jump _10_0_1_1_ENQUETE_CLIM


label _10_0_1_1_RELAIS_INFIRMERIE:
    call MAYBE_PLAY_SCRIPTED_DOOR("infirmerie", "infirmerie1") from _call_j10011_infirmary_relay
    scene infirmerie1 at adaptive_fullscreen, j10_heat(0.0022 + 0.00055 * len(j10011_relays_checked)) with dissolve
    stop music fadeout .6
    "L'infirmerie est déserte. Je m'attendais à croiser quelqu'un ; à la place, un bourdonnement électrique vient du couloir intérieur."
    "La diode du relais est fixe. Verte, évidemment."
    noam fatigue "Vous vous êtes tous passé le mot ou quoi ?"
    "Quand je m'approche, l'écran s'allume avant que je l'aie touché."
    noam reflexion "Ah. D'accord."
    menu:
        "Qu'est-ce que je vérifie d'abord ?"
        "L'écran":
            "FLUX : ACTIF. TEMPÉRATURE : 31,4 °C. PRESSION : NORMALE."
            "Une ligne supplémentaire apparaît au bas de l'écran. Elle s'efface si vite que je ne réussis pas à la lire."
            noam surpris "Attends !"
            "Je touche la bordure de l'écran. Rien ne se passe."
            think "J'ai peut-être simplement cligné des yeux."
            jump _10_0_1_1_RELAIS_INFIRMERIE_SUITE
        "La grille":
            $ j10011_grille_first += 1
            play sound "audio/sfx_metal_clank.mp3" volume .30
            "Je tends la main. Aucun souffle. Puis quelque chose frappe dans la gaine, une seule fois."
            noam hesitation "Elias ?"
            "Je me rends compte de l'absurdité de la question. Il est à l'autre bout de la station."
            jump _10_0_1_1_RELAIS_INFIRMERIE_SUITE
        "Le conduit":
            "Le métal est brûlant par endroits. Je pose deux doigts sur une zone plus froide."
            "Une vibration lente passe sous ma main. Pas un grondement continu : plutôt un mouvement bref, suivi d'un autre."
            "Je retire les doigts. Plus rien."
            noam inquiet "..."
            jump _10_0_1_1_RELAIS_INFIRMERIE_SUITE


label _10_0_1_1_RELAIS_INFIRMERIE_SUITE:
    "Je contrôle les deux autres éléments, sans rien apprendre de plus. L'écran affirme que la pression est normale, tandis que la grille reste immobile."
    if len(j10011_relays_checked) == 2:
        think "Trois relais. Aucun air. Aucun signal d'erreur. Elias avait raison, ça n'a aucun sens."
    elif len(j10011_relays_checked) == 1:
        think "Deux relais identiques, et pourtant j'ai l'impression que quelque chose d'autre se passe dans celui-ci."
    else:
        think "Il vaut mieux que je vérifie les deux autres avant d'aller inquiéter Elias."
    play sound "audio/sfx_metal_creak.mp3" volume .22
    "Je m'éloigne de la grille. Au moment de tourner le dos, j'entends de nouveau le bruit dans la gaine."
    "Pas le même rythme."
    think "Je vais arrêter d'écouter les tuyaux comme si quelqu'un allait me répondre."
    $ j10011_relay_infirmary_checked = True
    $ j10011_relays_checked.append("infirmerie")
    $ j10011_relay_order.append("infirmerie")
    jump _10_0_1_1_ENQUETE_CLIM


label _10_0_1_1_RETOUR_ELIAS:
    if j10011_grille_first == 3:
        $ unlock_succes("succes022")
    scene couloir_infirmerie at adaptive_fullscreen, j10_heat(0.00385) with dissolve
    "J'ai fini. Je vérifie sur ma tablette que j'ai bien noté les trois relevés avant de retourner à la maintenance."
    play sound "audio/sfx_metal_creak.mp3" volume .22
    "En arrivant au croisement, j'entends un petit claquement derrière la cloison. Ça ressemble au bruit que j'ai entendu près des relais."
    "Je range ma tablette et m'approche du mur."
    # Le premier accès mnésique est volontairement elliptique. Le joueur
    # ne dispose que du même trou de mémoire que Noam.
    scene black with Dissolve(0.15)
    pause 0.35
    scene couloir_infirmerie at adaptive_fullscreen, j10_heat(0.00385) with dissolve
    "J'ai la main contre la cloison. Je ne sais plus très bien pourquoi je me suis arrêté là."
    "Je ressors ma tablette pour vérifier mes relevés. Il s'est écoulé plusieurs minutes depuis le dernier. J'ai dû rester planté ici sans m'en rendre compte."
    jump _10_0_1_1_DOPPELGANGER


# Horreur d'anticipation : garder le même éclairage et la même géographie.
# Les deux CG sont montrées une seule fois. Le silence puis l'absence
# de réponse sont la menace ; le bruit final ne révèle pas l'identité.
label _10_0_1_1_DOPPELGANGER:
    stop music fadeout 2.0
    show couloir_infirmerie at adaptive_fullscreen, j10_heat, j10_corridor_watch
    window hide
    pause 1.0
    window auto
    "J'attends que ça recommence. Rien. Je continue mon chemin."
    "Au moment de passer le croisement, je crois apercevoir quelqu'un du coin de l'œil."
    window hide
    pause 0.55
    scene bg_cg030 at adaptive_fullscreen, j10_heat, j10_silhouette_zoom
    with Dissolve(0.35)
    pause 1.3
    window auto
    noam neutre "Salut... ?"
    window hide
    pause 1.0
    window auto
    "J'attends une réponse. Je n'arrive pas à distinguer son visage."
    think "Pourquoi il ne répond pas ?"
    $ unlock_gallery_image("bg_cg030")
    $ investigation_add("silhouette_couloirs")
    window hide
    pause 0.8
    # Un seul changement rapide, après que le joueur a pu observer le plan.
    scene bg_cg030_1 at adaptive_fullscreen, j10_heat_horror
    with None
    pause 0.65
    window auto
    "Attends..."
    window hide
    pause 0.45
    scene couloir_infirmerie at adaptive_fullscreen, j10_heat_horror
    with None
    pause 0.95
    window auto
    "Il n'y a plus personne. Je fais quelques pas en avant, puis je m'arrête."
    noam inquiet "Hé !"
    window hide
    pause 0.7
    play sound "audio/sfx_metal_clank.mp3"
    pause 0.25
    show couloir_infirmerie at adaptive_fullscreen, j10_heat_horror, j10_corridor_turn
    pause 0.65
    window auto
    "Le bruit vient de derrière moi. Je me retourne, mais le couloir est vide de ce côté aussi."
    "Je reste un moment sans bouger. Je sors ma tablette de ma poche."
    "J'ouvre mes relevés. Les trois sont là. Je ne sais même pas pourquoi je vérifie."
    think "Elias. Je retourne voir Elias."
    jump _10_0_1_1_2_ANNONCE_KAMI


label _10_0_1_1_2_ANNONCE_KAMI:
    play sound sfx_announce
    show screen kami_broadcast_ui
    pause 0.6
    scene bg_diffusion_zen at adaptive_fullscreen, j10_heat with dissolve
    $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.6)
    kami "Alors, vous supportez bien la chaleur ?"
    scene bg_diffusion_meteo at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Le Canon est très sollicité depuis hier. Son refroidissement mobilise une partie des ressources de la station. Vous allez donc avoir un peu chaud."
    $ bc_show("noam", "inquiet", px=-70, py=-50, pz=0.85)
    noam inquiet "Les relais indiquent pourtant un débit normal. Pourquoi ?"
    $ bc_hide()
    scene bg_diffusion_zen at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Noam, il est déjà bien avancé dans l'après-midi et tu voudrais que je te fasse un cours de maintenance ? Non."
    scene bg_diffusion_colere at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Évitez simplement la salle du Canon. J'ai encore du travail à faire."
    scene bg_diffusion_taquin at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Alors oui, certains ont cru que les Commandements pouvaient être bafoués. Quelle idée de dire publiquement qu'ils ne s'appliquaient plus..."
    $ bc_show("noam", "inquiet", px=-70, py=-50, pz=0.85)
    noam inquiet "Mais ils ne savaient pas que tu allais revenir !"
    $ bc_hide()
    kami "Et qui leur a donné cette idée, Noam ? Vous avez pu sauver des gens, mais tout ça, c'est aussi de votre faute, vous savez !"
    scene bg_diffusion_amour at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Vous devriez être contents. Il y en a qui ont réussi à rentrer chez eux avant que je les sanctionne."
    $ bc_show("noam", "colere", px=-70, py=-50, pz=0.85)
    noam colere "Combien de personnes sont mortes ?"
    $ bc_hide()
    scene bg_diffusion_champagne at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Dix jours aujourd'hui ! Déjà un tiers de votre séjour. Venez au Conclave, je vais vous présenter le prochain vote."
    scene bg_diffusion_taquin at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Tout le monde. Et ne traînez pas."
    hide screen kami_broadcast_ui
    scene couloir_infirmerie at adaptive_fullscreen, j10_heat with dissolve
    $ showGroup([("noam", "reflexion"), ("sael", "mefiant")])
    $ kd_direct.begin("horror", auto=False)
    $ kd_direct.two_shot("noam", "sael", duration=.32)
    $ kd_listen("sael", "noam", "surprise")
    sael inquiet "Noam ?"
    noam surpris "AH !"
    sael inquiet "..."
    sael mefiant "Tu as un problème ?"
    noam hesitation "Non. Enfin... ça dépend. Tu es là depuis longtemps ?"
    sael reflechit "Je viens de sortir de l'infirmerie."
    $ kd_direct.shot("close", "noam", hold=0)
    noam inquiet "Tu as croisé quelqu'un ?"
    sael mefiant "Non. Pourquoi ?"
    "Je regarde derrière elle, puis au fond du couloir. Tout paraît parfaitement normal."
    noam fatigue "Je crois que j'ai eu un coup de chaud."
    sael raison "Alors tu devrais t'asseoir."
    noam hesitation "Mais Kami nous attend..."
    $ kd_direct.shot("medium", "sael", hold=0)
    sael determine "Kami peut attendre deux minutes si tu t'apprêtes à tomber. Ce n'est pas elle qui devra te ramasser."
    noam taquin "C'est presque gentil, dit comme ça."
    sael mefiant "Ne prends pas de mauvaises habitudes."
    "Elle sort une petite bouteille de sa poche et me la tend."
    sael neutre "Bois."
    noam neutre "Merci."
    "Je prends deux gorgées. L'eau est tiède, mais mes mains arrêtent peu à peu de trembler."
    $ kd_direct.two_shot("sael", "noam", duration=.32)
    sael reflechit "Tu as l'air d'avoir vu quelque chose de déplaisant."
    noam hesitation "Je ne sais pas."
    sael mefiant "Ça m'aide pas beaucoup."
    noam fatigue "Je sais."
    "Elle me regarde encore, puis tend la main vers la direction du Conclave."
    sael determine "Viens. Elias pourra écouter ton rapport plus tard."
    $ kd_direct.shot("reaction", "noam", hold=0)
    think "Comment sait-elle que je devais voir Elias ? Il m'en a peut-être parlé au matin. Ce n'est pas le moment de lui demander."
    $ kd_direct.end()
    $ hideGroup()
    call MAYBE_PLAY_SCRIPTED_DOOR("conclave", "bg_conclave") from _call_MAYBE_PLAY_SCRIPTED_DOOR_34
    scene bg_conclave at adaptive_fullscreen, j10_heat with dissolve
    $ showGroup([
        ("elias", "fatigue"), ("mara", "stress"),
        ("noam", "reflexion"), ("lysa", "inquiet"),
        ("julian", "hesitation"), ("iris", "inquiet"),
        ("tomas", "raison"), ("elen", "inquiet"),
        ("kael", "calme"), ("nyra", "raison"),
        ("ryn", "colere"), ("sael", "mefiant"),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("wide", hold=0)
    $ kd_direct.shot("medium", "julian", hold=0)
    julian taquin "Ah ! Le dernier représentant arrive enfin. Nous envisagions de faire voter une motion pour constater ton absence."
    mara taquin "Ça lui prendrait au moins trois discours pour le faire."
    julian surpris "Je pourrais être bref !"
    lysa blase "Tu n'en as jamais apporté la preuve."
    if j901_julian_discours_done and not j10011_julian_route_seen:
        julian "Je tiens à préciser qu'hier, mon intervention a peut-être permis à des milliers de personnes de se disperser."
        lysa blase "Oui, Julian. Tu nous l'as déjà dit."
        julian "Je pensais qu'il convenait de le rappeler à notre collègue."
    $ kd_direct.shot("medium", "noam", hold=0)
    noam fatigue "Désolé. J'ai eu un... souci dans le couloir."
    elen inquiet "Tu es tout pâle. Tu veux t'asseoir ?"
    $ kd_direct.two_shot("iris", "noam", duration=.32)
    iris inquiet "Il a une mine terrible. Noam, tu as mangé ?"
    noam neutre "Oui."
    iris reflechit "Bu de l'eau ?"
    noam neutre "Oui, maman."
    iris colere "Ne commence pas !"
    mara taquin "Si vous cherchez une troisième infirmière, je peux m'occuper de vous. Je vous préviens, j'ai jamais fait de piqûre."
    "Tomas devient tout rouge."
    tomas gene "..."
    sael determine "Iris n'est pas infirmière. Et je préfère que tu ne touches pas aux seringues."
    iris colere "Mais arrêtez de parler de ça ! Noam, assieds-toi."
    elen sourire "Vous pouvez éviter de vous chamailler pendant que Noam va mal ?"
    $ kd_direct.shot("close", "noam", hold=0)
    $ kd_listen("noam", "lysa", "surprise")
    noam desaccord "Je vais BIEN !"
    "Ma voix est plus forte que prévu. Lysa me regarde avec un air que je lui ai déjà vu quand elle ne croit absolument pas ce qu'on lui raconte."
    kael calme "Laissez-le s'asseoir."
    "Je prends ma place. Elias se penche aussitôt vers moi."
    $ kd_direct.two_shot("elias", "noam", duration=.32)
    elias reflechit "Alors ? Les relais ?"
    noam neutre "Trois voyants verts, trois écrans qui disent que tout va bien. Zéro souffle."
    elias inquiet "Merde. Aucun message d'erreur ?"
    noam reflexion "Non. Juste une valeur qui a sauté, je crois. Et..."
    elias reflechit "Et quoi ?"
    "Je regarde l'entrée de la salle, puis reviens à Elias."
    $ kd_direct.shot("close", "noam", hold=0)
    noam hesitation "Dans le couloir de l'infirmerie, j'ai vu quelqu'un qui..."
    $ kd_direct.end()
    play sound sfx_announce
    $ hideGroup()
    show screen kami_broadcast_ui
    scene bg_diffusion_zen at adaptive_fullscreen, j10_heat with dissolve
    kami "Bien ! Vous êtes tous là, on commence. Noam, tu discuteras avec Elias plus tard."
    "Un frisson me traverse, malgré la chaleur."
    scene bg_diffusion_taquin at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Et ne faites pas ces têtes ! J'ai choisi un sujet plein de promesses. D'intimité. De liberté. Et de délicieux petits secrets !"
    scene bg_diffusion_professeur at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Au douzième jour, vous voterez sur l'autorisation des dispositifs de brouillage."
    $ unlock_dossier_chapter(4)
    $ unlock_dossier_prop("p4_vote_brouilleurs")
    $ dossier_current_chapter = 4
    kami "En cas d'adoption unanime, leur possession, leur fabrication et leur utilisation seront autorisées, dans les limites prévues par les autres Commandements."
    call screen vote_dossier(standalone=True)
    scene bg_diffusion_amour at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Vous voyez ? Je sais être une patronne formidable !"
    $ bc_show("ryn", "colere", px=-70, py=-50, pz=0.85)
    ryn "Et si on refuse ?"
    $ bc_hide()
    scene bg_diffusion_colere at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Alors les zones qui utiliseront encore des brouilleurs seront DÉTRUITES par le Canon !"
    "Personne ne réagit tout de suite."
    scene bg_diffusion_taquin at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Quoi ? Je suis censée vous expliquer qu'une interdiction ne sert à rien si elle n'est pas sanctionnée ?"
    $ bc_show("nyra", "raison", px=-70, py=-50, pz=0.85)
    nyra "Attends, Kami. Ça concerne aussi les installations qui ont déjà un brouilleur ?"
    $ bc_hide()
    scene bg_diffusion_professeur at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Évidemment. Vous n'allez tout de même pas faire deux poids, deux mesures."
    $ bc_show("elen", "inquiet", px=-70, py=-50, pz=0.85)
    elen "Mais il y a des brouilleurs dans nos chambres !"
    $ bc_hide()
    scene bg_diffusion_amour at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Très bien observé, Elen ! Je les retirerai, bien sûr. Je refuse de favoriser mes petits chéris."
    $ bc_show("mara", "stress", px=-70, py=-50, pz=0.85)
    mara "Tu parles d'intimité après avoir expliqué que tu veux détruire ceux qui la protègent."
    $ bc_hide()
    $ unlock_dossier_arg("p4_intimite")
    scene bg_diffusion_taquin at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Mara, tu as une manière extraordinairement vulgaire de résumer les choses."
    $ bc_show("julian", "inquiet", px=-70, py=-50, pz=0.85)
    julian "Tu ne peux pas décider de retirer notre vie privée sur un coup de tête !"
    $ bc_hide()
    scene bg_diffusion_zen at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Vos caméras et vos microphones enregistrent toujours. Les brouilleurs empêchent la transmission en direct depuis les zones qu'ils couvrent : je ne peux ni vous entendre ni vous observer sur le moment."
    $ bc_show("iris", "reflechit", px=-70, py=-50, pz=0.85)
    iris "Et les enregistrements ? Tu peux les récupérer ?"
    $ bc_hide()
    scene bg_diffusion_amour at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Pas avant sept jours, Iris. Les enregistrements protégés restent inaccessibles jusque-là."
    $ bc_show("elias", "reflechit", px=-70, py=-50, pz=0.85)
    elias "Donc si quelqu'un entre dans une chambre, tu ne le vois pas non plus ?"
    $ bc_hide()
    scene bg_diffusion_professeur at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Exactement. Même si vous retirez le brouilleur entre-temps, je ne pourrai pas consulter ces enregistrements avant la fin des sept jours."
    $ unlock_dossier_arg("p4_preuves")
    $ bc_show("noam", "inquiet", px=-70, py=-50, pz=0.85)
    noam inquiet "Donc si quelqu'un entre dans une chambre..."
    $ bc_hide()
    scene bg_diffusion_taquin at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Eh bien, il faut espérer que son occupant n'ait pas oublié de fermer la porte !"
    "Je regarde Kael. Il ne détourne pas les yeux de l'écran."
    if investigation_has("photo_lea_disparue"):
        $ unlock_dossier_arg("p4_voleur")
    scene bg_diffusion_colere at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Le vote aura lieu au jour douze. Vous avez le temps de discuter, de vous disputer et de me décevoir !"
    scene bg_diffusion_amour at adaptive_fullscreen, j10_heat with Dissolve(.10)
    kami "Profitez-en. Le temps passe si vite quand on s'amuse !"
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen, j10_heat with dissolve
    $ showGroup([
        ("elias", "fatigue"), ("mara", "stress"),
        ("noam", "reflexion"), ("lysa", "inquiet"),
        ("julian", "hesitation"), ("iris", "inquiet"),
        ("tomas", "raison"), ("elen", "inquiet"),
        ("kael", "calme"), ("nyra", "raison"),
        ("ryn", "colere"), ("sael", "mefiant"),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("wide", hold=0)
    mara colere "Bon. On autorise, et on arrête de lui donner des excuses pour tuer des gens."
    ryn colere "Pour une fois que je suis d'accord avec toi."
    mara taquin "Fais attention, ça pourrait devenir une habitude."
    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas reflechit "Il faut quand même parler des risques. Un brouilleur pourrait masquer une infraction, ou empêcher un signal de secours."
    $ kd_direct.two_shot("iris", "tomas", duration=.32)
    iris colere "Tomas, tu as entendu la partie où elle veut détruire des quartiers entiers ?!"
    tomas inquiet "Oui ! Je ne demande pas d'interdire les brouilleurs. Je demande qu'on sache ce que ça implique !"
    elias reflechit "Il a pas complètement tort. Si une personne se fait agresser dans une zone coupée du réseau..."
    ryn colere "Alors on l'aide nous-mêmes ! On n'a pas besoin de Kami pour ça !"
    $ kd_direct.end()
    call cutin("elias") from _call_kd_cutin_10_elias
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("close", "elias", hold=0)
    elias colere "ET SI Y A PERSONNE POUR L'AIDER ?!"
    "Ryn se tourne vers lui. Pendant un instant, j'ai peur qu'ils recommencent la dispute de ce matin."
    $ kd_direct.two_shot("sael", "ryn", duration=.32)
    sael determine "On peut les autoriser et travailler sur une alerte indépendante. Ça n'oblige pas à laisser Kami surveiller chaque pièce."
    nyra raison "Kael, avant de parler de brouilleurs, j'aimerais que tu nous confirmes qu'on pourra toujours émettre une alerte en cas d'urgence."
    $ kd_direct.two_shot("nyra", "kael", duration=.32)
    kael reflechit "On peut concevoir un canal séparé. À condition d'avoir les composants."
    elias fatigue "Des composants. Génial. On va donc avoir besoin de ceux qui ont disparu."
    "Kael serre les mains sur ses genoux."
    $ kd_direct.shot("reaction", "kael", hold=0)
    elen inquiet "Vous pensez que quelqu'un les a pris pour fabriquer un brouilleur ?"
    kael calme "On n'en sait rien."
    "Sa voix est calme, mais il vient de répondre plus vite que tous les autres."
    lysa reflechit "C'est la deuxième fois qu'on voudrait résoudre le problème en devinant ce que quelqu'un a fait. Ça ne nous réussit pas vraiment."
    julian inquiet "Nous pouvons au moins nous mettre d'accord sur la nécessité de protéger les gens."


    $ kd_direct.shot("medium", "noam", hold=0)
    noam reflexion "J'aurais une question."
    "La discussion continue encore quelques secondes. Personne ne m'entend. Je recommence, plus fort."
    $ kd_direct.shot("close", "noam", hold=0)
    $ kd_listen("noam", "sael", "surprise")
    noam inquiet "Est-ce que quelqu'un est passé dans le couloir de l'infirmerie, juste avant l'annonce ?"
    "Elias me regarde. Sael s'immobilise."
    iris inquiet "Pourquoi tu demandes ça ?"
    noam hesitation "Je crois avoir... J'ai eu l'impression qu'il y avait quelqu'un."
    $ kd_direct.shot("medium", "mara", hold=0)
    mara stress "Tu as vu quelqu'un ?"
    noam fatigue "J'arrive pas à être sûr."
    julian inquiet "C'est une façon particulièrement inquiétante de demander où nous étions."
    ryn colere "Tu suspectes quelqu'un ?"
    noam neutre "Non. Je voudrais juste savoir."
    $ kd_direct.end()
    tuto "(Vérifie les alibis des représentants présents.)"
    $ j10011_alibis_checked = []
    jump _10_0_1_1_ALIBIS


label _10_0_1_1_ALIBIS:
    if len(j10011_alibis_checked) >= 5:
        $ unlock_succes("succes023")
        jump _10_0_1_1_APRES_ALIBIS
    menu:
        "À qui demander ?"
        "Tomas et Nyra" if "tomas_nyra" not in j10011_alibis_checked:
            $ kd_direct.begin("debate", auto=False)
            $ kd_direct.two_shot("tomas", "nyra", duration=.32)
            tomas gene "J'étais aux archives. Nyra m'a retrouvé juste avant l'annonce."
            nyra raison "Tomas et moi sommes partis ensemble des archives pour rejoindre le Conclave. On n'est pas passés par l'infirmerie."
            noam reflexion "Vous êtes sûrs de l'heure ?"
            nyra neutre "À quelques minutes près. Tomas, tu avais regardé l'heure en partant ?"
            tomas inquiet "On peut en demander un, si ça t'aide..."
            noam neutre "Pas maintenant. Merci."
            $ kd_direct.shot("wide", hold=0)
            $ kd_direct.end()
            $ j10011_alibis_checked.append("tomas_nyra")
            jump _10_0_1_1_ALIBIS
        "Mara et Elen" if "mara_elen" not in j10011_alibis_checked:
            $ kd_direct.begin("debate", auto=False)
            $ kd_direct.two_shot("mara", "elen", duration=.32)
            mara stress "Cafétéria. Elen était avec moi."
            elen inquiet "On essayait de trouver de quoi rendre l'air moins étouffant..."
            mara taquin "Elle proposait des éventails en papier. Pour douze personnes. Dans une station spatiale."
            elen desaccord "Tu as dit que c'était une bonne idée !"
            mara neutre "J'ai dit que ça nous occuperait. C'est différent."
            noam neutre "Et vous êtes venues directement ici ?"
            elen neutre "Oui."
            $ kd_direct.shot("wide", hold=0)
            $ kd_direct.end()
            $ j10011_alibis_checked.append("mara_elen")
            jump _10_0_1_1_ALIBIS
        "Elias" if "elias" not in j10011_alibis_checked:
            $ kd_direct.begin("debate", auto=False)
            $ kd_direct.shot("medium", "elias", hold=0)
            elias reflechit "Maintenance. J'ai pas quitté le poste depuis que t'es parti."
            noam inquiet "Même quand Kami a commencé à parler ?"
            elias fatigue "Surtout quand Kami a commencé à parler ! Je voulais entendre si elle avait une explication pour cette fichue clim."
            noam neutre "D'accord."
            elias inquiet "Noam, sérieusement... tu cherches quoi ?"
            noam hesitation "Je sais pas."
            $ kd_direct.shot("wide", hold=0)
            $ kd_direct.end()
            $ j10011_alibis_checked.append("elias")
            jump _10_0_1_1_ALIBIS
        "Sael" if "sael" not in j10011_alibis_checked:
            $ kd_direct.begin("debate", auto=False)
            $ kd_direct.two_shot("sael", "noam", duration=.32)
            sael mefiant "Je t'ai trouvé devant l'infirmerie. C'est toi qui regardais le couloir."
            noam reflexion "Tu n'as croisé personne d'autre ?"
            sael neutre "Non."
            noam hesitation "Même pas quelqu'un qui partait ?"
            sael determine "Non, Noam. Et si tu m'expliquais enfin pourquoi tu poses ces questions ?"
            noam fatigue "J'essaie de comprendre un truc."
            sael neutre "Alors commence par nous le dire."
            $ kd_direct.shot("wide", hold=0)
            $ kd_direct.end()
            $ j10011_alibis_checked.append("sael")
            jump _10_0_1_1_ALIBIS
        "Iris et Kael" if "iris_kael" not in j10011_alibis_checked:
            $ kd_direct.begin("debate", auto=False)
            $ kd_direct.two_shot("iris", "kael", duration=.32)
            iris inquiet "J'ai retrouvé Kael dans le couloir du Conclave. On est arrivés ensemble."
            kael calme "Je n'ai pas quitté ce secteur depuis."
            noam reflexion "Tu n'es pas passé près de l'infirmerie ?"
            kael doute "Non."
            iris desaccord "Noam, qu'est-ce qui se passe avec toi ?"
            noam hesitation "Rien. J'essaie juste de vérifier."
            $ kd_direct.shot("wide", hold=0)
            $ kd_direct.end()
            $ j10011_alibis_checked.append("iris_kael")
            jump _10_0_1_1_ALIBIS


label _10_0_1_1_APRES_ALIBIS:
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("wide", hold=0)
    "Je repasse les réponses. Certaines se recoupent, d'autres non. Aucune ne me permet de décider si j'ai réellement vu quelqu'un."
    noam reflexion "D'accord... Merci."
    $ kd_direct.shot("medium", "mara", hold=0)
    mara stress "Non, c'est pas « merci » ! Tu débarques avec une tête de cadavre, tu demandes où on était tous et tu nous dis rien !"
    lysa neutre "Mara, laisse-lui une seconde."
    mara colere "Je lui ai laissé toute la discussion !"
    $ kd_direct.shot("medium", "elen", hold=0)
    elen inquiet "Noam, tu te sens bien ?"
    noam hesitation "Oui. Enfin, je crois."
    iris desaccord "Tu crois beaucoup de choses depuis ton arrivée. Pas une seule réponse claire."
    $ kd_direct.shot("close", "noam", hold=0)
    $ kd_listen("noam", "iris", "surprise")
    noam inquiet "Je ne sais même pas ce que je suis censé vous dire !"
    "La phrase sort plus fort que prévu. Je sens aussitôt tous les regards sur moi."
    $ kd_direct.two_shot("sael", "noam", duration=.32)
    sael neutre "Tu étais déjà dans cet état dans le couloir."
    elias inquiet "Il avait quoi ?"
    sael reflechit "Il regardait devant lui comme si quelqu'un lui parlait."
    noam desaccord "Personne ne me parlait !"
    $ kd_direct.end()
    $ kd_polish_reset()
    stop music fadeout .5
    # Conserver le cadrage pendant le malaise. Le flou affecte aussi
    # les représentants, pas seulement le décor, et épargne le dialogue.
    $ _j10_previous_manual_camera = _cinema_manual_override
    $ _j10_previous_manual_lighting = _cinema_manual_speaker_focus
    $ _j10_previous_closeup = getattr(store, "_kd_closeup_tag", None)
    $ _cinema_manual_override = True
    $ _cinema_manual_speaker_focus = False
    $ _kd_closeup_tag = None
    $ cam_reset(t=0.0)
    $ j10_malaise_focus(0.0, 4.0, 1.1)
    "La voix de Sael s'arrête. J'ai du mal à faire le point sur son visage."
    call J10_MALAISE_BLINK(0.06) from _call_j10_malaise_blink_1
    $ j10_malaise_focus(4.0, 9.0, 0.9)
    noam hesitation "Pourquoi vous me regardez comme ça ?"
    lysa inquiet "Noam..."
    "Je veux lui répondre, mais j'ai du mal à distinguer ses lèvres."
    play sound sfx_heartbeat fadein 0.8
    call J10_MALAISE_BLINK(0.13) from _call_j10_malaise_blink_2
    $ j10_malaise_focus(9.0, 16.0, 1.0)
    "Je cligne encore des yeux. Ça ne s'arrange pas. J'ai le cœur qui bat de plus en plus vite."
    iris inquiet "Noam ! Assieds-toi !"
    noam fatigue "Je suis déjà..."
    "Je baisse les yeux. Je suis debout, les doigts crispés sur le dossier de ma chaise. Je ne me souviens pas de m'être levé."
    call J10_MALAISE_BLINK(0.22) from _call_j10_malaise_blink_3
    $ j10_malaise_focus(16.0, 27.0, 0.75)
    elias panique "Hé ! Noam, regarde-moi !"
    noam inquiet "Elias, je..."
    "Je sens mes genoux se dérober. Quelqu'un m'attrape le bras."
    window hide
    $ j10_malaise_focus(27.0, 38.0, 0.40)
    $ renpy.pause(0.40, hard=True)
    show screen j10_eyelids(hold=0.12, reopen=False)
    $ renpy.pause(0.24, hard=True)
    scene black
    hide screen j10_eyelids
    $ _cinema_manual_override = _j10_previous_manual_camera
    $ _cinema_manual_speaker_focus = _j10_previous_manual_lighting
    $ _kd_closeup_tag = _j10_previous_closeup
    $ cam_reset(t=0.0)
    window auto
    stop sound fadeout .35
    $ kd_polish_reset()
    pause 3.0
    call end_day("11", sleeping=True) from _call_end_day_1
    jump _11_0_1_1_REVEIL_CHAMBRE
