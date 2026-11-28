default j12011_sael_route_seen = False
default j12011_julian_route_seen = False

transform j12_bed_suspense:
    subpixel True
    xalign 0.50
    yalign 0.76
    zoom 1.0
    ease 1.5 zoom 1.20

transform j12_room_light_on:
    matrixcolor BrightnessMatrix(-0.26)
    easeout 0.35 matrixcolor BrightnessMatrix(0.22)

label _12_0_1_1_REVEIL_CHAMBRE:
    $ cafeteria_food_level = "low"
    $ current_period = "Nuit"
    $ current_day = 12
    $ j12011_sael_route_seen = False
    $ j12011_julian_route_seen = False
    $ noam_has_juliette_drawing = False
    scene bg_chambre at adaptive_fullscreen with fade
    play music "music/bgm_fatal_assembly.mp3" fadein 2.0
    play sound sfx_creak volume 0.6
    "Un frottement me réveille. Ça vient de la chambre, tout près du lit."
    $ investigation_add("bruits_chambre")
    noam faible "Y a quelqu'un ?"
    "Rien. La ventilation tourne et le couloir reste silencieux."
    "Je reste assis au bord du lit, sans bouger. Je distingue les meubles avec la faible lumière des veilleuses."
    noam hesitation "J'ai pourtant bien entendu quelque chose..."
    "Je me lève pour vérifier la chambre, sans allumer le plafonnier."

    $ pnc_room = "chambre_j12"
    $ pnc_flags = {}
    $ room_scene_indices["chambre"] = 1
    call screen pnc_chambre_j12()
    return

    # Durée : 0m45 + exploration


screen pnc_chambre_j12():
    modal True
    zorder 200
    use room_scene_background("chambre")
    use room_scene_interactions("chambre", {
        "chambre1_aeration": "_12_0_1_1_aeration",
        "chambre1_lit": "_12_0_1_1_sous_lit",
        "chambre1_television": "_12_0_1_1_television",
        "chambre1_tiroir": "_12_0_1_1_tiroir_lit",
        "chambre2_armoire": "_12_0_1_1_placard",
        "chambre2_porte_dehors": "_12_0_1_1_recoucher",
        "chambre2_porte_sdb": "_12_0_1_1_salle_de_bain",
        "chambre3_brouilleur": "_12_0_1_1_brouilleur",
        "chambre3_photo_juliette": "_12_0_1_1_photo_juliette",
        "chambre3_tablette": "_12_0_1_1_tablette",
    })
    if room_scene_stem("chambre") == "chambre3" and not noam_has_juliette_drawing:
        $ missing_photo_path = "images/background/interact/chambre/chambre3/photo_juliette.png"
        imagebutton:
            idle room_interaction_null()
            hover room_interaction_null()
            focus_mask room_interaction_layer(missing_photo_path, "chambre", "art")
            xpos 0 ypos 0
            action Jump("_12_0_1_1_photo_juliette")
    frame:
        xalign 0.5 yalign 0.04
        background Solid("#071722DC")
        padding (18, 10)
        text _("FOUILLER LA CHAMBRE  ·  [len(pnc_flags)]/3 INDICES MINIMUM") size 18 color "#DCEFFC"


label _12_0_1_1_aeration:
    $ pnc_flags["aeration"] = True
    "Le souffle de la grille est régulier. Je reste quand même l'oreille collée au métal."
    noam fatigue "Allez. Fais juste ton boulot."
    "Pas de pas. Pas de frottement. Rien derrière le bruit du ventilateur."
    think "Elias serait fier. Une machine fonctionne et personne n'a besoin de taper dessus."
    call screen pnc_chambre_j12()
    return


label _12_0_1_1_sous_lit:
    $ pnc_flags["lit"] = True
    "Je soulève la couverture et regarde le bord du matelas. Rien n'a bougé."
    call screen pnc_chambre_j12()
    return

label _12_0_1_1_tiroir_lit:
    $ pnc_flags["tiroir_lit"] = True
    scene bg_chambre at adaptive_fullscreen
    stop music fadeout 0.45
    "Je m'accroupis devant le tiroir du lit. Il est suffisamment grand pour qu'on y range une couverture."
    think "Personne ne se cacherait là-dessous. C'est impossible... Enfin, je crois ?"
    window hide
    show bg_chambre at adaptive_fullscreen, j12_bed_suspense
    $ renpy.pause(1.6, hard=True)
    play sound sfx_creak volume 0.45
    $ renpy.pause(0.65, hard=True)
    window auto
    "Je tire doucement le tiroir. Il n'y a que du linge et une vieille chaussette."
    noam fatigue "Putain... Il n'y a personne."
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music "music/bgm_fatal_assembly.mp3" fadein 1.4
    call screen pnc_chambre_j12()
    return

label _12_0_1_1_television:
    $ pnc_flags["television"] = True
    "L'écran mural est froid. Aucun voyant, aucune annonce."
    noam fatigue "Pour une fois, reste éteint."
    call screen pnc_chambre_j12()
    return


label _12_0_1_1_placard:
    $ pnc_flags["placard"] = True
    "J'ouvre le placard d'un coup. Les cintres claquent et je sursaute comme un idiot."
    noam colere "Putain..."
    "Un sweat dépasse de l'étagère. À côté, la poussière porte une trace de paume."
    "Je compare avec ma main. Même taille, peut-être. Impossible de me rappeler quand j'ai touché cette étagère."
    think "Encore un truc assez bizarre pour m'empêcher de dormir, pas assez pour prouver quoi que ce soit."
    call screen pnc_chambre_j12()
    return


label _12_0_1_1_bureau:
    $ pnc_flags["bureau"] = True
    "La tablette est là. Mon badge aussi, face contre le bureau."
    noam reflexion "Je l'avais remis comme ça ?"
    "Je le retourne, puis je m'arrête."
    think "Parfait. Demain, je ne saurai plus dans quel sens je l'ai laissé."
    noam fatigue "Bravo, Noam."
    call screen pnc_chambre_j12()
    return


label _12_0_1_1_salle_de_bain:
    $ pnc_flags["salle_de_bain"] = True
    "La salle de bain est vide. Dans le miroir, j'ai les yeux rouges et la tête de quelqu'un qui ment quand il dit que ça va."
    noam taquin "Très rassurant."
    "Je me passe de l'eau sur le visage. En ressortant, je vérifie quand même derrière la porte."
    call screen pnc_chambre_j12()
    return


label _12_0_1_1_brouilleur:
    $ pnc_flags["brouilleur"] = True
    "Le voyant du brouilleur pulse normalement."
    noam reflexion "Sept jours pour revoir une chambre..."
    "Le boîtier n'a pas été forcé. Il protège la chambre de Kami et il protège aussi celui qui entre."
    think "On doit voter là-dessus dans quelques heures. Évidemment."
    call screen pnc_chambre_j12()
    return


label _12_0_1_1_tablette:
    $ pnc_flags["tablette"] = True
    "L'historique de la tablette ne montre aucune activité pendant la nuit."
    noam fatigue "Ça aurait été trop simple."
    "J'ouvre la conversation avec Elias, puis je referme avant d'écrire."
    think "Je vais pas le réveiller pour lui demander si ma chambre a respiré."
    call screen pnc_chambre_j12()
    return


label _12_0_1_1_photo_juliette:
    $ pnc_flags["photo_juliette"] = True
    "L'emplacement du dessin de Juliette est toujours vide. Je passe un doigt sur le bord du cadre."
    noam faible "Je vais le retrouver."
    think "Cette fois, je la tiens."
    call screen pnc_chambre_j12()
    return


label _12_0_1_1_recoucher:
    "J'appuie sur la poignée. La porte est toujours verrouillée. Je vérifie le voyant : rien d'anormal."
    if len(pnc_flags) < 3:
        think "Je vais encore vérifier quelques trucs avant de sortir."
        call screen pnc_chambre_j12()
        return
    stop music fadeout 0.7
    "Je reste debout devant la porte. Je tends l'oreille, mais je n'entends plus rien."
    window hide
    $ renpy.pause(2.5, hard=True)
    window auto
    "Je n'ai plus envie de me recoucher. Tant pis, je vais prendre un café."
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen, j12_room_light_on
    window hide
    $ renpy.pause(0.45, hard=True)
    window auto
    "J'allume les lumières. Je m'habille et déverrouille la porte."
    jump _12_0_1_1_CAFETERIA

label _12_0_1_1_CAFETERIA:
    $ current_period = "Matin"
    play music "music/bgm_soft_neon_morning.mp3" fadein 2.0
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_52
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Je vais à la cafétéria. Un café me fera du bien."
    $ current_scene_active = "_12_0_1_1_ROUTE_CAFETERIA"
    $ free_time_active = False
    $ free_time_next_label = None
    $ exploration_libre_active = True
    $ exploration_libre_next_label = "_12_0_1_1_CAFETERIA_ARRIVEE"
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

# Anciens points de retour conservés pour les sauvegardes.
label _call_nav_j12_cafeteria:
    jump _12_0_1_1_CAFETERIA_ARRIVEE

label _12_0_1_1_CAFETERIA_ARRIVEE:
    $ current_scene_active = None
    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_53
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play sound sfx_door
    $ showGroup([("noam", "fatigue", 0.50)])
    goumi vide "Bonjour, Noam. Tu arrives avant le service."
    noam fatigue "C'est interdit ?"
    goumi vide "Non. C'est inhabituel."
    noam taquin "Donc je suis suspect ?"
    goumi vide "Je n'ai pas dit cela."
    noam fatigue "Tant mieux. J'ai eu ma dose d'interrogatoires."
    "Derrière le comptoir, Goumi range des assiettes d'un bras et aligne des tranches de pain de l'autre."
    goumi vide "Que souhaites-tu manger ?"
    noam neutre "Du pain, des œufs, ce que tu as."
    goumi vide "Des œufs, oui. Pour le pain, une tranche."
    noam taquin "Une seule ? C'est une punition ?"
    goumi vide "Non. Le stock est anormalement bas."
    noam reflechit "Anormalement ?"
    goumi vide "Les réserves ont diminué plus vite que prévu. J'ai réduit les portions jusqu'à la livraison du jour quatorze."
    $ investigation_add("manque_nourriture")
    noam inquiet "On est toujours douze."
    goumi vide "Je sais compter les représentants. Je ne connais pas la cause de l'écart."
    noam taquin "Tu veux que je mène une enquête sur les tranches de pain ?"
    goumi vide "Je ne possède pas de protocole d'enquête sur les tranches de pain."
    noam fatigue "C'était une blague."
    goumi vide "Souhaites-tu que j'en crée un ?"
    noam surpris "Non !"
    goumi vide "Compris."
    "Je regarde les étagères derrière lui. Deux compartiments sont presque vides."
    think "Un dessin, une photo, des batteries, des vidéos. Maintenant de la nourriture."
    noam neutre "Une tranche, ça ira."
    goumi vide "Très bien. Avec un verre d'eau. Sael m'a demandé d'y veiller."
    noam taquin "Même les robots me surveillent maintenant."
    goumi vide "Je surveille ton plateau. Pas tes pensées."
    noam fatigue "Ça nous change."
    "Je m'assieds avec mon plateau."
    elen joie "GOUUUUMI !"
    "Je sursaute si fort que ma fourchette tape contre l'assiette."
    $ showGroup([("noam", "fatigue", 0.55), ("elen", "rire", 0.25)])
    play music "music/bgm_fallin_love.mp3" fadein 2.0
    elen joie "Noam ?! Mais tu fais quoi debout à cette heure ?"
    noam fatigue "Je mange."
    elen taquin "Je vois ça ! Je veux dire : VOLONTAIREMENT ?"
    noam taquin "Apparemment, je suis devenu une attraction."
    elen rire "Une attraction qui s'est écroulée en plein Conclave, oui !"
    "Son sourire disparaît dès qu'elle entend sa propre phrase."
    elen hesitation "Pardon. C'était nul."
    noam neutre "Un peu."
    elen fatigue "Tu vas mieux ?"
    noam sourire "Je tiens debout. C'est déjà pas mal."
    elen joie "Tant mieux ! Goumi, je peux avoir des œufs et deux tranches de pain, s'il te plaît ?"
    goumi vide "Une seule tranche de pain. Les réserves ont diminué."
    elen surpris "Encore ?! Mais hier déjà, tu m'en as donné moins !"
    noam neutre "On devrait être ravitaillés au cours du quatorzième jour. Il faut juste tenir jusque-là."
    elen inquiet "Ne me dis pas que c'est à cause de moi ??!"
    noam sourire "J'ai pas dit ça, Elen."
    elen desaccord "Non mais je ne mange pas tant que ça... Enfin, ça dépend des jours, mais je suis pas la seule à demander du rab !"
    goumi vide "D'après mes relevés, tu es effectivement la représentante qui mange le plus du Conclave."
    elen surpris "QUOI ?!"
    elen triste "Oh non... Il faut que je fasse attention à ne pas trop grossir. Goumi, pourquoi tu me l'as jamais dit avant ?"
    goumi vide "Tu ne me l'avais pas demandé."
    "Elen s'assied en face de moi et regarde son assiette."
    elen hesitation "Tiens, prends ma portion. T'étais malade hier, tu dois en avoir plus besoin que moi."
    play sound "audio/sfx_j12_stomach.wav"
    with hpunch
    pause 0.65
    elen hesitation "..."
    noam rire "Non, mange ! J'ai largement assez, et visiblement ton ventre est pas d'accord."
    elen hesitation "Il était pas obligé de faire autant de bruit..."
    "Elle récupère son assiette et commence à manger."

    "Elle tient trois bouchées avant de reposer sa fourchette."
    elen inquiet "Noam ?"
    noam neutre "Oui ?"
    elen hesitation "Tu es fâché contre nous ?"
    noam inquiet "Pourquoi tu dis ça ?"
    elen fatigue "Parce que tu nous évites. Et quand je te demande comment ça va, tu réponds toujours « ça va »."
    noam fatigue "Je suis juste fatigué."
    elen desaccord "Tu vois ?"
    noam desaccord "Elen, j'ai pas envie d'en parler. Tu peux pas me tirer les mots de la bouche."
    "Elle recule légèrement sur sa chaise."
    elen triste "Je voulais juste t'aider."
    noam inquiet "Je sais. Mais..."
    elen fatigue "D'accord. Je vais pas insister."
    "Elle se remet à couper un morceau d'œuf déjà trop petit."
    noam fatigue "Je suis pas fâché contre toi."
    elen neutre "D'accord."
    noam hesitation "J'arrive juste pas à expliquer ce qui se passe dans ma tête."
    elen neutre "Alors explique pas. On peut juste manger."
    noam sourire "Ouais. Ça, je sais faire."

    elen taquin "Au fait, tu sais ce que j'ai rêvé cette nuit ?"
    noam fatigue "Je vais regretter de demander ?"
    elen rire "Kami était un cupcake géant. Elle nous faisait voter pour choisir qui aurait le droit de la manger."
    noam surpris "Hein ?"
    elen joie "J'ai voté pour tout le monde. Je voulais pas qu'on se dispute."
    noam taquin "Et ça s'est terminé comment ?"
    elen triste "Elle m'a mangée, moi."
    "Elle rit toute seule, puis voit ma tête."
    elen neutre "C'était qu'un rêve."
    noam sourire "Ouais."
    "On finit par parler de la station de recyclage."
    elen joie "Au fait, tu sais comment ça marche, leur truc pour laver le linge ? J'ai jamais mis mes affaires à laver et elles reviennent toujours propres !"
    noam reflexion "Attends, tu les mets où quand elles sont sales ?"
    elen neutre "Dans ma chambre, je les laisse sur la chaise ou dans le panier. Quand je reviens, elles sont propres et pliées ! Au début je pensais que Goumi s'en occupait, mais ma porte est tout le temps fermée."
    noam inquiet "Tu es sûre de ne jamais les avoir apportées au recyclage ?"
    elen determine "Mais oui ! J'y suis même jamais allée. Je me demandais justement comment ils faisaient pour les récupérer."
    noam reflexion "C'est bizarre. Il faudra qu'on demande à Goumi."
    $ investigation_add("linge_disparu")
    $ unlock_dossier_arg("p4_linge_disparu")
    elen sourire "Bonne idée. Parce que si ça marche comme ça ici, j'ai envie du même système chez moi !"

    $ hideGroup()
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_54
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    stop music fadeout 0.7
    play sound sfx_announce
    play music "music/bgm_system_override.mp3" fadein 1.0
    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "BONJOUR, mes petits représentants ! Debout, debout. Nous avons une liberté individuelle à disséquer."
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "J'espère que vous avez bien dormi ! Depuis que vous utilisez vos brouilleurs, je ne peux même plus vous souhaiter bonne nuit individuellement. Quelle ingratitude."
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Le vote sur les brouilleurs aura lieu aujourd'hui à QUATORZE HEURES précises."
    $ unlock_dossier_chapter(4)
    $ unlock_dossier_prop("p4_vote_brouilleurs")
    kami "Ne me forcez pas à venir vous chercher. J'ai douze adultes à surveiller et, bizarrement, aucun ne se comporte comme tel."
    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    kami "Vous pouvez débattre. Vous pouvez même m'expliquer pourquoi ne pas être observé serait un besoin essentiel. J'adore quand vous rebaptisez vos privilèges."
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Si le texte est rejeté, les zones qui utilisent encore ces appareils seront sanctionnées. Pas les appareils. Les zones. Je préfère éviter les malentendus après coup."
    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    kami "Quatorze heures. Soyez à l'heure, soyez beaux et essayez de ne pas vous détester avant le scrutin. Gardez-en un peu pour après."
    hide screen kami_broadcast_ui
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    play music "music/bgm_introspective_atmosphere.mp3" fadein 2.0
    think "Quatorze heures. Il faut que j'arrive à me concentrer d'ici là."
    "La douleur derrière mes yeux revient. Je prends le couloir de l'infirmerie."
    call MAYBE_PLAY_SCRIPTED_DOOR("infirmerie", "bg_infirmerie") from _call_MAYBE_PLAY_SCRIPTED_DOOR_56
    scene bg_infirmerie at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "fatigue", 0.27), ("sael", "neutre", 0.73)])
    sael surpris "Noam ? Tu cherches quelque chose ?"
    noam fatigue "J'ai encore un peu mal à la tête. Je pensais prendre quelque chose pour me rebooster avant le vote."
    sael reflechit "Tu as mangé ce matin ?"
    noam neutre "Oui. Et j'ai bu de l'eau."
    sael neutre "Très bien. Je peux te donner un complexe de plusieurs vitamines. Ça peut t'aider à récupérer si tu manges moins en ce moment, mais ça ne remplacera pas le repos."
    "Elle prend une boîte dans l'armoire et me la tend."
    sael determine "Respecte la dose indiquée. Si tu as de nouveau des vertiges ou de la fièvre, tu viens me voir, d'accord ?"
    noam fatigue "D'accord, merci. Je vais essayer de dormir un peu avant le vote."
    sael neutre "Bonne idée. Mets une alarme pour ne pas avoir à surveiller l'heure."
    $ hideGroup()
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_57
    scene bg_chambre at adaptive_fullscreen with fade
    "Je m'allonge sans réussir à fermer les yeux. Le vote approche. Quelqu'un sait peut-être ce que j'ai vu et, dans quelques heures, on va décider s'il peut continuer à se cacher."
    "J'ouvre la conversation d'Elen, puis je regarde le cadre vide."
    noam fatigue "Pas maintenant."
    call show_custom_title("Peu avant quatorze heures") from _call_j12_before_vote
    $ current_period = "Après-midi"
    "Il est presque quatorze heures. Je vais devoir y aller."
    $ current_scene_active = "_12_0_1_1_ROUTE_VOTE"
    $ free_time_active = False
    $ free_time_next_label = None
    $ exploration_libre_active = True
    $ exploration_libre_next_label = "_12_0_1_1_ATTENTE_VOTE"
    $ exploration_libre_seen_rooms = []
    $ exploration_libre_required_visits = 0
    $ exploration_libre_allowed_rooms = ["conclave"]
    $ exploration_libre_title = _("Rejoindre le vote")
    $ exploration_libre_destination_room = "conclave"
    $ exploration_libre_last_room = None
    $ corridor_current = "dortoir"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ sync_character_links_from_persistent()
    jump START_EXPLORATION_LIBRE_MAP

label _call_optional_kd_route_j12_julian:
    jump _12_0_1_1_ATTENTE_VOTE

label _call_offer_exploration_j12:
    jump _12_0_1_1_ATTENTE_VOTE

    # Durée : 4m10 + rencontre optionnelle et exploration

# Compatibilité des sauvegardes créées avant la navigation par destination.
# Ces deux points étaient générés par les anciens appels de porte du J12 et
# peuvent encore se trouver dans la pile de retour d'une partie en cours.
label _call_MAYBE_PLAY_SCRIPTED_DOOR_59:
    jump _12_0_1_1_ATTENTE_VOTE

label _call_MAYBE_PLAY_SCRIPTED_DOOR_60:
    jump _12_0_1_1_ATTENTE_VOTE

label _12_0_1_1_ATTENTE_VOTE:
    $ current_scene_active = None
    $ current_period = "Après-midi"
    scene bg_conclave at adaptive_fullscreen with fade
    play music "music/bgm_world_decline.mp3" fadein 2.0
    call trial_intro(subtitle=_("JOUR [current_day]")) from _call_kd_trial_intro_12_0_1_1
    "Quand j'arrive, Julian utilise l'écran noir de sa tablette comme miroir. Mara le regarde faire avec un sourire mauvais."
    $ showGroup([
        ("elias", "fatigue", -0.11), ("mara", "stress", 0.01),
        ("noam", "fatigue", 0.13), ("lysa", "inquiet", 0.25),
        ("julian", "hesitation", 0.37), ("iris", "inquiet", 0.49),
        ("tomas", "raison", 0.60), ("elen", "inquiet", 0.72),
        ("kael", "calme", 0.84), ("nyra", "raison", 0.96),
        ("ryn", "colere", 1.08), ("sael", "mefiant", 1.20),
    ])
    julian taquin "Un vote peut être historique. On ne se présente pas devant l'histoire avec un col froissé."
    mara taquin "Ton col est de travers. Depuis ce matin."
    julian surpris "QUOI ?!"
    "Il se retourne vers l'écran mural. Mara éclate de rire."
    lysa blase "T'es cruelle, Mara."
    mara taquin "Je sais. Ça me détend."
    iris fatigue "Génial. On va perdre le vote parce qu'il cherche son bon profil."
    elen rire "Au moins, pendant ce temps-là, on parle pas du vote !"
    "Personne ne rit. Elen se tasse dans son siège."
    ryn colere "Moi, j'ai très envie qu'on en parle, du vote."
    tomas inquiet "On a encore quelques minutes. Ce n'est peut-être pas la peine de..."
    ryn colere "De quoi ? De se préparer ?"
    tomas hesitation "De commencer en s'engueulant."
    ryn colere "Bonne chance."
    "Elias fixe un gobelet vide. Kael garde les deux mains autour de sa tablette."
    noam neutre "Salut."
    elias fatigue "Tiens. T'es encore debout."
    noam taquin "Je vois que tout le monde est très original aujourd'hui."
    elias sourire "J'ai décidé de suivre la mode."
    iris inquiet "Noam, tu tiens le coup ?"
    noam fatigue "Sael m'a posé quatre questions et j'en ai raté une. Apparemment, je vis encore."
    sael neutre "J'ai posé quatre questions."
    noam taquin "Et elles étaient toutes difficiles."
    sael mefiant "Tu as dormi combien d'heures ?"
    noam fatigue "Ça fait une cinquième."
    "Sael me lance un regard qui promet une sixième question. Ryn repousse son siège."
    ryn colere "Bon. Qui compte voter contre ? Qu'on perde pas une heure à faire semblant."
    nyra raison "Non, Ryn. On ne va pas demander à chacun de déclarer son vote devant les autres. Tu connais la règle."
    ryn colere "Je pose une question, pas un bulletin."
    sael determine "Tu veux surtout mettre la pression avant qu'ils parlent."
    ryn colere "Je veux pas découvrir après coup qu'un de nous nous a plantés."
    "Je relève la tête."
    mara stress "Tu peux choisir un autre mot que 'plantés' ? Juste aujourd'hui ?"
    ryn colere "J'ai pas dit que j'allais le faire !"
    lysa blase "C'est précisément pour ça que tu devrais choisir un autre verbe."
    "Deux personnes rient. Ça s'arrête tout de suite."
    play sound sfx_announce
    $ hideGroup()
    show screen kami_broadcast_ui
    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    play music "music/bgm_system_override.mp3" fadein 1.0
    kami "VOILÀÀÀ ! Douze représentants, douze avis et déjà plusieurs menaces avant l'ouverture. Vous êtes efficaces aujourd'hui."
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Vous devez décider si les dispositifs de brouillage peuvent être possédés, fabriqués et utilisés librement, dans les limites des autres Commandements."
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Il faut l'unanimité. Un seul vote contraire, une seule petite main qui tremble, et les interdictions restent en place."
    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    kami "Je vous laisse débattre. Dites tout ce que vous n'oserez plus vous dire après le résultat."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    play music "music/bgm_world_decline.mp3" fadein 1.0
    $ showGroup([
        ("elias", "fatigue", -0.11), ("mara", "stress", 0.01),
        ("noam", "fatigue", 0.13), ("lysa", "inquiet", 0.25),
        ("julian", "hesitation", 0.37), ("iris", "inquiet", 0.49),
        ("tomas", "raison", 0.60), ("elen", "inquiet", 0.72),
        ("kael", "calme", 0.84), ("nyra", "raison", 0.96),
        ("ryn", "colere", 1.08), ("sael", "mefiant", 1.20),
    ])
    mara stress "Moi, c'est oui. J'en ai marre de baisser la voix jusque dans ma salle de bain."
    julian taquin "La liberté de tes conversations avec toi-même mérite effectivement notre mobilisation."
    mara taquin "Tu veux que je te raconte ce que j'y fais ?"
    julian surpris "Non merci !"
    elen inquiet "Je veux pouvoir parler dans ma chambre sans me demander si Kami garde chaque mot. C'est tout."
    $ unlock_dossier_arg("p4_intimite")
    iris reflechit "Ce qui m'intéresse, c'est ce qu'elle détecte encore quand un brouilleur tourne. Le signal ? La consommation ? Une anomalie dans son propre réseau ?"
    ryn colere "C'est pas un examen sur Kami, Iris."
    iris colere "Non, c'est exactement le problème ! Si elle voit encore le brouilleur, on doit savoir ce qu'il cache vraiment."
    kael triste "Il cache assez pour qu'on ne voie pas qui est entré dans ma chambre."
    "Elias pose son gobelet vide."
    elias reflechit "Ouais. Si quelqu'un entre pendant que ça tourne, on fait quoi ? On attend sept jours ?"
    nyra raison "Elias, je comprends que tu veuilles qu'on puisse identifier quelqu'un qui entre dans une chambre. Mais on peut chercher une solution sans donner à Kami accès à tout ce qu'on fait chez nous."
    $ unlock_dossier_arg("p4_preuves")
    ryn colere "Et tu proposes quoi ? Qu'on laisse Kami fouiller nos chambres dès qu'il manque une chaussette ?"
    kael colere "Il ne manque pas une chaussette. On m'a pris la photo de ma sœur."
    $ unlock_dossier_arg("p4_voleur")
    sael mefiant "Ryn, arrête. Personne n'a dit que ce vol n'était pas grave."
    tomas raison "Même si le texte passe, le délai d'accès reste de sept jours. Les images sont bloquées, pas détruites. Enfin... normalement."
    $ unlock_dossier_arg("p4_delai")
    julian taquin "Sept jours ? Mon prochain discours aura déjà été remplacé par deux autres."
    lysa blase "On peut commencer dès maintenant."
    noam reflexion "Et les couloirs ? Les brouilleurs bloquent aussi les images dehors ?"
    iris inquiet "Noam, pourquoi tu demandes ça ?"
    noam fatigue "Pour rien. Laissez tomber."
    lysa blase "Soit tu poses ta question, soit tu arrêtes de nous demander de la deviner."
    noam inquiet "J'ai dit laissez tomber."
    "Elle ne répond pas. Son regard reste posé sur moi un instant de trop."
    ryn colere "J'en ai marre de demander la permission pour fermer ma propre porte !"
    sael neutre "Moi aussi. Ça n'efface pas ce qui est arrivé à Kael."
    noam inquiet "Et si quelqu'un se sert déjà de ces appareils pour entrer dans nos chambres ?"
    mara stress "Noam..."
    noam colere "On en parle depuis des jours et on n'a toujours rien trouvé ! Pas une trace !"
    nyra raison "Noam, rien ne nous permet encore de dire que les brouilleurs ont servi à ça. J'aimerais qu'on ne parte pas de cette hypothèse pour décider du vote."
    "Nyra parle sans hausser le ton. Je l'entends quand même comme un reproche."


    call play_stat_dialogue("j12") from _call_play_stat_dialogue_11
    iris reflechit "Kael a déjà demandé les archives. On sait pourquoi elles sont bloquées."
    kael fatigue "Je sais surtout qu'on me demande d'attendre."
    noam reflexion "Et les couloirs, eux..."
    "Je m'interromps. Lysa me regarde."
    lysa reflechit "Quoi, les couloirs ?"
    noam fatigue "Rien. Continuez."
    lysa blase "Ouais. Encore rien."
    ryn colere "Je vote pour. Je vais pas demander à une caméra la permission d'aller pisser."
    mara taquin "Ça te ferait pas de mal de demander la permission avant certaines choses."
    ryn colere "QUOI, ENCORE ?!"
    call kd_vn_reaction("ryn", "colere", "#ff9c55")
    sael determine "On peut vouloir garder les brouilleurs et admettre qu'ils ont peut-être servi à quelqu'un. Les deux sont vrais."
    elias reflechit "Voilà. C'est ça que j'essayais de dire."
    iris taquin "En beaucoup moins clair."
    elias fatigue "Je sais."
    "Les voix se recouvrent. Chacun défend sa chambre, sa peur, son vol. Personne ne parle de la même chose."
    noam inquiet "Et si quelqu'un se sert des brouilleurs pour nous faire du mal ?"
    "La question m'échappe plus sèchement que je ne le voudrais."
    julian inquiet "Alors on cherche qui. On ne rend pas nos chambres à Kami parce que l'un de nous pourrait mal agir."
    noam reflechit "Et si c'est déjà arrivé ?"
    iris inquiet "Noam..."
    kael triste "Quelqu'un est déjà entré. Ma photo a disparu."
    mara stress "Et le dessin de Juliette aussi."
    lysa reflechit "Personne n'a encore prouvé que les brouilleurs avaient servi à ces vols."
    "Elle dit ça en me regardant. Je détourne les yeux."
    nyra raison "On va continuer à chercher vos affaires, tous les deux. Mais je refuse qu'on décide que les brouilleurs sont responsables simplement parce qu'on n'a rien trouvé d'autre."
    "Elle a raison. C'est précisément ce qui m'énerve."
    jump _12_0_1_1_DEBAT_VOTE

    # Durée : 3m40 + choix statistique


label _12_0_1_1_DEBAT_VOTE:
    $ hideGroup()
    play sound sfx_announce
    stop music fadeout 0.5
    scene bg_diffusion_champagne at adaptive_fullscreen with fade
    show screen kami_broadcast_ui
    play music "music/bgm_system_override.mp3" fadein 0.8
    kami "STOP. Stop, stop, stop. Douze personnes qui parlent de liberté en même temps, c'est exactement le contraire de la liberté."
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Vous tournez en rond. Alors je vous prête un arbitre. Neutre. Impartial. Programmé par mes soins, évidemment."
    scene bg_diffusion_fier at adaptive_fullscreen with dissolve
    kami "Je vous présente {k}PARADOX{/k}. Il défend la liberté ET la sécurité. Il n'a aucun avis. Il a juste toutes vos contradictions."
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Et comme Noam a tellement de choses à nous dire aujourd'hui, c'est lui qui va l'affronter."
    $ bc_show("noam", "surpris")
    noam surpris "Pourquoi moi ?"
    $ bc_hide()
    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    kami "Parce que tu es le seul ici à ne pas savoir ce que tu penses. Les autres regarderont. Et jugeront. Ils adorent ça."
    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    kami "Trois manches. À la fin, PARADOX dira de quel côté tu penches. Il ne ment jamais. Il te ressemble beaucoup trop pour ça."
    hide screen kami_broadcast_ui
    stop music fadeout 0.8
    scene bg_conclave at adaptive_fullscreen with dissolve
    play music "music/bgm_fatal_assembly.mp3" fadein 1.0
    $ showGroup([
        ("elias", "fatigue", -0.11), ("mara", "stress", 0.01),
        ("noam", "fatigue", 0.13), ("lysa", "inquiet", 0.25),
        ("julian", "hesitation", 0.37), ("iris", "inquiet", 0.49),
        ("tomas", "raison", 0.60), ("elen", "inquiet", 0.72),
        ("kael", "calme", 0.84), ("nyra", "raison", 0.96),
        ("ryn", "colere", 1.08), ("sael", "mefiant", 1.20),
    ])
    "Le centre de la table s'allume. Un hexagone se déplie au-dessus de nous, moitié cyan, moitié ambre. Au milieu, un œil s'ouvre."
    ryn colere "Super. Un juge avec un œil géant. Elle cherche même plus à être subtile."
    julian taquin "Je trouve la mise en scène plutôt réussie, moi."
    lysa blase "Noam. Si t'as pas envie, dis-le."
    noam fatigue "Elle va pas me laisser le choix."
    lysa reflechit "Ouais. Mais t'as le droit de le dire."
    "Je pose les mains sur la console. Elle est tiède, comme si quelqu'un venait de la quitter."
    call j12_paradox_begin from _call_j12_paradox_begin
    call j12_paradox_phase1 from _call_j12_paradox_phase1
    $ j12011_p1 = _return

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([
        ("elias", "fatigue", -0.11), ("mara", "stress", 0.01),
        ("noam", "fatigue", 0.13), ("lysa", "inquiet", 0.25),
        ("julian", "hesitation", 0.37), ("iris", "inquiet", 0.49),
        ("tomas", "raison", 0.60), ("elen", "inquiet", 0.72),
        ("kael", "calme", 0.84), ("nyra", "raison", 0.96),
        ("ryn", "colere", 1.08), ("sael", "mefiant", 1.20),
    ])
    "L'œil se fissure sur toute sa hauteur. Il continue quand même à me regarder."
    if j12011_p1["sec"] > j12011_p1["lib"] + 1:
        ryn colere "T'as gardé tous les arguments sécurité. Évidemment."
        kael calme "Il a gardé le mien aussi. Celui sur la photo."
        ryn colere "C'était pas une attaque contre toi, Kael."
        kael fatigue "Je sais. Mais c'était quand même ma sœur."
    elif j12011_p1["lib"] > j12011_p1["sec"] + 1:
        ryn rire "Ha ! Enfin quelqu'un qui comprend."
        kael triste "Tu as rejeté « une photo a disparu ». Elle a pas disparu toute seule, Noam."
        noam hesitation "C'était pas contre toi."
        kael fatigue "Ouais. Ça l'est jamais."
    else:
        mara taquin "Il a tout pris. Les deux camps. Le genre de mec qui commande une pizza moitié-moitié."
        iris taquin "Ou le genre qui réfléchit avant de choisir."
        mara taquin "C'est ce que je dis. Il est chiant."
    if j12011_p1["clue"]:
        think "Un fragment du noyau tombe dans un dossier qui s'ouvre sur le côté de l'écran. Un indice."
    else:
        think "Trop lent. Le noyau a encaissé, mais il n'a rien lâché."

    "L'hexagone se replie. Deux grilles apparaissent à sa place."
    tomas inquiet "Une bataille navale ? Sérieusement ?"
    iris reflechit "Regarde sa grille. Il voit déjà tes bateaux."
    elias reflechit "Il triche, quoi."
    julian taquin "Il « dispose d'informations privilégiées ». C'est plus élégant."
    call j12_paradox_phase2 from _call_j12_paradox_phase2
    $ j12011_p2 = _return

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([
        ("elias", "fatigue", -0.11), ("mara", "stress", 0.01),
        ("noam", "fatigue", 0.13), ("lysa", "inquiet", 0.25),
        ("julian", "hesitation", 0.37), ("iris", "inquiet", 0.49),
        ("tomas", "raison", 0.60), ("elen", "inquiet", 0.72),
        ("kael", "calme", 0.84), ("nyra", "raison", 0.96),
        ("ryn", "colere", 1.08), ("sael", "mefiant", 1.20),
    ])
    if j12011_p2["uses"]["camera"] > 0:
        ryn colere "T'as allumé ses caméras pour gagner une partie de bataille navale ?!"
        noam desaccord "C'était un jeu, Ryn."
        elias fatigue "Ouais. Le jeu de Kami."
    elif j12011_p2["used"] == 0 and j12011_p2["win"]:
        iris sourire "Sans rien activer. Il voyait tout et t'as gagné quand même."
        noam fatigue "J'ai surtout eu de la chance."
        sael mefiant "Ou il voulait te montrer que c'était possible."
    elif j12011_p2["used"] == 0:
        tomas inquiet "Tu n'as rien activé. Il voyait tout, toi rien. C'était perdu d'avance."
        noam fatigue "Je sais."
        lysa reflechit "Tu savais, et t'as quand même refusé."
    else:
        mara taquin "Un petit tir par-ci, un petit déplacement par-là... Tu prends vite le pli."
        noam desaccord "J'avais pas trop le choix."
        lysa blase "C'est ce que tout le monde dit après."
    if not j12011_p2["win"]:
        think "Défaite. Le noyau ricane presque. Il garde son indice pour la dernière épreuve."

    "La table affiche un plan. Six salles, un corps au milieu de la cafétéria. Autour, cinq jetons avec nos visages."
    $ close_up("julian")
    julian surpris "Pourquoi mon visage est dans sa simulation de meurtre ?!"
    mara taquin "Parce que t'as une tête de suspect. Ça se voit depuis le premier jour."
    ryn colere "Et moi ? Je suis là aussi !"
    iris colere "C'est Kami. Elle met nos têtes partout pour qu'on se regarde de travers. Ça veut rien dire."
    think "Ou elle veut voir lequel je soupçonne en premier."
    call j12_paradox_phase3 from _call_j12_paradox_phase3
    $ j12011_p3 = _return

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([
        ("elias", "fatigue", -0.11), ("mara", "stress", 0.01),
        ("noam", "fatigue", 0.13), ("lysa", "inquiet", 0.25),
        ("julian", "hesitation", 0.37), ("iris", "inquiet", 0.49),
        ("tomas", "raison", 0.60), ("elen", "inquiet", 0.72),
        ("kael", "calme", 0.84), ("nyra", "raison", 0.96),
        ("ryn", "colere", 1.08), ("sael", "mefiant", 1.20),
    ])
    julian colere "Une ceinture ?! Je n'ai jamais porté de ceinture gravée de ma vie !"
    mara taquin "T'en as trois. Je les ai vues dans ta chambre."
    julian surpris "Qu'est-ce que tu faisais dans ma chambre ?!"
    mara taquin "Ah. Bonne question. On en parle après le vote ?"
    call reactions([("julian", "surpris"), ("ryn", "colere"), ("elen", "inquiet")]) from _call_kd_reactions_12_paradox
    call j12_paradox_verdict from _call_j12_paradox_verdict

    $ hideGroup()
    play sound sfx_announce
    stop music fadeout 0.5
    scene bg_diffusion_fier at adaptive_fullscreen with fade
    show screen kami_broadcast_ui
    play music "music/bgm_system_override.mp3" fadein 0.8
    if j12011_wire_result == "security":
        kami "SÉCURITÉ ! Noam veut garder mes yeux ouverts. Je suis touchée. Vraiment. Presque."
        scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
        kami "Bien sûr, ce n'était qu'un jeu. Ça ne compte pas. Mais vous l'avez tous vu, alors ça compte un peu quand même."
        scene bg_diffusion_zen at adaptive_fullscreen with dissolve
        kami "Ryn, respire. Ta porte est encore à toi. Pour l'instant."
    else:
        kami "LIBERTÉ. Noam préfère les portes fermées. Quelle surprise venant de quelqu'un qui ne dort plus."
        scene bg_diffusion_triste at adaptive_fullscreen with dissolve
        kami "Je ne le prends pas personnellement. Je ne prends jamais rien personnellement. C'est très reposant."
        scene bg_diffusion_zen at adaptive_fullscreen with dissolve
        kami "Gardez juste ce résultat en tête la prochaine fois que quelqu'un entrera dans une chambre. Ou dans un couloir."
    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    kami "Le vrai vote, maintenant. Débattez. Je ne regarde pas. Enfin... vous savez bien que si."
    hide screen kami_broadcast_ui
    stop music fadeout 0.8
    scene bg_conclave at adaptive_fullscreen with dissolve
    think "PARADOX a tranché. Moi, je ne sais toujours pas ce que j'ai vu dans ce couloir."
    jump _12_0_1_1_DEBAT_TRAITRE

    # Durée : 3m10 + trois phases du procès (≈ 12 min)


label _12_0_1_1_DEBAT_SECURITE:
    # Compatibilité des anciennes sauvegardes : les débats alternatifs
    # rejoignent désormais la confrontation commune.
    scene bg_conclave at adaptive_fullscreen with dissolve
    play music "music/bgm_fatal_assembly.mp3" fadein 1.5
    $ showGroup([
        ("noam", "fatigue", 0.18), ("kael", "calme", 0.42),
        ("mara", "stress", 0.66), ("nyra", "raison", 0.88),
    ])
    noam inquiet "Si on dit oui, les caméras serviront encore à quelque chose ?"
    kael triste "Pas pour ma chambre. Pas tout de suite."
    mara stress "Et si on dit non, ça veut dire que Kami pourra nous écouter quand elle veut."
    noam desaccord "Je sais ! C'est ça qui m'énerve."
    nyra raison "Je ne peux pas te promettre que tu retrouveras ton dessin si on vote contre. Et si on vote pour, je ne peux pas non plus te promettre que personne ne recommencera."
    noam fatigue "Super. On est bien avancés."
    "Mara ouvre la bouche, regarde Kael et renonce à sa plaisanterie."


    jump _12_0_1_1_DEBAT_TRAITRE

    # Durée : 0m35


label _12_0_1_1_DEBAT_LIBERTE:
    # Compatibilité des anciennes sauvegardes : conserver ce label.
    scene bg_conclave at adaptive_fullscreen with dissolve
    play music "music/bgm_fatal_assembly.mp3" fadein 1.5
    $ showGroup([
        ("noam", "fatigue", 0.18), ("ryn", "colere", 0.42),
        ("sael", "mefiant", 0.66), ("lysa", "inquiet", 0.88),
    ])
    ryn colere "J'ai pas signé pour que Kami me regarde dormir !"
    sael mefiant "Et les personnes à qui l'on a volé quelque chose, elles ont signé pour qu'on ne cherche jamais ?"
    ryn colere "J'ai pas dit ça."
    noam reflexion "Moi non plus, je sais plus où mettre la limite."
    lysa blase "Ça nous change des gens qui savent tout."
    "Ryn lui lance un regard noir. Elle ne baisse pas les yeux."


    jump _12_0_1_1_DEBAT_TRAITRE

    # Durée : 0m30


label _12_0_1_1_DEBAT_TRAITRE:
    play music "music/bgm_fatal_assembly.mp3" fadein 1.0
    $ showGroup([
        ("elias", "fatigue", -0.11), ("mara", "stress", 0.01),
        ("noam", "fatigue", 0.13), ("lysa", "inquiet", 0.25),
        ("julian", "hesitation", 0.37), ("iris", "inquiet", 0.49),
        ("tomas", "raison", 0.60), ("elen", "inquiet", 0.72),
        ("kael", "calme", 0.84), ("nyra", "raison", 0.96),
        ("ryn", "colere", 1.08), ("sael", "mefiant", 1.20),
    ])
    mara stress "Bon. On a retourné le problème dans tous les sens. On vote ?"
    tomas inquiet "Il reste deux précisions sur le texte. Peut-être trois."
    ryn colere "Sérieusement, Tomas ?!"
    tomas raison "Oui. Le texte ne dit pas clairement ce qu'on fait des dispositifs déjà installés."
    elias fatigue "Oh, non. On va refaire l'épisode des campements."
    elen inquiet "Ne dis pas ça..."
    julian taquin "Je propose un amendement interdisant l'expression « déclaration préalable »."
    iris desaccord "Julian, ferme-la une seconde."
    "Tout le monde repart en même temps. Elen se mord la lèvre. Elias s'enfonce dans son fauteuil. Kael serre sa tablette contre la table."
    think "Hier, ils étaient dans ma chambre. Aujourd'hui, je cherche lequel d'entre eux pourrait effacer une caméra."
    "Je croise le regard de Lysa. Elle a déjà compris que je n'écoute plus."
    lysa inquiet "Noam ?"
    noam fatigue "..."
    mara agace "De toute façon, on peut y passer trois jours, ça changera rien au..."
    noam colere "ARRÊTEZ !"
    with vpunch
    play sound sfx_metal_clank
    "Ma chaise heurte le sol derrière moi."
    elen inquiet "Noam ?"
    noam colere "Vous pouvez vous taire trente secondes ?!"
    ryn colere "C'est littéralement le sujet du vote !"
    noam colere "JE SAIS !"
    iris inquiet "Noam, assieds-toi."
    noam inquiet "Non. J'ai besoin de vous dire un truc."
    sael mefiant "Alors parle. Mais arrête de crier sur tout le monde."
    noam reflexion "Hier, j'ai consulté les caméras du couloir près de l'infirmerie. Le moment où j'ai cru voir quelqu'un."
    julian hesitation "Et ?"
    noam inquiet "Ils ont été supprimés."
    "Ryn inspire pour répondre. Tomas parle avant lui."
    tomas surpris "Supprimés ? Pas simplement indisponibles à cause du brouillage ?"
    noam colere "SUPPRIMÉS. Le terminal l'a affiché."
    kael inquiet "Tu es sûr de l'heure ?"
    noam desaccord "J'ai vérifié !"
    lysa reflechit "Et Kami t'a dit quoi ?"
    noam inquiet "Que ça venait d'un accès autorisé. Pas d'elle."
    "Nyra cesse enfin de prendre des notes."
    mara stress "Un accès autorisé à bord de la station ?"
    noam reflexion "Oui."
    elias reflechit "Attends. Un accès autorisé, ça peut être une console de maintenance. Y en a plusieurs qui..."
    noam colere "Tu crois que j'ai pas pensé à ça ?!"
    elias colere "JE DEMANDE !"
    "Il se raidit. Je viens de lui tomber dessus alors qu'il essaie seulement de comprendre."
    noam fatigue "Désolé."
    elias fatigue "Ouais."
    nyra raison "Attends. Un segment a réellement été supprimé, ça mérite qu'on s'en occupe. Mais on n'a toujours pas le nom de la personne qui l'a fait."
    noam inquiet "Je sais !"
    ryn colere "Alors pourquoi tu nous regardes comme si l'un de nous avait fait le coup ?"
    "Je regarde la table. Je n'ai pas de réponse qui ne les accuse pas."
    iris inquiet "Noam, tu as encore mal à la tête ?"
    noam colere "Arrête avec ça, Iris !"
    iris colere "Je te pose une question !"
    noam desespoir "Je sais même plus ce que j'ai vu ! Peut-être que y avait rien, peut-être que quelqu'un était vraiment là... et le seul truc qui pouvait me répondre a disparu !"
    elen inquiet "Mais on peut chercher ensemble..."
    call cutin("noam") from _call_kd_cutin_12_noam
    noam colere "Et si c'était justement quelqu'un ici qui l'avait effacé ?!"
    "Cette fois, personne ne répond."
    pause 0.6
    call reactions([("mara", "stress"), ("ryn", "colere"), ("julian", "inquiet")]) from _call_kd_reactions_12_accusation
    mara stress "Tu crois que c'est l'un de nous ?"
    noam peur "J'en sais rien. C'est ça le problème."
    ryn colere "C'est trop facile, ça. Tu balances un truc pareil et après tu sais pas ?"
    sael determine "Ryn, recule."
    ryn colere "Je suis assis !"
    sael mefiant "Alors reste-le."
    "Elen regarde autour de la table comme si quelqu'un allait lever la main."
    julian inquiet "Il faut vérifier les accès. Mais on ne va pas choisir un coupable parce que Kami t'a poussé jusque-là."
    noam colere "Tu crois que je m'amuse ?!"
    julian colere "NON ! Je crois que tu vas mal et qu'elle s'en sert ! Et là, tu lui facilites le travail !"
    "Julian se tait. Toute sa belle assurance a disparu."
    kael calme "Les images de ma chambre sont bloquées sept jours. Celles du couloir ont été supprimées. Ce sont deux choses différentes."
    noam fatigue "Je sais."
    kael colere "Alors arrête de tout mélanger. Moi aussi, je veux une réponse."
    $ close_up("lysa")
    lysa reflechit "Noam. Tu peux dire que t'as peur. T'as même de bonnes raisons."
    lysa inquiet "Mais si tu nous regardes tous comme des coupables, on va finir par te répondre comme si on l'était."
    noam fatigue "Je voulais juste savoir."
    nyra raison "Noam, donne-moi ce qu'on a de concret. Un segment effacé, un accès que Kami dit autorisé, aucun nom. Si tu veux qu'on retrouve quelqu'un, il faut partir de là."
    noam desaccord "Arrête avec tes listes, Nyra ! C'est de moi qu'on parle, là !"
    "Nyra serre la mâchoire, puis se tait."
    iris desaccord "Noam, ça suffit. Elle essaie de t'aider."
    noam colere "J'ai pas besoin que tout le monde m'aide !"
    "Ma voix se casse sur le dernier mot."
    elen fatigue "D'accord..."
    "Elen baisse les yeux. Ce matin, elle m'a proposé la moitié de son petit-déjeuner."
    ryn fatigue "On a encore un vote."
    tomas inquiet "Et... on doit toujours prendre une décision sur les brouilleurs."
    noam fatigue "Alors votez."
    iris inquiet "Noam..."
    noam desaccord "Je veux juste sortir."
    "Je pars avant que quelqu'un puisse répondre."
    jump _12_0_1_1_APRES_EXPLOSION

    # Durée : 3m25


label _12_0_1_1_APRES_EXPLOSION:
    stop music fadeout 1.0
    "Une chaise bouge derrière moi."
    elen inquiet "Je devrais peut-être..."
    sael neutre "Laisse-le respirer."
    "Je ne sais pas si elle a raison. Je suis juste soulagé que personne ne me rattrape."
    play sound sfx_door
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_65
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Je marche trop vite et dois m'appuyer contre le mur au premier croisement."
    think "J'ai parlé des images. Au moins, ça, je l'ai fait."
    think "Et j'ai accusé tout le monde de quelque chose que je ne peux pas prouver."
    noam fatigue "Merde..."
    "Elias m'a aidé avec la ventilation. Elen voulait partager son petit-déjeuner. Julian vient de m'engueuler parce qu'il pense que Kami me manipule."
    think "Et moi, je les ai tous mis dans la même case."
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_66
    scene bg_chambre at adaptive_fullscreen with dissolve
    $ current_period = "Soir"
    play music "music/bgm_calm_not_peace.mp3" fadein 2.0
    "La chambre est comme je l'ai laissée. Je reste une seconde dans l'entrée avant de refermer."
    noam fatigue "Quel abruti..."
    "Je m'assieds au bord du lit. Sur la tablette, l'heure du vote passe sans moi."
    think "Ils vont décider. Je ne sais même pas si j'ai encore le droit de leur en vouloir."
    "J'ouvre la messagerie. Le nom d'Elen est en haut. Je n'écris rien."
    "Je ne bouge pas."
    "Un frottement vient du conduit. Je lève les yeux d'un coup."
    pause 1.0
    "Le ventilateur accélère, puis reprend son rythme. Cette fois, je reconnais le bruit."
    noam fatigue "D'accord. Pas ce soir."
    "Je m'allonge sans retirer mes vêtements."
    think "Demain, je lui parle. Pour de vrai."
    "Je m'endors avant de pouvoir décider par quoi commencer."
    scene black with fade
    stop music fadeout 3.0
    call show_chapter_title("Fin du chapitre 4", "Chapitre 4 — Quelque chose ne tourne pas rond") from _call_show_chapter_title_18
    call end_day("13", sleeping=True) from _call_end_day_12_0_1_1
    # L'autre branche J13 n'a pas encore de scénario.
    if getattr(store, "j12011_wire_result", "security") != "security":
        call screen kd_route_vote_convergence
    jump _13_0_1_1_0_REVEIL_CHAMBRE

    # Durée : 1m35
    # Total estimé : 17m15 + exploration, choix statistique et procès PARADOX
