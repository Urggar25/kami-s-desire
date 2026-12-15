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
    play music audio.music_politics fadein .7 volume .43
    call trial_intro(subtitle=_("JOUR [current_day]")) from _call_devoures_j30_intro
    $ showGroup([("noam","fatigue"),("nyra","raison"),("julian","agace"),("tomas","raison"),("kael","neutre"),("sael","neutre"),("elias","fatigue"),("mara","neutre"),("ryn","agace"),("lysa","blase"),("elen","neutre")], instant=True)
    "Personne ne cherche à fermer la porte. Je vois deux sacs laissés dehors contre la cloison. Lysa a gardé le sien sur ses genoux."
    julian reflexion "On sait si les chaussures sont comprises dans ce qu'on oublie, ou si on peut encore reconnaître les nôtres après ?"
    lysa blase "Ne leur pose pas la question. Ils vont te demander de les laisser ici pour aller plus vite."
    julian agace "Ah. Sans chaussures et sans mémoire, magnifique sortie. J'aurais cru qu'au moins un de ces deux éléments était nécessaire pour rentrer chez moi."
    sael raison "Tu pourras rentrer chez toi, Julian. On parle des gens à qui ça va arriver un jour et qui ne seront pas dans cette salle pour savoir ce qu'on s'est dit."
    elen reflexion "Est-ce qu'on saurait ce qu'on a fait ? Après. Est-ce qu'on nous le redirait ?"
    tomas reflexion "Ce n'est pas écrit. On a demandé, mais ça ne fait pas partie du texte."
    elen fatigue "Ah. D'accord. Je demandais juste."
    $ hideGroup()
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Dernier scrutin de cette édition. La proposition est la suivante : quiconque transgresse un Commandement verra désormais sa mémoire effacée, plutôt que d'être éliminé."
    kami "Vous pouvez voter."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue"),("nyra","raison"),("julian","agace"),("tomas","raison"),("kael","neutre"),("sael","neutre"),("elias","fatigue"),("mara","neutre"),("ryn","agace"),("lysa","blase"),("elen","neutre")], instant=True)
    $ hideGroup()
    $ vote_phase3_amendment_override = _("Quiconque transgresse un Commandement verra désormais sa mémoire effacée, plutôt que d’être éliminé.")
    $ vote_phase3_time_left = 10
    $ vote_phase3_hover_side = None
    $ vote_phase3_player_choice = None
    $ renpy.block_rollback()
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
    stop music fadeout 1.0
    "Je prends ma tablette. Il y a encore sur l'écran d'accueil la discussion avec Iris du quinze. Je cherche Elen. Je la retrouve dans le couloir, penchée sur un sac ouvert. Elle cherche son chargeur."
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
    play sound "audio/sfx_door.mp3" volume .24
    "Quand la porte s'ouvre, personne ne prend le registre. Il faut que je demande qui l'emporte. Cette fois, quatre personnes me répondent. Quatre copies. La mienne va à Juliette d'abord. Je ne sais pas comment je vais m'y prendre pour lui en parler."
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
    "Quand je lui remets le dossier, il reste encore des sections où nos versions ne coïncident pas. Notamment le vingt et un. Personne n'a pu expliquer où était passée la livraison."
    "On la laisse se faire son avis. Je ne sais pas si j'aurai un jour le courage de revenir lui dire bonjour."
    "Je rentre auprès de Juliette. Elle avait mis une assiette pour moi. Je lui demande si je peux m'asseoir à côté d'elle."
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
    "Elen a trouvé quelqu'un à qui parler de son côté. Elle ne me dit pas ce qu'elle lui a raconté. Je ne lui demande pas de relire son témoignage."
    "Je n'ai plus accès au registre du Conclave. Si quelqu'un doit me poser une question, il a mon numéro."
    "Kael m'envoie une photo d'une table. Quatre chaises mal rangées, aucun carton avec un nom dessus. Il me demande si je viens manger chez lui un dimanche."
    "Je lui réponds oui. Puis j'efface mon message et je lui demande à quelle heure."
    stop music fadeout 1.0
    call devoures_finish("devoures_rupture") from _call_finish_devoures_rupture
    return
    # Durée : environ 3 minutes, en plus de la partie commune.
