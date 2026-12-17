default devoures_j17_helped_lock = False
default devoures_j17_brought_food = False
default devoures_j17_lysa_seen = False
default _devoures_j17_had_distribution = False
default devoures_j17_pledged = 0
default devoures_j17_warned_ryn = False

label devoures_j17:
    $ current_day = 17
    $ day_id = 17
    $ roadmap_set_current("day_devoures_17")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    $ devoures_j17_helped_lock = False
    scene bg_chambre at adaptive_fullscreen with fade
    "Je me suis levé un peu avant l'annonce matinale de Kami. Je n'arrivais pas à dormir plus longtemps."
    "Je relis le message de Nyra. Elle attend qu'on rapporte ce qu'il nous reste. Je baisse les yeux vers le tiroir."
    $ devoures_j17_brought_food = False
    $ devoures_j17_lysa_seen = False
    $ devoures_j17_pledged = 0
    $ devoures_requisition_choice = "aucun"
    $ devoures_j17_warned_ryn = False
    if devoures_provisions > 4:
        "Hier soir, j'ai mangé dans ma chambre avant de me coucher. Il y a moins de pain qu'hier. Je le soulève : il reste deux pommes et assez de pain pour deux bonnes parts."
        $ devoures_provisions = 4
    if devoures_provisions > 0:
        menu (screen="critical_choice", noam_expr="hesitation", cc_prompt=_("Qu'est-ce que je fais du sac ?"), cc_targets={_("Rapporter une partie et garder le reste"): {"label": "_devoures_j17_partiel_indisponible"}, _("Garder la nourriture"): {"label": "_devoures_j17_garder_indisponible"}}):
            "Rapporter tout le sac à la cafétéria":
                $ devoures_j17_pledged = devoures_provisions
                "Je prends le sac. Je l'aurais bien mis sous ma veste, mais je vais le sortir dans cinq minutes de toute façon."
            "Rapporter une partie et garder le reste":
                pass
            "Garder la nourriture":
                pass
    $ current_scene_active = "_DEV17_CAFE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_dev17_exit_chambre
    call CORRIDOR_NAVIGATION("dortoir") from _call_dev17_walk_cafe
    $ current_scene_active = None
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("mara", "agace", .14), ("ryn", "agace", .30), ("elen", "inquiet", .46), ("nyra", "raison", .64), ("noam", "fatigue", .82)], instant=True)
    $ kd_music_cue(audio.music_daily_02, fadein=1.6)
    "Elen a mis la théière au milieu de la table. À côté, Mara essaie de faire tenir une tasse sur une soucoupe trop petite."
    elen inquiet "Ah non, attends, prends-en une autre. J'ai sorti celle-là pour la jeter."
    mara agace "Elle est très bien. C'est l'anse qui est pétée, je vais pas boire par l'anse."
    elen reflexion "Y a le bord aussi. Là où tu viens de mettre ton pouce, justement."
    "Mara retourne la tasse. Elle passe le doigt de l'autre côté."
    mara surpris "Mais comment t'as fait pour l'abîmer des deux côtés ?"
    elen neutre "J'ai cassé l'anse, pas le bord. Je la tenais pour la jeter quand elle m'est tombée des mains."
    noam sourire "Elle a dû le prendre assez mal."
    "Elen ne relève pas. Elle me pousse une soucoupe."
    elen neutre "T'as bien fait de prendre la tienne. J'ai trouvé des tisanes médicinales à l'infirmerie. Je me suis dit que ça nous apporterait peut-être quelques nutriments."
    noam reflexion "C'est surtout de l'eau chaude, non ? Ça va pas nous faire un petit-déjeuner."
    elen reflexion "Je sais. Mais si t'en veux, attends un peu : la première tasse, elle avait quasi pas de goût."
    elen triste "Déjà qu'on a même pas de sucre... C'était super amer !"
    mara raison "Moi je veux bien de l'eau chaude. Mais si t'as mis un de ces trucs qui sentent la soupe, dis-moi avant, parce que je vais vraiment croire que c'en est."
    elen sourire "C'est de la menthe, Mara. Tu veux la sentir ?"
    mara neutre "Non, non. Sers-moi. De ce côté-là, que j'oublie pas où c'est cassé."
    "Elen sert Mara. Quand la théière arrive devant Ryn, il recule sa chaise au lieu de tendre sa tasse."
    elen inquiet "Attends, je t'ai pas servi. Tu pars déjà ?"
    ryn agace "Non. Laisse-moi juste un peu de place à côté de la tasse."
    $ kd_music_cue(audio.music_suspicion, fadein=.9, fadeout=.6)
    "Ryn pousse sa soucoupe vers le bord. Il pose un emballage à côté."
    ryn colere "J'ai regardé derrière les bacs ce matin. Y a rien. Par contre, ça, c'était par terre devant les chambres. Ça vous dit quelque chose ?"
    call cutin("mara") from _call_devoures_j17_mara
    mara colere "C'est à moi. Il était dans la poche de mon pantalon depuis quelques jours. T'es allé le chercher dans quelle poubelle, au juste ?"
    ryn agace "Il était pas dans une poubelle. Et je l'ai ramassé parce que j'ai cru qu'il venait d'être ouvert."
    mara raison "Ben tu t'es trompé. Je voulais pas le laisser là, si c'est ça qui t'intéresse. J'ai sorti ma tablette de ma poche en passant. Il a dû tomber."
    noam agace "Tu peux le reprendre, Ryn ? Si ça a trainé par terre autant éviter de le laisser sur la table."
    "Ryn reprend le papier. Elen pousse sa tasse pleine vers moi."
    ryn raison "Hier, Kami nous a dit qu'il manquait rien à la livraison. J'ai cherché derrière les caisses avant de venir ici. J'aurais mangé n'importe quoi. Même un bout de pain ramassé par terre."
    mara agace "Tu sais rien de ce que je fais avant d'arriver ici. Et je te dois pas la liste de ce que j'avais dans mes poches."
    elen inquiet "Nyra, on lui montre le carnet ? Je l'ai laissé au bout de la table."
    "Nyra ouvre le carnet. Je me lève pour voir ; les bords de la table se brouillent. Je me rassois."
    if devoures_public_stock == 0:
        nyra fatigue "Rien depuis hier."
    nyra raison "Si vous avez de quoi partager, c'est maintenant. Une pomme, un peu de pain, prenez pas la peine de faire le tri."
    if devoures_j17_pledged > 0:
        "Quand je pose le sac sur la table, Mara écarte sa tasse pour me faire de la place."
        if devoures_j17_pledged == 4:
            "J'en sors deux pommes et le pain. Elen le coupe en deux pour estimer ce que ça fait."
        else:
            "Je pose de quoi manger devant Elen. Elle ouvre son carnet."
        noam hesitation "J'aurais pu venir hier. J'avais pas envie de vous revoir après le débat."
        nyra raison "Elen, tu notes combien ?"
        $ devoures_public_stock += devoures_j17_pledged
        $ devoures_provisions -= devoures_j17_pledged
        $ devoures_requisition_choice = "total" if devoures_provisions == 0 else "partiel"
        $ devoures_reported_provisions = True
        $ devoures_j17_brought_food = True
        if devoures_j17_pledged == 4:
            elen neutre "Deux pommes et deux parts de pain. Je note quatre portions, avec ton nom ?"
        else:
            elen neutre "Ça fait [devoures_j17_pledged] en portions. Je mets ton nom à côté, Noam ?"
        noam neutre "Ouais."
    elif devoures_provisions > 0:
        "Je serre ma tasse à deux mains. Je regarde Ryn plutôt que Nyra. J'ai laissé le sac assez loin derrière mes affaires pour qu'il ne tombe pas si quelqu'un ouvre le tiroir. Pourquoi j'ai pensé à ça ?"
        "Personne ne répond."
    elif devoures_public_stock == 0:
        "Elen garde le doigt sur la même ligne. Personne ne répond."
    if devoures_public_stock > 0:
        nyra raison "On les met au frais. On compte avant de sortir quoi que ce soit, avec quelqu'un d'autre à côté."
    else:
        nyra raison "Bon. Je vais pas écrire des noms pour la forme. On n'a rien à distribuer."
    ryn colere "Et si quelqu'un d'autre en a mais qu'il vient pas ? On le laisse finir son sac dans sa chambre ?"
    nyra raison "On a dit hier qu'on ne rentrerait pas chez les autres. Si tu veux changer ça, fais venir les autres et demande-leur. Là, tu demandes à Elen de te regarder fouiller chez Mara."
    ryn agace "J'ai pas dit que j'allais chez Mara."
    mara agace "Non, t'as juste ramené mon emballage à table."
    ryn raison "Bon, si je frappe chez toi et que tu me laisses entrer, je peux te demander ce qu'il te reste ? Ou c'est déjà interdit aussi ?"
    nyra raison "Tu peux poser une question. Et quand la réponse te plaît pas, tu rentres dans ta chambre. C'est pas compliqué."
    elen reflexion "Moi j'aimerais bien qu'on me dise avant de venir. Ma chambre est en bazar. J'ai pas envie que vous vous mettiez à regarder partout."
    "Elen ferme le carnet. Le bruit fait tourner la tête à Ryn."
    noam reflexion "Ryn, tu voulais savoir qui avait mangé ce qu'on avait reçu. Là tu veux qu'on te laisse entrer chez les gens. Qu'est-ce que tu vas faire si quelqu'un te dit oui pour pas avoir l'air de cacher un truc ?"
    ryn colere "Chez moi, quand une ration est pour trois, je sais à qui je laisse le dernier bout. Ici j'sais même pas qui a mangé hier. Viens pas me dire que ça t'énerve pas."
    mara colere "Non, t'es juste le seul à faire le tour des poubelles."
    ryn colere "T'es pas obligée de rester si t'as rien d'autre à dire."
    call cutin("mara") from _call_devoures17_mara_sortie
    mara colere "Tu veux me mettre dehors pour un bout de plastique ? Vas-y. Dis-le en me regardant droit dans les yeux."
    nyra colere "Ryn, laisse-la tranquille."
    ryn colere "..."
    "Mara repousse sa chaise. Elen se lève pour la laisser passer."
    $ group_exit("mara")
    "Elen reste debout une seconde. Mara est déjà derrière elle quand elle se rassoit."
    elen inquiet "Je lui laisse sa place ?"
    noam fatigue "Ouais. Attends qu'elle revienne. Y a personne qui veut sa chaise."
    ryn raison "Elle croit toujours que j'ai fouillé chez elle. J'aurais pas posé ça sur la table si j'avais trouvé autre chose."
    nyra raison "J'ai entendu. Et tu vas la laisser tranquille. Par contre, quand on ouvrira, tu viens compter avec moi."
    ryn raison "Avant que les gens se servent. Pas après."
    nyra raison "Oui. Je te préviens."
    elen inquiet "Je garde quand même sa place ?"
    noam fatigue "Laisse sa tasse. Si elle revient pas, je lui rapporterai."
    "Ryn ouvre la bouche comme s'il allait demander l'heure. Il regarde la chaise de Mara à la place."
    ryn agace "Y en a d'autres qui ont entendu « tout apporter », hier. Ils vont pouvoir faire semblant d'avoir compris autre chose, maintenant."
    noam agace "T'aurais donné quoi, toi, s'il t'en restait ?"
    "Ryn me regarde enfin. J'aurais voulu poser la question moins fort."
    ryn raison "J'en sais rien. J'ai cherché de quoi manger avant de venir ici. Si j'avais trouvé quelque chose, je sais pas si tu l'aurais vu. Ça te va comme réponse ?"
    elen inquiet "Moi, je suis contente que tu me le dises."
    ryn agace "C'est pas à toi que je répondais, Elen."
    "Elen garde la main sur le carnet. Elle n'en tourne pas la page."
    nyra raison "Elen, laisse le carnet ici, qu'on puisse voir ce qui entre et ce qui sort. Noam, tu peux passer à la maintenance ? Elias m'attend pour le cadenas et je voudrais rester là si quelqu'un d'autre vient."
    noam raison "J'y vais. Je vais juste boire ça avant."
    "Je bois debout. En bas du message de Nyra, la tablette affiche déjà midi passé. Je finis la tasse et je me mets en route."
    $ hideGroup()
    $ current_period = "Après-midi"
    stop music fadeout .65
    $ current_scene_active = "_DEV17_ATELIER"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_dev17_exit_cafe
    call CORRIDOR_NAVIGATION("cafeteria") from _call_dev17_walk_atelier
    $ current_scene_active = None
    scene bg_maintenance at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_comedy_02, fadein=1.0, fadeout=.7)
    $ showGroup([("elias", "reflexion", .27), ("noam", "neutre", .69)], instant=True)
    "Elias a fait de la place sur l'établi. Au milieu, le cadenas ferme sur une poignée qui n'est fixée à rien."
    noam surpris "Ah. Je croyais que t'avais fini."
    elias reflexion "Il ferme à plat. Sur la porte, le poids tire de travers. Essaie de l'ouvrir sans soulever la poignée."
    "Je tourne. Rien. Elias soulève le cadenas avec deux doigts et la clé bouge d'un coup."
    noam neutre "Tu peux faire en sorte que ça arrive pas ? Si quelqu'un s'énerve dessus..."
    elias raison "C'est pour ça que Kael me cherche une plaque. Si je la trouve, je peux faire une cale. Sinon on apprend à le tenir droit, c'est tout."
    "La porte s'ouvre."
    $ showGroup([("elias","reflexion",.18),("noam","neutre",.47),("kael","neutre",.8)], instant=True)
    "Kael déballe le dessous de sa manette. Elias le pose contre la poignée."
    kael neutre "Prends-la si ça t'arrange. Par contre, quand tu sors la vis, garde-moi ce qui reste. J'aimerais bien rejouer un jour."
    elias raison "Non, garde-la. Même avec cette épaisseur, ça va frotter contre la porte. On fera sans cale aujourd'hui."
    kael fatigue "Tant mieux. Je sais pas pourquoi j'y tiens autant, j'arrivais même plus à tourner à droite."
    "Kael se frotte les yeux. Elias lui rend la plaque sans rien dire."
    kael neutre "Je te la laisse si tu changes d'avis. M'attends pas pour manger."
    "Il s'arrête sur le pas de la porte, puis referme doucement derrière lui."
    $ showGroup([("elias","reflexion",.27),("noam","neutre",.69)], instant=True)
    menu:
        "Apprendre à ouvrir le cadenas avec Elias.":
            noam raison "Fais-moi essayer, plutôt. J'ai pas envie que tu sois le seul à pouvoir l'ouvrir."
            elias raison "Tiens-le à plat. Je te montre les repères, ensuite tu tournes."
            call devoures_lock_calibration from _call_devoures_lock_calibration
            $ devoures_j17_helped_lock = bool(_return)
            if devoures_j17_helped_lock:
                elias sourire "Oui, c'est le troisième. Maintenant refais-le sans que je touche à la poignée."
                "La clé tourne. Je lâche le cadenas seulement quand il est ouvert."
            else:
                elias raison "Ça accroche encore. Laisse, je te montrerai sur la porte ; ici on arrive pas à le tenir comme il faut."
        "Prévenir Elen et Ryn que le cadenas est presque prêt.":
            noam raison "Je vais les prévenir. Elen a le carnet, et Ryn croit qu'on va l'attendre pour ouvrir."
            "J'écris aux deux. Elen répond tout de suite. Ryn me demande de lui dire quand on y est, pas quand c'est fini."
            elias raison "Dis-lui qu'on revient ensemble. Je veux pas qu'il croie que ça s'ouvre en forçant."
            $ devoures_j17_warned_ryn = True
    "Elias pose le cadenas à plat. Il tourne la clé une dernière fois, le visage tout près de l'établi."
    elias reflexion "Écoute. Ça devrait claquer, cette fois."
    stop music fadeout .5
    play sound "audio/sfx_metal_clank.mp3" volume .24
    pause .4
    $ close_up("elias", t=.11)
    elias sourire "Voilà. Celui-là je l'entends. Avant ça faisait juste le bruit de ma main qui glissait dessus."
    noam surpris "Elle est petite. Ça va partir d'une poche, un truc pareil."
    $ release_cam(t=.16)
    elias raison "Alors on la passe à Nyra devant tout le monde. Je veux pas avoir à expliquer demain à qui je l'ai donnée."
    "Elias rassemble ses outils. Il a les mains prises. Je lui tiens la porte avec le pied avant de partir avec le cadenas."
    $ hideGroup()
    $ current_scene_active = "_DEV17_RETURN_CAFE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_maintenance") from _call_dev17_exit_atelier
    call CORRIDOR_NAVIGATION("maintenance") from _call_dev17_return_cafe
    $ current_scene_active = None
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("nyra", "raison", .16), ("elias", "fatigue", .38), ("mara", "neutre", .57), ("noam", "reflexion", .79)], instant=True)
    elias raison "Passe-moi le cadenas. Je ferme une fois, tu regardes où je tiens la poignée."
    "Je le lui tends. Il passe l'anse dans la plaque, la soulève du bout du pouce et pousse jusqu'au déclic."
    play sound "audio/sfx_metal_clank.mp3" volume .38
    $ hideGroup()
    scene bg_devoures_cafeteria_locked at adaptive_fullscreen
    $ showGroup([("nyra", "raison", .16), ("elias", "fatigue", .38), ("mara", "neutre", .57), ("noam", "reflexion", .79)], instant=True)
    if devoures_public_stock > 0:
        "Le cadenas tape contre la porte. Derrière la porte du distributeur, il y a ce qu'on a apporté pour le partage. On voit tout par la vitre."
    else:
        "Le cadenas tape contre la porte. J'ai vu l'intérieur avant qu'Elias la referme. Même le bac du bas est vide."
    $ kd_music_cue(audio.music_anxiety, fadein=1.35)
    nyra raison "T'as pu faire un double ?"
    elias raison "Non. Si on perd celle-là, il faut que je démonte le cadenas."
    mara reflexion "Tu la gardes, alors ? T'es le seul à savoir l'ouvrir."
    elias agace "Je veux pas que tout le monde vienne me chercher pendant que je bosse. Je peux montrer le geste, c'est pas sorcier."
    nyra raison "On fixe la règle maintenant : personne n'ouvre seul et on écrit dans le carnet ce qu'on prend. Je peux annoncer les heures, mais je ne veux pas aussi décider qui a le droit d'ouvrir. Je préfère confier la clé à quelqu'un d'autre avant que ça devienne un sujet de dispute."
    if devoures_j17_brought_food:
        nyra raison "Noam, t'as apporté de quoi manger. Je voudrais que ce soit toi qui gardes la clé. Tu peux faire ça ?"
    else:
        nyra raison "Noam, tu m'as aidée à compter hier. Tu peux garder la clé ? Si tu veux me la rendre, tu viens me voir. Ne la prête pas dans le couloir."
    call reactions([("noam", "surpris"), ("mara", "reflexion"), ("elias", "inquiet")]) from _call_devoures_j17_key_handoff
    noam surpris "Moi ?"
    mara raison "Et le carnet reste ici. Même quand c'est toi qui ouvres, Nyra."
    "Elias pose la clé. Je la prends. Elle est tellement légère que j'ai envie de la remettre sur la table et de dire que j'ai rien signé."
    if devoures_j17_helped_lock:
        "Je soulève le cadenas comme à l'atelier. La clé tourne du premier coup. Elias recule sans intervenir."
    else:
        "La clé bloque. Je tire dessus par réflexe ; Elias redresse le cadenas et me laisse finir."
    noam raison "Bon. Mais quand quelqu'un vient me voir, je veux pas avoir à lui expliquer seul pourquoi je peux pas ouvrir."
    nyra raison "Tu lui dis de venir me chercher. Il faut deux personnes, et le carnet reste ici."
    mara agace "Attends. T'as dit deux personnes. Deux personnes, c'est pas forcément toi et lui ?"
    nyra raison "Non. Si je suis pas là, tu peux rester avec lui. Tu regardes ce qui sort et tu le dis si le chiffre est faux."
    mara raison "Et si c'est moi qui viens parce que j'ai faim ? T'appelles qui pour vérifier que je me sers pas ?"
    noam reflexion "T'as pas besoin de mettre la main dedans. Tu peux juste me dire combien tu vois."
    mara agace "Ça, tu pouvais le dire ce matin, avant qu'on passe dix minutes à parler de rentrer dans ma chambre."
    "Je regarde le fond de sa tasse. Je la lui ai gardée. Elle est revenue la chercher sans me le demander."
    noam fatigue "Ben je te le dis maintenant. Si quelqu'un se met à raconter que t'as caché de la nourriture, j'aurai été là."
    mara raison "D'accord. Mais viens pas me chercher chez moi toutes les fois où tu dois tourner ça."
    elias raison "Ça tombe bien, moi je repars. Si ça coince, soulevez le poids au lieu de tirer sur la clé. Noam a vu."
    nyra raison "Elias, attends au moins qu'on ait fermé une fois. Après je te retiens plus."
    elias fatigue "Je reste là. Je touche plus à rien sauf si vous me le demandez."
    $ _devoures_j17_had_distribution = devoures_public_stock > 1
    $ showGroup([("nyra","raison",.15),("mara","agace",.35),("noam","reflexion",.6),("elen","inquiet",.82)], instant=True)
    "Elen arrive avec le carnet ouvert. Mara la suit du regard ; elle n'a pas touché à sa tasse depuis son retour."
    if devoures_j17_warned_ryn:
        "La porte se rouvre juste derrière Elen."
        $ group_enter("ryn", "agace", x=.98)
        "Ryn se penche pour voir le fond du bac. Mara recule sa chaise sans le regarder."
        ryn raison "J'ai lu ton message. J'ai cru que vous alliez le refermer avant que j'arrive."
    if devoures_public_stock == 1:
        elen inquiet "Il en reste qu'un. J'en fais quoi ?"
        nyra raison "Laisse-le fermé. On allait garder une réserve, et avec celui-là on n'a même pas de quoi servir la table."
        mara agace "T'aurais pu me le dire avant de me faire me lever."
        "Elen referme le bac. Elle note « un en réserve, rien sorti », sans décoller les yeux de sa ligne."
    elif _devoures_j17_had_distribution:
        $ _devoures_j17_reserve = min(2, max(1, devoures_public_stock // 2))
        $ _devoures_j17_served = devoures_public_stock - _devoures_j17_reserve
        elen inquiet "Je note [devoures_public_stock] avant qu'on ouvre quoi que ce soit ? Ça fait pas beaucoup à diviser."
        nyra raison "Oui. On garde [_devoures_j17_reserve] en réserve. Demain, si on a rien de plus, on aura au moins ça à ressortir."
        mara agace "Garder pour demain, d'accord, mais ce qu'on sort là, c'est pour qui ? J'ai pas mangé ce matin. Ceux qui sont pas venus ont faim aussi."
        noam fatigue "On partage ce qu'on sort en petits morceaux. Si on distribue des portions entières, presque personne n'aura rien."
        "J'ai la bouche pleine de salive dès qu'Elen commence à partager. Je regarde le carnet pour éviter de fixer ses mains."
        elen inquiet "Je peux garder les morceaux des absents sous une assiette. Mais il faut leur dire qu'ils sont là."
        if devoures_j17_warned_ryn:
            ryn raison "Je peux leur dire. Mets le nombre de portions qui restent, pas le nombre de bouts. Je veux pouvoir recompter demain."
        else:
            mara raison "Faudrait déjà dire à Ryn qu'on a ouvert. T'avais dit que tu l'attendrais, non ?"
            nyra raison "Oui. J'ai ouvert pour essayer la clé et j'ai accepté qu'Elen commence. C'est pas elle qui a changé d'avis. Je le dirai à Ryn."
        elen neutre "J'ai noté [_devoures_j17_served] sortis et [_devoures_j17_reserve] gardés. Noam, regarde ma ligne avant de tourner la clé."
        "Je recompte les portions dans le bac. Pendant ce temps Mara prend un morceau, le casse en deux et repose le plus gros. Elle ne s'assoit pas pour manger."
        mara agace "Le reste attendra, alors. Mais demain, j'ai pas envie d'entendre que c'était pas pour nous."
        $ devoures_public_stock = _devoures_j17_reserve
    else:
        elen inquiet "J'écris zéro ? J'ai pensé laisser la ligne vide, mais après quelqu'un va croire qu'on a pas compté."
        noam fatigue "Écris zéro. Au moins, demain on saura que c'était déjà vide."
        mara agace "On peut arrêter de rester tous devant, du coup ? Y a rien à regarder."
        "Personne ne se lève. Elen écrit le chiffre, puis le repasse alors qu'il est déjà lisible."
    "Je ferme le cadenas. Le déclic est bien plus net qu'à l'atelier."
    if not devoures_j17_warned_ryn:
        "La porte de la cafétéria s'ouvre. Je reconnais les pas de Ryn avant qu'il arrive à la table."
        $ group_enter("ryn", "agace", x=.98)
    if not devoures_j17_warned_ryn:
        if _devoures_j17_had_distribution:
            "Elen couvre les morceaux. Ryn regarde les miettes sur la table."
            ryn colere "T'avais dit que tu me préviendrais avant. Maintenant je suis censé compter quoi ? Les miettes ?"
            nyra raison "J'ai laissé commencer. C'est moi qui ai changé ce qu'on avait dit."
            ryn agace "Ouais. La prochaine fois tu peux compter sans moi aussi. Je viendrai regarder ce qu'il reste."
            "Il tire le carnet vers lui. Nyra lâche la page au lieu de la retenir."
        elif devoures_public_stock == 1:
            ryn agace "Vous en avez gardé un ? T'avais dit que je compterais avec toi."
            nyra raison "T'as raison. On n'a rien distribué, mais je t'avais dit de venir avant de fermer."
        else:
            ryn agace "J'arrive après la fermeture, du coup. Vous avez fermé quoi ?"
            nyra raison "Un bac vide. J'aurais quand même dû te prévenir, je t'avais dit que je le ferais."
    elif devoures_public_stock > 0:
        ryn agace "J'ai vu ce que vous avez mis de côté. Ça fait pas que j'ai moins faim. Tu peux pas en sortir un ? Même si on le coupe ?"
    else:
        ryn raison "Bon. J'étais là. Si demain on me dit que quelqu'un s'est servi avant moi, je saurai au moins à qui poser la question."
    if devoures_public_stock > 0:
        if not devoures_j17_warned_ryn:
            ryn agace "Le carnet dit qu'il en reste. Ouvre, que je voie ce qu'on a vraiment."
        elif devoures_public_stock == 1:
            ryn agace "Je sais. C'est le dernier. J'ai quand même envie de te le demander."
        nyra raison "On a dit qu'il y aurait une réserve. Si Noam ouvre, moi je reste. Et s'il sort une portion, on l'écrit devant tout le monde."
        $ close_up("noam", t=.11)
        menu:
            "Sortir une portion de plus devant Mara et Nyra." if devoures_public_stock > 1:
                $ release_cam(t=.16)
                noam raison "Un de plus, oui. Pas pour toi tout seul. Elen, tu changes le chiffre devant nous ?"
                $ devoures_public_stock -= 1
                play sound "audio/sfx_metal_clank.mp3" volume .24
                "Je passe une portion à Elen. Ryn tend la main, la ramène vers lui et regarde qui est encore assis."
                mara agace "Je voulais qu'on les garde. Je vais pas te dire que ça m'arrange parce que j'ai faim, moi aussi."
                "Elen barre le chiffre sans l'effacer. Il en reste un dans le frigo. Je referme avant que quelqu'un me demande de recommencer."
            "Montrer ce qui reste sans le sortir." if devoures_public_stock == 1:
                $ release_cam(t=.16)
                noam raison "Je te montre. Mais si t'attends de moi que je l'ouvre aussi, non."
                play sound "audio/sfx_metal_clank.mp3" volume .24
                "Mara vient se mettre à côté de moi. Ryn regarde au fond du bac. Sa main se lève jusqu'au bord du bac, puis s'arrête."
                ryn fatigue "Ferme. Laisse tomber."
                "Je tourne la clé. Cette fois il ne tient pas la porte."
            "Garder la réserve fermée.":
                $ release_cam(t=.16)
                noam agace "Non. Si j'ouvre maintenant, demain y en a un qui me demandera pourquoi j'ai pas fait la même chose pour lui."
                ryn colere "C'est pas demain que je te le demande, Noam."
                "Il laisse le carnet ouvert et repousse la chaise avec le genou. Je garde la clé dans la main, même quand il ne me regarde plus."
    elif not devoures_j17_warned_ryn:
        "Ryn regarde le zéro, puis le bac derrière la vitre. Il ne me demande pas d'ouvrir."
    "Ryn repousse sa chaise du pied et prend la direction de la porte."
    $ group_exit("ryn", animated=True)
    "Elen pose le carnet à côté du frigo. Je commence à poser la clé dessus par réflexe, puis je la mets dans ma poche."
    $ hideGroup()
    stop music fadeout .9
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Sur ma tablette, Julian a recopié la demande de ravitaillement qu'il vient d'envoyer à Kami. Je commence à écrire « tu nous diras si elle répond » dans la messagerie. J'efface. Il sait bien qu'on attend."
    "Je m'assieds. La clé me pique à travers le pantalon. Je la change de poche et je me rassieds pour voir."
    stop music fadeout .7
    "Je tire le tiroir. Avant que j'aie le temps de regarder dedans, ma tablette vibre. Je la pose sur mes genoux."
    call messenger_play("iris", "iris", [
        ("iris", _("Je repensais au sac. T'as fini par l'apporter ?")),
    ], objective_text=_("Lire le message d'Iris")) from _call_devoures_j17_iris_sms
    menu:
        "Lui dire ce que j'ai fait du sac.":
            if devoures_requisition_choice == "total":
                $ _devoures_j17_iris_replies = [("noam", _("J'ai tout donné. J'ai plus rien dans le tiroir.")), ("iris", _("Ok. J'ai vu ton nom dans le carnet. Je savais pas que t'avais tout mis.")), ("iris", _("Merci de me l'avoir dit."))]
            elif devoures_requisition_choice == "partiel":
                $ _devoures_j17_iris_replies = [("noam", _("J'en ai donné une partie. J'ai gardé le reste.")), ("iris", _("Ah ok. J'ai vu ton nom dans le carnet. Je savais pas si t'en avais plus.")), ("iris", _("C'était juste ça que je voulais savoir."))]
            elif devoures_provisions <= 0:
                $ _devoures_j17_iris_replies = [("noam", _("Non. J'avais plus rien à apporter.")), ("iris", _("Ah. Je pensais qu'il t'en restait. Désolée."))]
            else:
                $ _devoures_j17_iris_replies = [("noam", _("J'ai gardé le sac. Il est dans le tiroir.")), ("iris", _("D'accord. J'allais pas te demander de le donner.")), ("iris", _("J'attendais juste que tu me le dises."))]
        "Lui dire que je lui répondrai demain.":
            $ _devoures_j17_iris_replies = [("noam", _("Je te dis demain ? J'arrive plus à réfléchir.")), ("iris", _("Ouais. Si tu me vois demain, viens me le dire toi. J'ai pas envie de te le redemander.")), ("iris", _("Bonne nuit Noam."))]
    $ messenger_begin("iris", "iris", _devoures_j17_iris_replies, _("Continuer la conversation avec Iris"), notify=False)
    show screen messenger_conversation
    call screen messenger_objective_gate
    $ _devoures_j17_iris_replies = None
    "Je repose la tablette face contre le bureau et je ferme le tiroir."
    $ current_period = "Nuit"
    "Je suis encore assis sur le lit quand on toque. Deux coups, puis un troisième, plus léger."
    play sound "audio/sfx_knock.mp3"
    noam fatigue "C'est qui ?"
    kael neutre "C'est moi. Kael."
    call PLAY_DOOR_OPEN(renpy.displayable("bg_chambre")) from _call_devoures_j17_kael_open
    scene bg_chambre at adaptive_fullscreen
    $ showGroup([("noam","fatigue",.34),("kael","neutre",.68)], instant=True)
    kael reflexion "Je peux entrer ? Ça te dérange si je ferme derrière moi ?"
    noam neutre "Entre. J'allais éteindre, mais je dors pas."
    "Kael referme. Il repère ma chaise et s'assoit seulement quand je lui fais signe."
    $ kd_music_cue(audio.music_friendship_01, fadein=1.8)
    noam reflexion "J'ai essayé de te demander hier. Dès qu'on se croise y a du monde. T'as trouvé quelque chose, finalement ? Dans les vidéos ?"
    kael neutre "Non. Ça m'a pas aidé."
    noam surpris "Même pour le dessin ? Je t'avais dit à peu près quand celui de Juliette a disparu. T'as pu regarder ce passage-là ?"
    "Kael baisse les yeux sur le bureau. Il tire la chaise un peu plus près, mais ne s'appuie pas dessus."
    kael reflexion "J'ai... j'ai voulu regarder. Les images ont été supprimées, Noam."
    noam surpris "Celles de ma chambre ?"
    kael neutre "Oui."
    noam fatigue "Putain. J'attendais de te voir depuis le vote et j'étais sûr que t'allais me dire qui l'avait pris."
    noam fatigue "Bon. On est revenus au point de départ. Je sais même pas pourquoi je pensais que ça serait aussi simple."
    stop music fadeout .7
    "Je prends la tablette pour la mettre à charger. Kael ne se lève pas."
    kael reflexion "Quand tu repenses à un truc que t'as vécu, toi... Comment tu sais que c'est vraiment arrivé comme tu t'en souviens ?"
    "Je garde le chargeur dans la main. J'attends qu'il me dise de quel souvenir il parle."
    $ hideGroup()
    call devoures_day_end(17) from _call_devoures_day_end_j17
    jump devoures_j18

label _devoures_j17_lysa_couloir:
    $ devoures_j17_lysa_seen = True
    scene expression Image(corridor_background("dortoir")) at adaptive_fullscreen
    $ showGroup([("noam","neutre",.31),("lysa","blase",.69)], instant=True)
    lysa blase "Noam ? Attends. Tu vas à la cafétéria ?"
    noam neutre "Ouais. Tu viens ?"
    lysa neutre "J'y suis déjà allée. Y avait un carnet sur la table et j'ai cru qu'il fallait mettre son nom même si on n'avait rien. J'ai commencé à écrire et puis... Bref. Si tu vois un L avec un gros trait par-dessus, c'est moi."
    noam reflexion "T'as fait demi-tour pour ça ?"
    lysa blase "Non, j'ai fait demi-tour parce que j'avais faim et que j'ai ouvert le même placard deux fois. La deuxième, j'ai fait semblant de chercher une cuillère. Y avait personne."
    noam sourire "T'as pris la cuillère au moins ?"
    lysa sourire "Évidemment. Et maintenant j'en ai une dans ma chambre et j'ai toujours rien à manger."
    noam neutre "Je peux te garder une place si tu viens."
    lysa neutre "Peut-être. Si je viens, je te rejoins à table."
    $ hideGroup()
    return
