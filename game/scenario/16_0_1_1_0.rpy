default j16_julian_seen = False

transform j16_wake_look:
    subpixel True
    zoom 1.24
    xalign 0.5 yalign 0.5
    blur 22
    ease 0.32 blur 8
    ease 0.42 xalign 0.05
    ease 0.60 xalign 0.95
    ease 0.38 xalign 0.5 blur 0

transform j16_headache_pulse:
    blur 0
    pause 1.25
    ease 0.48 blur 11
    ease 0.72 blur 2
    pause 0.65
    ease 0.45 blur 18
    ease 0.85 blur 0
    pause 2.8
    repeat

label _16_0_1_1_0_REVEIL_CHAMBRE:
    $ cafeteria_food_level = "low"
    $ current_period = "Matin"
    $ current_day = 16
    $ noam_has_juliette_drawing = False
    $ j16_julian_seen = False
    $ investigation_forget_j15()
    window hide
    scene black
    play sound "audio/sfx_heartbeat.mp3" loop volume 0.65
    play music "music/bgm_introspective_atmosphere.mp3" fadein 3.0
    scene bg_cg012 at adaptive_fullscreen, j16_wake_look
    with vpunch
    pause 1.8
    window show
    noam peur "Quoi ?!"
    "Je me redresse d'un coup et manque de tomber du lit. Je regarde de chaque côté de moi, puis vers la porte. Je suis dans ma chambre."
    noam inquiet "Mais... j'étais dans le couloir, là !"
    "Je venais d'ouvrir la porte de l'Observation. Je devais retrouver Kael. J'en suis certain, c'était il y a quelques secondes."
    $ j10_malaise_focus(0, 20, 0.30)
    noam colere "Aïe... Putain !"
    pause 0.45
    $ j10_malaise_focus(20, 0, 1.4)
    "J'appuie mes deux mains contre mes tempes. J'ai tellement mal que j'ai du mal à garder les yeux ouverts."
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Mes chaussures sont au pied du lit. J'ai encore mes vêtements de la veille. Je regarde la porte, puis mon lit. Comment je suis arrivé là ?"
    noam inquiet "Kael ?"
    "Personne ne répond. Je reste assis au bord du lit, incapable de décider si je dois me lever ou attendre que ça passe."
    stop sound fadeout 0.8
    play sound "audio/sfx_announce.mp3"
    show screen kami_broadcast_ui
    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    kami "Bonjour, mes chers représentants ! Bienvenue dans votre seizième journée au Conclave !"
    noam peur "Seizième ?!"
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Pas de vote aujourd'hui ! Vous avez donc tout le loisir de profiter des merveilleux équipements mis à votre disposition."
    kami "Et, si possible, de faire un peu moins de bruit dans les couloirs qu'hier. Bonne journée !"
    hide screen kami_broadcast_ui
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je saisis ma tablette et vérifie la date. Jour seize. Je regarde la date une deuxième fois."
    noam inquiet "Non... Attends, c'est pas possible."
    "Je cherche la conversation avec Kael. Il m'avait envoyé un message juste avant que je parte le retrouver."
    $ j15_restore_kael_history()
    call messenger_review("kael", "kael", "Relire les messages de Kael") from _call_j16_messenger_review
    "Le dernier message est bien celui d'hier. Rien après. J'ai beau remonter la conversation, je ne trouve rien qui m'aide à comprendre comment j'ai passé le reste de la journée."
    "Je voudrais rester au lit, mais si Kael est à la cafétéria, je pourrai enfin lui demander ce qu'on a fait."
    noam fatigue "Faut que je le trouve."
    jump _16_0_1_1_CAFETERIA_TENSION

label _16_0_1_1_CAFETERIA_TENSION:
    $ current_scene_active = "_16_ROUTE_CAFETERIA"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ free_time_active = False
    $ exploration_libre_active = False
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_j16_exit_bed
    scene couloir_dortoir at adaptive_fullscreen
    "Je dois m'appuyer contre le mur dès que je sors de ma chambre. Je reste un moment comme ça, le temps que le couloir arrête de tourner."
    call CORRIDOR_NAVIGATION("dortoir") from _call_j16_nav_cafeteria
    $ current_scene_active = None
    jump _16_0_1_1_CAFETERIA_TENSION_ARRIVEE

label KD_ROUTE_J16_JULIAN_WALK:
    $ j16_julian_seen = True
    scene couloir_dortoir at adaptive_fullscreen
    $ showGroup([("julian", "sourire", 0.65), ("noam", "fatigue", 0.30)])
    julian sourire "Ah, Noam ! Je savais bien que tu finirais par sortir de ta chambre."
    "Je retire ma main du mur. J'ai à peine le temps de faire un pas que je dois m'y appuyer de nouveau."
    julian inquiet "Oh. Attends, t'as vraiment l'air mal. Tu veux que je t'emmène à l'infirmerie ?"
    noam fatigue "Non, non. C'est juste ma tête."
    julian sourire "Allons, je ne vais tout de même pas abandonner un homme en détresse au milieu d'un couloir. Allez, prends mon bras."
    noam agace "Julian, j'arrive à marcher."
    julian "Tu viens de te tenir au mur deux fois en dix secondes."
    noam fatigue "Je vais à la cafétéria. Laisse-moi y aller, s'il te plaît."
    julian hesitation "Bon... comme tu veux. Mais si tu tombes, je vais être obligé de te porter et franchement, ça m'arrange pas."
    "Il me laisse passer. Je garde une main près du mur."
    $ hideGroup()
    return

label _16_0_1_1_CAFETERIA_TENSION_ARRIVEE:
    scene bg_cafeteria at adaptive_fullscreen
    play music "music/bgm_world_decline.mp3" fadein 2.0
    "Je repère Elias près du buffet et plusieurs personnes autour d'une table. Je cherche Kael, mais je ne le vois nulle part."
    $ showGroup([
        ("mara", "agace", 0.06), ("iris", "neutre", 0.20),
        ("lysa", "blase", 0.34), ("elen", "joie", 0.48),
        ("nyra", "neutre", 0.62), ("ryn", "fatigue", 0.76),
        ("elias", "neutre", 0.90),
    ])
    iris agace "Mais goûte ! C'est dégueulasse, même en mettant du sucre."
    elias fatigue "Bah oui, ça a un goût de flotte."
    "Elias tend pourtant la main vers la tasse d'Iris."
    elias "Tu vas la finir ? Il ne faudrait pas le jeter."
    iris surpris "T'es sérieux ? Tiens, prends-la."
    "Mara m'aperçoit. Elle se penche vers Ryn et lui dit quelque chose que j'entends à peine."
    mara mefiant "{size=-10}Il a fini par sortir, lui.{/size}"
    ryn fatigue "{size=-10}Laisse tomber.{/size}"
    elen joie "Salut Noam ! Tu veux du café ?"
    noam fatigue "Ouais, merci. Kael est pas venu ?"
    "Ryn repousse sa chaise et va déposer son assiette. Mara continue de manger sans me répondre."
    "Je prends une tasse et m'assois au bout de la table. La place à côté de moi reste libre."
    iris inquiet "Tu prends pas de sucre aujourd'hui ?"
    noam hesitation "Ah... Si. J'ai oublié."
    iris inquiet "T'as une sale tête. Tu veux que je regarde ?"
    noam fatigue "C'est bon, j'ai juste mal à la tête."
    lysa blase "Laisse-le, Iris."
    "Je cherche le sucre, mais il est devant Mara. Elle le pousse vers Elen sans me regarder."
    elen inquiet "Euh, tiens Noam."
    noam "Merci."
    "J'entends Ryn revenir derrière moi."
    ryn agace "{size=-10}Et après ça revient comme si de rien n'était...{/size}"
    noam agace "Tu parles de moi ?"
    mara agace "T'as décidé hier que t'avais mieux à faire que voter avec nous. Fais ce que tu veux, maintenant."
    iris colere "Mara, il vient d'arriver."
    mara "Bah oui, aujourd'hui il a trouvé le temps."
    "Je laisse ma tasse sur la table. J'ai envie de lui répondre, mais j'ai tellement mal au crâne que je renonce."
    noam fatigue "Je cherche Kael. Quelqu'un l'a vu ?"
    nyra reflexion "Je l'ai croisé tôt dans les dortoirs. Il m'a demandé si les caméras fonctionnaient et qui pouvait consulter les enregistrements. Il ne voulait pas que je l'aide."
    noam inquiet "Il t'a dit pourquoi ?"
    nyra "Non. Il a fermé sa porte. Je ne vais pas la forcer."
    call play_stat_dialogue("j16") from _call_play_stat_dialogue_15
    "J'essaie de me rappeler ce que j'ai fait après avoir ouvert la porte de l'Observation. Une douleur remonte derrière mes yeux."
    $ j10_malaise_focus(0, 14, 0.30)
    pause 0.35
    $ j10_malaise_focus(14, 0, 0.9)
    elen inquiet "Noam ?"
    noam fatigue "Ça va... Désolé."
    "Nyra regarde sa tablette et se lève."
    nyra raison "Je vais au stockage. Goumi me donne des quantités qui ne correspondent pas à mes relevés. Noam, si tu as deux minutes, viens. J'aimerais que quelqu'un vérifie les chiffres avec moi."
    noam hesitation "Maintenant ?"
    nyra "Quand tu veux, mais avant midi. Je serai là-bas."
    "Elle récupère sa tasse. Je bois une dernière gorgée et me lève à mon tour."
    $ hideGroup()
    $ current_scene_active = "_16_ROUTE_STOCKAGE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_j16_exit_cafe
    call CORRIDOR_NAVIGATION("cafeteria") from _call_j16_nav_stockage
    $ current_scene_active = None
    call KD_EXTRA_J16_NYRA from _call_kd_extra_j16_nyra
    "J'ai encore mal à la tête. Je vais rentrer dans ma chambre et m'allonger un peu. Je chercherai Kael plus tard."
    $ current_scene_active = "_16_ROUTE_KAEL"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_sas") from _call_j16_exit_stockage
    call CORRIDOR_NAVIGATION("sas") from _call_j16_nav_kael
    $ current_scene_active = None
    jump _16_0_1_1_CORRIDOR_KAEL

label _16_0_1_1_CORRIDOR_KAEL:
    scene couloir_dortoir at adaptive_fullscreen
    play music "music/bgm_fatal_assembly.mp3" fadein 1.5
    kael fatigue "Noam ?"
    $ showGroup([("noam", "inquiet", 0.30), ("kael", "fatigue", 0.62)])
    noam inquiet "Ah putain, enfin ! Dis-moi, je suis rentré à quelle heure hier ?"
    kael inquietude "Comment je suis censé savoir ça ? T'es pas rentré avec moi."
    noam inquiet "Je sais pas. J'espérais que tu m'avais accompagné ou que tu m'avais vu rentrer. Ça fait depuis ce matin que j'essaie de comprendre."
    kael fatigue "Attends, t'as bu quelque chose hier ? T'as fait un malaise ?"
    noam agace "J'en sais rien, justement !"
    noam fatigue "Je me suis réveillé ce matin et je te jure que j'ai aucun souvenir d'hier après-midi. Je me souviens d'avoir ouvert la porte de l'Observation et après... rien."
    "Kael me dévisage. Il ouvre la bouche, puis regarde sa tablette."
    kael reflexion "Attends... Ça aurait un rapport avec ça ?"
    noam inquiet "Avec quoi ?"
    kael fatigue "Non, attends. Quand tu dis rien, tu parles de notre discussion ou de toute l'après-midi ?"
    noam inquiet "Je me rappelle la dispute devant la cafétéria. J'ai reçu ton message et je suis parti te rejoindre. Je me rappelle même avoir posé la main sur la porte. Après, je me réveille dans mon lit."
    kael reflexion "Et tu n'as pas retrouvé un message de toi, une note, n'importe quoi sur ta tablette ?"
    noam fatigue "J'ai tout relu. Le dernier truc que j'ai reçu, c'est toi qui me demandais pourquoi j'étais en retard."
    "Kael regarde de nouveau sa tablette, puis la range."
    kael inquietude "C'est vraiment pas normal, Noam."
    noam agace "Merci, j'avais remarqué."
    noam colere "Mais oui ! Dis-moi ce qu'on a fait ! On a regardé les caméras ?"
    kael inquietude "Les enregistrements ne sont plus accessibles. J'ai essayé de les rouvrir ce matin."
    noam surpris "Et ce qu'il y avait dessus ?"
    kael fatigue "Je vais pas te raconter ça ici."
    noam agace "Alors on va dans ma chambre. La caméra est cachée. Enfin, tu sais très bien pourquoi."
    kael "Non, et elle entend quand même. C'est pas ça, le problème."
    noam colere "Mais quel est le problème, alors ? Je t'ai fait quelque chose hier ? On s'est engueulés ?"
    kael inquietude "Non ! Pas quand j'étais avec toi, en tout cas. Je ne sais pas ce que t'as fait ensuite."
    noam "Bon, bah raconte-moi au moins ce moment-là. Même si c'est pas important."
    kael fatigue "Tu vas me demander de te le prouver, et j'ai plus rien à te montrer. J'ai besoin de vérifier un truc avant."
    noam inquiet "C'est à ce point-là ?"
    "Il ne répond pas. Il jette un coup d'œil vers le croisement."
    noam agace "Kael, je te demande pas de me trouver une explication. Je te demande ce que j'ai vu."
    noam colere "Tu me dis qu'on a vu quelque chose, que les images ont disparu et maintenant tu refuses de m'expliquer ? Tu te rends compte de ce que tu me demandes ?!"
    kael fatigue "Arrête de crier, s'il te plaît."
    think "Il sait quelque chose. Pourquoi il veut pas me le dire ?"
    call refutation_run("j16_kael_memory") from _call_refutation_j16_kael_memory
    call cutin("kael") from _call_kd_cutin_16_kael
    kael colere "Le vote d'hier a été adopté ! Tu n'étais pas là, mais les accès ont changé. J'ai trouvé des trucs dans les Archives que je pouvais pas consulter avant. Ça ne prouve pas ce qui t'est arrivé, mais arrête de dire qu'on n'a aucune piste."
    noam surpris "Quoi ?"
    kael fatigue "Ton dossier médical. Va le lire. Je suis allé voir le mien ce matin et il y a une référence bizarre. Je veux savoir si tu as la même."
    noam inquiet "Pourquoi tu me parles d'un dossier médical ? Ça a un rapport avec ce qu'on a regardé hier ?"
    kael reflexion "Je ne sais pas. J'ai cherché le code dans les archives informatiques et je tombe sur rien. C'est peut-être une vieille référence, mais si tu l'as aussi, ça vaut le coup de chercher."
    noam fatigue "Tu pouvais pas commencer par ça ?"
    kael fatigue "Je pensais que tu te souvenais de la veille ! Je voulais justement te parler de ce que j'avais trouvé ce matin."
    noam inquiet "Et si j'ai rien ?"
    kael "Alors on cherchera autre chose. Mais regarde avant de revenir me voir. Je veux pas te mettre une idée en tête et que tu te mettes à chercher uniquement ce qui m'arrange."
    noam "Tu sais que ça me rassure absolument pas, ce que tu racontes."
    kael fatigue "Moi non plus."
    noam fatigue "Kael... C'est toi qui m'as ramené dans ma chambre ?"
    kael "Non. Quand je suis parti de l'Observation, t'étais encore devant le terminal."
    noam inquiet "Et j'avais l'air normal quand tu m'as laissé ?"
    kael reflexion "T'étais encore en train de chercher dans les archives. Tu m'as même pas demandé de t'attendre."
    "J'essaie de me représenter la scène, mais je n'arrive pas à retrouver le moindre souvenir."
    noam fatigue "D'accord. Je vais aller voir."
    kael "Fais attention à toi, quand même."
    "Il s'éloigne vers les chambres. Je le laisse partir, même si j'ai toujours envie de le rattraper."
    $ hideGroup()
    $ current_scene_active = "_16_ROUTE_ARCHIVES"
    call CORRIDOR_NAVIGATION("dortoir") from _call_j16_nav_archives
    $ current_scene_active = None
    jump _16_0_1_1_ARCHIVES_SAEL_CLIFFHANGER


label _16_0_1_1_ARCHIVES_SAEL_CLIFFHANGER:

    $ current_period = "Après-midi"

    scene bg_archive at adaptive_fullscreen
    play music "music/bgm_cold_metadata.mp3" fadein 2.0

    "Les Archives sont presque vides à cette heure-ci. Je croise seulement deux terminaux allumés au fond de la salle et personne devant les rayonnages principaux."
    "Je m'installe devant un écran et passe mon badge."

    play sound sfx_beep

    "Je dois fouiller quelques menus avant de trouver la partie médicale. Visiblement, l'accès semble récent."

    noam reflexion "Donc Kael disait vrai..."

    "Je sélectionne mon nom."
    "Le dossier est beaucoup plus banal que ce que j'imaginais. Groupe sanguin, allergies, examens à l'arrivée, anciennes blessures, passages à l'infirmerie... Je descends rapidement jusqu'aux dernières lignes."
    "Une référence que je ne connais pas apparaît entre deux entrées."

    noam inquiet "M16... ?"

    "Je clique dessus. Rien ne s'ouvre. Pas de description ni de compte rendu. En revanche, deux dates figurent dans l'historique : jour dix et jour quinze."
    "Je vérifie la première. C'est le jour où j'ai fait mon malaise. Je ne me souviens pas d'avoir passé d'examen ce jour-là."

    noam desaccord "Évidemment."

    "J'essaie une recherche interne. Aucun résultat. Une seconde. Toujours rien."
    "Un bruit de pages qu'on tourne me fait lever la tête. Cette fois, ce n'est pas un terminal. Quelqu'un fouille réellement dans les rayonnages derrière moi."

    noam inquiet "Tomas ? C'est toi ?"

    sael neutre "Non, désolée de te décevoir."

    "Sael apparaît au bout de l'allée avec trois ouvrages coincés sous le bras. Elle pose le premier sur une table, l'ouvre presque au milieu et recommence à parcourir l'index."

    $ showGroup([
        ("noam", "inquiet", 0.30),
        ("sael", "reflechit", 0.64),
    ])

    noam surpris "Tu comptes lire tout ça aujourd'hui ?"
    sael reflechit "J'espère bien que non. J'en ai déjà parcouru deux autres et je commence à en avoir marre."
    noam "Tu cherches quoi ?"
    "Elle garde un doigt entre deux pages."
    sael "Une référence. M16."
    "Je tourne la tête vers le terminal."
    noam inquiet "Attends, M16 ?! C'est dans ton dossier aussi ?"
    sael mefiant "Aussi ? Montre-moi."
    "Je lui fais une place devant l'écran."
    sael reflechit "Ah oui, c'est exactement la même chose. Par contre, je n'ai pas deux dates dans le mien."
    noam "Tu sais depuis quand on a accès à tout ça ?"
    sael raison "Ce matin, j'ai cherché une ancienne fiche de soins. Le menu était nouveau, alors j'ai regardé mon dossier. J'ai essayé de retrouver cette référence sur les terminaux, puis j'ai demandé à Goumi s'il connaissait le code."
    noam "Et ?"
    sael agace "Il m'a expliqué comment prendre rendez-vous à l'infirmerie. Je lui ai posé la question trois fois, de trois façons différentes."
    noam fatigue "Ah, super."
    sael "Du coup j'ai pris quelques bouquins à l'infirmerie. Il y a des listes de protocoles à la fin, mais elles ne sont même pas classées dans le même ordre d'un livre à l'autre."
    "Elle me tend le plus épais des ouvrages."
    sael neutre "Tiens, regarde dans celui-là. Moi je termine le mien."
    noam inquiet "Kael m'a envoyé ici. Il a trouvé un truc étrange dans son dossier ce matin."
    sael reflechit "M16 ?"
    noam "Il ne m'a pas donné la référence. Il voulait que je regarde par moi-même."
    sael mefiant "Donc on ne sait pas si c'est la même chose. Tu lui demanderas quand tu le reverras."
    noam "Ouais."
    "J'ouvre le livre. Les premières pages sont couvertes de codes qui ne me disent rien."
    noam fatigue "Il y en a combien, là ?"
    sael "Beaucoup. Cherche les M, pas besoin de tout lire."
    noam "Je suis dans les M ! M04, M07... M52. Pourquoi ils passent de sept à cinquante-deux ?"
    sael reflechit "Parce qu'ils les ont classés par spécialité. Regarde le sommaire plutôt."
    "Je retourne au début du livre. Sael continue de feuilleter le sien."
    noam inquiet "Ce qui me dérange, c'est la date. Le dix, j'ai fait un malaise. Et le quinze... J'ai un gros problème avec cette journée."
    sael mefiant "Tu veux dire quoi ?"
    noam hesitation "Je t'expliquerai. Déjà, j'aimerais savoir ce que c'est."
    "Elle me regarde un instant, puis reprend sa recherche."

    "Elle tourne encore quelques pages. Une première fois trop vite, puis elle revient en arrière."

    sael reflechit "Oh ! Attends."

    "Son doigt reste posé sur une ligne."

    noam inquiet "Tu as trouvé ?"

    "Sael ne répond pas immédiatement. Elle relit le passage une deuxième fois, puis pousse le livre vers moi."
    "Au milieu d'une liste de procédures anciennes, une seule ligne correspond au code de mon dossier."

    $ unlock_gallery_image("bg_cg042")
    $ investigation_add("m16")
    $ hideGroup()
    call kd_vn_cg_impact("#e4f0ff")
    scene bg_cg042 at adaptive_fullscreen with memory_rip
    $ cam_move(fx=0.50, fy=0.70, z=1.10, t=5.5)
    $ horror_music_slow(fadeout=0.35, fadein=0.75)

    "Je reste à la regarder quelques secondes sans comprendre ce que les mots viennent réellement de dire."
    "Ma voix est plus basse que je ne le voudrais. Je relis la ligne, puis encore une fois, comme si elle pouvait finir par changer."

    noam inquiet "Qu'est-ce que ça veut dire ...?"

    "Sael tourne la page. La suivante a été arrachée proprement au ras de la reliure."

    noam inquiet "C'est une blague ?"

    sael mefiant "Visiblement, on a le droit d'en savoir un peu, mais pas trop quand même..."

    "Je reprends le livre et vérifie moi-même, comme si elle pouvait avoir raté quelque chose. Il ne reste qu'un morceau de papier au niveau de la couture."

    $ cam_reset(t=0.25)
    scene bg_archive at adaptive_fullscreen with memory_rip
    $ showGroup([
        ("noam", "colere", 0.30),
        ("sael", "mefiant", 0.64),
    ])

    noam inquiet "Accès mnésique... C'est la mémoire, non ?"
    sael mefiant "Oui, mais le mot 'accès' ne dit pas ce qu'ils font. Il manque justement la partie qui devait l'expliquer."
    noam "Tu crois qu'ils ont arraché la page exprès ?"
    sael "Je ne vais pas te dire que quelqu'un l'a fait exprès sans savoir depuis quand elle manque. Il faudrait trouver un autre exemplaire."
    "Je retourne devant le terminal et lui montre les dates. La référence M16 est toujours affichée."
    noam inquiet "Le dix, c'est le jour de mon malaise. Et le quinze, c'était hier. Je me rappelle avoir ouvert la porte de l'Observation et... c'est tout. Après, je me suis réveillé ce matin dans mon lit."
    sael surpris "Attends. Tu as oublié toute l'après-midi ?"
    noam "Oui. Même le trajet pour rentrer. Kael me dit qu'on a parlé, mais je me souviens même pas de l'avoir vu."
    sael inquiet "Et tu avais bu ? Pris un médicament ?"
    noam agace "Non, pas avant d'y aller, en tout cas. C'est ça qui me fout la trouille : je peux même pas te dire ce que j'ai fait après."
    "Sael regarde les deux dates, puis revient au livre."
    sael reflechit "Moi, je n'arrive pas à associer la date de mon dossier à quoi que ce soit. Mais si je l'ai oubliée..."
    noam inquiet "Tu penses qu'il y a un rapport ?"
    "Elle relit le code à voix basse."
    sael peur "M16... Peut-être qu'on nous a trifouillé la mémoire ?!"

    $ hideGroup()
    scene black with dissolve

    pause 1.0

    call show_chapter_title("Fin du chapitre 5", "Chapitre 5 — Les apparences sont trompeuses") from _call_show_chapter_title_20
    call end_day("17") from _call_end_day_17
    jump _17_0_1_1_0_ANNONCE_KAMI
