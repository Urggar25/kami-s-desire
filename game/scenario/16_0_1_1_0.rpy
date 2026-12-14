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
    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    $ kd_set_sensory("pain")
    window hide
    scene black
    play sound "audio/sfx_heartbeat.mp3" loop volume 0.65
    stop music fadeout .15
    scene bg_cg012 at adaptive_fullscreen, j16_wake_look
    with vpunch
    pause 1.8
    window show
    pause .25
    noam peur "Quoi ?!"
    "Je me redresse d'un coup et manque de tomber du lit. Je regarde de chaque côté de moi, puis vers la porte. Je suis dans ma chambre."
    noam inquiet "Mais... j'étais dans le couloir, là !"
    "Je venais d'ouvrir la porte de l'Observation. Je devais retrouver Kael. J'en suis certain, c'était il y a quelques secondes."
    $ j10_malaise_focus(0, 20, 0.30)
    noam colere "Aïe... Putain !"
    pause 0.45
    $ j10_malaise_focus(20, 0, 1.4)
    "J'appuie mes deux mains contre mes tempes. J'ai tellement mal que j'ai du mal à garder les yeux ouverts."
    $ cam_reset(t=0.0)
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Mes chaussures sont au pied du lit. J'ai encore mes vêtements de la veille. Je regarde la porte, puis mon lit. Comment je suis arrivé là ?"
    noam inquiet "Kael ?"
    "Personne ne répond. Je reste assis au bord du lit, incapable de décider si je dois me lever ou attendre que ça passe."
    stop sound fadeout 0.8
    stop sound fadeout .15
    play sound "audio/sfx_announce.mp3"
    show screen kami_broadcast_ui
    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    kami "Bonjour, mes chers représentants ! Bienvenue dans votre seizième journée au Conclave !"
    $ bc_show("noam", "peur", reaction="shock")
    noam peur "Seizième ?!"
    $ bc_hide()
    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)
    kami "Pas de vote aujourd'hui ! Vous avez donc tout le loisir de profiter des merveilleux équipements mis à votre disposition."
    kami "Et, si possible, de faire un peu moins de bruit dans les couloirs qu'hier. Bonne journée !"
    hide screen kami_broadcast_ui
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_anxiety fadein 2 fadeout 0.6 volume 0.8 if_changed
    "Je saisis ma tablette et vérifie la date. Jour seize. Je regarde la date une deuxième fois."
    noam inquiet "Non... Attends, c'est pas possible."
    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.54,.55,1.0,1.045,1.8) with dissolve
    "Je cherche la conversation avec Kael. Il m'avait envoyé un message juste avant que je parte le retrouver."
    $ j15_restore_kael_history()
    call messenger_review("kael", "kael", "Relire les messages de Kael") from _call_j16_messenger_review
    scene bg_chambre at adaptive_fullscreen with dissolve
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
    scene couloir_dortoir at adaptive_fullscreen, kd_sensory_drift(.45,1.3)
    "Je dois m'appuyer contre le mur dès que je sors de ma chambre. Je reste un moment comme ça, le temps que le couloir arrête de tourner."
    scene couloir_dortoir at adaptive_fullscreen
    $ cam_reset(t=0.0)
    $ kd_set_sensory()
    call CORRIDOR_NAVIGATION("dortoir") from _call_j16_nav_cafeteria
    $ current_scene_active = None
    jump _16_0_1_1_CAFETERIA_TENSION_ARRIVEE

label KD_ROUTE_J16_JULIAN_WALK:
    $ succes_ch5_encounter("j16_julian")
    $ unlock_succes("succes036")
    $ j16_julian_seen = True
    scene couloir_dortoir at adaptive_fullscreen
    $ showGroup([("julian", "sourire", 0.65), ("noam", "fatigue", 0.30)])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("julian", "noam", duration=.32)
    julian sourire "Ah, Noam ! Je savais bien que tu finirais par sortir de ta chambre."
    "Je retire ma main du mur. J'ai à peine le temps de faire un pas que je dois m'y appuyer de nouveau."
    $ kd_direct.profile("intimate")
    $ kd_direct.shot("medium", "julian", hold=0)
    $ kd_listen("julian", "noam", "hesitate")
    julian inquiet "Oh. Attends, t'as vraiment l'air mal. Tu veux que je t'emmène à l'infirmerie ?"
    noam fatigue "Non, non. C'est juste ma tête."
    julian sourire "Allons, je ne vais tout de même pas abandonner un homme en détresse au milieu d'un couloir. Allez, prends mon bras."
    $ kd_direct.two_shot("julian", "noam", duration=.32)
    noam agace "Julian, j'arrive à marcher."
    julian "Tu viens de te tenir au mur deux fois en dix secondes."
    $ kd_direct.shot("medium", "noam", hold=0)
    noam fatigue "Je vais à la cafétéria. Laisse-moi y aller, s'il te plaît."
    julian hesitation "Bon... comme tu veux. Mais si tu tombes, je vais être obligé de te porter et franchement, ça m'arrange pas."
    $ kd_direct.leave("julian", fast=True)
    $ kd_direct.end()
    "Il me laisse passer. Je garde une main près du mur."
    $ hideGroup()
    return

label _16_0_1_1_CAFETERIA_TENSION_ARRIVEE:
    scene bg_cafeteria at adaptive_fullscreen
    play music audio.music_suspicion fadein 2.0 fadeout 0.6 volume 1.0 if_changed
    "Je repère Elias près du buffet et plusieurs personnes autour d'une table. Je cherche Kael, mais je ne le vois nulle part."
    $ showGroup([("mara", "agace"), ("ryn", "fatigue"), ("iris", "neutre"), ("lysa", "blase"), ("elen", "joie"), ("nyra", "neutre"), ("elias", "neutre"), ("noam", "fatigue")])





    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("iris", "elias", duration=.32)
    iris agace "Mais goûte ! C'est dégueulasse, même en mettant du sucre."
    elias fatigue "Bah oui, ça a un goût de flotte."
    "Elias tend pourtant la main vers la tasse d'Iris."
    elias "Tu vas la finir ? Il ne faudrait pas le jeter."
    iris surpris "T'es sérieux ? Tiens, prends-la."
    $ kd_direct.two_shot("mara", "ryn", duration=.32)
    "Mara m'aperçoit. Elle se penche vers Ryn et lui dit quelque chose que j'entends à peine."
    mara mefiant "{size=-10}Il a fini par sortir, lui.{/size}"
    ryn fatigue "{size=-10}Laisse tomber.{/size}"
    $ kd_direct.shot("medium", "elen", hold=0)
    elen joie "Salut Noam ! Tu veux du café ?"
    noam fatigue "Ouais, merci. Kael est pas venu ?"
    $ kd_direct.leave("ryn", fast=True)
    "Ryn repousse sa chaise et va déposer son assiette. Mara continue de manger sans me répondre."
    $ kd_direct.shot("isolate", "noam", hold=0)
    "Je prends une tasse et m'assois au bout de la table. La place à côté de moi reste libre."
    $ kd_direct.two_shot("noam", "iris", duration=.32)
    iris inquiet "Tu prends pas de sucre aujourd'hui ?"
    noam hesitation "Ah... Si. J'ai oublié."
    iris inquiet "Tu veux que je regarde ?"
    noam fatigue "C'est bon, j'ai juste mal à la tête."
    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa blase "Laisse-le, Iris."
    $ kd_direct.two_shot("mara", "elen", duration=.32)
    "Je cherche le sucre, mais il est devant Mara. Elle le pousse vers Elen sans me regarder."
    elen inquiet "Euh, tiens Noam."
    noam "Merci."
    $ kd_direct.enter("ryn", "agace", .12, fast=True)
    "J'entends Ryn revenir derrière moi."
    ryn agace "{size=-10}Et après ça revient comme si de rien n'était...{/size}"
    $ kd_direct.two_shot("noam", "ryn", duration=.32)
    noam agace "Tu parles de moi ?"
    $ kd_direct.two_shot("mara", "noam", duration=.32)
    mara agace "T'as décidé hier que t'avais mieux à faire que voter avec nous. Fais ce que tu veux, maintenant."
    $ kd_direct.two_shot("iris", "mara", duration=.32)
    iris colere "Mara, il vient d'arriver."
    mara "Bah oui, aujourd'hui il a trouvé le temps."
    $ kd_direct.shot("close", "noam", hold=0)
    "Je laisse ma tasse sur la table. J'ai envie de lui répondre, mais j'ai tellement mal au crâne que je renonce."
    noam fatigue "Je cherche Kael. Quelqu'un l'a vu ?"
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra reflexion "Je l'ai croisé tôt dans les dortoirs. Il m'a demandé si les caméras fonctionnaient et qui pouvait consulter les enregistrements. Il ne voulait pas que je l'aide."
    noam inquiet "Il t'a dit pourquoi ?"
    nyra "Non. Il a fermé sa porte. Je ne vais pas la forcer."
    $ kd_direct.end()
    call play_stat_dialogue("j16") from _call_play_stat_dialogue_15
    $ cam_reset(t=0.0)
    "J'essaie de me rappeler ce que j'ai fait après avoir ouvert la porte de l'Observation. Une douleur remonte derrière mes yeux."
    $ j10_malaise_focus(0, 14, 0.30)
    pause 0.35
    $ j10_malaise_focus(14, 0, 0.9)
    pause .35
    $ cam_reset(t=0.0)
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.shot("reaction", "elen", hold=0)
    elen inquiet "Noam ?"
    $ kd_direct.shot("medium", "noam", hold=0)
    noam fatigue "Ça va... Désolé."
    "Nyra regarde sa tablette et se lève."
    $ kd_direct.two_shot("nyra", "noam", duration=.32)
    nyra raison "Je vais au stockage. Goumi me donne des quantités qui ne correspondent pas à mes relevés. Noam, si tu as deux minutes, viens. J'aimerais que quelqu'un vérifie les chiffres avec moi."
    noam hesitation "Maintenant ?"
    nyra "Quand tu veux, mais avant midi. Je serai là-bas."
    $ kd_direct.leave("nyra", fast=True)
    $ kd_direct.end()
    "Elle récupère sa tasse. Je bois une dernière gorgée et me lève à mon tour."
    $ hideGroup()
    $ current_scene_active = "_16_ROUTE_STOCKAGE"
    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_j16_exit_cafe
    call CORRIDOR_NAVIGATION("cafeteria") from _call_j16_nav_stockage
    $ current_scene_active = None
    call KD_EXTRA_J16_NYRA from _call_kd_extra_j16_nyra
    $ succes_ch5_encounter("j16_nyra")
    "J'ai encore mal à la tête. Je vais rentrer dans ma chambre et m'allonger un peu. Je chercherai Kael plus tard."
    $ current_scene_active = "_16_ROUTE_KAEL"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_sas") from _call_j16_exit_stockage
    call CORRIDOR_NAVIGATION("sas") from _call_j16_nav_kael
    $ current_scene_active = None
    jump _16_0_1_1_CORRIDOR_KAEL

label _16_0_1_1_CORRIDOR_KAEL:
    scene couloir_dortoir at adaptive_fullscreen
    play music audio.music_suspicion fadein 1.3 fadeout 0.6 volume 0.75 if_changed
    kael fatigue "Noam ?"
    $ showGroup([("noam", "inquiet", 0.30), ("kael", "fatigue", 0.62)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "kael", duration=.32)
    noam inquiet "Ah putain, enfin ! Dis-moi, je suis rentré à quelle heure hier ?"
    kael inquietude "Comment je suis censé savoir ça ? T'es pas rentré avec moi."
    noam inquiet "Je sais pas. J'espérais que tu m'avais accompagné ou que tu m'avais vu rentrer. Ça fait depuis ce matin que j'essaie de comprendre."
    $ kd_direct.shot("medium", "kael", hold=0)
    kael fatigue "Attends, t'as bu quelque chose hier ? T'as fait un malaise ?"
    noam agace "J'en sais rien, justement !"
    $ kd_direct.shot("close", "noam", hold=0)
    noam fatigue "Je me suis réveillé ce matin et je te jure que j'ai aucun souvenir d'hier après-midi. Je me souviens d'avoir ouvert la porte de l'Observation et après... rien."
    "Kael me dévisage. Il ouvre la bouche, puis regarde sa tablette."
    $ kd_direct.shot("reaction", "kael", hold=0)
    kael reflexion "Attends... Ça aurait un rapport avec ça ?"
    noam inquiet "Avec quoi ?"
    kael fatigue "Non, attends. Quand tu dis rien, tu parles de notre discussion ou de toute l'après-midi ?"
    $ kd_direct.two_shot("noam", "kael", duration=.32)
    noam inquiet "Je me rappelle la dispute devant la cafétéria. J'ai reçu ton message et je suis parti te rejoindre. Je me rappelle même avoir posé la main sur la porte. Après, je me réveille dans mon lit."
    kael reflexion "Et tu n'as pas retrouvé un message de toi, une note, n'importe quoi sur ta tablette ?"
    noam fatigue "J'ai tout relu. Le dernier truc que j'ai reçu, c'est toi qui me demandais pourquoi j'étais en retard."
    "Kael regarde de nouveau sa tablette, puis la range."
    $ kd_direct.shot("close", "kael", hold=0)
    kael inquietude "C'est vraiment pas normal, Noam."
    noam agace "Merci, j'avais remarqué."
    $ kd_direct.profile("confrontation")
    $ kd_direct.shot("medium", "noam", hold=0)
    play music kd_ost("music_anger", "music_suspicion") fadein 0.8 fadeout 0.6 volume 0.85 if_changed
    noam colere "Mais oui ! Dis-moi ce qu'on a fait ! On a regardé les caméras ?"
    kael inquietude "Les enregistrements ne sont plus accessibles. J'ai essayé de les rouvrir ce matin."
    noam surpris "Et ce qu'il y avait dessus ?"
    $ kd_direct.two_shot("noam", "kael", duration=.32)
    kael fatigue "Je vais pas te raconter ça ici."
    noam agace "Alors on va dans ma chambre. La caméra est cachée. Enfin, tu sais très bien pourquoi."
    kael "Non, et elle entend quand même. C'est pas ça, le problème."
    noam colere "Mais quel est le problème, alors ? Je t'ai fait quelque chose hier ? On s'est engueulés ?"
    $ kd_direct.shot("medium", "kael", hold=0)
    kael inquietude "Non ! Pas quand j'étais avec toi, en tout cas. Je ne sais pas ce que t'as fait ensuite."
    noam "Bon, bah raconte-moi au moins ce moment-là. Même si c'est pas important."
    kael fatigue "Tu vas me demander de te le prouver, et j'ai plus rien à te montrer. J'ai besoin de vérifier un truc avant."
    noam inquiet "C'est à ce point-là ?"
    $ kd_direct.shot("reaction", "kael", hold=0)
    "Il ne répond pas. Il jette un coup d'œil vers le croisement."
    noam agace "Kael, je te demande pas de me trouver une explication. Je te demande ce que j'ai vu."
    $ kd_direct.shot("close", "noam", hold=0)
    $ kd_listen("noam", "kael", "hesitate")
    noam colere "Tu me dis qu'on a vu quelque chose, que les images ont disparu et maintenant tu refuses de m'expliquer ? Tu te rends compte de ce que tu me demandes ?!"
    kael fatigue "Arrête de crier, s'il te plaît."
    think "Il sait quelque chose. Pourquoi il veut pas me le dire ?"
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    call refutation_run("j16_kael_memory") from _call_refutation_j16_kael_memory
    if succes_ch5_kael_j15 and isinstance(_return, (tuple, list)) and _return[0] == "success":
        $ unlock_succes("succes035")
    call cutin("kael") from _call_kd_cutin_16_kael
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("medium", "kael", hold=0)
    kael colere "Le vote d'hier a été adopté ! Tu n'étais pas là, mais les accès ont changé. J'ai trouvé des trucs dans les Archives que je pouvais pas consulter avant. Ça ne prouve pas ce qui t'est arrivé, mais arrête de dire qu'on n'a aucune piste."
    noam surpris "Quoi ?"
    $ kd_direct.two_shot("kael", "noam", duration=.32)
    kael fatigue "Ton dossier médical. Va le lire. Je suis allé voir le mien ce matin et il y a une référence bizarre. Je veux savoir si tu as la même."
    noam inquiet "Pourquoi tu me parles d'un dossier médical ? Ça a un rapport avec ce qu'on a regardé hier ?"
    kael reflexion "Je ne sais pas. J'ai cherché le code dans les archives informatiques et je tombe sur rien. C'est peut-être une vieille référence, mais si tu l'as aussi, ça vaut le coup de chercher."
    noam fatigue "Tu pouvais pas commencer par ça ?"
    kael fatigue "Je pensais que tu te souvenais de la veille ! Je voulais justement te parler de ce que j'avais trouvé ce matin."
    $ kd_direct.shot("medium", "noam", hold=0)
    noam inquiet "Et si j'ai rien ?"
    kael "Alors on cherchera autre chose. Mais regarde avant de revenir me voir. Je veux pas te mettre une idée en tête et que tu te mettes à chercher uniquement ce qui m'arrange."
    noam "Tu sais que ça me rassure absolument pas, ce que tu racontes."
    kael fatigue "Moi non plus."
    $ kd_direct.two_shot("noam", "kael", duration=.32)
    noam fatigue "Kael... C'est toi qui m'as ramené dans ma chambre ?"
    $ kd_direct.shot("close", "kael", hold=0)
    kael "Non. Quand je suis parti de l'Observation, t'étais encore devant le terminal."
    noam inquiet "Et j'avais l'air normal quand tu m'as laissé ?"
    kael reflexion "T'étais encore en train de chercher dans les archives. Tu m'as même pas demandé de t'attendre."
    $ kd_direct.shot("reaction", "noam", hold=0)
    "J'essaie de me représenter la scène, mais je n'arrive pas à retrouver le moindre souvenir."
    noam fatigue "D'accord. Je vais aller voir."
    kael "Fais attention à toi, quand même."
    $ kd_direct.leave("kael", fast=True)
    $ kd_direct.end()
    "Il s'éloigne vers les chambres. Je le laisse partir, même si j'ai toujours envie de le rattraper."
    $ hideGroup()
    $ current_scene_active = "_16_ROUTE_ARCHIVES"
    $ cam_reset(t=0.0)
    $ kd_polish_reset()
    call CORRIDOR_NAVIGATION("dortoir") from _call_j16_nav_archives
    $ current_scene_active = None
    jump _16_0_1_1_ARCHIVES_SAEL_CLIFFHANGER


label _16_0_1_1_ARCHIVES_SAEL_CLIFFHANGER:

    $ current_period = "Après-midi"

    scene bg_archive at adaptive_fullscreen
    play music audio.music_mystery_01 fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    "Les Archives sont presque vides à cette heure-ci. Je croise seulement deux terminaux allumés au fond de la salle et personne devant les rayonnages principaux."
    scene archive2 at adaptive_fullscreen, kd_cg_frame(.5,.53,1.0,1.055,2.1) with dissolve
    "Je m'installe devant un écran et passe mon badge."

    play sound sfx_beep

    "Je dois fouiller quelques menus avant de trouver la partie médicale. Visiblement, l'accès semble récent."

    noam reflexion "Donc Kael disait vrai..."

    "Je sélectionne mon nom."
    "Le dossier est beaucoup plus banal que ce que j'imaginais. Groupe sanguin, allergies, examens à l'arrivée, anciennes blessures, passages à l'infirmerie... Je descends rapidement jusqu'aux dernières lignes."
    "Une référence que je ne connais pas apparaît entre deux entrées."

    stop music fadeout .5
    noam inquiet "M16... ?"

    pause .3
    "Je clique dessus. Rien ne s'ouvre. Pas de description ni de compte rendu. En revanche, deux dates figurent dans l'historique : jour dix et jour quinze."
    "Je vérifie la première. C'est le jour où j'ai fait mon malaise. Je ne me souviens pas d'avoir passé d'examen ce jour-là."
    "Je repense aux vitamines que Sael m'a données au douzième jour, avant le vote. J'ai commencé à perdre les pédales peu après, mais la première date du dossier est encore plus ancienne. Ça n'explique rien."

    noam desaccord "Évidemment."

    play sound "audio/sfx_beep.mp3" volume .18
    "J'essaie une recherche interne. Aucun résultat. Une seconde. Toujours rien."
    play sound "audio/sfx_paper.mp3" volume .35
    "Un bruit de pages qu'on tourne me fait lever la tête. Cette fois, ce n'est pas un terminal. Quelqu'un fouille réellement dans les rayonnages derrière moi."

    noam inquiet "Tomas ? C'est toi ?"

    sael neutre "Non, désolée de te décevoir."

    scene bg_archive at adaptive_fullscreen with dissolve
    "Sael apparaît au bout de l'allée avec trois ouvrages coincés sous le bras. Elle pose le premier sur une table, l'ouvre presque au milieu et recommence à parcourir l'index."

    $ showGroup([
        ("noam", "inquiet", 0.30),
        ("sael", "reflechit", 0.64),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "sael", duration=.32)
    play music audio.music_mystery_02 fadein 1.5 fadeout 0.6 volume 0.75 if_changed

    noam surpris "Tu comptes lire tout ça aujourd'hui ?"
    sael reflechit "J'espère bien que non. J'en ai déjà parcouru deux autres et je commence à en avoir marre."
    noam "Tu cherches quoi ?"
    "Elle garde un doigt entre deux pages."
    $ kd_direct.shot("close", "sael", hold=0)
    sael "Une référence. M16."
    "Je tourne la tête vers le terminal."
    $ kd_direct.shot("reaction", "noam", hold=0)
    noam inquiet "Attends, M16 ?! C'est dans ton dossier aussi ?"
    sael mefiant "Aussi ? Montre-moi."
    "Je lui fais une place devant l'écran."
    $ kd_direct.two_shot("sael", "noam", duration=.32)
    sael reflechit "Ah oui, c'est exactement la même chose. Par contre, je n'ai pas deux dates dans le mien."
    noam "Tu sais depuis quand on a accès à tout ça ?"
    sael raison "Ce matin, j'ai cherché une ancienne fiche de soins. Le menu était nouveau, alors j'ai regardé mon dossier. J'ai essayé de retrouver cette référence sur les terminaux, puis j'ai demandé à Goumi s'il connaissait le code."
    noam "Et ?"
    sael agace "Il m'a expliqué comment prendre rendez-vous à l'infirmerie. Je lui ai posé la question trois fois, de trois façons différentes."
    noam fatigue "Ah, super."
    sael "Du coup j'ai pris quelques bouquins à l'infirmerie. Il y a des listes de protocoles à la fin, mais elles ne sont même pas classées dans le même ordre d'un livre à l'autre."
    play sound "audio/sfx_paper.mp3" volume .30
    "Elle me tend le plus épais des ouvrages."
    sael neutre "Tiens, regarde dans celui-là. Moi je termine le mien."
    noam inquiet "Kael m'a envoyé ici. Il a trouvé un truc étrange dans son dossier ce matin."
    sael reflechit "M16 ?"
    noam "Il ne m'a pas donné la référence. Il voulait que je regarde par moi-même."
    sael mefiant "Donc on ne sait pas si c'est la même chose. Tu lui demanderas quand tu le reverras."
    noam "Ouais."
    $ kd_direct.shot("medium", "noam", hold=0)
    "J'ouvre le livre. Les premières pages sont couvertes de codes qui ne me disent rien."
    noam fatigue "Il y en a combien, là ?"
    sael "Beaucoup. Cherche les M, pas besoin de tout lire."
    noam "Je suis dans les M ! M04, M07... M52. Pourquoi ils passent de sept à cinquante-deux ?"
    $ kd_direct.shot("medium", "sael", hold=0)
    sael reflechit "Parce qu'ils les ont classés par spécialité. Regarde le sommaire plutôt."
    "Je retourne au début du livre. Sael continue de feuilleter le sien."
    $ kd_direct.two_shot("noam", "sael", duration=.32)
    noam inquiet "Ce qui me dérange, c'est la date. Le dix, j'ai fait un malaise. Et le quinze... J'ai un gros problème avec cette journée."
    sael mefiant "Tu veux dire quoi ?"
    noam hesitation "Je t'expliquerai. Déjà, j'aimerais savoir ce que c'est."
    "Elle me regarde un instant, puis reprend sa recherche."

    play sound "audio/sfx_paper.mp3" volume .25
    "Elle tourne encore quelques pages. Une première fois trop vite, puis elle revient en arrière."

    $ kd_direct.shot("reaction", "sael", hold=0)
    stop music fadeout .55
    sael reflechit "Oh ! Attends."

    "Son doigt reste posé sur une ligne."

    noam inquiet "Tu as trouvé ?"

    $ kd_direct.shot("close", "sael", hold=0)
    pause .3
    "Sael ne répond pas immédiatement. Elle relit le passage une deuxième fois, puis pousse le livre vers moi."
    "Au milieu d'une liste de procédures anciennes, une seule ligne correspond au code de mon dossier."

    $ unlock_gallery_image("bg_cg042")
    $ investigation_add("m16")
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()
    call kd_vn_cg_impact("#e4f0ff")
    scene bg_cg042 at adaptive_fullscreen with memory_rip
    $ cam_move(fx=0.50, fy=0.70, z=1.10, t=5.5)
    $ horror_music_slow(fadeout=0.35, fadein=0.75)

    "Je regarde la ligne. J'arrive pas à comprendre ce que je lis."
    "Je la relis à voix basse."

    noam inquiet "Qu'est-ce que ça veut dire ...?"

    play sound "audio/sfx_paper.mp3" volume .32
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
    $ kd_direct.begin("horror", auto=False)
    $ kd_direct.two_shot("noam", "sael", duration=.32)

    $ kd_direct.shot("medium", "noam", hold=0)
    noam inquiet "Accès mnésique... C'est la mémoire, non ?"
    $ kd_direct.shot("medium", "sael", hold=0)
    sael mefiant "Oui, mais le mot 'accès' ne dit pas ce qu'ils font. Il manque justement la partie qui devait l'expliquer."
    noam "Tu crois qu'ils ont arraché la page exprès ?"
    sael "Je ne vais pas te dire que quelqu'un l'a fait exprès sans savoir depuis quand elle manque. Il faudrait trouver un autre exemplaire."
    "Je retourne devant le terminal et lui montre les dates. La référence M16 est toujours affichée."
    $ kd_direct.two_shot("noam", "sael", duration=.32)
    noam inquiet "Le dix, c'est le jour de mon malaise. Et le quinze, c'était hier. Je me rappelle avoir ouvert la porte de l'Observation et... c'est tout. Après, je me suis réveillé ce matin dans mon lit."
    $ kd_direct.shot("reaction", "sael", hold=0)
    sael surpris "Attends. Tu as oublié toute l'après-midi ?"
    noam "Oui. Même le trajet pour rentrer. Kael me dit qu'on a parlé, mais je me souviens même pas de l'avoir vu."
    sael inquiet "Et tu avais bu ? Pris un médicament ?"
    $ kd_direct.shot("close", "noam", hold=0)
    noam agace "Non, pas avant d'y aller, en tout cas. C'est ça qui me fout la trouille : je peux même pas te dire ce que j'ai fait après."
    "Sael regarde les deux dates, puis revient au livre."
    $ kd_direct.shot("medium", "sael", hold=0)
    sael reflechit "Moi, je n'arrive pas à associer la date de mon dossier à quoi que ce soit. Mais si je l'ai oubliée..."
    noam inquiet "Tu penses qu'il y a un rapport ?"
    stop music fadeout .35
    $ kd_direct.shot("close", "sael", hold=0)
    "Elle relit le code à voix basse."
    sael peur "M16... Peut-être qu'on nous a trifouillé la mémoire ?!"

    $ kd_direct.end()
    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    $ hideGroup()
    scene black with dissolve

    pause 1.0

    call show_chapter_title("Fin du chapitre 5", "Chapitre 5 — Les apparences sont trompeuses") from _call_show_chapter_title_20
    call end_day("17") from _call_end_day_17
    jump _17_0_1_1_0_ANNONCE_KAMI
