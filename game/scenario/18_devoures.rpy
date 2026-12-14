label devoures_j18:
    $ current_day = 18
    $ day_id = 18
    $ roadmap_set_current("day_devoures_18")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen with fade
    "Je tourne le paquet que j'avais prévu pour ce matin encore fermé. Dans cette lumière, je vois très bien ce qu'il y a à travers le plastique. Ça ne change d'un côté à l'autre que parce que j'ai écrasé un coin."
    "Je le remets dans le tiroir. Je me lave les dents avant de partir, par habitude. J'ai l'impression que le dentifrice a le goût le plus fort de tout ce que j'ai mangé depuis le dernier vrai repas."
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein 1.0 if_changed
    $ showGroup([("julian", "reflexion", .14), ("elen", "neutre", .31), ("mara", "neutre", .47), ("nyra", "raison", .63), ("noam", "fatigue", .81)], instant=True)
    "Julian tire une chaise au milieu du passage, l'examine, puis la repousse sans s'asseoir. Elen a le bout du pied exactement là où il veut remettre le dernier pied de la chaise."
    elen surpris "Aïe. Enfin, tu m'as pas touchée, mais je croyais."
    julian sourire "Pardonne-moi. C'est pour une prise de parole. Je ne vais pas te demander de changer de place, juste de ne pas faire grincer la chaise pendant trente secondes."
    mara blase "Pour qui ? Parce qu'on te voit très bien, et on était même assez tranquilles avant que tu décides de nous placer."
    julian reflexion "Pas pour vous. Pour la caméra. Celle-là, au-dessus du frigo. Elle voit la porte et elle doit voir le cadenas."
    noam reflexion "Tu lui as demandé de répondre, à Kami ? Tu peux lui envoyer le relevé plutôt que parler au plafond."
    julian agace "Je lui ai envoyé la demande hier. J'ai reçu une confirmation de réception. Ça fait moins mal de parler à l'endroit où elle me regarde que d'attendre devant le mot 'reçu'."
    nyra raison "Si tu donnes un chiffre, tu dis lequel. Douze petites portions le seize pour douze personnes. Zéro en stock le dix-sept. Tu ne dis pas que personne n'a rien mangé depuis le quatorze."
    julian reflexion "Vingt fois que tu me corrigeras sur ça si je le dis. Très bien. Je ne le dirai pas."
    "Il essaye de déplacer la chaise une dernière fois, se rend compte qu'il l'a déjà mise contre la table, et laisse sa main sur le dossier."
    stop music fadeout 1.5
    $ close_up("julian")
    julian neutre "Kami. C'est moi, Julian. Je m'adresse à toi comme à la responsable du Conclave, pas comme à la voix qui nous demande de faire taire nos tablettes quand elle a quelque chose à annoncer. Tu nous as fait venir ici. Il n'y a pas de magasin, pas de voisin, et je serais enchanté que tu me contredises, mais je ne vois aucun moyen de sortir nous approvisionner."
    julian colere "Le quatorze, tes systèmes ont déclaré la livraison conforme. Deux jours plus tard, il restait douze petites portions. Douze. Depuis hier, il ne reste rien. Notre prochaine livraison est prévue le vingt-et-un. Tu as fait des prévisions, je suppose. Alors montre-les-nous. Ou dis-nous où, dans ces prévisions, on était censés aller manger lorsque les étagères seraient vides."
    "Je regarde le voyant. Comme il ne change pas, j'ai envie de vérifier qu'il n'a jamais changé. Je ne l'ai pas suffisamment regardé avant pour être certain."
    julian agace "Ne nous réponds pas que tu as reçu le message. Tu es la seule personne ici qui puisse décider d'une livraison. Si tu ne dis rien, comment veux-tu qu'on le prenne ? Tu cherches à nous affamer, Kami ? Dis-le si c'est le cas. Je ne te demande même plus d'expliquer pourquoi."
    call reactions([("elen", "inquiet"), ("nyra", "reflexion"), ("mara", "neutre")]) from _call_devoures_j18_camera
    elen inquiet "Je crois qu'elle entend depuis les tables aussi. Enfin, c'est pas pour te dire de le refaire."
    mara raison "Il a fini, Elen. Laisse la chaise là."
    "Personne ne la reprend. Julian la tire vers lui et s'assied. Son dos est tourné à la caméra, maintenant."
    julian fatigue "Si vous voulez bien ne pas raconter que je me suis adressé à une ampoule, ça m'arrange. Je sais à quoi je viens de ressembler."
    nyra raison "Tu as posé une question. Laisse-lui le temps de ne pas répondre."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_conclave at adaptive_fullscreen with dissolve
    play music audio.music_politics fadein .8 if_changed
    call trial_intro(subtitle=_("JOUR [current_day]")) from _call_devoures_j18_trial
    $ showGroup([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    "La salle est presque pleine. La chaise d'Iris est vide. Sa tablette reste dans son support et personne ne la déplace. J'avais prévu de m'asseoir à côté d'elle."
    tomas reflexion "On laisse les écrans ouverts. Si quelqu'un veut s'exprimer, il doit pouvoir le faire sans nous demander l'autorisation."
    mara neutre "Deux heures plus tôt, on disait qu'on laisserait les écrans éteints. Tu as changé d'avis ?"
    tomas fatigue "Je dis que c'est un scrutin secret. Si quelqu'un vote, je vais pas lui tenir le poignet. Si personne ne vote, je veux qu'on puisse dire que c'était une décision de chacun."
    ryn colere "Le vote d'aujourd'hui ne nous donne pas à manger. Si on est onze à attendre en regardant des écrans, au moins elle saura pourquoi."
    lysa blase "À condition qu'elle ait écouté Julian. Il est à la place qu'on lui a montrée, comme nous. Ça l'empêchera pas de prendre son bulletin s'il change d'avis."
    julian fatigue "J'ai entendu mon nom. Je ne change pas d'avis. J'étais venu vérifier qu'il y avait bien un vote, et pas encore une réunion décalée sans que personne soit prévenu."
    sael raison "Ça tombe bien. Moi aussi."
    play sound "audio/sfx_beep.mp3"
    $ hideGroup()
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Il est quatorze heures. Le scrutin du dix-huitième jour est ouvert. J'attends vos bulletins."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    "Je retourne ma tablette. Tomas laisse la sienne dans le bon sens et se frotte les yeux des deux mains. Au bout d'un moment, je ne sais plus si c'est le ventilateur ou son fauteuil qui grince."
    play sound "audio/sfx_beep.mp3"
    $ hideGroup()
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Le scrutin est clos. Aucun suffrage exprimé. L'amendement n'est donc pas adopté."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    stop music fadeout 1.0
    "On attend la suite. Elen se lève et appuie sur la tablette de la chaise vide pour l'éteindre."
    elen fatigue "C'est allumé depuis qu'on est arrivés. Elle va retrouver ça sans batterie. Je lui ramène en passant ?"
    nyra raison "Non, c'est le terminal de la salle. Tu peux prendre de ses nouvelles si tu veux. Laisse ça ici."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Iris me tient la porte entrouverte après la deuxième fois où je frappe. Elle a mis son pull à l'envers. Elle suit mon regard et remonte le col pour cacher l'étiquette."
    $ showGroup([("iris", "fatigue", .31), ("noam", "inquiet", .7)], instant=True)
    iris agace "J'allais pas le retourner juste pour ouvrir la porte. Qu'est-ce qu'elle a dit, Kami ?"
    noam inquiet "Que le vote était rejeté. Elle n'a rien dit d'autre. T'as encore mal ?"
    iris fatigue "Par moments. Ça revient surtout quand je bois trop vite. J'ai essayé de dormir, mais avec les gens qui passent, tu sais jamais s'ils frappent chez toi ou deux portes plus loin."
    noam inquiet "Tu veux qu'on demande que quelqu'un vienne voir ? Pas tout le monde, juste qu'on dise que ça dure. T'as arrêté de boire avant-hier quand je t'ai donné le verre."
    iris agace "J'ai arrêté sur le moment. J'ai toujours la bouteille. Regarde, je l'ai même remplie. Ce serait vraiment bien si tu me laissais faire deux trucs, boire et m'endormir, sans me demander entre les deux si j'en suis capable."
    menu:
        "Laisser un paquet à Iris, sans lui demander de le manger.":
            $ devoures_provisions -= 1
            "Je pose le sachet près de sa bouteille. Elle ouvre la bouche, mais je suis déjà en train de reculer pour lui laisser fermer la porte."
            noam raison "C'est pas un ordre. Décide plus tard. Tu peux même me le rendre."
            iris fatigue "Je sais. Attends. Laisse-le là, c'est bon."
        "Rester un moment avec elle sans parler de nourriture.":
            "Je lui demande seulement si je peux m'asseoir. Elle me montre le coin de la chambre le plus loin de son lit, puis me fait signe de venir un peu plus près."
            iris fatigue "Si je m'endors, tu prends pas ça comme une invitation à remettre ma chambre en ordre. La pile à droite, elle est comme ça pour une raison."
            noam neutre "C'est quoi, la raison ?"
            iris fatigue "Je veux pas la ranger."
    $ hideGroup()
    $ current_period = "Nuit"
    "Je passe devant la cafétéria avant de rentrer. La porte du frigo est fermée. Il y a trois jours, j'aurais pas été capable de dire dans quel sens elle s'ouvrait."
    call devoures_day_end(18) from _call_devoures_day_end_j18
    jump devoures_j19
    # Durée estimée : 6 à 8 minutes.
