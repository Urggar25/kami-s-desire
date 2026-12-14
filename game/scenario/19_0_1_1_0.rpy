default j19_elen_seen = False
default j19_julian_seen = False
default j19_mara_refutation_success = False

label _19_0_1_1_0_REVEIL_CHAMBRE:

    $ current_period = "Nuit"

    $ cafeteria_food_level = "null"
    $ current_day = 19
    $ noam_has_juliette_drawing = False
    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    $ kd_set_light("night")

    scene black
    play music audio.music_anxiety fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    "Je ne sais pas combien de temps j'ai dormi."
    "Une heure, peut-être deux. Pas davantage."

    play sound "audio/sfx_duct_scrape.wav" volume 0.62

    "Un frottement métallique me tire encore une fois du sommeil."

    noam peur "..."

    scene chambre3 at adaptive_fullscreen, kd_cg_frame(0.54,0.27,1.0,1.065,2.4) with dissolve
    "Je reste immobile, les yeux ouverts dans le noir. La lumière de ma tablette est encore allumée. La grille n'a pas bougé depuis que je me suis rendormi."

    pause 1.0

    "Le bruit revient, beaucoup plus loin cette fois. Quelque chose glisse contre la tôle, puis s'arrête. Je retiens ma respiration sans même m'en rendre compte."

    think "C'est peut-être juste le métal qui travaille."
    think "Ou un Goumi."
    think "Ou rien du tout."

    scene black with dissolve
    "Je ferme les yeux et essaie de me rendormir."

    pause 1.5

    stop music fadeout .45
    play sound "audio/sfx_duct_scrape.wav" volume 0.72

    "Le même bruit recommence."

    noam colere "Putain..."

    scene chambre3 at adaptive_fullscreen, kd_cg_frame(0.54,0.25,1.0,1.075,2.2) with dissolve
    "Je me redresse et garde les yeux fixés sur la grille pendant un long moment. Rien ne bouge. Rien ne dépasse. Pourtant je n'arrive plus à détourner le regard."

    think "Demain, Elias condamne ça."
    think "Je m'en fous si j'ai moins d'air. Je veux juste un mur."

    scene black with dissolve
    pause 1.0

    $ current_period = "Matin"
    $ kd_set_light()
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(3.0,1.1) with fade

    "Quand je me réveille pour de bon, j'ai l'impression de ne pas avoir fermé l'œil. Ma nuque me fait mal et j'ai cette sensation désagréable d'avoir passé toute la nuit à attendre quelque chose qui n'est jamais venu."

    noam inquiet "Super..."

    scene chambre3 at adaptive_fullscreen, kd_cg_frame(0.54,0.26,1.0,1.055,2.1) with dissolve
    "Je m'approche de la ventilation et passe mes doigts sur le cadre. Les aimants tiennent toujours."

    think "Donc personne n'est entré."

    pause 0.5

    think "Ou alors personne n'a eu besoin d'entrer."

    noam panne "..."

    "Je retire ma main."

    noam colere "Arrête."

    "Je parle tout seul maintenant. Parfait."

    $ cam_reset(t=0.0)
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "couloir_dortoir") from _call_j19_chambre_exit
    scene couloir_dortoir at adaptive_fullscreen with dissolve

    "Je sors avec une seule idée en tête : trouver Elias avant qu'il ne disparaisse encore je ne sais où."

    "Je n'ai fait que quelques mètres lorsque j'aperçois Mara au bout du couloir. Elle avance tranquillement dans ma direction avec une tasse à la main."

    $ showGroup([
        ("noam", "fatigue", 0.28),
        ("mara", "neutre", 0.72),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("noam", "mara", duration=.35)

    mara "Salut. Tu vas prendre un café ?"

    noam "Je cherche Elias. Tu l'as revu depuis qu'on s'est quittés hier ?"

    "Mara s'arrête à ma hauteur."

    $ kd_direct.shot("medium", "mara", hold=0)
    mara reflexion "Depuis qu'on s'est quittés ? Quand ça ?"

    noam "Quand on est sortis des conduits. Tu devais essayer de le retrouver pour lui parler de la salle des Goumi."

    "Elle me regarde sans comprendre. Je crois d'abord qu'elle se fout de moi."

    $ kd_direct.shot("close", "mara", hold=0)
    $ kd_listen("mara", "noam", "hesitate")
    mara mefiant "Attends, qu'est-ce que tu racontes ? J'étais dans ma chambre hier soir."

    $ kd_direct.two_shot("noam", "mara", duration=.35)
    noam inquiet "Mara, on a passé des heures derrière les murs. T'es même revenue me chercher avec ta lampe après être partie chercher Elias."

    $ kd_direct.profile("confrontation")
    $ kd_direct.shot("close", "mara", hold=0)
    mara colere "Mais je suis jamais rentrée dans tes conduits ! De quoi tu parles, bordel ?"

    "Je cherche son regard. Elle ne sourit pas."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    call cutin("mara", expr="colere_noire") from _call_kd_cutin_19_mara
    mara colere_noire "Mais j'étais pas avec toi !"

    $ investigation_add("mara_exploration", notify=False)
    $ hideGroup()
    call refutation_run("j19_mara_exploration") from _call_objection_mara_j19
    $ j19_mara_refutation_success = (_return[0] == "success") if isinstance(_return, (tuple, list)) else bool(_return)
    scene couloir_dortoir at adaptive_fullscreen
    $ showGroup([("noam", "inquiet", 0.28), ("mara", "mefiant", 0.72)])
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.two_shot("noam", "mara", duration=.35)

    if j19_mara_refutation_success:
        $ unlock_succes("succes041")
        $ kd_direct.shot("close", "noam", hold=0)
        noam determine "Dans le passage étroit, ma manche s'est coincée. C'est toi qui l'as dégagée avec le tournevis. Tu m'as même dit que tu commençais à pouvoir facturer tes interventions."
        $ kd_direct.shot("reaction", "mara", hold=0)
        "Elle ouvre la bouche, puis hésite. Je ne sais pas si c'est le détail qui la trouble ou le fait que j'en sois aussi certain."
    else:
        "J'essaie de lui expliquer dans quel ordre on a visité les conduits, mais je me perds dans mes explications. Je finis par lui raconter comment elle a libéré ma manche avec le tournevis."
        $ kd_direct.shot("close", "mara", hold=0)
        mara agace "Tu peux me donner tous les détails que tu veux, Noam. Ça veut pas dire que j'y étais."

    $ kd_direct.two_shot("mara", "noam", duration=.35)
    mara colere "Je te jure que j'étais dans ma chambre. Je suis même pas allée chercher Elias !"

    $ investigation_add("mara_nie")
    $ kd_direct.shot("reaction", "noam", hold=0)
    "Je n'arrive pas à lui faire changer de version. Ce qui me gêne le plus, c'est qu'elle a l'air aussi convaincue que moi."

    $ kd_direct.shot("medium", "mara", hold=0)
    mara mefiant "Attends. Quand tu parles de conduits derrière les murs, tu veux dire qu'il y en a aussi derrière ma chambre ?"

    noam hesitation "Oui. Ça dessert une bonne partie du Conclave, pas seulement les dortoirs."

    $ kd_direct.end()
    play sound "audio/sfx_door.mp3" volume .34
    "Mara se tourne vers la ventilation du couloir. Sa voix monte tellement qu'une porte s'ouvre à quelques mètres de nous."

    $ showGroup([("iris", "neutre", 0.28), ("noam", "fatigue", 0.50), ("mara", "stress", 0.72)])
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.two_shot("iris", "mara", duration=.35)
    iris colere "Vous pouvez pas vous engueuler moins fort ?!"
    mara colere "Noam vient de me dire qu'il y a un passage entre nos chambres ! Apparemment, on pourrait se balader derrière nos lits sans que personne le sache."

    "Iris me fixe. D'autres portes commencent à s'ouvrir."

    $ kd_direct.shot("medium", "noam", hold=0)
    noam inquiet "J'allais justement en parler à Elias. Il a regardé ma grille hier, il sait qu'il y a quelque chose derrière."

    $ kd_direct.two_shot("iris", "noam", duration=.35)
    iris "On va à la cafétéria. Tu vas expliquer ça aux autres avant que tout le monde entende une version différente."

    "Mara ne me laisse pas le temps de protester. Elle sort sa tablette pour prévenir le groupe."

    $ kd_direct.end()
    $ hideGroup()

    jump _19_0_1_1_RESEAU_PUBLIC


label _19_0_1_1_RESEAU_PUBLIC:

    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    "Dix minutes plus tard, toute la cafétéria est au courant."
    "Je suis debout près d'une table. Tout le monde me regarde. Je sais même pas par où commencer."

    $ showGroup([
        ("noam", "inquiet", -0.10),
        ("lysa", "blase", 0.01),
        ("ryn", "colere", 0.12),
        ("mara", "colere", 0.23),
        ("tomas", "reflechit", 0.34),
        ("elen", "inquiet", 0.45),
        ("julian", "surpris", 0.56),
        ("iris", "colere", 0.67),
        ("nyra", "neutre", 0.78),
        ("kael", "inquietude", 0.89),
        ("elias", "inquiet", 1.00),
        ("sael", "mefiant", 1.11),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("wide", hold=0)

    $ kd_direct.shot("medium", "ryn", hold=0)
    ryn colere "Donc attends, je résume."
    ryn colere "Il y a un passage derrière nos chambres. Tu peux ramper dedans. Et tu peux aller d'une chambre à l'autre sans passer par le couloir."

    noam raison "Oui."

    $ kd_direct.two_shot("iris", "noam", duration=.35)
    iris colere "Et tu pensais nous prévenir quand ? Après avoir fini la visite guidée ?!"

    noam colere "Je l'ai découvert hier !"

    mara colere "Avec moi, apparemment."

    noam desaccord "Je sais ce que j'ai vu."

    mara "Et moi je sais où j'étais !"

    $ kd_direct.shot("close", "elen", hold=0)
    elen inquiet "Mais du coup... quelqu'un pourrait vraiment entrer dans nos chambres ?"

    elias ecoute "Si les grilles donnent directement sur le réseau, oui."

    $ kd_direct.shot("medium", "iris", hold=0)
    iris colere "Génial. Vraiment génial."

    sael mefiant "Tu as vu quelqu'un l'utiliser ?"

    noam hesitation "Non."

    $ kd_direct.two_shot("ryn", "noam", duration=.35)
    ryn "T'as entendu quelque chose ?"

    noam "Oui. Plusieurs fois."

    elias inquiet "Cette nuit aussi ?"

    noam "Oui."

    $ kd_direct.shot("reaction", "elias", hold=0)
    "Elias croise les bras et lève les yeux vers la ventilation."

    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas reflechit "Tu disais que le réseau ne passait pas seulement derrière les chambres. Est-ce que tu pourrais nous dire jusqu'où tu es allé ?"

    nyra raison "Noam, donne-nous les endroits que tu as reconnus. Même si tu ne sais pas comment ils sont reliés, ça nous aidera."

    noam reflexion "Je peux pas te faire un plan précis. On a reconnu les dortoirs, la cafétéria, plusieurs couloirs... et une salle qu'on connaissait même pas."

    elias "Quelle salle ?"

    noam "Une zone de maintenance. Il y avait deux Goumi à l'intérieur."

    $ kd_direct.two_shot("elias", "noam", duration=.35)
    elias surpris "Deux Goumi ?"

    noam "Un presque entier et un autre démonté."

    elias ecoute "Donc ils passent probablement par ce réseau pour leur entretien."

    tomas raison "Ça explique pourquoi le réseau existe. Pas pourquoi il passe juste derrière nos lits."

    "Lysa regarde la grille au-dessus de nous sans rien dire."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    call play_stat_dialogue("j19") from _call_play_stat_dialogue_18
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("wide", hold=0)

    kael inquietude "Et les caméras ?"

    "Tout le monde tourne légèrement la tête vers lui."

    $ kd_direct.shot("close", "kael", hold=0)
    kael "Il y en a dans les conduits ?"

    noam "J'en ai pas vu."

    $ kd_direct.two_shot("kael", "noam", duration=.35)
    kael "Donc on peut circuler là-dedans sans être vu."

    nyra neutre "Attends, Kael. Il n'a pas vu de caméra, mais ça ne nous garantit pas qu'on ne puisse pas être surveillés là-dedans."

    kael "J'ai compris. Mais si Kami avait surveillé les conduits, tu crois vraiment qu'elle aurait laissé Noam aller aussi loin ?"

    nyra raison "Peut-être. Je ne connais pas son système aussi bien que toi, mais je préfère qu'on vérifie avant de partir du principe qu'on est seuls."

    kael inquietude "Ouais. De toute façon, ça ne change rien pour les chambres."

    $ kd_direct.shot("reaction", "kael", hold=0)
    "Il regarde autour de lui, de plus en plus tendu."

    kael "On devrait fermer toutes les grilles maintenant."

    iris colere "Pour une fois, je suis d'accord."

    mara "Moi aussi. Et on commence par les chambres des filles."

    noam inquiet "Je veux surtout qu'on s'occupe de la mienne aussi. J'ai entendu quelque chose deux nuits de suite."

    $ kd_direct.two_shot("iris", "noam", duration=.35)
    iris "On comprend, mais tu n'es pas le seul à dormir derrière une grille."

    "Elias frappe dans ses mains pour que tout le monde l'écoute."

    $ kd_direct.shot("medium", "elias", hold=0)
    elias ecoute "Je peux poser des plaques, mais je ne pourrai pas faire douze chambres en une journée. Il faut que vous me laissiez le temps de préparer les fixations."

    sael raison "Commence par les femmes, puis on verra ce qu'il reste à faire."

    elias fatigue "D'accord. Noam, si tu veux m'aider, on gagnera peut-être du temps."

    "J'acquiesce, même si j'aurais préféré qu'il commence par ma chambre."

    nyra reflexion "D'abord, on sécurise les grilles. Ensuite on décide qui retourne dans les conduits, et pour chercher quoi."

    ryn "Le fouiller."

    sael mefiant "Pas seuls."

    $ kd_direct.shot("close", "nyra", hold=0)
    nyra "Pas seuls, et pas tant que les chambres ne sont pas sécurisées. Je préfère qu'on termine ça avant de retourner là-dedans."

    $ kd_direct.two_shot("ryn", "nyra", duration=.35)
    ryn colere "On part dans deux jours."

    "La phrase refroidit immédiatement la pièce."

    tomas triste "Jour vingt-et-un."

    elen triste "Ça arrive vite..."

    lysa blase "C'est souvent le problème avec les dates."

    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra raison "Elias, tu nous préviens quand les chambres sont sécurisées. Ryn, si tu veux explorer le réseau, prépare un plan avec Kael. On en reparlera avant de partir."

    $ kd_direct.shot("isolate", "noam", hold=0)
    "Je hoche la tête sans répondre."

    think "Deux jours."
    think "Deux jours avant de partir d'ici avec autant de questions qu'en arrivant."

    "Et, pour la première fois, cette idée ne me rassure pas du tout."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()

    "Je vais repasser par ma chambre avant d'aller aider Elias."
    call KD_J19_RETOUR_CHAMBRE from _call_j19_manual_return_morning
    "Je range rapidement mes affaires. Quand Elias me prévient qu'il commence les travaux, je vais le rejoindre."

    jump _19_0_1_1_SECURISATION


label _19_0_1_1_SECURISATION:

    $ current_period = "Après-midi"

    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play music kd_ost("music_hope", "music_friendship_01") fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    "Elias passe une bonne partie de l'après-midi à transporter des plaques métalliques depuis la maintenance jusque dans les dortoirs."
    "Je l'aide autant que possible, même si Mara a décrété devant tout le monde que ma présence dans les chambres des filles n'était 'pas forcément l'idée du siècle'."

    $ showGroup([
        ("noam", "fatigue", 0.30),
        ("elias", "fatigue", 0.70),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("elias", "noam", duration=.35)

    elias fatigue "Remonte un peu ton côté, s'il te plaît. La plaque pèse quinze kilos et j'ai pas envie de la prendre sur les doigts pendant que je perce."

    play sound "audio/sfx_drill.mp3" volume .45
    "Je remonte la plaque et la maintiens contre le cadre pendant qu'il pose les fixations."

    stop sound fadeout .3
    "Il termine de fixer la plaque devant la grille de Lysa et vérifie les attaches une par une."

    $ kd_direct.shot("medium", "noam", hold=0)
    noam reflexion "Ça tiendra si quelqu'un essaie de l'ouvrir depuis l'intérieur du conduit ?"

    $ kd_direct.two_shot("elias", "noam", duration=.35)
    elias "J'ai fixé la plaque sur le cadre. Il faudrait des outils pour la faire sauter. Mais je te promets pas de finir la tienne aujourd'hui : j'ai encore celles des filles à faire."

    noam inquiet "Donc je vais passer une autre nuit avec ce truc derrière mon lit."

    elias "Noam, je fais ce que je peux. Si tu entends quelque chose, viens me chercher comme on en a parlé hier. Ne démonte surtout pas la grille."

    $ kd_direct.shot("medium", "elias", hold=0)
    "Il récupère sa caisse à outils et se dirige vers la chambre suivante."

    noam "Elias."

    "Il s'arrête sans se retourner."

    $ kd_direct.profile("intimate")
    $ kd_direct.shot("close", "noam", hold=0)
    noam reflexion "Tu crois Mara ?"

    elias "Sur quoi ?"

    noam "Quand elle dit qu'elle était pas avec moi hier."

    "Il garde le silence quelques secondes."

    $ kd_direct.shot("close", "elias", hold=0)
    elias ecoute "J'en sais rien."

    noam "Elle t'a pas cherché ?"

    $ kd_direct.two_shot("elias", "noam", duration=.35)
    elias "Je l'ai pas croisée. Hier matin, j'avais un message d'elle qui disait que vous me cherchiez, mais ça ne me dit pas où elle était pendant la nuit."

    $ kd_direct.shot("reaction", "noam", hold=0)
    noam inquiet "Donc elle t'a bien écrit..."

    elias "Oui. Ça ne prouve pas qu'elle est entrée dans les conduits avec toi."

    noam "Elle m'a dit qu'elle avait fait le tour de la maintenance, de la cafétéria, de la salle de repos..."

    elias "Et ?"

    noam "Rien."

    elias fatigue "Bah alors... rien."

    $ kd_direct.leave("elias", fast=True)
    "Il reprend sa marche."

    elias "Commence pas à chercher un complot dans chaque phrase, sérieux. On en a déjà assez comme ça."

    noam "Ouais."

    $ kd_direct.end()
    $ hideGroup()
    "Je reste seul dans le couloir. J'aurais voulu qu'il me dise qu'il l'avait vue."

    $ hideGroup()

    scene bg_cafeteria at adaptive_fullscreen with dissolve

    "Quand je repasse par la cafétéria un peu plus tard, l'ambiance est étrange."
    "Plus personne ne parle des votes. Deux jours avant la navette. J'arrive pas à penser plus loin."

    $ showGroup([
        ("lysa", "blase", 0.18),
        ("mara", "neutre", 0.30),
        ("iris", "agace", 0.42),
        ("elen", "triste", 0.54),
        ("tomas", "reflechit", 0.66),
        ("nyra", "neutre", 0.78),
        ("noam", "fatigue", 0.90),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("elen", "tomas", duration=.35)

    elen triste "Deux jours... ça fait bizarre de le dire comme ça."

    tomas reflechit "Techniquement, un peu moins. La navette doit arriver dans la journée du vingt-et-un."

    $ kd_direct.two_shot("iris", "tomas", duration=.35)
    iris fatigue "Merci Tomas. Ça rend tout ça beaucoup plus joyeux."

    tomas "Je voulais juste être précis."

    lysa "Erreur classique."

    $ kd_direct.shot("medium", "mara", hold=0)
    mara neutre "Moi j'ai surtout hâte de dormir dans une chambre où personne peut débarquer par le mur."

    "Elle jette un regard dans ma direction."

    $ kd_direct.two_shot("noam", "mara", duration=.35)
    noam colere "Je vais finir par changer de table."

    mara taquin "Oh ça va, je rigole."

    noam "Depuis ce matin."

    mara "Parce que c'est drôle depuis ce matin."

    $ kd_direct.profile("debate")
    $ kd_direct.shot("close", "nyra", hold=0)
    nyra raison "Mara, j'aimerais bien qu'on ait tort de s'inquiéter. Mais il faut partir du principe que quelqu'un peut se servir de ce réseau tant que les grilles ne sont pas sécurisées."

    "Mara perd aussitôt son sourire."

    $ kd_direct.two_shot("iris", "nyra", duration=.35)
    iris inquiet "Tu penses vraiment que quelqu'un passe là-dedans ?"

    nyra "Je ne sais pas si quelqu'un l'utilise déjà. C'est ce qu'on doit vérifier."

    iris "Très rassurant."

    lysa blase "Aujourd'hui tout le monde fait de son mieux."

    $ kd_direct.shot("reaction", "mara", hold=0)
    "Je regarde Mara. Elle discute normalement avec Elen, comme si notre conversation dans le couloir n'avait jamais eu lieu."

    think "Elle ne se souvient vraiment de rien."

    $ kd_direct.shot("isolate", "noam", hold=0)
    "Et bizarrement, ça me fout encore plus mal que si elle avait juste menti."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()
    "Je décide de rentrer dans ma chambre."
    call KD_J19_RETOUR_CHAMBRE from _call_offer_exploration_j19
    jump _19_0_1_1_SOIREE


# Deux trajets du J19 utilisent les mêmes rencontres facultatives.
label KD_J19_RETOUR_CHAMBRE:
    $ current_scene_active = "_19_ROUTE_CHAMBRE"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ free_time_active = False
    $ exploration_libre_active = False
    $ scripted_room_current = "cafeteria"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_cafeteria", "couloir_cafeteria") from _call_j19_route_exit_cafeteria
    $ corridor_current = "cafeteria"

label KD_J19_RETOUR_COULOIR:
    call CORRIDOR_NAVIGATION(corridor_current) from _call_j19_route_corridor
    if _return == "repos":
        jump KD_J19_REPOS
    if _return == "dortoir":
        jump KD_J19_DORTOIR
    jump KD_J19_RETOUR_COULOIR

label KD_J19_REPOS:
    scene bg_repos at adaptive_fullscreen
    call screen kd_j19_repos_route
    if _return == "julian":
        $ j19_julian_seen = True
        call KD_EXTRA_J19_JULIAN from _call_kd_extra_j19_julian
        jump KD_J19_REPOS
    $ corridor_current = "cafeteria"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_cafeteria", "couloir_cafeteria") from _call_j19_repos_exit
    jump KD_J19_RETOUR_COULOIR

label KD_J19_DORTOIR:
    scene bg_dortoir at adaptive_fullscreen
    call screen pnc_dortoir
    if _return == "j19_chambre":
        call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_j19_chambre_return
        scene bg_chambre at adaptive_fullscreen
        $ current_scene_active = None
        return
    $ corridor_current = "dortoir"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "couloir_dortoir") from _call_j19_dortoir_exit
    jump KD_J19_RETOUR_COULOIR

screen kd_j19_repos_route():
    modal True
    zorder 200
    add Solid("#000")
    use room_scene_background("repos")
    if room_scene_stem("repos") == "repos1":
        $ exit_path = "images/background/interact/repos/repos1/porte_couloir_cafeteria.png"
        imagebutton:
            idle room_interaction_null()
            hover automatic_scene_lighting(room_interaction_hover_with_overlays(exit_path, "repos"))
            focus_mask room_interaction_layer(exit_path, "repos", "art")
            xpos 0
            ypos 0
            action Return("exit")
    if not j19_julian_seen:
        imagebutton:
            idle Transform(character_image("julian", "sourire"), zoom=1.0)
            hover Transform(character_image("julian", "neutre"), zoom=1.0)
            focus_mask True
            xalign 0.52
            yalign 1.0
            action Return("julian")
            tooltip _("Parler à Julian")
    use room_scene_navigation_band("repos", -1, 0)
    use room_scene_navigation_band("repos", 1, config.screen_width - ROOM_SCENE_NAV_WIDTH)
    frame:
        xalign 0.03
        yalign 0.97
        background Solid("#0b1118d0")
        padding (16, 12)
        vbox:
            spacing 6
            text _("OBJECTIF : Rejoindre sa chambre") size 24 color "#A6D8FF"
            textbutton _("Retour au couloir") action Return("exit")


label _19_0_1_1_SOIREE:
    $ current_period = "Soir"

    $ scripted_room_current = "chambre"
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_daily_01 fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    play sound "audio/sfx_drill.mp3" volume .24
    "Depuis ma chambre, j'entends encore la perceuse d'Elias. Il lui reste deux grilles à sécuriser avant d'avoir fini celles des filles."
    "La mienne sera pour demain. Je vérifie les aimants de la grille, puis j'éteins la lumière près du bureau."

    stop sound fadeout .3
    "Je passe une partie de la soirée à essayer de lire sans retenir une seule phrase. Chaque fois qu'un bruit traverse la structure du Conclave, mes yeux remontent automatiquement vers la grille."

    think "Demain soir, ce sera fermé."
    think "Encore une nuit."

    scene chambre1 at adaptive_fullscreen with dissolve
    "Je me couche tard, persuadé que l'épuisement finira par gagner."

    stop music fadeout 2.0
    scene black with dissolve

    pause 2.0

    $ kd_set_light("night")
    play sound "audio/sfx_duct_scrape.wav" volume 0.76

    "Le bruit me réveille presque immédiatement."

    pause 0.8

    scene chambre3 at adaptive_fullscreen, kd_cg_frame(0.53,0.26,1.0,1.08,2.3) with dissolve
    "Cette fois, je sais que je ne l'ai pas rêvé."

    play sound "audio/sfx_duct_scrape.wav" volume 0.84

    "Quelque chose avance dans le conduit. Lentement. Régulièrement."

    noam peur "..."

    "Je me redresse. Mon cœur bat déjà trop vite."

    play sound "audio/sfx_duct_scrape.wav" volume 0.92

    show chambre3 at adaptive_fullscreen, kd_cg_frame(.54,.25,1.08,1.12,2.1)
    "Le bruit passe derrière ma grille."

    "Puis continue."

    "Vers la chambre suivante."

    noam panne "..."

    "Je reste assis plusieurs secondes, incapable de décider quoi faire."

    think "Va chercher Elias."

    "Je pose les pieds au sol."

    think "Va chercher Elias. Maintenant."

    scene chambre2 at adaptive_fullscreen with dissolve
    "Je regarde la porte."

    play sound "audio/sfx_duct_scrape.wav" volume 0.86

    "Un nouveau frottement résonne plus loin."

    "Je me lève. Cette fois, je peux pas rester là à attendre."

    noam determine "Non." id j19_chasse_noam_non

    $ cam_reset(t=0.0)
    scene bg_chambre at adaptive_fullscreen with vpunch

    "J'ouvre la porte et sors presque en courant."

    jump _19_0_1_1_CHASSE


label _19_0_1_1_CHASSE:

    $ current_period = "Nuit"
    $ kd_set_light("night")
    $ kd_set_sensory("pain")

    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play music audio.music_fear fadein 1.0 fadeout 0.6 volume 1.0 if_changed
    $ danger_on()

    "Le couloir est désert. Les lumières nocturnes donnent aux murs une couleur blafarde qui me fait regretter immédiatement d'être sorti."

    "Je devrais aller chercher Elias."

    "À la place, je prends la direction de la cafétéria."

    think "Une lampe."
    think "Quelque chose pour me défendre."

    "Je marche vite. Puis je cours."

    play sound "audio/sfx_run.mp3" volume .44
    scene couloir_cafeteria at adaptive_fullscreen with dissolve

    "Je n'entends plus rien derrière les murs, mais ça ne me calme pas. Au contraire, j'ai l'impression d'avoir perdu sa trace."

    stop sound fadeout .3
    scene bg_cafeteria at adaptive_fullscreen with dissolve

    "La cafétéria est plongée dans le noir, à l'exception des veilleuses près du buffet."

    show bg_cafeteria at adaptive_fullscreen, kd_cg_frame(.55,.65,1.0,1.065,1.4)
    "J'ouvre un tiroir, puis un autre. Mes mains tremblent tellement que je fais tomber deux couverts au sol."

    play sound sfx_drop

    noam colere "Putain..."

    "Je finis par trouver une petite lampe portative dans un placard de service."

    "Puis j'ouvre le tiroir des ustensiles de cuisine."

    "Ma main s'arrête sur un couteau."

    pause 0.8

    think "C'est stupide."

    "Je le prends quand même."

    "Pas pour attaquer qui que ce soit. Enfin... je crois."

    noam panne "..."

    "Je serre la poignée et quitte la cafétéria."

    $ cam_reset(t=0.0)
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_j19_chase_return
    stop sound fadeout .3
    scene bg_chambre at adaptive_fullscreen with dissolve

    "De retour dans ma chambre, je tire sur les bords de la grille pour la dégager de ses aimants. Cette fois je ne prends même pas le temps de réfléchir."

    noam determine "Je vais voir ce qu'il y a là-dedans."

    "La phrase sonne mal dès qu'elle sort de ma bouche."

    "Je passe la tête dans l'ouverture. Rien."

    "Je me glisse à l'intérieur avec la lampe dans une main et le couteau dans l'autre."

    $ kd_set_sensory()
    $ cam_reset(t=0.0)
    scene bg_conduit_reseau at adaptive_fullscreen, haunted_background with dissolve
    $ flashlight_on()

    python:
        j19_chase_trace_steps = [
            {"path_type": "curve_right", "time_limit": 3.6, "wait_time": 0.65, "tolerance": 52, "max_errors": 3, "anchor_x": 710, "anchor_y": 620},
            {"path_type": "vertical_up", "time_limit": 3.2, "wait_time": 0.55, "tolerance": 48, "max_errors": 3, "anchor_x": 1110, "anchor_y": 620},
            {"path_type": "s_curve", "time_limit": 2.9, "wait_time": 0.48, "tolerance": 44, "max_errors": 2, "anchor_x": 860, "anchor_y": 620},
            {"path_type": "curve_left", "time_limit": 2.6, "wait_time": 0.42, "tolerance": 40, "max_errors": 2, "anchor_x": 1210, "anchor_y": 620},
            {"path_type": "arc", "time_limit": 2.3, "wait_time": 0.36, "tolerance": 38, "max_errors": 2, "anchor_x": 960, "anchor_y": 650},
        ]

    $ flashlight_off()
    $ danger_off()
    stop sound fadeout .3
    $ cam_reset(t=0.0)
    tuto "Enchaîne les cinq tracés. Chaque réussite te rapproche de la source."
    call trace_qte_sequence(
        j19_chase_trace_steps,
        "bg_conduit_reseau",
        start_zoom=1.0,
        zoom_step=0.055,
        show_tutorial=True
    ) from _call_trace_qte_sequence_j19_chasse
    $ j19_chase_trace_result = _return
    if j19_chase_trace_result.get("success", False):
        $ unlock_succes("succes042")
    $ flashlight_on()
    $ danger_on()

    scene bg_conduit_reseau at adaptive_fullscreen, haunted_background

    "Le conduit paraît plus étroit que la veille."
    "Ou peut-être que je suis simplement beaucoup plus conscient de ce qui pourrait se trouver devant moi."

    "Je rampe lentement. La lumière découpe des portions de tôle, des câbles, des angles que je reconnais vaguement."

    play sound "audio/sfx_duct_scrape.wav" volume 0.78

    "Un bruit retentit au loin."

    noam peur "Je t'ai entendu."

    "Ma propre voix me fait sursauter."

    "Je continue."

    "Je dépasse la première bifurcation. Puis la deuxième. Je connais maintenant assez le réseau pour savoir dans quelle direction je vais."

    think "La salle des Goumi."

    "Le bruit vient de là."

    "J'accélère. Mon genou cogne contre une plaque, ma paume glisse sur une arête et une douleur vive traverse ma main."

    noam colere "Aïe..."

    "Je regarde rapidement. Une petite coupure. Rien de grave."

    "Je repars immédiatement."

    stop music fadeout .6
    "À mesure que j'approche, le bruit disparaît."

    "Je ralentis."

    "La grille qui donne sur la salle est devant moi."

    "Elle est entrouverte."

    noam inquiet "..."

    "Je suis presque certain de l'avoir refermée hier."

    think "Presque." id j19_conduit_presque

    "Je pousse doucement la grille du bout des doigts."

    scene bg_conduit_reseau at adaptive_fullscreen
    play sound "audio/sfx_metal_open.mp3" volume .32
    pause 1.0

    "Elle s'ouvre sans résistance."

    "Je descends."

    $ cam_reset(t=0.0)
    jump _19_0_1_1_CADAVRE


label _19_0_1_1_CADAVRE:

    scene bg_salle_goumi_cachee at adaptive_fullscreen with creep_diss
    stop music fadeout .45

    "Mes pieds touchent le sol de la salle des Goumi."

    "Je garde la lampe braquée devant moi."

    "Les deux stations des Goumi sont toujours là. Les établis aussi. Rien ne semble avoir bougé."

    noam peur "..."

    "Je fais quelques pas."

    "Le faisceau passe sur une caisse ouverte, un bras mécanique, plusieurs outils rangés contre le mur."

    "Puis sur la grande table de maintenance au centre de la pièce."

    pause 1.0

    "Je m'arrête."

    noam panne "..."

    "Il y a quelque chose dessus."

    "Au début, mon cerveau essaie de le ranger avec le reste. Une coque. Une pièce détachée. Un autre robot en cours de réparation."

    "Puis la lumière éclaire une main."

    $ unlock_gallery_image("bg_cg040")
    $ flashlight_on(pattern=0)
    stop music fadeout 0.25
    scene bg_cg040 at adaptive_fullscreen with creep_diss
    $ cam_move(fx=0.53, fy=0.44, z=1.12, t=6.5)

    pause 1.0

    "Une vraie main."

    noam peur "Non..."

    "Je relève lentement la lampe."

    "Un bras. Une épaule. Des cheveux."

    "Je connais ces cheveux."

    noam peur "Non."

    "Je m'approche malgré moi. Chaque pas me donne envie de reculer."

    "Le faisceau atteint enfin son visage."

    pause 1.5

    stop music fadeout .5
    $ shake(3, .18)
    noam desespoir "{cps=8}Mara...{/cps}"

    "Elle est allongée sur la table de maintenance des Goumi."

    "Immobile."

    "La tête légèrement tournée sur le côté, comme si quelqu'un l'avait simplement déposée là."

    "Pendant plusieurs secondes, je n'arrive pas à faire le moindre mouvement."

    think "Non." id j19_cadavre_non_1

    "Je lui ai parlé ce matin. Elle était encore avec Elen cet après-midi."

    noam inquiet "Mara ? Qu'est-ce que tu fais là ?"

    "Je pose le couteau sur le bord de la table et m'approche. Elle ne réagit pas quand je l'appelle de nouveau."

    noam "Mara, réveille-toi. C'est moi."

    "Je lui prends doucement l'épaule et la secoue. Sa tête bouge avec le reste de son corps, mais ses yeux restent fermés."

    noam peur "Mara ! Arrête, c'est pas drôle !"

    "Je la secoue plus fort. Je cherche un mouvement de sa poitrine, le moindre signe qu'elle m'entend. Rien."

    stop sound fadeout .3
    "Je prends son poignet. Sa peau est froide. Mes doigts tremblent tellement que je dois m'y reprendre à deux fois avant de réussir à les maintenir en place."

    pause 1.5

    "Je ne sens aucun battement. Je change de poignet, persuadé que j'ai mal placé mes doigts."

    pause 1.2

    "Toujours rien."

    noam desespoir "Non... non, Mara..."

    $ investigation_add("corps_mara")

    "Je reste penché sur elle, incapable de lâcher sa main."

    play music kd_ost("music_panic", "music_fear") fadein 1.3 fadeout 0.6 volume 0.55 if_changed
    $ horror_audio_cut(duration=0.40, restore_volume=0.68)
    play sound "audio/sfx_duct_scrape.wav" volume 0.86

    "Un bruit métallique retentit derrière moi. Je lâche son poignet et récupère le couteau sur la table avant de me retourner."

    stop sound fadeout .3
    $ cam_reset(t=0.0)
    # Noam reste conscient : le compteur change sans quitter le décor.
    call end_day("20") from _call_end_day_20
    jump _20_0_1_1_0_REVEIL
