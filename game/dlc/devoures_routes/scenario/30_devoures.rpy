# Les Dévorés — jour 30
default devoures_final_ballot = None

label devoures_j30:
    $ current_day = 30
    $ day_id = 30
    $ roadmap_set_current("day_devoures_30")
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen
    "Je me lève avant l'alarme. Je l'éteins sans la laisser sonner. Dans le couloir, j'entends quelqu'un rouler sa valise dans un sens, puis dans l'autre. Elle passe à chaque fois sur le même joint du sol."
    if devoures_policy != "rupture":
        "Je mets la clé du cadenas avec mes affaires. Je la ressors. Je peux pas la ramener à Juliette comme un souvenir. J'irai la poser près du réfrigérateur avant de partir."
    else:
        "Je mets la main dans ma poche sans réfléchir. Elle est vide. J'espère que Nyra ne gardera pas la clé une fois qu'on aura fermé le dernier stock."

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    play music audio.music_politics fadein .7 volume .43
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_devoures_j30_intro
    $ trial_session_group([("noam","fatigue"),("nyra","raison"),("julian","agace"),("tomas","raison"),("kael","neutre"),("sael","neutre"),("elias","fatigue"),("mara","neutre"),("ryn","agace"),("lysa","blase"),("elen","neutre")], instant=True)
    mara fatigue "Tu crois qu'on va nous laisser manger dans la navette ?"
    kael neutre "Si tu prends ton paquet, oui."
    mara raison "Je pensais à un vrai repas. Je sais même plus ce qu'ils servaient en venant."
    elias fatigue "Tu te rappelles pas du truc avec la sauce ?"
    lysa blase "La description est très précise, Elias."
    elias agace "Le truc dans le bol ! Ça avait un goût de..."
    "Il s'interrompt. Personne ne lui demande de finir."
    kael fatigue "On mangera chez moi. Un jour. Quand on aura tous envie de venir."
    mara raison "Je veux bien. Mais si t'as pas mon panini, je repars."
    kael sourire "Oui, chef."
    julian reflexion "Je me permets de rappeler que je n'ai reçu aucune invitation."
    lysa blase "Il n'a que quatre chaises."
    julian agace "J'apporterai la mienne !"
    tomas fatigue "Vous avez vraiment prévu d'emporter des chaises ?"
    mara sourire "Ah, Tomas."
    julian fatigue "Pour une fois, j'essayais de faire une plaisanterie."
    noam neutre "C'était presque réussi."
    nyra raison "Il nous reste un vote et un départ à organiser. Après, vous pourrez vous disputer sur les chaises autant que vous voulez."
    kael fatigue "Promis."
    sael raison "Il faut que tout le monde entende le dernier texte. Même ceux qui ont déjà fait leurs affaires."
    ryn agace "Je suis là. Je vais l'entendre."
    elen fatigue "Moi aussi."
    "Les sacs sont prêts. Onze représentants assistent au dernier scrutin."
    julian reflexion "On sait si les chaussures sont comprises dans ce qu'on oublie, ou si on peut encore reconnaître les nôtres après ?"
    lysa blase "Ne leur pose pas la question. Ils vont te demander de les laisser ici pour aller plus vite."
    julian agace "Ah. Sans chaussures et sans mémoire, magnifique sortie. J'aurais cru qu'au moins un de ces deux éléments était nécessaire pour rentrer chez moi."
    sael raison "Tu pourras rentrer chez toi, Julian. On parle des gens à qui ça va arriver un jour et qui ne seront pas dans cette salle pour savoir ce qu'on s'est dit."
    elen reflexion "Est-ce qu'on saurait ce qu'on a fait ? Après. Est-ce qu'on nous le redirait ?"
    tomas reflexion "Ce n'est pas écrit. On a demandé, mais ça ne fait pas partie du texte."
    elen fatigue "Ah. D'accord. Je demandais juste."
    $ hideGroup()
    noam reflexion "Attends. Effacer la mémoire, ça veut dire toute la mémoire ? Ou ce que la personne a fait pour enfreindre un Commandement ?"
    tomas raison "On n'a pas cette précision."
    mara raison "Alors on est censés voter sur quoi exactement ?"
    nyra raison "Le remplacement d'une sanction par une autre. Le texte ne détaille pas son fonctionnement."
    ryn agace "Je préfère me réveiller sans savoir comment je m'appelle plutôt que de pas me réveiller."
    kael raison "Tu sais pas si tu préférerais. Tu peux pas te mettre à la place du type qui va se réveiller."
    ryn colere "Bah si ! Au moins il est vivant !"
    sael raison "Il pourrait ne plus reconnaître ses enfants."
    ryn colere "Et mort, il les reconnaît ?"
    pause .45
    mara fatigue "Putain."
    julian reflexion "Je voudrais poser le problème autrement. Est-ce que l'on considère que la personne qui sort de cette procédure est la même que celle qui y entre ?"
    lysa blase "Tu vas lui demander de signer un papier ?"
    julian agace "Non, Lysa. Je pose une question que je trouve importante."
    lysa raison "Moi aussi. Qui va décider de ce qu'on a oublié ? Si quelqu'un revient chez lui et qu'on lui raconte n'importe quoi sur ce qu'il a fait, il pourra même pas répondre."
    elias inquiet "Et ce qu'il sait faire ? Si j'oublie comment démonter un moteur, ça veut dire que je dois tout réapprendre ?"
    tomas reflexion "On ne sait pas si les savoir-faire seraient affectés."
    elias agace "D'accord. Donc on ne sait rien."
    nyra raison "On sait ce qui est actuellement prévu. La mort. Ce n'est pas une hypothèse."
    mara raison "C'est vrai."
    kael raison "On peut avoir peur des deux."
    noam fatigue "J'ai peur des deux, oui."
    sael raison "Je pense à quelqu'un qui a fait une erreur une fois dans sa vie. Je voudrais qu'il puisse revenir chez lui. Mais je voudrais aussi qu'il sache chez qui il revient."
    elen triste "Et si on lui dit qu'il a fait quelque chose de terrible, il va être obligé de nous croire ?"
    ryn fatigue "Tu parles de toi ?"
    elen triste "Je me pose la question."
    ryn agace "Les Commandements sont pas appliqués ici, Elen."
    elen fatigue "Je sais."
    $ close_up("elen")
    elen triste "Mais si quelqu'un me proposait d'oublier ce que j'ai fait, je crois que j'aurais envie de dire oui. Et je crois pas que ça ferait du bien à la famille d'Iris."
    $ release_cam(t=.16)
    "Personne ne répond tout de suite."
    sael triste "Non."
    julian fatigue "Il faudrait pouvoir réparer une faute sans être obligé de l'oublier."
    mara raison "Et il faudrait pouvoir vivre sans qu'on te demande de mériter le droit de continuer à vivre."
    tomas raison "Je ne crois pas que ce texte règle cette question. Je crois qu'il en change une partie."
    kael reflexion "Et si on vote contre parce qu'on veut une meilleure solution, elle va nous donner quand, la meilleure solution ?"
    nyra raison "Ce ne sera pas nous qui voterons la prochaine fois."
    noam fatigue "C'est notre dernier bulletin."
    lysa fatigue "Ouais."
    ryn raison "Alors moi, j'aimerais qu'on arrête de parler comme si on avait une deuxième chance de choisir."
    julian reflexion "Et moi, j'aimerais qu'on ne prenne pas la première proposition qu'on nous donne sous prétexte que c'est la dernière."
    ryn colere "T'as mieux à proposer ?"
    julian agace "Pas sur cet écran, Ryn !"
    call reactions([("tomas","inquiet"),("sael","triste"),("nyra","raison")]) from _call_devoures30_debat_react
    tomas fatigue "On n'a pas de troisième proposition. On peut en parler pendant dix minutes de plus, elle n'apparaîtra pas."
    mara fatigue "Je déteste ce truc."
    noam raison "Moi aussi. Mais je vais voter."
    play sound sfx_announce
    if not kd_trial_live():
        show screen kami_broadcast_ui
    if kd_trial_live():
        $ trial_kami("professeur")
    else:
        scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Dernier scrutin de cette édition. La proposition est la suivante : quiconque transgresse un Commandement verra désormais sa mémoire effacée, plutôt que d'être éliminé."
    kami "Vous pouvez voter."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    $ trial_session_group([("noam","fatigue"),("nyra","raison"),("julian","agace"),("tomas","raison"),("kael","neutre"),("sael","neutre"),("elias","fatigue"),("mara","neutre"),("ryn","agace"),("lysa","blase"),("elen","neutre")], instant=True)
    if devoures_policy == "collectif":
        sael raison "Noam, je veux te demander un truc avant que tu votes. Tu t'es engagé à ce que personne ne perde son repas à cause d'une faute. Je voudrais qu'on se rappelle de ça après."
        noam raison "On s'en rappellera."
        tomas fatigue "Il faut aussi se rappeler que nous avions besoin de nous mettre d'accord chaque fois. Ce n'était pas facile."
        mara raison "Non. Et je préfère quand même ça."
    elif devoures_policy == "autorite":
        kael raison "Tu sais ce qui me fait bizarre ? Tu nous dis que le droit de contester est important et depuis deux jours, tu nous demandes d'attendre avant de contester tes décisions."
        noam raison "On a distribué les repas sans perdre une seule portion."
        kael colere "C'est pas la question !"
        nyra raison "Kael. On ne va pas discuter de sa façon de voter."
        kael fatigue "Je sais. Je voulais qu'il l'entende."
    else:
        julian fatigue "Je suppose que nous allons chacun voter et chacun raconter pourquoi. Comme le reste."
        noam raison "Oui. Si on a envie de le raconter."
        julian agace "J'aurais apprécié de savoir ce que nous aurions voulu défendre ensemble."
        sael raison "On ne défend pas tous la même chose. C'est pour ça que chacun a son bulletin."
        kael fatigue "Et c'est peut-être la seule décision qui nous appartient encore."
    $ wide_shot(t=.14)
    $ hideGroup()
    $ vote_phase3_amendment_override = _("Quiconque transgresse un Commandement verra désormais sa mémoire effacée, plutôt que d’être éliminé.")
    $ vote_phase3_time_left = 10
    $ vote_phase3_hover_side = None
    $ vote_phase3_player_choice = None
    $ renpy.block_rollback()
    $ trial_end()
    $ devoures_final_ballot = renpy.call_screen("vote_screen")
    $ devoures_final_ballot = devoures_final_ballot if devoures_final_ballot in ("pour", "contre", "abstention") else "abstention"
    if devoures_final_ballot == "pour":
        "Je vote pour parce que je veux empêcher la prochaine mort. Mon doigt reste au-dessus du bouton même après que l'écran est passé au gris."
    elif devoures_final_ballot == "contre":
        "Je vote contre. J'ai peur de ce que ça laisse en place. Je cherche un troisième bouton qui dirait ça, alors que je sais depuis le début qu'il n'y est pas."
    else:
        "Je laisse les commandes s'éteindre. Je trouve ça plus facile que d'appuyer sur un bouton."
    $ _devoures_ballots = ["pour"] * 7 + ["abstention"] * 3 + [devoures_final_ballot]
    $ renpy.random.shuffle(_devoures_ballots)
    $ vote_phase3_results = [("Bulletin %02d" % (i + 1), value) for i, value in enumerate(_devoures_ballots)]
    $ vote_phase3_pending_votes = list(vote_phase3_results)
    $ vote_phase3_counts = {"pour":0, "abstention":0, "contre":0}
    $ vote_phase3_current_name = ""
    $ vote_phase3_current_vote = None
    $ vote_phase3_tally_index = 0
    $ vote_phase3_tally_done = False
    $ renpy.call_screen("vote_phase3_tally_screen")
    $ vote_phase3_amendment_override = None
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    if devoures_final_ballot == "contre":
        kami "Un vote défavorable fait obstacle à l'adoption du texte. Les sanctions prévues par les Commandements restent inchangées."
    else:
        kami "Aucun vote défavorable n'a été exprimé. L'amendement est adopté."
    kami "La navette pour la Terre part à dix heures. Merci de libérer la salle et de vérifier vos effets personnels."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    stop music fadeout 1.0
    $ trial_session_group([("noam","fatigue"),("nyra","raison"),("julian","agace"),("tomas","raison"),("kael","neutre"),("sael","neutre"),("elias","fatigue"),("mara","neutre"),("ryn","agace"),("lysa","blase"),("elen","neutre")], instant=True)
    if devoures_final_ballot == "contre":
        ryn colere "On n'a pas réussi. Même ça, on n'a pas réussi."
        mara fatigue "Ryn, on ne sait pas pourquoi."
        ryn colere "Je sais que les gens vont continuer à mourir !"
        julian fatigue "Je sais."
        noam fatigue "On avait le droit de refuser. Je pensais que c'était important de le garder."
        sael triste "Oui. Et maintenant, il faudra vivre avec ce résultat."
    else:
        ryn fatigue "C'est passé."
        elias inquiet "Donc c'est fini, les exécutions ?"
        tomas raison "Le texte est adopté. Il faudra voir comment il sera appliqué."
        ryn agace "Tu peux pas me laisser deux secondes pour être content ?"
        tomas fatigue "Si. Pardon."
        elen triste "J'espère qu'ils pourront rentrer chez eux."
    nyra raison "Il reste les affaires d'Iris. Je veux qu'on les emporte avec nous, et qu'on ne laisse rien dans cette salle."
    julian fatigue "Je voudrais dire quelque chose."
    lysa blase "On a combien de temps avant le départ ?"
    julian neutre "Très peu. C'est pour cela que je serai bref."
    mara fatigue "Vas-y."
    julian fatigue "Je suis heureux que vous soyez encore là. Voilà. Je n'avais rien préparé de plus."
    pause .5
    elias neutre "Ah."
    lysa neutre "C'est vrai que c'était bref."
    julian fatigue "Oui. Ne t'y habitue pas."
    ryn fatigue "Allez. Je veux sortir d'ici."
    sael raison "Attendez. On a commencé à onze aujourd'hui. On devrait au moins prendre le temps de penser à celle qui n'est pas là."
    noam triste "Iris."
    "Sa place est vide. Il n'y aura pas de douzième bulletin."
    nyra fatigue "On y va."
    $ trial_end()
    $ hideGroup()
    "Je prends ma tablette. La discussion avec Iris du quinze est encore dans mes messages. Je retrouve Elen dans le couloir."
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue"),("elen","inquiet")], instant=True)
    elen reflexion "Tu peux regarder devant toi ? Je crois que je l'ai laissé par terre tout à l'heure. J'en ai emprunté un à Iris et maintenant je voulais le remettre avec ses affaires, mais je sais pas si c'est bien celui-là. Je sais même pas pourquoi je fais ça."
    noam fatigue "Il est là. Il est dans ma poche depuis hier. Je l'avais pris parce que j'avais plus de batterie."
    elen fatigue "Tu peux le garder. Enfin, non, c'est pas à moi de dire que tu peux. Je suis fatiguée. Désolée, je te dis des trucs et au bout de trois secondes ils ont changé."
    if devoures_choice == "denoncer":
        elen inquiet "Quand on va arriver, laisse-moi répondre la première si quelqu'un me parle. Même si je mets du temps. L'autre jour, quand t'as parlé, je me rappelle surtout que je savais plus où mettre mes mains."
        noam fatigue "D'accord. Je reste à côté ?"
        elen hesitation "Si je te le demande, oui."
    elif devoures_choice == "proteger":
        elen triste "Si je te demande de pas regarder mon sac, tu le regardes pas. Mais si quelqu'un demande ce que j'ai fait, je veux répondre, Noam. Tu dis pas oui à ma place pendant que je cherche mes mots."
        noam fatigue "J'allais pas… Si, peut-être. Je ferai attention."
    else:
        elen triste "Je te demanderai pas d'en reparler aujourd'hui. Je veux juste que tu me laisses dire que je t'ai vu. T'as pas disparu après que t'as mangé."
        noam fatigue "Non. Je suis encore là."
    pause .65
    "Je pose le chargeur dans la poche extérieure de son sac. Elle me regarde faire, puis garde la main sur la fermeture sans la tirer."
    elen fatigue "Tu sais, j'ai encore le carton que tu m'avais donné le vingt. Celui avec les trucs qu'on voulait manger."
    noam reflexion "T'as gardé ça ?"
    elen triste "Oui. Je pensais le jeter. Et puis je l'ai repris."
    noam fatigue "Tu peux le garder si tu veux."
    elen triste "Je sais. Je sais que je peux."
    pause .45
    noam triste "Je voulais juste dire que je te demanderai pas de le donner à quelqu'un."
    elen fatigue "D'accord. Et toi, t'as tout ?"
    noam reflexion "Je crois. J'ai laissé le sac vide dans ma chambre."
    elen inquiet "Tu vas pas revenir le chercher ?"
    noam fatigue "Non."
    elen triste "Bon. On devrait y aller."
    noam neutre "Ouais."
    "Elle prend son sac. Je l'accompagne jusqu'au sas."
    if devoures_policy == "collectif":
        jump devoures_final_collectif
    elif devoures_policy == "autorite":
        jump devoures_final_autorite
    else:
        jump devoures_final_rupture

# Durée cible : 5 à 10 minutes, selon lecture et choix.

label devoures_final_collectif:
    $ kd_ending_checkpoint("replay_devoures_collectif")
    scene bg_sas at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue"),("nyra","raison"),("tomas","raison"),("elen","neutre"),("mara","neutre")], instant=True)
    play sound "audio/sfx_paper.mp3" volume .22
    "Tomas a posé le registre ouvert sur une caisse vide. Il y a quelque chose d'écrit sous le témoignage de Mara. Je lis « Pas d'accord » et un nom. Mara remarque que je regarde."
    mara raison "Je suis pas d'accord avec Tomas, pas avec moi. Le texte passait de « on ne sait pas » à « on peut exclure », et j'ai pas vu à quel moment on avait appris quelque chose entre les deux."
    tomas reflexion "Tu as raison sur ça. J'avais voulu faire tenir l'arrivée de mercredi sur une seule page. On peut en prendre une autre."
    mara raison "C'était jeudi."
    tomas reflexion "C'était… Oui. Tu vois, garde-le, ça, aussi."
    nyra raison "Le règlement du stock s'arrête ici. Personne n'a à demander qui a droit à quoi une fois dans la navette. J'enlève la feuille d'astreinte. Si quelqu'un tient à la garder, qu'il en fasse une copie d'abord."
    "Nyra décolle l'angle. Je m'aperçois que j'avais prévu de retenir le papier par réflexe, juste pour m'assurer que personne ne le prendrait. Je range ma main."
    elen fatigue "Moi, je voudrais une ligne à moi avant qu'on parte. J'ai pas préparé un texte que vous allez aimer. Je crois même que j'arriverai pas à tout lire si tu me demandes de le faire ici."
    tomas reflexion "Tu peux l'écrire. On joint la page. Tu peux aussi garder la deuxième copie."
    elen reflexion "Et vous me croyez si je dis que je recommencerais pas ?"
    mara raison "Je sais pas. Je peux pas te dire que je te crois juste parce que la navette est là. Mais je vais pas brûler ta page non plus."
    $ close_up("elen")
    "Elen hoche la tête et écrit debout. Elle gomme trois fois le même mot. Nyra lui pousse le registre un peu plus près. Mon nom est déjà en bas, à côté de la correction sur l'heure."
    "Julian rejoint le groupe, suivi de Sael."
    $ showGroup([("noam","fatigue"),("nyra","raison"),("tomas","raison"),("elen","neutre"),("mara","neutre"),("julian","fatigue"),("sael","raison")], instant=True)
    julian fatigue "Excusez-moi. Est-ce que j'ai le droit d'ajouter quelque chose avant que vous fermiez ce dossier ?"
    nyra raison "Oui. Quoi ?"
    julian reflexion "Je voudrais qu'on mette la preuve du changement de calendrier avec la première page. Pas uniquement dans le dossier d'Elias."
    tomas raison "Elle y est. La modification et l'absence de notification visible."
    julian fatigue "Et il est écrit qu'on ne sait pas où étaient les caisses ?"
    noam raison "Oui."
    julian fatigue "D'accord. Je vais signer ça."
    mara reflexion "Tu signes parce que tu crois qu'on a trouvé la vérité ?"
    julian neutre "Non. Je signe parce que je crois qu'on a le droit de savoir ce qu'on n'a pas pu établir."
    sael raison "Je voudrais aussi un document qui n'ait rien à voir avec les provisions. La liste des affaires d'Iris. Ce que nous lui avons demandé, ce qu'elle nous a dit."
    nyra raison "Elle part avec la boîte. Sa famille décidera."
    elen triste "Je voudrais qu'ils sachent qu'elle était drôle."
    noam triste "Oui."
    mara fatigue "Je sais pas si on a le droit de leur parler comme si on était ses amis."
    sael raison "On peut leur dire ce qu'on a connu d'elle. Ils n'ont pas à nous répondre."
    tomas raison "Je vais laisser ma version à côté de la tienne. Je ne vais pas les fusionner."
    noam fatigue "Merci."
    julian reflexion "Donc quatre copies du dossier, avec les désaccords dans chacune ?"
    mara raison "Voilà. Tu pourras pas dire que t'avais pas ma version."
    julian fatigue "Très bien. Je vais essayer de ne pas être vexé que la mienne ne soit pas la seule."
    elen triste "Je veux aussi garder la mienne."
    nyra raison "Tu la gardes."
    "Je dépose la clé du frigo avec le dernier relevé. Je n'ai plus à l'emporter."
    play sound "audio/sfx_door.mp3" volume .24
    "Quand la porte s'ouvre, nous emportons quatre copies identiques du dossier, désaccords compris. La mienne va à Juliette d'abord. Je ne sais pas comment je vais m'y prendre pour lui en parler."
    $ hideGroup()
    scene bg_navette at adaptive_fullscreen with dissolve
    play music audio.music_grief_02 fadein 1.5 volume .50
    "Sur la rangée devant moi, Elen a laissé une place vide. Mara s'assied à l'autre bout. La place reste libre jusqu'au départ."
    scene black with fade
    "J'ai appris, en rentrant, que les premiers comptes rendus de notre séjour parlaient d'une victime sans donner son nom."
    "Deux semaines plus tard, Tomas m'envoie la version qu'il veut montrer aux journalistes. Elle comporte le témoignage d'Elen. Le mien aussi."
    if devoures_choice == "manger":
        "J'ai écrit que j'avais mangé. Ce n'est pas Tomas qui a mis cette phrase entre guillemets. Je l'ai écrite moi-même et j'ai refusé qu'il l'enlève."
    elif devoures_choice == "proteger":
        "J'ai écrit l'heure à laquelle j'aurais pu prévenir les autres. Je lui ai demandé de laisser aussi celle à laquelle je l'ai finalement fait."
    else:
        "J'ai écrit exactement ce que j'avais entendu dans la cafétéria. Pas que j'avais empêché ce qui s'était passé. Je ne l'avais pas empêché."
    "Une personne de la famille d'Iris demande qu'on lui remette les copies avant publication. Elle ne veut voir ni Elen ni moi. Nous acceptons."
    "Quand je lui remets le dossier, il reste des sections où nos versions ne coïncident pas. Notamment le vingt et un. La trace du changement de créneau est là. Elle me demande où étaient les caisses. Je dois lui dire que je ne sais pas."
    "On la laisse se faire son avis. Je ne sais pas si j'aurai un jour le courage de revenir lui dire bonjour."
    "Je rentre auprès de Juliette. Elle avait mis une assiette pour moi. Je lui demande si je peux m'asseoir à côté d'elle."
    "Elle me demande si je veux manger maintenant. Je lui réponds que non."
    "Elle laisse l'assiette sur la table et vient s'asseoir près de moi."
    stop music fadeout 1.0
    call devoures_finish("devoures_collectif") from _call_finish_devoures_collectif
    return
    # Durée : environ 3 minutes, en plus de la partie commune.

label devoures_final_autorite:
    $ kd_ending_checkpoint("replay_devoures_autorite")
    scene bg_sas at adaptive_fullscreen with dissolve
    play music audio.music_mystery_02 fadein .6 volume .35
    $ showGroup([("noam","fatigue"),("nyra","raison"),("tomas","raison"),("julian","agace"),("elen","neutre")], instant=True)
    "Un ruban au sol sépare les sacs comptés des autres. Julian attend depuis assez longtemps derrière le ruban pour écouter sa propre respiration."
    julian agace "Moi, je veux juste savoir pourquoi mon sac est devenu un cas particulier. J'ai deux cahiers. Il y a quatre jours, ça vous aurait fait plaisir que quelqu'un ait encore le courage d'écrire."
    nyra raison "Tu peux prendre tes cahiers. C'est l'attestation de restitution qu'on attend, pas ton sac. Recule un peu, laisse Tomas la place de finir."
    tomas reflexion "La caisse des effets d'Iris est dedans. Il faut choisir qui certifie la liste après l'atterrissage."
    elen reflexion "Est-ce que je peux garder le chargeur qu'il y a dans mon sac ? Je peux écrire que je l'ai pris. Ou dire pourquoi. Je sais pas comment il faut faire."
    "Je m'entends lui répondre de patienter. C'est sorti sans aucune difficulté, comme si elle était arrivée en retard à un guichet où je travaillais depuis des années."
    $ close_up("noam")
    noam fatigue "Mets mon nom. Pour la liste, et pour le reste aussi. Les chambres, les portions, les gens qu'on a obligé à venir s'expliquer. Je ne vais pas rentrer et laisser Nyra se débrouiller avec ça."
    nyra raison "Je ne te demande pas de me remplacer. Si tu signes, tu signes que c'étaient des décisions communes. Tu ne t'en serviras pas pour prétendre que tu as tout vu."
    noam fatigue "Je sais. Sauf que s'ils nous demandent qui doit continuer à vérifier les déclarations, c'est moi qu'il faut qu'ils rappellent. Sinon ils vont les perdre avant d'avoir fini de lire."
    julian reflexion "Et si quelqu'un voulait ne plus apparaître du tout dans ton cahier ?"
    noam fatigue "Il peut demander une correction."
    "Silence. Je pourrais encore dire que je plaisantais. Je regarde Julian, qui sait très bien que je ne plaisantais pas."
    tomas reflexion "Il n'y a pas de champ pour effacer une ligne, Noam. Tu veux que j'en ajoute un ?"
    "Je regarde la caisse. Puis je demande à Tomas de ne pas toucher au modèle avant qu'on soit rentrés."
    call reactions([("elen","inquiet"), ("julian","agace"), ("tomas","inquiet")]) from _call_devoures_30_registre_react
    "Elen ouvre la bouche. Elle n'insiste pas pour le chargeur."
    elen triste "Je peux m'asseoir à côté de Sael ?"
    noam raison "Attends, je vais t'indiquer ta place."
    elen inquiet "Mais elle est là, Sael. Je la vois."
    "Je regarde le tableau. La place qu'on lui a réservée est près de la sortie, avec quelqu'un chargé de l'accompagner."
    noam fatigue "Non. Tu sais pourquoi."
    "Sael nous entend. Elle s'avance, mais je lui fais signe d'attendre aussi."
    "Sael rejoint Elen, malgré mon signe."
    $ showGroup([("noam","fatigue"),("nyra","raison"),("tomas","raison"),("julian","agace"),("elen","neutre"),("sael","raison")], instant=True)
    sael raison "Je ne vois pas ce qui m'empêche de m'asseoir à côté d'elle."
    noam raison "La répartition a été faite. On ne va pas changer toutes les places maintenant."
    sael colere "Il y a onze personnes dans cette navette !"
    julian reflexion "Je suis disposé à lui céder mon siège."
    noam fatigue "Non, Julian. On ne va pas recommencer à négocier avec chaque personne."
    nyra raison "Noam. Les restrictions concernaient le stock. Nous quittons le Conclave."
    noam raison "Et je suis responsable de la restitution des affaires et de l'embarquement. J'aimerais qu'on le fasse correctement."
    sael raison "Qui t'a donné ce droit ?"
    pause .6
    call cutin("noam") from _call_devoures30_noam_autorite
    noam determine "On a décidé que je serais chargé de l'organisation. Si tu veux contester, tu le feras une fois qu'on sera rentrés."
    sael colere "Alors tu décides aussi quand j'ai le droit de contester ?"
    noam raison "Sael. On part."
    "Elle me fixe. Puis elle prend son sac et rejoint l'embarquement sans répondre."
    $ showGroup([("noam","fatigue"),("nyra","raison"),("tomas","raison"),("julian","agace"),("elen","neutre")], instant=True)
    julian fatigue "Je me demande à quel moment nous avons cessé de te demander de l'aide."
    noam raison "On a réussi à distribuer chaque portion. Tu le sais."
    julian fatigue "Oui. Je le sais."
    elen triste "Je peux monter, maintenant ?"
    noam raison "Oui."
    "Elle attend que je m'écarte. Je ne comprends qu'après quelques secondes que c'est moi qui bloque le passage."
    $ hideGroup()
    scene bg_navette at adaptive_fullscreen with dissolve
    play music audio.music_despair fadein 1.2 volume .48
    "J'avais une liste de personnes à appeler en rentrant. Je la plie en deux pour laisser de la place à la nouvelle."
    scene black with fade
    "Trois semaines après notre retour, on me demande de présenter une version du règlement du Conclave pour les prochains états d'urgence."
    "Il y a déjà un formulaire. On a conservé les lignes pour les retraits de provisions, les personnes à surveiller et les autorisations. On a ajouté une case pour les décisions contestées."
    "On m'a proposé d'en être le référent. Je n'étais pas obligé d'accepter."
    if devoures_choice == "manger":
        "Mon propre nom figure dans la première liste. J'ai demandé qu'il soit visible mais que personne ne puisse modifier la décision sans passer par moi."
    elif devoures_choice == "proteger":
        "On a mis un astérisque à côté de mon nom pour le retard de signalement. J'ai expliqué que la situation était exceptionnelle. On a enlevé l'astérisque."
    else:
        "On a fait apparaître mon nom dans les signalements recevables. J'ai demandé qu'on ne le diffuse pas pour des raisons de confidentialité."
    if devoures_final_ballot == "contre":
        "Des gens me demandent si le rejet du dernier amendement change quoi que ce soit aux sanctions. Je leur réponds que ce n'est pas à moi de les discuter lorsque la décision a déjà été prise."
    else:
        "Les gens veulent savoir s'ils pourront contester la sanction décidée par Kami. Je leur réponds que le formulaire comporte une procédure de recours."
    "Juliette m'écrit qu'elle a déjà préparé le repas."
    "Le responsable du service m'a laissé un commentaire sur la procédure : il demande si l'on peut retirer une mesure lorsque la personne concernée n'a plus besoin d'être surveillée."
    "Je lui réponds que l'on pourra revoir chaque cas individuellement. Il me demande qui doit valider la levée."
    "Je commence à écrire « le responsable du service ». Je remplace par mon nom."
    "Une notification arrive de Juliette."
    "« Noam, tu viens ? »"
    "Je regarde le dossier. Il me reste seulement deux décisions à valider."
    "« J'arrive. »"
    "Je n'envoie pas le message."
    "Je ferme son message pour examiner la dernière contestation. Le formulaire ne prévoit pas de date de fin pour les restrictions. Je le valide quand même."
    stop music fadeout 1.0
    call devoures_finish("devoures_autorite") from _call_finish_devoures_autorite
    return
    # Durée : environ 3 à 4 minutes, en plus de la partie commune.

label devoures_final_rupture:
    $ kd_ending_checkpoint("replay_devoures_rupture")
    scene bg_sas at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue"),("nyra","raison"),("kael","neutre"),("sael","neutre"),("lysa","blase"),("elen","neutre")], instant=True)
    "Nyra a une page qui attend nos signatures. En haut : « Déclaration commune ». Sael la tient par un coin pour qu'elle ne glisse pas."
    sael raison "Je peux signer que j'étais là. Pour le reste, non. Tu peux écrire que je ne veux pas, si ça t'aide à fermer ton dossier."
    nyra raison "J'ai pas besoin de signer à ta place. Je veux savoir ce que vous me laissez dire quand on me demandera ce qui s'est passé. Je ne peux pas simplement lever les bras et dire qu'on était onze et que j'ai pas leurs numéros."
    kael reflexion "Tu peux leur laisser le mien si je te le donne. Pas si tu l'as récupéré dans un registre."
    lysa blase "Le mien est dans la tablette. Personnellement, j'espère qu'elle va le perdre."
    elen reflexion "Je vais dire ce que j'ai fait. À qui je dois le dire ? Je dois le dire devant tout le monde ? Ça m'aiderait de savoir à qui, au moins, pour arrêter de le répéter dans ma tête."
    $ close_up("noam")
    noam fatigue "Je peux t'accompagner pour la première fois. Par contre je ne vais pas raconter la suite pour toi et je ne vais pas te dire de la taire non plus. On a assez passé de temps à choisir pour les autres."
    nyra reflexion "Et si deux districts publient deux versions qui s'annulent ?"
    noam fatigue "Quelqu'un nous demandera peut-être de leur parler. Cette fois, on pourra leur répondre sans tenir la porte du stock."
    pause .7
    play sound "audio/sfx_paper.mp3" volume .15
    "Sael repousse la feuille vers Nyra. Elle ne s'arrache pas, elle ne disparaît pas. Ça reste un texte qu'une personne a écrit et que d'autres n'ont pas signé."
    sael raison "Je vais appeler quelqu'un à Limen avant de savoir ce que tu as dit, Nyra. Je préfère te prévenir."
    nyra raison "D'accord. Évite de dire que j'ai essayé de t'en empêcher si je ne l'ai pas fait."
    sael raison "D'accord."
    lysa raison "Attendez. Je viens de voir une phrase qui dit qu'on a tous accepté de rester dans nos chambres le vingt-trois."
    nyra reflexion "C'est une première version. On peut la corriger."
    lysa fatigue "Non. Je veux pas passer les cinq prochaines années à vérifier ce que t'écris sur moi."
    kael raison "On peut lui donner les éléments qu'on a. Pas lui demander de parler pour nous."
    sael fatigue "Et si la famille d'Iris reçoit onze lettres différentes ?"
    noam fatigue "Elle recevra ce qu'on choisira de lui donner. Elle n'est pas obligée de les lire."
    elen triste "J'ai peur que quelqu'un lui envoie ma lettre avant que je puisse lui parler."
    nyra raison "Tu peux la garder avec toi jusqu'à ce que tu sois prête."
    kael reflexion "Et si quelqu'un raconte que c'était Noam qui dirigeait la garde ?"
    noam raison "Je pourrai dire que j'ai rendu la clé. Elias a vu qui l'avait au dernier inventaire."
    lysa fatigue "Oui. Mais s'il raconte ça à des gens qui te connaissent pas, tu pourras pas leur répondre à tous."
    noam fatigue "Je sais."
    sael raison "Il y aura des gens qui ne voudront entendre qu'une version. On ne pourra rien y faire."
    nyra fatigue "J'aimerais que vous me préveniez si quelqu'un publie des informations sur Iris. Pas pour vous demander de les retirer. Pour que sa famille ne le découvre pas par hasard."
    elen triste "D'accord."
    kael raison "Moi aussi."
    lysa raison "On peut faire ça. Sans signer ton papier."
    nyra fatigue "Très bien."
    "Nyra conserve sa déclaration sans chercher de nouvelles signatures."
    noam fatigue "Et la clé ?"
    nyra raison "Je l'ai laissée au frigo. Elle ne sert plus à rien."
    kael neutre "Tant mieux."
    "Pour la première fois, nous avançons vers la porte sans attendre qu'une personne nous dise de le faire."
    $ hideGroup()
    scene bg_navette at adaptive_fullscreen with dissolve
    "Kael s'assied derrière moi. Elen a pris le siège contre le hublot et tient son sac sur ses genoux. Lysa traverse pour lui demander si elle peut s'asseoir à côté. Elle ne me regarde pas pour savoir quoi faire quand Elen lui dit oui."
    "Je rouvre ma déclaration. Il y a mon nom en haut et aucun autre en bas. Je n'ajoute personne."
    play music audio.music_mystery_01 fadein 1.4 volume .38
    scene black with fade
    "Une semaine après l'atterrissage, le premier article attribue à Nyra la version officielle du Conclave. Puis quelqu'un publie la lettre d'Elias. Elle dit autre chose."
    "Julian m'appelle trois fois pour me demander de le contredire. Il dit que les gens vont croire tout et n'importe quoi si nous ne parlons pas ensemble. Je raccroche à la troisième fois sans avoir répondu."
    "Je transmets mon propre récit aux proches d'Iris. Je leur donne la date, l'heure et ce dont je me souviens. Même quand ça ne m'arrange pas."
    if devoures_choice == "manger":
        "Je m'arrête avant la phrase concernant le repas. Je la laisse telle qu'elle est. Je leur dis ce que j'ai fait."
    elif devoures_choice == "proteger":
        "Je leur explique que j'ai attendu le lendemain pour dire ce que j'avais vu. Je ne leur demande pas de comprendre pourquoi."
    else:
        "Je leur dis que j'ai parlé, mais qu'Iris était déjà morte quand je l'ai fait."
    "Un journaliste m'envoie une citation qui m'est attribuée. Je ne l'ai jamais prononcée. Je lui transmets mon récit et il me répond qu'il a déjà publié l'article."
    "Le lendemain, une autre publication contredit la première. Ni l'une ni l'autre n'explique ce que le journal du sas permet réellement d'établir."
    "Je reçois une demande des proches d'Iris. Ils veulent savoir pourquoi la livraison a été avancée. Je leur transmets les éléments d'Elias. Je ne leur invente pas la réponse que nous n'avons pas obtenue."
    "Le lendemain, je reçois un message d'Elen. Elle me demande si je peux lui envoyer l'adresse à laquelle j'ai écrit. Je lui réponds. Je ne lui demande pas de me montrer sa lettre."
    "Je ne sais pas ce qu'ils lui diront."
    "Elen a trouvé quelqu'un à qui parler de son côté. Elle ne me dit pas ce qu'elle lui a raconté. Je ne lui demande pas de relire son témoignage."
    "Je n'ai plus accès au registre du Conclave. Si quelqu'un doit me poser une question, il a mon numéro."
    "Kael m'envoie une photo d'une table. Quatre chaises mal rangées, aucun carton avec un nom dessus. Il me demande si je viens manger chez lui un dimanche."
    "Je lui réponds oui. Puis j'efface mon message et je lui demande à quelle heure."
    stop music fadeout 1.0
    call devoures_finish("devoures_rupture") from _call_finish_devoures_rupture
    return
    # Durée : environ 3 minutes, en plus de la partie commune.
