label _18_0_1_1_0_REVEIL_CHAMBRE:

    $ cafeteria_food_level = "null"
    $ current_day = 18
    $ current_period = "Nuit"
    $ noam_has_juliette_drawing = False

    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    $ kd_set_light("night")
    scene bg_conduit_reseau at adaptive_fullscreen, haunted_background
    stop music fadeout .2
    $ danger_on()
    $ flashlight_on()

    # Mara est encore dans la chambre, hors du champ de vision.

    "Le bruit résonne encore quelque part dans le conduit."
    "Je garde ma main contre la paroi. J'ose plus bouger."

    noam peur "..."

    "Je tends l'oreille. Pendant quelques secondes, il n'y a plus rien. Seulement ma respiration, beaucoup trop forte dans cet espace étroit, et le léger grincement de la tôle sous mon poids."

    mara "Noam ?"

    "Sa voix me parvient depuis ma chambre, étouffée par plusieurs mètres de conduit."

    mara stress "Réponds-moi, bordel."

    noam inquiet "Je suis là."

    mara "Tu bouges pas. Je vais chercher Elias."

    noam "D'accord."

    mara "Et cette fois, tu fais exactement ce que je te dis."

    noam "Je bouge pas."


    $ hideGroup()
    play sound "audio/sfx_door.mp3" volume .18
    "J'entends ses pas s'éloigner dans ma chambre, puis la porte se refermer."
    "Le silence revient aussitôt."

    play sound "audio/sfx_breath.mp3" volume .24
    pause 1.0

    stop sound fadeout .4
    "Je regarde une dernière fois la treizième grille devant moi. Derrière, la pièce technique reste plongée dans l'obscurité. Rien ne bouge."
    "Ça devrait me rassurer. Ça ne marche pas."

    noam reflexion "Qu'est-ce que c'est que cet endroit... ?"

    "Je recule lentement jusqu'au croisement, puis je m'adosse comme je peux contre la paroi. Pour la première fois depuis que je suis entré ici, je regrette vraiment d'avoir démonté cette grille."

    "Les minutes passent beaucoup plus lentement que prévu. J'essaie de compter, puis j'abandonne rapidement. À force d'écouter chaque vibration, j'ai l'impression d'entendre du mouvement partout."

    noam hesitation "Mara... ?"

    "Aucune réponse."

    noam inquiet "Mara ?"

    "Toujours rien. Je regarde derrière moi, vers le chemin qui mène à ma chambre."

    think "Elle a peut-être juste mis du temps à le trouver."

    "Je vérifie une nouvelle fois la pièce derrière la grille. Rien n'a changé."

    pause 1.5

    mara "Noam ?"

    play sound "audio/sfx_thud.mp3" volume .24
    "Je sursaute si fort que mon coude frappe la paroi."

    noam surpris "Putain !"

    "Une lumière apparaît au loin. Mara rampe jusqu'au croisement."
    $ showP("mara", "rire", 0.72)
    mara rire "Eh bah, t'es vraiment à cran."
    $ danger_off()
    play music audio.music_mystery_01 fadein 1.8 fadeout 0.6 volume 0.45 if_changed

    noam colere "Tu pouvais prévenir avant de gueuler dans le conduit !"

    mara "J'ai appelé deux fois. C'est toi qui répondais pas."

    "Elle souffle en s'installant tant bien que mal à côté de moi."

    # Vue subjective : aucun sprite debout dans le conduit.




    mara agace "J'ai fait le tour. Pas d'Elias."

    noam inquiet "Il est pas dans sa chambre ?"

    mara "Non. Pas à la maintenance non plus. J'ai même regardé à la cafétéria et dans la salle de repos. Rien."

    noam reflexion "C'est bizarre."

    mara taquin "Ou alors monsieur a simplement décidé qu'il avait mieux à faire que venir sauver deux abrutis coincés dans un mur."

    "Je laisse échapper un souffle qui ressemble presque à un rire, mais mon regard revient immédiatement vers la treizième ouverture."

    mara mefiant "C'est là ?"

    noam "Ouais."

    $ hideP("mara")
    "Mara s'approche à son tour de la grille et éclaire la pièce."

    mara reflexion "..."

    noam "Tu vois quelque chose ?"

    mara "Des câbles. Des supports. Deux ou trois gros blocs au fond."

    noam "Et la trace au sol ?"

    mara "Ouais."

    "Elle bouge lentement sa lampe, puis soupire."

    mara agace "Bon. Ça nous avance pas beaucoup."

    noam "J'ai entendu quelque chose derrière moi."

    mara "Dans le conduit ?"

    noam "Oui. Et la trace dans la poussière était pas là quand je suis passé."

    "Mara tourne la tête vers le passage derrière nous."

    mara mefiant "T'es sûr ?"

    noam "Non."

    mara "Au moins t'es honnête."

    noam "Mais j'ai vraiment entendu quelque chose."

    mara stress "Alors on va éviter de rester plantés ici pendant trois heures."

    noam "Tu veux repartir ?"

    mara "Je veux surtout voir où on est avant de repartir. On a déjà fait la moitié du boulot."

    "Je la regarde, un peu surpris."

    noam "Il y a trente secondes tu voulais que je sorte de là."

    mara agace "Il y a trente secondes t'étais seul dans le noir à jouer au héros. Maintenant je suis là. Nuance."

    noam taquin "Ça change tout ?"

    mara rire "Évidemment. Je suis très rassurante comme présence."

    noam "C'est pas le premier mot qui me vient."

    mara "Continue et je te laisse ici."

    "Son ton est parfaitement normal. Ça suffit à faire retomber un peu la tension."

    "Je pointe la grille devant nous."

    noam "On regarde juste cette pièce. Après on revient chercher Elias quand il réapparaît."

    mara "Ça me va."

    jump _18_0_1_1_SALLE_ROBOTS


label _18_0_1_1_SALLE_ROBOTS:

    # Garder le conduit jusqu'au franchissement réel de la grille.
    # Vue subjective : aucun sprite debout dans le conduit.




    "La grille ressemble à celle de ma chambre. Je prends appui contre la paroi pour tirer sur les bords : les aimants résistent un instant."

    mara taquin "Regarde-moi ça. Une nuit dans les murs et monsieur devient déjà professionnel du cambriolage."

    noam "Tu veux le faire ?"

    mara "Non, non. Je critique beaucoup mieux quand quelqu'un d'autre travaille."

    play sound "audio/sfx_metal_clank.mp3" volume .33
    "La grille se détache d'un coup. Je la retiens avant qu'elle ne tombe. L'ouverture est juste assez large pour passer."

    noam "Je passe en premier."

    mara "Quelle galanterie."

    stop music fadeout .6
    "Je me glisse de l'autre côté et descends prudemment. Mes pieds rencontrent enfin un sol stable."
    $ hideGroup()
    scene bg_salle_goumi_cachee at adaptive_fullscreen with dissolve
    # Laisser le silence accompagner la première découverte.

    "La pièce est plus grande que je le pensais. Très basse par endroits, encombrée de câbles et de structures métalliques, elle ressemble moins à une salle normale qu'à un espace qu'on aurait construit entre deux autres zones du Conclave."

    noam surpris "Mara..."

    mara "Quoi ?"

    noam "Viens voir."

    "Elle passe à son tour, jure en accrochant sa manche, puis se redresse à côté de moi."
    # Mara vient d'entrer dans la salle, la CG révèle ce qu'elle voit.

    $ unlock_gallery_image("bg_cg046")
    $ hideGroup()
    # Pas de flash : la lampe reste la seule source de lumière.
    scene bg_cg046 at adaptive_fullscreen, kd_night_cg, kd_cg_frame(.50,.47,1.0,1.055,2.4) with dissolve

    $ investigation_add("salle_goumi")
    tuto "Fais glisser le décor pour regarder autour de toi. Clique sur les petits éclats lumineux pour examiner les éléments de la salle."
    $ cam_reset(t=0.0)
    call investigation_room_run from _call_investigation_room_j18
    stop sound fadeout .25
    $ investigation_add("batteries_retrouvees")
    $ investigation_add("goumi_demonte", notify=False)
    if investigation_has("materiel_technique_manquant"):
        $ _investigation_add_link("salle_goumi", "materiel_technique_manquant")
    $ investigation_add("mara_exploration", notify=False)
    if all(investigation_has(k) for k in ("traces_conduit", "conduits_chambres", "salle_goumi", "batteries_retrouvees", "goumi_demonte", "mara_exploration")):
        $ unlock_succes("succes040")

    play music audio.music_mystery_02 fadein 1.8 fadeout 0.6 volume 0.45 if_changed
    scene bg_salle_goumi_cachee at adaptive_fullscreen with dissolve
    $ showGroup([
        ("noam", "surpris", 0.34),
        ("mara", "mefiant", 0.66),
    ])
    # La salle permet de se tenir debout, contrairement au conduit.

    noam reflexion "Cette batterie ressemble à celles qu'Elias nous avait décrites."
    mara mefiant "Il en cherchait deux, non ?"
    noam "Oui. Je n'en vois qu'une qui corresponde."
    mara "On lui montrera où elle est. L'autre est toujours dans la nature, alors."
    "Je préfère laisser la batterie en place jusqu'à ce qu'Elias puisse la voir."
    $ hideGroup()
    "Je m'approche d'un autre conduit qui quitte la pièce sur le côté. Il est plus large que celui des dortoirs et descend légèrement avant de se diviser en plusieurs branches."

    noam reflexion "Ça continue."

    mara "Évidemment que ça continue. Pourquoi quelque chose serait simple ici ?"

    noam "On avait dit qu'on regardait juste la pièce."

    mara rire "Et techniquement, on regarde toujours la pièce. Juste... la sortie de la pièce."

    noam taquin "Belle mauvaise foi."

    mara "Merci. J'y travaille depuis des années."

    "Je m'accroupis près de l'ouverture."

    "Un léger courant d'air vient de l'intérieur. Plus loin, je distingue une lumière régulière qui passe à travers une autre grille."

    noam "Si ça rejoint vraiment le reste du Conclave, on peut peut-être comprendre le plan sans ramper trois kilomètres."

    mara "Voilà. Dix minutes. Et après on retourne se coucher comme des gens sains d'esprit."

    noam "Dix minutes."

    "Je passe à nouveau dans le conduit. Mara me suit sans discuter."

    $ cam_reset(t=0.0)
    jump _18_0_1_1_RESEAU_CONCLAVE


label _18_0_1_1_RESEAU_CONCLAVE:

    $ current_period = "Matin"
    $ kd_set_light("night")
    scene bg_conduit_reseau at adaptive_fullscreen, haunted_background with dissolve
    play music audio.music_mystery_01 fadein 1.5 fadeout 0.6 volume 0.5 if_changed
    $ flashlight_on()

    # Vue subjective : aucun sprite debout dans le conduit.




    "Cette partie du réseau est beaucoup plus confortable. Je peux avancer à quatre pattes sans me cogner constamment les épaules contre les parois."

    "Après quelques mètres, le conduit se sépare. Une branche remonte vers les dortoirs. Une autre continue droit devant."

    mara "On est où, là ?"

    noam reflexion "Si ma chambre est derrière nous... probablement entre les dortoirs et la cafétéria."

    mara "Probablement, c'est rassurant."

    noam "Tu veux faire demi-tour ?"

    mara "Pas encore."

    show bg_conduit_reseau at adaptive_fullscreen, kd_cg_frame(.60,.46,1.04,1.09,2.7)
    "Nous continuons. Une première grille apparaît sur notre droite. Je coupe ma lampe et m'approche doucement."

    "De l'autre côté, des chaises sont empilées près d'une table basse. Même dans la pénombre, je reconnais immédiatement la salle de repos."

    noam inquiet "La salle de repos."

    mara "Sérieux ?"

    "Elle se penche par-dessus mon épaule pour regarder."

    show bg_conduit_reseau at adaptive_fullscreen, kd_cg_frame(.42,.53,1.04,1.09,2.7)
    mara reflexion "Donc ça passe vraiment partout."

    "Nous repartons. Plus loin, une nouvelle bifurcation descend légèrement. À travers une autre grille, j'aperçois des rangées d'étagères."

    noam "Le stockage."

    mara "Et là-bas ?"

    "Elle montre une branche plus étroite."

    noam "Aucune idée."

    mara rire "Très utile, monsieur le guide."

    stop music fadeout .7
    "Nous avançons encore. À chaque nouvelle ouverture, le même malaise revient. Ce n'est pas juste quelques gaines techniques. Il y a presque un deuxième Conclave derrière les murs."

    "On pourrait faire une bonne partie du Conclave sans croiser personne dans les couloirs."

    noam panne "..."

    mara mefiant "T'y penses aussi ?"

    noam "À quoi ?"

    mara "Au fait qu'on dort juste derrière ces grilles depuis plus de deux semaines."

    noam inquiet "Ouais." id j18_reseau_noam_ouais

    mara "Super. Je vais adorer retrouver mon lit."

    noam "Je pense que je vais remettre ma grille correctement."

    mara taquin "Moi je vais mettre une armoire devant."

    noam "Pratique pour l'aération."

    mara "Je préfère mourir étouffée que me réveiller avec Ryn qui sort du mur."

    "Je ris malgré moi."

    noam "Pourquoi Ryn ?"

    mara "Parce qu'il a la tête parfaite pour sortir d'une bouche d'aération à trois heures du matin."

    noam "Je lui dirai."

    mara colere "Tu fais ça et je te pousse dans le prochain trou."

    "On continue encore un peu. Le conduit tourne à gauche, puis descend assez pour que je doive m'aider des mains."

    "Au loin, j'entends un bourdonnement régulier."

    noam reflexion "On doit être près d'une autre salle."

    mara "Tu reconnais le bruit ?"

    noam "Non."

    "Une grille apparaît plus bas, encore trop loin pour voir ce qu'il y a derrière."

    "Je commence à descendre."

    mara "Attends."

    "Je m'arrête." id j18_reseau_arret

    noam "Quoi ?"

    show bg_conduit_reseau at adaptive_fullscreen, kd_cg_frame(.54,.28,1.03,1.10,3.0)
    "Mara éclaire au-dessus de nous. Un conduit secondaire part presque verticalement sur quelques mètres avant de tourner."

    mara reflexion "T'avais vu ça ?"

    noam "Non."

    mara "Ça monte vers quelque chose."

    noam "Et le passage en bas aussi."

    mara "Ouais, mais en bas on voit déjà une grille. Ça va juste donner dans une autre pièce."

    noam "C'est un peu le principe de ce qu'on est en train de chercher."

    mara rire "T'es chiant quand tu veux."

    "Elle pointe le conduit supérieur avec sa lampe."

    mara "Là, on sait même pas où ça mène. Si on veut comprendre le réseau, c'est plus intéressant."

    show bg_conduit_reseau at adaptive_fullscreen, kd_cg_frame(.52,.62,1.04,1.09,2.3)
    "Je regarde à nouveau vers le bas. La lumière derrière la grille est blanche, beaucoup plus forte que celle des autres salles, mais d'ici je ne distingue absolument rien."

    noam reflexion "..." id j18_reseau_silence_noam

    $ cam_reset(t=0.0)
    call play_stat_dialogue("j18") from _call_play_stat_dialogue_17

    mara "On regarde cinq minutes et après on redescend si tu veux."

    noam "D'accord."

    "Je me détourne de la grille et commence à grimper dans la branche qu'elle m'a montrée."

    "Quelques secondes plus tard, la lumière blanche disparaît derrière nous."

    $ cam_reset(t=0.0)
    jump _18_0_1_1_ZONE_ETROITE


label _18_0_1_1_ZONE_ETROITE:

    scene bg_cavite_technique at adaptive_fullscreen, haunted_background with dissolve

    # Vue subjective : aucun sprite debout dans le conduit.




    play music audio.music_anxiety fadein 2 fadeout 0.6 volume 0.3 if_changed
    "Le nouveau passage se resserre rapidement. Je dois avancer presque à plat ventre, les bras tendus devant moi pour pousser la lampe."

    noam desaccord "Tu pouvais pas choisir le conduit le plus large ?"

    mara "C'est toi qui es passé devant."

    noam "Parce que tu m'as montré celui-là."

    mara rire "Et t'as obéi. C'est mignon."

    noam "Je te déteste."

    mara taquin "Je sais. Ça te donne du charme."

    "Je secoue la tête et continue."

    "Au bout de quelques mètres, le passage débouche enfin dans une petite cavité technique. Ce n'est pas vraiment une pièce, plutôt un espace laissé entre deux parois, assez haut pour s'asseoir mais pas pour se tenir debout."

    "Une trappe métallique est fixée au fond."

    noam reflexion "On a trouvé quelque chose."

    mara "Je savais que j'avais raison."

    noam "Tu savais rien du tout."

    mara "Laisse-moi savourer."

    "Je m'approche de la trappe. Elle n'a pas de poignée de notre côté, seulement deux petites attaches métalliques."

    noam "Ça doit s'ouvrir de l'autre côté."

    mara "Ou avec ça."

    "Elle me tend le tournevis."

    noam "Tu veux vraiment qu'on démonte encore un truc ?"

    mara "On a commencé une carrière, autant aller jusqu'au bout."

    play sound "audio/sfx_metal_creak.mp3" volume .18
    "Je soupire et glisse la lame contre la première attache. Elle résiste."

    mara "Force un peu."

    noam "J'essaie."

    mara "Pas comme ça. Mets-le plus bas."

    noam "Tu veux prendre ma place ?"

    mara "J'veux bien, mais avec ma poitrine, je passerai jamais là."

    noam taquin "Évidemment."

    mara rire "Tu vois, tu commences à comprendre."

    "Je pousse un peu plus fort. L'attache bouge de quelques millimètres, puis revient en place."

    noam desaccord "Ça bougera pas."

    mara "Attends. Passe-moi la lampe."

    "Je lui tends. Pendant qu'elle éclaire le mécanisme, je me penche davantage."

    play sound "audio/sfx_thud.mp3" volume .34
    stop music fadeout .35
    "Un bruit sourd résonne derrière la trappe."

    noam inquiet "T'as entendu ?"

    mara "Ouais."

    pause .55
    "Nous restons silencieux."

    "Le bruit ne revient pas."

    noam "C'était de l'autre côté."

    mara mefiant "Ou dans le mur."

    noam "Ça change pas grand-chose."

    mara "On peut essayer l'autre attache."

    "Je regarde la trappe, puis le passage derrière nous."

    show bg_cavite_technique at adaptive_fullscreen, kd_cg_frame(.50,.49,1.06,1.15,3.8)
    play sound "audio/sfx_breath.mp3" volume .28
    "Depuis quelques minutes, j'ai l'impression de manquer d'air. C'est sûrement dans ma tête, mais plus j'avance, plus cet endroit me serre."

    noam hesitation "Non."

    mara "Non quoi ?"

    noam "On arrête."

    mara "Maintenant ?"

    noam "Ouais."

    mara agace "On est littéralement à deux vis de voir ce qu'il y a derrière."

    noam "Et on sait pas ce qu'il y a derrière."

    mara "C'était un peu le but."

    show bg_cavite_technique at adaptive_fullscreen, kd_cg_frame(.50,.49,1.15,1.18,2.4)
    noam inquiet "Je sais. Mais j'ai pas envie de rester ici."

    "Elle me regarde sans répondre immédiatement."

    mara neutre "T'es pas bien ?"

    noam "J'en sais rien. J'ai juste..."

    "Je cherche mes mots."

    noam hesitation "J'aime pas ça. J'aime vraiment pas ça."

    mara taquin "Ça m'aide, tiens."

    noam colere "Mara."

    "Mon ton sort plus sec que prévu. Elle lève immédiatement une main."

    stop sound fadeout .35
    mara "D'accord. On sort."

    "Je récupère le tournevis et commence à reculer vers l'ouverture."

    mara "Attends deux secondes, au moins laisse-moi regarder si—"

    noam determine "Non, Mara. J'ai dit qu'on sort."

    "Un silence passe."

    mara neutre "Très bien."

    "Elle ne discute plus."

    "Je me retourne comme je peux et commence à ramper vers le conduit principal. Après quelques mètres, mon épaule accroche une plaque métallique et quelque chose claque derrière moi."

    noam surpris "Merde !"

    "Je tire sur mon bras. La manche de ma veste est coincée dans une petite pièce saillante."

    mara "Bouge pas."

    noam inquiet "Je suis coincé."

    mara "J'ai vu. Bouge pas ou tu vas déchirer tout le bordel."

    "Elle se rapproche et libère ma manche avec le tournevis."

    mara taquin "Voilà. Sauvé une deuxième fois. Je commence à pouvoir facturer."

    noam reflexion "Tu m'avais déjà sorti ça à la cafétéria."

    mara "Quoi ?"

    noam "La facture. Quand tu m'avais laissé m'asseoir avec vous."

    "Mara me regarde une seconde de trop."

    mara taquin "Ah. Ouais. Peut-être."

    noam hesitation "Peut-être ?"

    mara agace "Tu tiens vraiment un registre de toutes mes blagues ?"

    noam "Merci quand même."

    mara "De rien. Maintenant avance avant que tu changes encore d'avis."

    "Je reprends ma progression."

    play sound "audio/sfx_metal_clank.mp3" volume .47
    "Quelques secondes plus tard, un bruit métallique retentit derrière nous. Plus net cette fois."

    pause .3
    "Je m'arrête."

    mara stress "Continue."

    noam "Mais—"

    mara "T'as voulu sortir. Alors on sort."

    "Elle n'a pas tort."

    "Je continue sans regarder derrière moi."

    $ cam_reset(t=0.0)
    jump _18_0_1_1_RETOUR_RESEAU


label _18_0_1_1_RETOUR_RESEAU:

    scene bg_conduit_reseau at adaptive_fullscreen, haunted_background with dissolve

    # Vue subjective : aucun sprite debout dans le conduit.




    "Le conduit principal me paraît immense quand nous le retrouvons enfin. Je m'assois quelques secondes contre la paroi et prends une longue inspiration."
    play music audio.music_mystery_01 fadein 1.6 fadeout 0.6 volume 0.38 if_changed

    mara "Ça va mieux ?"

    noam "Ouais."

    mara "T'es devenu blanc d'un coup."

    noam "J'avais l'impression d'étouffer."

    mara taquin "Tu vois ? Ma poitrine n'était donc pas le principal problème d'espace."

    noam desaccord "T'es obligée ?"

    mara rire "Absolument."

    "Je souris malgré moi et essuie mon front avec ma manche."

    noam reflexion "On devrait vraiment revenir avec Elias."

    mara "Ouais. Avec du matériel, surtout. Et une corde. Et peut-être quelqu'un qui sait où il met les pieds."

    noam "Merci pour nous."

    mara "Je parle surtout de toi. Moi j'étais excellente."

    "Nous reprenons le chemin des dortoirs."

    "En passant devant les différentes grilles, je ne cherche même plus à identifier les salles. Maintenant que je sais qu'elles sont là, chaque ouverture me paraît plus intrusive que la précédente."

    "Quelqu'un pourrait rester ici, écouter une conversation, attendre qu'une pièce se vide, puis continuer son chemin sans jamais croiser personne dans les couloirs."

    think "Et personne ne nous a jamais parlé de ce réseau."

    "Je ralentis devant une bifurcation."

    mara "Quoi encore ?"

    noam "Rien." id j18_retour_noam_rien

    mara "T'as cette tête-là quand c'est pas rien."

    noam "Je réfléchis juste."

    mara taquin "Ah. Grave erreur."

    "Je reprends sans répondre."

    "Quelques minutes plus tard, nous retrouvons enfin le passage derrière les dortoirs, puis la grille ouverte de ma chambre."

    jump _18_0_1_1_SORTIE_CHAMBRE


label _18_0_1_1_SORTIE_CHAMBRE:

    stop sound fadeout .3
    $ cam_reset(t=0.0)
    $ kd_polish_reset()
    $ flashlight_off()
    $ hideGroup()
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(5.0,1.5) with dissolve
    play music audio.music_friendship_01 fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    "Je descends maladroitement sur mon bureau et manque de faire tomber la lampe. Quand mes pieds touchent enfin le sol de ma chambre, j'ai presque envie de m'allonger directement par terre."

    "Mara sort à son tour, beaucoup moins élégamment qu'elle ne l'aurait probablement souhaité."

    $ showGroup([("noam", "fatigue", 0.34), ("mara", "agace", 0.66)])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("mara", "noam", duration=.32)

    mara colere "Putain de grille."

    noam sourire "Très gracieux."

    mara "Ferme-la."

    "Elle remet ses cheveux en place et regarde l'ouverture derrière nous."

    $ kd_direct.profile("intimate")
    $ kd_direct.shot("medium", "mara", hold=0)
    mara reflexion "Donc... résumé."

    noam "Y'a un réseau entier derrière les murs. Les chambres, la salle de repos, le stockage... et sûrement encore plein d'autres salles."

    mara "Avec deux Goumi dans une salle planquée et une des batteries d'Elias. L'autre, on sait toujours pas où elle est."

    noam "Et d'autres passages qu'on n'a pas explorés."

    $ kd_direct.two_shot("mara", "noam", duration=.32)
    mara "Et un petit trou de merde dans lequel monsieur a décidé de faire une crise de claustrophobie."

    noam desaccord "J'ai pas fait une crise."

    mara taquin "T'étais blanc comme le mur."

    noam "J'étais fatigué."

    mara "Bien sûr."

    play sound "audio/sfx_metal_clank.mp3" volume .32
    "Je récupère la grille et la remets sur ses aimants."

    $ kd_direct.two_shot("mara", "noam", duration=.32)
    noam reflexion "On doit en parler à Elias."

    mara "Oui."

    noam "Et aux autres ?"

    "Mara hausse une épaule."

    mara "À toi de voir."

    noam "Pourquoi à moi ?"

    $ kd_direct.shot("medium", "mara", hold=0)
    mara "Parce que Ryn va coller un meuble devant sa grille. Et il va pas dormir de la nuit."

    noam "C'est pas complètement faux."

    mara "Et vu l'ambiance depuis hier, j'suis pas sûre que rajouter 'au fait, y'a des passages secrets derrière vos lits' soit notre meilleure idée du siècle."

    $ kd_direct.two_shot("noam", "mara", duration=.32)
    noam reflexion "On vérifie d'abord avec Elias."

    mara "Voilà. Pour une fois que tu dis un truc intelligent."

    noam taquin "Tu sais être rassurante."

    mara rire "Je sais. C'est mon charme naturel."

    $ kd_direct.shot("wide", hold=0)
    "Elle se dirige vers la porte, puis s'arrête."

    mara "Je vais essayer de le trouver encore une fois."

    noam "Je viens avec toi."

    mara "Non."

    noam "Pourquoi ?"

    $ kd_direct.shot("medium", "mara", hold=0)
    mara "Parce qu'il est bientôt midi et qu'on n'a pas dormi. Prends une douche, mange un truc. Je te préviens si je le trouve."

    noam "Je vais bien."

    mara agace "Ouais, et moi je suis raffinée. Assieds-toi."

    "Je la regarde quelques secondes, puis abandonne."

    noam "D'accord."

    mara taquin "Bon garçon."

    "Elle ouvre la porte."

    $ kd_direct.profile("intimate")
    $ kd_direct.shot("close", "noam", hold=0)
    noam "Mara."

    "Elle se retourne."

    noam "Merci d'être revenue."

    $ kd_direct.shot("reaction", "mara", hold=0)
    mara content "Ouais, bon. Commence pas à devenir sentimental, ça va me mettre mal à l'aise."

    $ kd_direct.leave("mara", fast=True)
    $ kd_direct.end()
    "Elle disparaît dans le couloir."
    $ hideGroup()

    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.54,.30,1.0,1.055,2.4) with dissolve
    "Je reste seul. Je regarde la grille que je viens de remettre en place."

    noam inquiet "..."

    "Elle tient contre le mur, mais je sais maintenant à quel point il serait facile de la retirer de l'autre côté."

    $ cam_reset(t=0.0)
    jump _18_0_1_1_CAFETERIA_MIDI


label _18_0_1_1_CAFETERIA_MIDI:

    $ scripted_room_current = "chambre"
    window hide
    scene black with Dissolve(0.8)
    pause 0.6
    scene bg_chambre at adaptive_fullscreen with Dissolve(0.8)
    window show
    "Je prends une douche, puis je m'allonge sur le lit. Je pensais fermer les yeux cinq minutes."
    "Quand je regarde ma tablette, il est presque midi. Mara ne m'a toujours rien envoyé."
    "Je m'habille et décide d'aller manger avant de chercher Elias."
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_130
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play music audio.music_daily_01 fadein 2.0 fadeout 0.6 volume 1.0 if_changed
    "En sortant, je vérifie que ma porte est verrouillée."

    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_131
    scene bg_cafeteria at adaptive_fullscreen with dissolve

    "La cafétéria est moins bruyante que d'habitude. Presque tout le monde parle bas. Personne n'a vraiment digéré la décision d'hier."

    $ showGroup([("nyra", "neutre"), ("tomas", "reflechit"), ("lysa", "blase"), ("iris", "fatigue"), ("elen", "neutre"), ("ryn", "fatigue"), ("noam", "fatigue")])







    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("wide", hold=0)

    elen "Noam ! T'étais où ? On t'a pas vu ce matin."
    noam "J'avais des choses à faire. Vous avez commencé sans moi ?"
    elen "On vient de s'installer. Prends une chaise."

    "Je m'assois avec eux. Tomas a posé sa tablette sur la table ; Nyra la tourne vers elle."

    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas reflechit "J'ai regardé le calendrier. Si Kami met fin au Conclave au jour vingt-et-un, il nous reste trois jours."
    nyra "C'est pour ça que je veux qu'on reprenne les votes."
    ryn colere "Pardon ?"
    elen surpris "Mais c'est toi qui nous as dit de refuser de voter !"
    $ kd_direct.shot("close", "nyra", hold=0)
    nyra "Oui. Et j'ai sous-estimé ce que nous risquions de perdre. J'ai cru qu'elle finirait par céder si on lui refusait les votes. Pour l'instant, rien ne l'indique."
    lysa blase "On a tenu une journée, Nyra."
    nyra "Et dans trois jours, nous pouvons être renvoyés chez nous sans avoir obtenu la moindre réponse. On ne sait même pas ce qu'elle comptait nous soumettre ensuite."
    ryn "Alors on retourne gentiment s'asseoir autour de sa table comme si rien ne s'était passé ?"
    nyra "On continue à exiger des explications. Mais si une proposition peut améliorer la vie des gens de nos districts, je ne vois pas au nom de quoi nous devrions la refuser."
    elen inquiet "Attends, moi j'ai déjà préparé des pancartes ! J'en ai fait pour ceux qui voulaient se joindre à nous cet après-midi."
    nyra "Elen, je ne vais pas défendre une mauvaise décision simplement parce que tu as passé du temps à fabriquer des pancartes."
    elen "C'est pas la question ! On s'est engagés ensemble. On peut pas annoncer à tout le monde qu'on change d'avis dès le lendemain."
    $ kd_direct.two_shot("nyra", "iris", duration=.32)
    iris fatigue "Et Kami, elle va retenir quoi ? Qu'il suffit de nous donner une date limite et qu'on obéit ?"
    tomas "Je comprends ce que tu dis, Nyra, mais on pourrait au moins attendre de voir si elle réagit aujourd'hui."
    nyra "Non. Je veux qu'on se mette d'accord avant le prochain vote. Si vous avez une autre stratégie, expliquez-la-moi."
    ryn colere "On en avait une. Tu viens de décider toute seule qu'elle était mauvaise."

    "Nyra le regarde sans répondre tout de suite."

    nyra "Je viens de vous dire que je m'étais trompée. Vous pouvez me le reprocher autant que vous voulez, ça ne changera rien au problème."
    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa "Elle nous a toujours donné aucune explication sur M16. J'ai pas envie de lui offrir ce qu'elle veut."
    noam reflexion "Et si le prochain vote n'a rien à voir avec les dossiers ?"
    iris "On n'en sait rien, justement."

    $ kd_direct.two_shot("tomas", "ryn", duration=.32)
    "Tomas essaie de reprendre la parole, mais Ryn commence à parler en même temps. Elen leur demande de baisser le ton."

    nyra "Très bien. Réfléchissez-y. Mais je refuse qu'on laisse passer une mesure importante juste pour prouver à Kami qu'on est capables de lui tenir tête."

    $ kd_direct.shot("wide", hold=0)
    "Personne ne lui donne vraiment raison. Elen reprend sa tablette et Ryn finit son repas sans la regarder."
    elen "Moi, j'irai pas voter cet après-midi. Désolée, Nyra."
    ryn "Moi non plus."
    nyra "Très bien. Je ne déposerai pas un bulletin toute seule au nom de tout le monde. Mais ne venez pas me dire demain que personne ne vous avait prévenus."

    "Je profite du moment pour regarder autour de moi."

    $ kd_direct.end()
    $ hideGroup()
    scene bg_cafeteria at adaptive_fullscreen, kd_cg_frame(.58,.26,1.0,1.065,2.7) with dissolve
    "Au-dessus d'une porte, une grille d'aération se fond presque complètement dans le mur."

    noam panne "..."

    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("nyra","neutre"), ("tomas","reflechit"), ("lysa","blase"), ("iris","fatigue"), ("elen","neutre"), ("ryn","fatigue"), ("noam","fatigue")])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("lysa", "noam", duration=.32)
    lysa "Elle t'a fait quoi ?"

    noam surpris "Quoi ?" id j18_cafeteria_noam_quoi

    lysa "La ventilation."

    "Elle pointe vaguement du menton dans la même direction."

    lysa taquin "Ça fait trente secondes que tu la regardes comme si elle venait d'insulter ta mère."

    noam hesitation "Rien. Je suis juste fatigué."

    $ kd_direct.two_shot("iris", "noam", duration=.32)
    iris fatigue "Tu devrais vraiment dormir cet après-midi."

    noam "Ouais."

    "Je baisse les yeux vers mon assiette."

    think "Pas maintenant."

    "Je veux d'abord parler à Elias."

    $ kd_direct.end()
    $ hideGroup()

    jump _18_0_1_1_CHERCHE_ELIAS


label _18_0_1_1_CHERCHE_ELIAS:
    $ current_scene_active = "_18_ROUTE_MAINTENANCE"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ free_time_active = False
    $ exploration_libre_active = False
    $ scripted_room_current = "cafeteria"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_cafeteria", "couloir_cafeteria") from _call_j18_cafeteria_exit
    scene couloir_cafeteria at adaptive_fullscreen
    "Je vais commencer par chercher Elias à la maintenance."
    $ cam_reset(t=0.0)
    $ kd_polish_reset()
    call CORRIDOR_NAVIGATION("cafeteria") from _call_exploration__18_0_1_1_CHERCHE_ELIAS
    $ current_scene_active = None
    jump _18_0_1_1_CHERCHE_ELIAS_ARRIVEE

label _18_0_1_1_CHERCHE_ELIAS_ARRIVEE:

    $ scripted_room_current = "maintenance"
    scene bg_maintenance at adaptive_fullscreen
    play music audio.music_daily_02 fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    "La salle est vide. Je fais le tour des établis et vérifie derrière les machines, mais Elias n'est pas là."
    "Je retourne dans le couloir, en espérant le croiser près des chambres."

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_maintenance", "couloir_maintenance") from _call_j18_maintenance_exit
    scene couloir_maintenance at adaptive_fullscreen
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ scripted_room_current = "couloir_dortoir"

    "J'arrive devant les chambres quand une porte s'ouvre un peu plus loin."
    play sound "audio/sfx_door.mp3" volume .22
    $ showGroup([("noam", "neutre", 0.30)])
    "Elias sort dans le couloir. Je l'appelle et il se tourne vers moi."
    $ showGroup([("noam", "neutre", 0.30), ("elias", "fatigue", 0.70)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("elias", "noam", duration=.32)

    elias fatigue "Ah, salut. Mara m'a envoyé un message, vous me cherchez depuis cette nuit ?"
    noam "Oui. Il y a un passage derrière la grille d'aération de ma chambre. On a réussi à rentrer dedans et on a trouvé une salle avec des Goumi."
    $ kd_direct.shot("reaction", "elias", hold=0)
    elias inquiet "Attends, vous êtes rentrés dans les conduits ? Tous les deux ?"
    noam "On a commencé par suivre les grilles, puis—"
    $ kd_direct.profile("confrontation")
    $ kd_direct.shot("close", "elias", hold=0)
    elias colere "Mais t'es complètement inconscient, Noam ! Tu ne sais même pas à quoi servent ces conduits ! Il suffit qu'une pièce se mette en marche pendant que t'es dedans, et je fais quoi, moi, pour te sortir de là ?"
    noam "On a surtout essayé de comprendre où ça menait. Mara m'a rejoint quand je lui ai demandé de l'aide."
    elias "Et ça aurait changé quoi si vous étiez restés coincés tous les deux ? Pourquoi vous m'avez pas attendu ?"
    $ kd_direct.shot("medium", "noam", hold=0)
    noam hesitation "On aurait dû. Désolé. On a aussi trouvé une des deux batteries qui avaient disparu."

    "Il s'interrompt et me regarde."

    $ kd_direct.shot("reaction", "elias", hold=0)
    elias inquiet "Une des batteries ? T'es sûr ?"
    noam "Elle ressemblait à celles que tu nous avais décrites. On l'a laissée là-bas."
    $ kd_direct.two_shot("elias", "noam", duration=.32)
    elias "Bon. Montre-moi déjà par où vous êtes entrés. Je veux voir cette grille avant de décider quoi que ce soit."

    $ kd_direct.end()
    $ hideGroup()
    jump _18_0_1_1_ELIAS_GRILLE

label _18_0_1_1_ELIAS_GRILLE:

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_j18_elias_room
    scene bg_chambre at adaptive_fullscreen with dissolve

    $ showGroup([
        ("noam", "neutre", 0.30),
        ("elias", "neutre", 0.70),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("elias", "noam", duration=.32)

    $ kd_direct.end()
    $ hideGroup()
    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.55,.28,1.0,1.07,2.2) with dissolve
    play sound "audio/sfx_metal_open.mp3" volume .24
    "Elias s'approche de la grille, la tire pour la dégager de ses aimants et éclaire l'intérieur avec sa tablette. Il reste silencieux un moment."

    elias neutre "C'est renforcé jusque dans le fond. Tu vois les passages de câbles sur les côtés ? À mon avis, c'est fait pour supporter beaucoup plus que le simple flux d'air."
    noam "Des robots ? Il y avait deux Goumi dans la salle, dont un complètement démonté."
    elias inquiet "Vous avez touché à quelque chose ? La batterie, les robots ?"
    noam "Non, on a juste regardé. Il y avait des outils et des pièces un peu partout."
    elias "Heureusement. Moi, on m'a montré l'atelier où je travaille, les portes et les équipements qu'on utilise tous les jours. Je ne connais pas cette salle."
    noam reflexion "Alors il y a des endroits auxquels on n'est pas censés avoir accès."
    elias "Apparemment. Mais on ne va pas retourner là-dedans sans savoir ce qui peut bouger à l'intérieur."

    scene bg_chambre at adaptive_fullscreen with dissolve
    $ showGroup([("noam","neutre",.30),("elias","neutre",.70)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("elias", "noam", duration=.32)
    "Il éclaire encore l'intérieur, puis se redresse."

    elias "Je vais pas rentrer maintenant."

    noam surpris "Pourquoi ?"

    $ kd_direct.shot("close", "elias", hold=0)
    elias "Parce que vous avez déjà foutu vos mains partout sans savoir si le sol tient, si y'a de l'électricité, des pièces mobiles ou je sais pas quoi."

    noam "On a fait attention."

    elias "C'est ce que disent les gens juste avant de casser un truc."

    $ kd_direct.two_shot("noam", "elias", duration=.32)
    noam taquin "Ça t'arrive jamais ?"

    "Il me regarde."

    $ kd_direct.shot("reaction", "elias", hold=0)
    elias colere "Très drôle."

    noam sourire "Un peu."

    "Il soupire."

    $ kd_direct.shot("medium", "elias", hold=0)
    elias "Je vais préparer deux lampes correctes, une corde et de quoi bloquer les grilles. On y retourne demain si on doit y retourner."

    noam "Pourquoi demain ?"

    elias "Parce que t'as l'air crevé et que moi aussi."

    noam "Mara disait exactement la même chose."

    elias "Pour une fois qu'elle dit pas une connerie."

    "Je m'assois au bord du lit."

    $ kd_direct.two_shot("elias", "noam", duration=.32)
    noam reflexion "Tu crois qu'on doit prévenir les autres ?"

    elias "Pas tant qu'on sait pas ce que c'est."

    noam "C'est aussi ce qu'on s'est dit."

    elias "Alors pour une fois, vous avez eu une bonne idée."

    play sound "audio/sfx_metal_clank.mp3" volume .37
    "Il remet la grille sur son cadre. Les aimants se referment avec un claquement sec."

    $ kd_direct.shot("medium", "noam", hold=0)
    noam "Cette nuit j'ai entendu du bruit, plusieurs fois. Tu crois que quelque chose pourrait passer par ici ?"
    elias "Une ventilation, ça fait du bruit. Il y a de l'air qui circule, des vibrations dans les parois, parfois des changements de pression. C'est normal."
    noam "C'était plus un frottement. Comme si quelque chose se déplaçait."
    $ kd_direct.shot("medium", "elias", hold=0)
    elias reflexion "Il pourrait y avoir de petits robots d'entretien dans ces conduits. Pas forcément ceux qu'on voit dans les chambres : celui qui a démonté les brouilleurs est ressorti par la porte. Mais les petits pourraient passer ici."
    noam inquiet "Tu crois que c'est ce que j'ai entendu ?"
    elias "C'est possible. Mais si tu entends encore quelque chose, viens me chercher au lieu de démonter la grille. Je regarderai avec toi."
    noam "D'accord."
    $ kd_direct.two_shot("elias", "noam", duration=.32)
    elias "Je suis sérieux, Noam. Laisse la ventilation tranquille cette nuit."

    $ kd_direct.leave("elias", fast=True)
    $ kd_direct.end()
    "Il sort sans attendre ma réponse."

    $ hideGroup()

    $ cam_reset(t=0.0)
    jump _18_0_1_1_APRES_MIDI_CALME


label _18_0_1_1_APRES_MIDI_CALME:

    $ current_period = "Après-midi"
    $ current_scene_active = "_18_ROUTE_OBSERVATION"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ free_time_active = False
    $ exploration_libre_active = False

    "Je n'ai pas envie de rester dans ma chambre. Je vais aller m'asseoir dans la salle d'observation."

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "couloir_dortoir") from _call_j18_observation_exit
    call CORRIDOR_NAVIGATION("dortoir") from _call_j18_observation_walk
    $ current_scene_active = None
    jump _18_0_1_1_OBSERVATION_ARRIVEE

label _18_0_1_1_OBSERVATION_ARRIVEE:

    $ scripted_room_current = "observation"
    scene bg_observation at adaptive_fullscreen
    play music audio.music_friendship_02 fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    "Je choisis un fauteuil assez loin des murs et regarde la Terre. Lysa vient s'asseoir à côté de moi quelques minutes plus tard."

    $ showGroup([("noam", "neutre", 0.25), ("lysa", "blase", 0.75)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "lysa", duration=.32)

    lysa "J'ai croisé Nyra. Elle essaie encore de convaincre les autres de reprendre les votes."
    noam "Et toi, elle t'a convaincue ?"
    lysa "Non. Enfin... je comprends ce qu'elle raconte. Mais ça me gonfle qu'on soit déjà en train de discuter du prochain vote alors qu'on sait toujours pas ce que Kami nous a fait."
    noam "À cause des dossiers ?"
    lysa "Évidemment. Elle nous balance M16, elle refuse de répondre, et maintenant elle menace de nous renvoyer chez nous. C'est quoi, cette façon de faire ?"

    "Elle passe son pouce sur le bord de l'accoudoir."

    $ kd_direct.shot("close", "lysa", hold=0)
    lysa "J'ai relu mon dossier ce matin. J'arrêtais pas de chercher une information que j'aurais pu vérifier toute seule."
    noam reflexion "Tu as trouvé quelque chose ?"
    lysa "Non. C'est justement ça qui m'inquiète. Tout ce que je sais de ma vie, je le tiens de mes souvenirs. Si quelqu'un a pu y toucher, comment je fais pour savoir ce qui est vrai ?"
    $ kd_direct.shot("medium", "noam", hold=0)
    noam "Ça voudrait pas dire que tout est faux. On a peut-être juste oublié une partie de ce qui nous est arrivé."
    lysa "Mais qui te dit que c'est seulement des oublis ? Si elle peut retirer des souvenirs, pourquoi elle pourrait pas en ajouter ?"

    "Je repense à mon réveil, il y a deux jours."

    $ kd_direct.two_shot("noam", "lysa", duration=.32)
    noam hesitation "Tu penses qu'on pourrait se rappeler de choses qui n'ont jamais eu lieu ?"
    lysa "J'en sais rien. Ce serait déjà pas mal qu'on sache si c'est possible. Parce que je peux te décrire des gens de chez moi, les endroits où j'ai grandi, des trucs complètement insignifiants dont je me souviens depuis des années."
    $ kd_direct.shot("close", "lysa", hold=0)
    $ kd_listen("lysa", "noam", "hesitate")
    lysa "Et si je rentre et que je découvre que ces gens n'existent pas ?"
    noam "Lysa..."
    lysa "Je sais, ça paraît complètement con. Mais j'arrivais pas à m'enlever ça de la tête ce matin."
    $ kd_direct.shot("medium", "noam", hold=0)
    noam "Non, ça paraît pas con. J'y ai pensé aussi."

    "Elle me regarde, un peu surprise."

    $ kd_direct.shot("reaction", "lysa", hold=0)
    lysa inquiet "Sérieusement ?"
    $ kd_direct.shot("close", "noam", hold=0)
    noam "Oui. Quand je me suis réveillé avant-hier, j'étais persuadé de savoir où j'étais quelques secondes avant. Sauf que j'avais perdu des heures."
    lysa "Tu vois... C'est de ça que j'aimerais qu'elle nous parle. Pas qu'elle nous menace de tout annuler dès qu'on pose une question."

    "Elle souffle et se renfonce dans son fauteuil."

    $ kd_direct.two_shot("noam", "lysa", duration=.32)
    lysa "J'espère vraiment qu'on aura l'occasion de vérifier certaines choses quand on rentrera."
    noam "Moi aussi."

    $ kd_direct.shot("wide", hold=0)
    "Nous restons devant la vitre. Lysa finit par sortir sa tablette, mais elle ne l'allume pas tout de suite."

    $ kd_direct.end()
    $ hideGroup()
    $ kd_polish_reset()
    $ cam_reset(t=0.0)

    play sound sfx_beep
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Il est quatorze heures. Le scrutin du dix-huitième jour est ouvert. J'attends vos bulletins."
    $ bc_show("lysa", "blase")
    lysa "Elle va vraiment continuer comme si de rien n'était ?"
    $ bc_hide()
    hide screen kami_broadcast_ui
    scene bg_observation at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "neutre", .25), ("lysa", "blase", .75)])
    "Je laisse ma tablette sur mes genoux sans l'ouvrir. Lysa ne touche pas à la sienne non plus."
    "Un peu plus tard, la sonnerie retentit de nouveau."
    $ hideGroup()
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Le scrutin est clos. Aucun suffrage exprimé. L'amendement n'est donc pas adopté."
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Puisque vous maintenez votre mouvement de protestation, aucun autre scrutin n'est programmé avant le jour vingt-et-un. Si vous ne reprenez pas vos fonctions d'ici là, la navette viendra vous chercher à la place du ravitaillement."
    $ bc_show("noam", "inquiet")
    noam "Donc... on part vraiment dans trois jours ?"
    $ bc_hide()
    kami "À vous de voir, Noam. La condition n'a pas changé."
    hide screen kami_broadcast_ui
    scene bg_observation at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "inquiet", .25), ("lysa", "blase", .75)])
    lysa "Bon. Au moins, maintenant, elle sait qu'on bluffait pas."
    "Je regarde la Terre derrière la vitre. Je suis moins certain qu'elle que ce soit une bonne nouvelle."
    $ hideGroup()
    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    # Durée additionnelle : environ 1 min.
    call START_FREE_TIME("_18_0_1_1_SOIR_CHAMBRE", start_corridor="cafeteria") from _call_START_FREE_TIME_J18


label _18_0_1_1_SOIR_CHAMBRE:

    $ current_period = "Soir"
    $ scripted_room_current = "chambre"
    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_daily_01 fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.52,.30,1.0,1.04,2.0) with dissolve
    "De retour dans ma chambre, je verrouille la porte et regarde aussitôt la grille. Elle est toujours bien fixée."
    "Je repense à ce qu'Elias m'a dit et je laisse l'aération dégagée. J'écarte simplement ce qui traîne sur le bureau pour pouvoir voir la grille depuis mon lit."

    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je m'allonge sans enlever immédiatement mes vêtements. Mon corps est épuisé, mais ma tête refuse encore de ralentir."

    think "La pièce des Goumi. Le réseau. Toutes ces grilles."
    think "Pourquoi personne ne nous a jamais parlé de ça ?"

    "Je repense à la branche que Mara m'a montrée, à la petite cavité, à cette trappe que nous n'avons pas réussi à ouvrir."

    think "On reviendra avec Elias."

    "Cette idée devrait suffire pour ce soir."

    "Je ferme les yeux."

    pause 2.0

    "Quelques minutes passent. Peut-être davantage."

    $ current_period = "Nuit"
    $ kd_set_light("night")
    scene chambre3 at adaptive_fullscreen

    stop music fadeout 2.0

    play sound "audio/sfx_duct_scrape.wav" volume 0.38
    "Un bruit de métal me tire du sommeil. Je mets quelques secondes à comprendre qu'il vient de ma chambre."

    $ danger_on()
    $ cam_move(fx=0.72, fy=0.48, z=1.13, t=9.0)

    "Je ne bouge pas." id j18_nuit_immobile
    "Le frottement s'interrompt. Je distingue à peine la grille dans le noir."

    think "C'est la ventilation. Elias me l'a dit."

    pause 2.0
    play sound "audio/sfx_duct_scrape.wav" volume 0.72

    "Le bruit reprend, beaucoup plus près. Cette fois, j'entends aussi quelque chose cogner contre les parois, à intervalles irréguliers."
    "Je me redresse lentement sans quitter la grille des yeux. Ma tablette est sur la table de chevet, à portée de main."

    play sound "audio/sfx_metal_clank.mp3" volume 0.65
    $ shake(3, .15)
    pause 0.8

    "La grille vibre. Je distingue un mouvement très bref entre deux ouvertures, mais je n'arrive pas à voir ce que c'est."
    noam peur "..."
    "Je prends ma tablette et cherche le nom d'Elias. Avant que je puisse lui écrire, j'entends un nouveau frottement, juste au niveau de la grille."

    pause 2.5

    "Quelque chose reste là, de l'autre côté. Je n'entends plus que ma respiration."

    play sound "audio/sfx_metal_clank.mp3" volume 0.45
    $ shake(2, .12)
    pause 0.6
    play sound "audio/sfx_duct_scrape.wav" volume 0.45

    "Le bruit s'éloigne enfin. J'attends encore, la tablette à la main. Je ne parviens pas à me convaincre que c'était simplement un robot."

    play sound "audio/sfx_tinnitus.wav" volume 0.40
    "Je laisse la lumière de ma tablette allumée jusqu'à ce que le silence me paraisse supportable."

    stop sound fadeout .45
    $ cam_reset(t=0.0)
    scene black with dread_pix
    $ danger_off()
    pause 1.0

    pause 1.0

    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    call end_day("19") from _call_end_day_19
    jump _19_0_1_1_0_REVEIL_CHAMBRE
