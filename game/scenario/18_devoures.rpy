# J18 — Une journée sans bulletin. La pénurie devient un problème de confiance.
# Les choix relationnels ne changent pas le résultat du scrutin.
default devoures_j18_position = "indecis"
default devoures_j18_provisions_choice = "aucun"
default devoures_j18_iris_help = False
# Portions d'Iris gardées pour le matin de J19 après le choix de Tomas.
default devoures_j18_iris_portions = 0

label devoures_j18:
    $ current_day = 18
    $ day_id = 18
    $ roadmap_set_current("day_devoures_18")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    $ devoures_j18_position = "indecis"
    $ devoures_j18_provisions_choice = "aucun"
    $ devoures_j18_iris_help = False
    $ devoures_j18_iris_portions = 0
    $ scripted_room_current = "chambre"
    scene bg_chambre at adaptive_fullscreen with fade
    $ kd_music_cue(audio.music_daily_01, fadein=1.5)
    "Je me lave les dents avant de partir. Je me rince deux fois. J'aimerais bien qu'il reste un peu du goût."
    "J'ouvre une note sur ma tablette. J'écris : « Le soleil, Juliette l'avait dessiné en haut à gauche. »"
    "Je le vois très bien, jusqu'à ce que j'essaie de me rappeler comment la feuille était accrochée. Le soleil est à droite."
    "Je relis « à gauche ». J'efface juste ces deux mots, puis je verrouille l'écran."
    "Je bois un verre d'eau. J'ai mal au ventre dès la fin du premier verre. Je laisse la bouteille sur le bureau."
    $ current_scene_active = "_DEV18_CAFE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_devoures_j18_exit_chambre
    call CORRIDOR_NAVIGATION("dortoir") from _call_devoures_j18_walk_cafe
    $ current_scene_active = None
    scene bg_devoures_cafeteria_locked at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein 1.0 if_changed
    $ showGroup([("julian", "reflexion", .14), ("elen", "neutre", .31), ("mara", "neutre", .47), ("nyra", "raison", .63), ("noam", "fatigue", .81)], instant=True)
    "Je m'arrête à l'entrée. Elen écrit au feutre sur une toile étalée en travers de deux tables. Julian est penché sur son épaule ; Nyra a déjà poussé les chaises contre le mur."
    noam surpris "Euh... vous faites quoi ?"
    elen neutre "Une banderole pour Kami. C'est celle du baby-foot. Retourne le coin, tu vas voir."
    noam reflexion "Et vous allez la mettre où ?"
    julian reflexion "Devant la caméra. Je compte lui demander d'avancer la livraison, mais j'aimerais qu'elle voie qu'on est plusieurs à le lui demander."
    "Elen pose la pointe du feutre sur la toile. Julian se penche encore."
    julian determine "Plus grand, Elen. Il faut que Kami puisse le lire sans avoir à prétendre que la caméra n'est pas assez bonne."
    elen inquiet "J'en suis au premier mot. Si je fais toutes les lettres comme ça, on va finir sur le mur."
    mara agace "Écris juste « Avance la livraison ». Elle a pas besoin d'un discours pour comprendre qu'on a faim."
    noam reflexion "T'as une autre couleur ? Sur ce coin-là on voit encore les règles du baby-foot à travers."
    elen neutre "Il y a du noir dans ma poche. Tu peux prendre le feutre ? J'ai les doigts pleins de bleu."
    "Je lui tends le feutre sans le déboucher. Elle me regarde jusqu'à ce que je comprenne."
    nyra raison "Mara, tiens l'autre bout. Noam, prends la table par le bord, il faut dégager le passage avant qu'on nous demande d'enlever tout ça. Julian, répète-moi ce que tu vas lui demander."
    julian determine "Une livraison. Pas des excuses, pas une confirmation de réception. De quoi manger et une heure à laquelle nous pouvons l'attendre."
    mara agace "Dis ça. Et si t'as envie d'ajouter un préambule, bois un verre d'eau à la place."
    julian agace "Je n'ai pas attendu d'avoir mal à l'estomac pour comprendre ce qu'était une phrase courte, Mara."
    "Mara tire trop fort sur la toile. Elen relève le feutre juste à temps."
    elen inquiet "Bougez plus. Le dernier mot déborde. Laisse-moi le finir comme ça."
    if devoures_public_stock > 0:
        mara raison "Et ce qui est derrière la vitre ? On fait quoi, on le regarde toute la journée ?"
        "Je touche la clé dans ma poche. Mara regarde ma main. Je la sors de ma poche sans la clé."
        nyra raison "Il reste [devoures_public_stock] portions dans le frigo. On les partage ce soir, à la cafétéria. On prévient tout le monde et Elen note ce qu'on sort. Ça nous laisse demain et le lendemain à tenir. Après, la livraison est censée arriver."
        elen inquiet "On garde une soucoupe pour ceux qui peuvent pas venir ? Iris, par exemple."
        nyra raison "Oui. Même quantité que les autres. Et si quelqu'un te demande sa part maintenant, tu lui dis de venir me voir."
        mara agace "Je viens de te le demander."
        nyra raison "Et je viens de te répondre."
    else:
        nyra fatigue "Le frigo est vide. Je vais pas faire revenir tout le monde ce soir pour rien. Julian, demande-lui une date plus proche."
    "Elen replie le coin de la banderole qui porte encore les règles. Je l'aide à la tenir pendant que Julian se place devant la caméra."
    stop music fadeout 1.2
    $ close_up("julian", t=.18)
    julian neutre "Kami. C'est Julian. Je ne t'appelle pas pour déposer une réclamation de plus. Tu nous as fait venir ici, tu as fixé la date des livraisons et tu contrôles tous les moyens de quitter cette station."
    julian reflexion "Le quatorze, tes systèmes ont confirmé que la livraison était complète. Le seize, les étagères étaient vides. La prochaine livraison est annoncée pour le vingt et un. Je voudrais simplement savoir comment tu comptes faire tenir douze personnes jusque-là."
    julian colere "Tu peux nous donner une explication, un calcul, même une mauvaise nouvelle. Mais il faut que tu nous répondes autrement qu'en nous disant que notre demande est enregistrée."
    $ release_cam(t=.16)
    "Il regarde le voyant. On attend avec lui. Elen a commencé à tordre le bord de son carnet entre deux doigts."
    pause .6
    julian reflexion "Kami ?"
    mara raison "Elle t'a entendu. Elle nous entend quand on parle d'autre chose."
    julian agace "Je sais. J'aurais aimé qu'elle me le confirme."
    elen inquiet "Peut-être qu'elle a pas encore fini de calculer ? Ça doit faire beaucoup de choses à vérifier."
    nyra fatigue "On n'a pas reçu de nouveau message. Et aucun horaire de livraison n'a changé."
    call cutin("julian") from _call_devoures_j18_julian_camera
    julian colere "Kami, si tu comptes attendre qu'on ne soit plus capables de demander, dis-le au moins maintenant. Ça nous évitera de te poser la question tous les matins."
    call reactions([("elen", "inquiet"), ("nyra", "reflexion"), ("mara", "neutre")]) from _call_devoures_j18_camera
    "Pas un mot. Julian repose lentement sa tablette. Cette fois, il ne cherche plus la caméra du regard."
    julian fatigue "Bon. Si vous voulez oublier les cinq dernières minutes, je ne vous en voudrai pas."
    mara neutre "On t'a écouté. C'est elle qui ne l'a pas fait."
    julian reflexion "Elle a écouté. C'est justement ce qui m'énerve."
    noam reflexion "Tu pensais vraiment qu'elle allait parler avec nous ?"
    julian fatigue "Je pensais qu'elle réagirait au moins à la dernière phrase. J'avais peur d'avoir l'air ridicule. Je crois que j'aurais préféré ça à parler tout seul."
    nyra raison "Tu lui as demandé quelque chose de précis. Laisse-moi terminer les demandes écrites. Pour le reste, on verra cet après-midi."
    "Julian regarde l'heure sur sa tablette. Il la tourne pour que nous la voyions aussi."
    julian neutre "À quatorze heures, elle nous demandera nos bulletins. Là, elle trouvera le moyen de nous parler."
    mara reflexion "Tu veux qu'on fasse quoi ? Qu'on reste tous à la cafétéria ?"
    julian determine "Non. Je veux qu'on y aille. Qu'on écoute. Et qu'on ne lui donne aucun bulletin."
    elen inquiet "C'est bien le vote sur les stocks des districts ?"
    julian reflexion "Oui. Je propose qu'on ne dépose rien tant qu'elle refuse de nous répondre sur la livraison. Je ne veux pas décider à ta place."
    mara agace "C'est bien la première fois que tu le précises."
    nyra raison "C'est une proposition, pas une consigne. Si quelqu'un veut voter, il vote. On en parlera au Conclave."
    noam fatigue "On lui demande une date plus proche que le vingt-et-un. Si elle nous répond, on voit ce qu'on fait. Mais dites-le là-bas, pas juste entre nous."
    "Personne ne répond tout de suite. Julian décroche un coin de la banderole. Elen attrape l'autre."
    $ hideGroup()
    $ current_period = "Après-midi"
    $ current_scene_active = "_DEV18_CONCLAVE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_devoures_j18_exit_cafe
    call CORRIDOR_NAVIGATION("cafeteria") from _call_devoures_j18_walk_conclave
    $ current_scene_active = None
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    play music audio.music_politics fadein .8 if_changed
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_devoures_j18_trial
    $ trial_session_group([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    "Presque toutes les places sont occupées. Devant celle d'Iris, le terminal est allumé."
    noam inquiet "Iris vient pas ?"
    elen inquiet "Elle a mal à la tête. Elle m'a dit qu'elle allait se reposer dans sa chambre. J'ai pas insisté."
    "Ryn parle déjà assez fort pour que je l'entende depuis la porte."
    sael raison "Vous pouvez éviter de vous mettre déjà en colère ? On n'a même pas commencé."
    ryn agace "Je suis assis, Sael. J'ai pas ouvert la bouche."
    lysa blase "Tu viens de l'ouvrir."
    ryn fatigue "Très bien. Je recommence. Je vais me taire."
    julian reflexion "Ce serait une excellente répétition pour ce que j'ai proposé ce matin."
    tomas raison "Justement, il faudrait qu'on parle de cette proposition. Je voudrais voir le texte de l'amendement avant que tout le monde décide de ne pas voter."
    mara agace "On en a parlé ce matin. T'étais pas à la cafétéria."
    tomas fatigue "Et c'est ça, le problème. Je suis arrivé et on m'a dit qu'on votait pas. J'aurais bien aimé être là quand vous en avez parlé."
    julian agace "Je n'ai jamais dit que les autres n'avaient pas le droit de voter."
    tomas raison "Tu as demandé que nous soyons tous là et que personne ne dépose de bulletin. Ça ressemble quand même à une consigne."
    julian reflexion "À une consigne ? Non, à une protestation collective. Les mots sont importants."
    mara agace "Vous allez pas vous disputer sur le mot « consigne ». C'est lui qui a proposé l'idée, pas un ordre militaire."
    kael raison "Sauf que quand on arrive ici et que tout le monde parle comme si c'était décidé, on a plus l'impression de choisir."
    ryn colere "Mais choisissez, alors ! Personne vous attache les mains !"
    elias reflexion "Y a un truc que je trouve pas dans le règlement. Ils expliquent ce qui se passe si le texte est rejeté. Mais si personne ne vote, il se passe quoi ?"
    tomas raison "Justement. Le texte tombe quand même. Et c'est pas Kami qui perd quelque chose : c'est les gens pour qui on était censés voter."
    ryn colere "Les gens que je représente, ils savent ce que c'est de manquer de nourriture. Je suis certain qu'ils préféreraient qu'on arrête de faire semblant que tout va bien."
    tomas agace "Et moi, je suis certain que tu ne peux pas parler pour chacun d'eux comme si tu les avais tous interrogés ce matin."
    ryn agace "Tu veux que je leur demande ? Donne-moi un moyen de les appeler. Parce que je te rappelle qu'on ne peut même pas sortir chercher du pain."
    sael raison "C'est pas la même question, Ryn. On ne dit pas que tu n'as pas le droit d'être en colère."
    ryn colere "Ça tombe bien, j'avais pas besoin de votre permission."
    sael colere "Je suis pas ta surveillante ! Je te demande juste de nous écouter une minute."
    "Ryn recule sa chaise de quelques centimètres. Il s'apprête à répondre, mais Tomas a déjà repris."
    tomas raison "Si on boycotte aujourd'hui et qu'elle laisse la livraison au vingt-et-un, qu'est-ce qu'on fait au prochain scrutin ? On boycotte encore ? Et celui d'après ?"
    julian reflexion "Je ne sais pas. Ça dépendra de sa réaction."
    tomas fatigue "D'accord. Mais on sait même pas ce qu'on fera si elle répond pas. On peut pas reprocher ça aux gens qu'on représente."
    mara raison "On peut essayer une fois. Ça n'oblige pas à recommencer."
    elen inquiet "Mais le texte, c'est peut-être quelque chose qu'on voulait tous voter, non ?"
    elias fatigue "J'ai vu l'annonce avant-hier, mais j'avais pas lu le texte en entier. Ils doivent publier tout ce qu'ils ont en stock ?"
    nyra raison "Les quantités et la date du prochain ravitaillement, district par district. Vous avez le texte sur vos terminaux. Lisez-le avant de dire ce que vous allez faire."
    mara colere "Nyra, on a passé toute la matinée à attendre une réponse !"
    nyra raison "Oui. Et je n'en ai pas reçu. Moi non plus, j'ai pas envie de voter. Ça veut pas dire que je peux décider pour Tomas."
    mara agace "Je te donne aucun droit, j'essaie juste qu'on fasse quelque chose ensemble."
    lysa raison "On peut être ensemble et ne pas appuyer sur les mêmes boutons. C'est ce qu'on fait depuis quinze jours."
    julian agace "Je voudrais quand même que ça se voie. Sinon, notre message sera noyé dans les abstentions ordinaires."
    tomas reflexion "Le bouton « Abstention », c'est quand tu veux déposer un bulletin sans dire oui ou non. Si tu veux boycotter, tu n'ouvres pas le bulletin."
    elias reflexion "Même si j'ouvre le bulletin et que j'attends sans rien choisir ?"
    tomas raison "Si tu ouvres le bulletin et que le temps s'écoule, ça compte aussi comme une abstention. Tu peux lire le texte, mais n'ouvre pas le bulletin si tu veux boycotter."
    elias fatigue "Ah, merde. J'allais appuyer dessus."
    elen surpris "Ah, moi j'allais appuyer sur « Abstention ». Je pensais que c'était justement pour dire qu'on participait pas."
    lysa blase "C'est le mot qu'on utilise qui t'a embrouillée. Là, on parle de ne rien envoyer du tout."
    elen neutre "D'accord. Je laisse la page du texte ouverte, alors."
    kael raison "Laissez au moins les tablettes allumées. On peut lire le texte sans voter."
    ryn agace "Tu comptes voter, toi ?"
    kael colere "Je viens de dire que je veux qu'on puisse regarder le texte. Pourquoi tu me demandes tout de suite ce que je vais faire ?"
    ryn colere "Parce que je voudrais savoir si on va vraiment faire ce boycott ou juste en parler jusqu'à ce qu'on ait reçu une livraison."
    mara raison "Il va pas y avoir une livraison parce qu'on parle cinq minutes de plus."
    ryn agace "Merci, Mara. J'avais pas remarqué."
    sael fatigue "Vous êtes épuisants. Personne ne vous demande de vous aimer. Juste de laisser les gens finir leurs phrases."
    julian sourire "J'aurais pu faire cette remarque moi-même, avec beaucoup plus d'élégance."
    lysa blase "Et on aurait mis dix minutes de plus."
    noam reflexion "On est quand même onze à faire le même constat. Kami nous laisse sans réponse et on n'a aucun autre moyen de la joindre."
    nyra raison "J'ai déposé deux demandes supplémentaires depuis ce matin. Elles sont enregistrées, elles aussi."
    elias raison "J'ai fait le tour des menus. J'ai trouvé où faire une demande à Kami, mais rien pour joindre les gens qui s'occupent des livraisons."
    elen inquiet "Et si elle nous dit d'attendre le vingt-et-un ?"
    if devoures_public_stock > 0:
        noam fatigue "Elle peut venir voir elle-même. Ce qu'on a mis de côté, on le partage ce soir. Après, y a plus rien."
    else:
        noam fatigue "Elle peut venir voir elle-même. Le frigo est vide et la prochaine livraison est encore dans trois jours."
    tomas raison "J'ai pas dit que je voulais rien faire. Je dis que si on laisse passer ce texte, c'est pas juste pour faire chier Kami."
    ryn colere "Tu peux aussi voter contre. Comme ça tu l'auras examiné, ton texte, et tu l'auras quand même rejeté."
    tomas agace "Tu sais très bien que ce n'est pas la même chose !"
    ryn agace "Je sais que dans les deux cas, on sera encore là demain à attendre."
    mara raison "Pour une fois, il a pas complètement tort."
    sael raison "Il n'a pas complètement raison non plus. Le résultat du vote va s'appliquer en dehors de cette station. C'est pas rien."
    julian reflexion "J'entends l'objection. Mais Kami tient manifestement à ce que nous soyons présents et que nous votions. C'est la seule prestation que nous pouvons réellement refuser."
    noam reflexion "Pourquoi t'es sûr qu'elle y tient ?"
    julian fatigue "Je ne suis pas sûr. J'espérais simplement que, pour une fois, elle aurait besoin de quelque chose que nous pouvons lui retirer."
    "Julian regarde le grand écran. Pour une fois, personne ne reprend derrière lui."
    nyra raison "Je ne voterai pas aujourd'hui. C'est mon choix. Et après le vote, je veux pas vous entendre demander des comptes à vos voisins."
    mara agace "Je te rappelle qu'on n'est pas des enfants."
    nyra colere "Alors comportons-nous comme des adultes. Surtout quand on est en désaccord."
    elen inquiet "Si je me lève pour prendre de l'eau, je vais pas être obligée de dire pourquoi ?"
    sael raison "Non, Elen. Tu peux te lever."
    "Elen serre son verre entre ses mains. Tomas, lui, a déjà ouvert le texte sur sa tablette."
    $ wide_shot(t=.14)
    "Julian regarde le grand écran et range une dernière fois son discours. Il ne le relit pas."
    julian neutre "J'avais préparé quelques mots pour le début du scrutin. Je crois que je vais les garder pour moi."
    lysa blase "Tu peux la garder pour quand on aura à nouveau du pain."
    julian reflexion "Je te remercie de ton soutien, Lysa."
    mara raison "La prochaine fois, demande d'abord qui est avec toi. Ça nous fera gagner du temps."
    julian fatigue "C'est noté."
    "Il sourit à peine. Pour une fois, il n'ajoute pas de dernière phrase."
    stop music fadeout .5
    play sound "audio/sfx_beep.mp3"
    $ hideGroup()
    if not kd_trial_live():
        show screen kami_broadcast_ui
    $ kd_music_cue(audio.music_kami, fadein=1.2)
    kami professeur "Il est quatorze heures. Le scrutin du dix-huitième jour est ouvert. J'attends vos bulletins." id devoures_j18_59e65d35 (diffusion="conclave")
    kami taquin "Oh ? Vous avez l'air particulièrement sages aujourd'hui. Julian, dois-je m'attendre à un autre discours ?"
    kami professeur "Peu importe. Les terminaux sont à votre disposition. À vous de choisir."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    $ trial_session_group([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    "Je retourne mon terminal. Tomas conserve le sien face à lui. Julian croise les mains et cherche un regard approbateur. Il n'en trouve aucun."
    julian reflexion "Je voyais ça autrement."
    mara agace "Chut. On doit se taire, tu te souviens ?"
    julian fatigue "J'ai compris."
    "Le ventilateur est plus bruyant que d'habitude. Ou peut-être qu'on n'a simplement jamais essayé de l'écouter aussi longtemps."
    $ wide_shot(t=.14)
    pause .4
    elen inquiet "Je peux aller chercher de l'eau maintenant, du coup ?"
    sael neutre "Tu peux. On a dit que tu pouvais."
    elen fatigue "Oui. Pardon. C'était pour Iris, je voulais lui en apporter avant qu'elle se rendorme."
    "Elen se lève. Elle a déjà fait un pas quand elle revient chercher son verre. Elle le prend et se dirige vers la porte."
    if kd_trial_live():
        $ trial_leave("elen", animated=True)
    else:
        $ group_exit("elen", animated=True)
    "Tomas fait défiler le texte. Son doigt s'arrête au-dessus de l'icône qui ouvre le bulletin."
    ryn agace "Tomas. Regarde-moi deux secondes. Tu vas voter ou pas ?"
    tomas fatigue "Si je te réponds, tu vas me laisser lire ?"
    "Ryn ne répond pas. La main de Tomas reste au-dessus de l'écran."
    menu:
        "Laisser Ryn attendre sa réponse.":
            $ devoures_j18_position = "boycott"
            "Je baisse les yeux vers mon propre terminal. Dans le reflet, je vois Tomas tourner la tête vers moi."
            ryn colere "J'te demande pas pour quoi tu votes. Je veux savoir si tu fais le boycott avec nous."
            tomas agace "Je ne voterai pas. Ça te suffit ou tu veux que je retourne la tablette pour que tu voies ?"
            "Il la retourne avant que Ryn réponde. Il garde la main à plat dessus, même quand Ryn se rassoit."
        "Demander à Ryn de détourner les yeux.":
            $ devoures_j18_position = "liberte"
            noam raison "Ryn. Regarde-moi, moi. Il n'a pas à te répondre."
            ryn agace "Je veux juste savoir si on fait encore ça ensemble."
            noam agace "Tu pourras lui demander quand ce sera fini. Là, tu le regardes voter."
            "Ryn se renfonce dans sa chaise. Tomas poursuit sa lecture. Je regarde le voyant de la caméra jusqu'à ce que j'entende sa tablette cogner la table."
            tomas fatigue "Je ne vote pas, aujourd'hui. Je tenais à finir de lire."
    "Lysa a replié ses bras sur la table. Elias essaie de déterminer si le petit voyant de son terminal s'éteint tout seul. Nyra ne bouge plus."
    pause .55
    "Je pense à la faim, à Julian debout devant le frigo, aux regards échangés sans qu'on ose demander quelque chose. Au bout d'un moment, j'entends même plus le ventilateur. J'attends juste le bip."
    play sound "audio/sfx_beep.mp3"
    $ hideGroup()
    if not kd_trial_live():
        show screen kami_broadcast_ui
    kami professeur "Ah, c'était donc ça ! Vous avez organisé quelque chose. J'aurais aimé que vos débats soient toujours aussi courts." id devoures_j18_e80b2b19 (diffusion="conclave")
    kami taquin "Une séance entière sans un seul bulletin... Vous auriez pu me prévenir, j'aurais préparé un petit carton de félicitations."
    kami "Le scrutin est clos. Aucun suffrage exprimé. L'amendement n'est donc pas adopté."
    kami professeur "Vous avez parfaitement le droit de ne pas participer. Je n'ai aucune raison de vous en empêcher."
    kami taquin "En revanche, votre refus ne constitue pas une demande de ravitaillement supplémentaire. Le programme continue. Avec vous, ou sans vos bulletins."
    kami professeur "J'attendais douze bulletins. J'ai reçu exactement autant de réponses que vous dites en recevoir de moi. Vous voyez ? Ce n'est pas particulièrement agréable."
    if not kd_trial_live():
        $ bc_show("nyra", "raison")
    nyra raison "Kami. Avance la prochaine livraison. On te demande pas un supplément pour le plaisir. Tu peux regarder le carnet, le frigo ou les gens devant toi. Le vingt-et-un, c'est trop loin."
    if not kd_trial_live():
        $ bc_hide()
    if devoures_public_stock > 0:
        kami taquin "Vous avez organisé le partage de ce qui reste. J'avais presque peur que vous vous ennuyiez."
    else:
        kami taquin "Vous vous êtes organisés pour ne pas voter. C'est déjà ça."
    if not kd_trial_live():
        $ bc_show("nyra", "raison")
    nyra raison "On ne peut pas attendre jusque-là. Si tu peux faire avancer une navette, fais-le. Ou dis-moi qui appeler, et je m'en occupe."
    if not kd_trial_live():
        $ bc_hide()
    kami professeur "Il n'y a pas de numéro à appeler. Votre demande est enregistrée, Nyra."
    kami taquin "Je sais. Ce n'est pas la réponse que vous vouliez. Vous pouvez reprendre vos occupations. À dans trois jours, mes représentants !"
    pause .4
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a not in ("iris", "elen")])
    $ trial_session_group([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    stop music fadeout .9
    ryn colere "Quoi ?! C'est tout ?"
    julian agace "Kami ! Attends, je n'ai pas fini !"
    "Il se lève avant de s'apercevoir que l'écran est déjà noir."
    mara colere "Elle est partie, Julian."
    julian colere "J'avais remarqué, merci !"
    elias fatigue "On avait pas dit qu'on se lèverait en même temps ? J'ai attendu un signe."
    lysa blase "Moi aussi. J'ai raté le signal, je crois."
    noam colere "Il y avait pas de signal ! On s'est assis et on a attendu comme des cons."
    sael raison "Noam, ça va. Tout le monde est déçu."
    noam agace "Non, je sais pas si ça va. On est exactement au même point qu'en arrivant."
    tomas fatigue "Et les stocks des districts, on en reparle quand ? On avait le texte devant nous. On en a même pas discuté."
    ryn colere "Toi, c'est toujours le texte ! On est en train de crever de faim et tu..."
    call cutin("tomas") from _call_devoures18_tomas_rupture
    tomas agace "Oui ! Et j'étais assis juste à côté de toi pendant qu'on essayait de faire quelque chose ! Je n'ai pas voté, Ryn. Tu veux quoi de plus ?!"
    "Ryn ouvre la bouche. Il ne trouve pas tout de suite sa réponse."
    ryn agace "J'ai pas dit que tu devais faire plus."
    tomas fatigue "Mais tu trouves quand même que je n'en ai pas assez fait. C'est ça qui me fatigue."
    if devoures_j18_position == "boycott":
        ryn fatigue "Au moins, on a tenu tous ensemble. On peut pas nous enlever ça."
        tomas agace "Et demain ? On fait la même chose devant la porte vide de la cafétéria ?"
        noam fatigue "J’ai laissé faire quand tu lui as demandé de répondre. Je vais pas lui demander d’être content en plus."
        julian reflexion "Je comprends. J'aurais aimé y croire jusqu'au bout, moi aussi."
    else:
        tomas fatigue "J'ai pas voté. Mais j'avais mes raisons d'hésiter. J'aimerais que vous arrêtiez de faire comme si j'avais voulu vous lâcher."
        noam raison "Je comprends. Personne ne peut te reprocher d'avoir fait ton choix."
        ryn agace "Et moi, personne ne comprend pourquoi je suis en colère ?"
        mara raison "On comprend. On t'entend depuis le début de la semaine."
        ryn fatigue "C'est bien ce que je craignais."
    sael fatigue "Je vais aller prendre de l'eau et voir si Elen a pu passer chez Iris. Ça sera toujours plus utile que de recommencer notre dispute."
    elias reflexion "Je veux quand même retrouver le texte du vote. Pas pour donner raison à Tomas, juste pour savoir ce qu'on a laissé passer."
    lysa neutre "Je peux t'aider à chercher. Je préfère encore ça à regarder le plafond."
    julian fatigue "J'avais sincèrement cru qu'elle se mettrait en colère. Qu'au moins, elle prendrait le temps de discuter. Elle a même pas eu besoin de hausser le ton."
    mara raison "Tu as essayé. On n'est pas obligés de se raconter que ça a marché."
    julian agace "Je sais. Je te demande pas de me consoler."
    mara fatigue "Je sais aussi."
    nyra raison "Je reste ici. Je vais envoyer une nouvelle demande d'approvisionnement."
    kael fatigue "Tu veux qu'on t'aide ?"
    nyra raison "Non. Je voudrais être seule."
    $ trial_end()
    $ hideGroup()
    $ current_period = "Soir"
    $ current_scene_active = "_DEV18_IRIS"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_devoures_j18_exit_conclave
    scene expression Image(corridor_background("dortoir")) at adaptive_fullscreen
    "Je viens de sortir du Conclave quand Kael m'appelle. Il était appuyé contre le mur, juste à côté de la porte."
    $ showGroup([("noam","fatigue",.32),("kael","neutre",.68)], instant=True)
    kael fatigue "Noam. T'as une seconde ?"
    noam neutre "Je vais voir Iris. Qu'est-ce qu'il y a ?"
    kael reflexion "T'as l'air de m'éviter depuis hier. J'ai dit un truc qu'il fallait pas ?"
    "Je pense au mot « soleil » qui est encore sur ma tablette."
    noam reflexion "Non. J'ai essayé de répondre à ta question, c'est tout."
    kael inquiet "Ah."
    "Il attend un peu. Je ne lui dis pas ce que j'ai écrit."
    kael neutre "Bon. Va la voir, on en reparlera."
    $ hideGroup()
    call CORRIDOR_NAVIGATION("dortoir") from _call_devoures_j18_walk_iris
    $ current_scene_active = None
    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_sadness, fadein=1.6)
    play sound "audio/sfx_knock.mp3" volume .3
    "Je frappe doucement. Il faut un moment avant qu'Iris me dise d'entrer."
    $ showGroup([("iris", "fatigue", .31), ("noam", "inquiet", .7)], instant=True)
    "Elle est allongée, le bras sur les yeux. Elle le baisse juste assez pour me reconnaître."
    iris fatigue "Ah, c'est toi. Tu peux laisser la lumière comme ça ?"
    noam inquiet "Ouais. Je reste près de la porte, si tu veux."
    iris fatigue "Non. Assieds-toi. Ça me fatigue de parler jusque-là."
    if devoures_public_stock > 0:
        noam neutre "On partage ce qui reste ce soir, à la cafétéria. Je te rapporte ta part si t'as pas envie de venir."
        iris fatigue "Laisse-moi me reposer un peu. Je vais essayer de venir. J'en ai marre de rester ici toute seule."
    iris fatigue "Et le vote... Kami a dit quoi ?"
    noam fatigue "Elle a rejeté le vote. Zéro bulletin. Elle a dit qu'on avait parfaitement le droit de se taire et que ça changeait rien."
    iris fatigue "Ah. Vous avez rien dit et elle vous a félicités. C'est bien elle."
    noam agace "C'était un peu plus compliqué."
    iris neutre "Je veux bien te croire. Elen m'a écrit qu'on entendait le ventilateur. J'ai eu l'impression que vous aviez tous passé une heure à regarder le plafond."
    noam reflexion "Il y a eu un moment où c'était pas loin. Tomas était le seul à regarder son terminal. Ryn a cru qu'il allait voter."
    iris surpris "Et il a fait quoi, Ryn ?"
    noam fatigue "Il lui a demandé ce qu'il fabriquait. Évidemment, Tomas l'a mal pris. Il lui a expliqué qu'il avait le droit de lire le texte."
    iris raison "Il avait raison."
    noam neutre "Oui. Et il a quand même fini par ne pas voter."
    iris sourire "Oh, attends. Tomas a vraiment dit non à quelque chose et Ryn lui a quand même crié dessus ?"
    noam sourire "Après le vote, c'est Tomas qui a engueulé Ryn."
    iris surpris "Vraiment ? Lui ?"
    noam sourire "Je te jure. Il a même juré. C'est la première fois que je l'entends faire ça."
    iris sourire "Ça, c'est ce que je voulais entendre. Tu aurais dû commencer par là."
    noam neutre "T'as quand même raté le discours de Julian."
    iris fatigue "J'ai pas raté grand-chose. Il m'a envoyé son texte ce matin."
    noam surpris "Il t'a envoyé ça ?"
    iris agace "Oui. Avec une demande de correction. J'ai mis « raccourcir » dans les commentaires."
    noam sourire "Il l'a fait ?"
    iris neutre "Non. Il m'a remerciée pour mon avis et m'a envoyé une version plus longue."
    "J'éclate de rire. Iris me regarde, satisfaite, avant de se frotter doucement le ventre."
    iris fatigue "J'aurais bien aimé être avec vous, quand même. Pas pour le discours. Pour voir comment chacun réagissait."
    noam inquiet "J'ai hésité à passer te chercher, mais je me suis dit que..."
    iris agace "Je sais. J'aurais voulu qu'on me demande, c'est tout."
    noam fatigue "D'accord. Pardon. J'arrive pas à arrêter de m'inquiéter."
    iris raison "Tu peux juste me raconter, Noam. Ça me va."
    "Iris essaie d'attraper sa bouteille. Elle s'arrête à mi-chemin et appuie une main sur le bord du lit."
    stop music fadeout .6
    $ close_up("iris", t=.14)
    iris inquiet "Attends. Deux secondes..."
    noam inquiet "Iris ?"
    iris fatigue "J'ai la tête qui tourne. Ça va passer."
    noam raison "Assieds-toi. La chaise est juste là."
    iris agace "Je... Laisse-moi une seconde."
    "Elle se rassoit sur le lit sans lâcher le dossier de la chaise."
    noam inquiet "T'as failli tomber."
    iris fatigue "J'ai dû me lever trop vite. Ou pas assez boire. J'en sais rien, en fait."
    noam raison "On va à l'infirmerie. Je t'accompagne, et personne d'autre n'a besoin de venir."
    iris agace "Pas maintenant. J'ai mis assez de temps à m'asseoir."
    noam inquiet "Mais tu disais déjà hier que ça finirait par passer. Et aujourd'hui, ça empire."
    iris colere "Je sais, Noam. J'arrive pas à te dire mieux que ça."
    "Je n'ai rien à répondre. Elle lâche enfin le dossier et replie la manche de son pull."
    iris fatigue "J'ai fait une demande à l'infirmerie. Sur le terminal. C'est... enregistré. C'est tout ce que j'ai eu."
    noam colere "On peut en envoyer une autre. Ou aller voir Sael. Au moins, elle viendra."
    iris raison "Sael est déjà passée et elle m'a apporté de l'eau. J'ai pas envie que tout le monde se retrouve dans cette chambre en même temps."
    noam fatigue "D'accord. Qu'est-ce que tu veux que je fasse, alors ?"
    iris agace "Reste un peu, si t'as le temps. On est pas obligés de parler."
    $ release_cam(t=.16)
    "Je rapproche la bouteille de son lit. Elle la prend d'une main et ne tente pas de boire tout de suite."
    menu:
        "Proposer de transmettre sa demande à Sael, sans la déranger maintenant.":
            $ devoures_j18_iris_help = True
            noam raison "D'accord. Je reste. Et si demain matin tu te sens encore comme ça, je peux dire à Sael que tu voudrais qu'on trouve une solution ? Pas lui demander de venir sans prévenir."
            iris fatigue "Oui. Dis-lui juste pour le vertige. J'ai pas envie qu'elle vienne en croyant que je peux plus me lever."
            noam neutre "Je comptais pas faire ça."
            iris raison "Je sais. Mais des fois tu parles vite quand t'as peur."
            noam fatigue "Ça, j'avais remarqué."
        "Rester auprès d'elle sans insister sur l'infirmerie.":
            $ devoures_j18_iris_help = False
            noam neutre "Je reste, alors. Et je vais essayer de parler d'autre chose. Il y a quelque chose que tu voulais me raconter avant que je me mette à paniquer ?"
            iris fatigue "Oui. J'avais presque trouvé un mot dans un jeu que Lysa m'a envoyé. Mais maintenant je suis plus très sûre des lettres."
            noam reflexion "T'en as combien ?"
            iris neutre "Six. Le nombre de cases, ça va. C'est les lettres que j'arrive plus à remettre."
            noam sourire "Je peux regarder ?"
            iris agace "Non. Je veux encore essayer toute seule."
    "Je reste avec elle un moment. On parle un peu moins fort à chaque phrase. Quand elle ferme les yeux, je finis par m'arrêter au milieu de la mienne."
    iris fatigue "Bon. Là, pour le coup, j'ai envie de dormir."
    noam inquiet "Tu veux que je laisse la porte entrouverte ? Comme ça, si tu as besoin de quelqu'un..."
    iris fatigue "Ferme-la. S'il me faut quelqu'un, j'ai la tablette. Je vais juste... Je vais essayer de dormir."
    noam neutre "D'accord. Je ferme."
    iris inquiet "Demain, si ça tourne encore... Tu viendras avec moi à l'infirmerie ?"
    noam raison "Oui. Je peux essayer de ne pas faire de commentaires."
    iris fatigue "Ce serait une première. Allez, laisse-moi fermer les yeux cinq minutes."
    noam neutre "D'accord. Je te laisse."
    "Je referme doucement derrière moi. Il y a des voix dans le couloir, mais je ne cherche pas à savoir de qui elles viennent."
    $ hideGroup()
    $ current_scene_active = "_DEV18_PARTAGE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_devoures_j18_exit_iris
    call CORRIDOR_NAVIGATION("dortoir") from _call_devoures_j18_walk_partage
    $ current_scene_active = None
    scene bg_devoures_cafeteria_locked at adaptive_fullscreen with dissolve
    if devoures_public_stock > 0:
        $ showGroup([("nyra","raison",.10),("elen","fatigue",.24),("sael","raison",.38),("iris","fatigue",.52),("tomas","reflexion",.67),("ryn","agace",.79),("noam","fatigue",.92)], instant=True)
        "Les douze places sont prises. Iris est déjà assise. Elen a laissé le verre qu'elle lui a apporté à côté de sa soucoupe."
        noam inquiet "Ça va, le trajet ?"
        iris fatigue "J'ai mis le temps. Laisse-moi reprendre mon souffle, ça va."
        nyra raison "Noam, ouvre. Elen, tu notes ce qu'on sort."
        "J'ouvre le frigo devant elles et je pose ce qui reste sur la table."
        if devoures_public_stock == 2:
            "La pomme et le dernier morceau de pain. Je coupe la pomme en six, puis le pain en six aussi. Douze parts. Pour certains, ce sera une lamelle de pomme ; pour les autres, un bout de pain."
        elif devoures_public_stock == 1:
            "Il ne reste que le morceau de pain. Je le coupe en douze. À la fin, trois morceaux tiennent ensemble dans le creux de ma main."
        else:
            "Je partage ce qui reste en douze parts aussi proches que possible. Elen attend que j'aie fini pour avancer les soucoupes."
        "Elen note les [devoures_public_stock] portions sorties. Je referme le cadenas sur le bac vide."
        $ devoures_public_stock = 0
        sael raison "Iris, attends un peu. Il faut que tu manges plus que ça."
        iris fatigue "Plus... Tu veux prendre ça où, Sael ?"
        "Sael regarde les soucoupes. Deux personnes ont déjà pris la leur."
        tomas raison "Prends la mienne. Je peux attendre. J'ai de la réserve."
        ryn agace "T'as encore quelque chose dans ta chambre ?"
        tomas raison "Non, Ryn. Je dis que je peux me passer d'une bouchée ce soir."
        "Tomas pousse sa soucoupe vers moi. Iris ouvre la bouche, puis la referme."
        menu (screen="critical_choice", noam_expr="hesitation", cc_prompt=_("Que faire de la part de Tomas ?"), cc_targets={_("Partager équitablement"): {"label": "_devoures_j18_partage_equitable_indisponible"}}):
            "Accepter l'offre de Tomas":
                noam raison "D'accord. Si c'est toi qui veux lui donner."
                tomas neutre "Oui. Vas-y."
                "Je rapproche la part de Tomas de celle d'Iris. Elen trace un petit trait à côté de son nom dans le carnet."
                iris fatigue "Merci, Tomas. Mais je vais les garder pour demain matin, si ça vous va. Là, j'ai surtout envie de dormir."
                tomas neutre "T'en fais pas pour moi. Fais comme tu le sens."
                $ devoures_j18_iris_portions = 2
                "Je trouve un sachet propre dans le bac de service et j'y mets les deux petites portions d'Iris. Je lui promets de les lui apporter demain."
            "Partager équitablement":
                pass
        "Iris regarde un moment les parts qu'on a mises de côté, puis les laisse dans le sachet. On se remet à manger autour d'elle. Tomas prend son verre et reste à table avec nous."
        "Je devrais avoir fini depuis longtemps. Je garde le dernier bout en bouche juste pour que ça dure encore un peu."
    else:
        $ showGroup([("nyra","raison",.2),("elen","fatigue",.43),("noam","fatigue",.75)], instant=True)
        "Je retrouve Nyra et Elen devant le carnet. Le bac était déjà vide. Elen range les soucoupes une à une."
        nyra fatigue "Reste ici un peu, si tu veux. On peut au moins s'asseoir."
        "Je tire une chaise. Elen revient s'asseoir près de moi."
    $ hideGroup()
    $ current_period = "Nuit"
    call devoures_day_end(18) from _call_devoures_day_end_j18
    jump devoures_j19
    # Durée minimale des répliques communes : environ 6m50 (2,5 s/réplique).
