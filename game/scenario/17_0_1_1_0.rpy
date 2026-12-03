default j17_lysa_seen = False

label _17_0_1_1_0_ANNONCE_KAMI:
    call show_chapter_title("Début du chapitre 6", "Chapitre 6 — Derrière les murs") from _call_show_chapter_title_21

    $ cafeteria_food_level = "low"
    $ current_period = "Matin"
    $ current_day = 17
    $ noam_has_juliette_drawing = False

    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music "audio/music/bgm_introspective_atmosphere.mp3" fadein 1.5 volume 0.75

    "Je n'ai presque pas dormi. Chaque fois que je fermais les yeux, je revoyais la même ligne dans ce vieux livre des Archives."

    "Je reviens toujours au même souvenir : la porte de l'Observation, avant-hier. Je n'arrive pas à me rappeler ce qu'il y avait de l'autre côté."

    noam inquiet "..."

    "Hier soir, on est restés devant le dossier avec Sael sans trouver d'autre explication. La mention M16 est toujours là. Si d'autres l'ont aussi, il faut qu'on le sache."

    noam reflexion "Il faut qu'ils sachent."

    "Je reste assis quelques secondes au bord du lit, puis je me lève. Mon crâne va mieux qu'hier. Le reste, beaucoup moins. J'ai toujours cette impression qu'il me manque quelque chose."

    jump _17_0_1_1_CAFETERIA_M16


label _17_0_1_1_CAFETERIA_M16:
    $ j17_lysa_seen = False
    $ current_scene_active = "_17_ROUTE_CAFETERIA"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ free_time_active = False
    $ exploration_libre_active = False
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_102
    scene couloir_dortoir at adaptive_fullscreen
    "Je vais leur demander de regarder leurs dossiers. J'espère simplement qu'ils accepteront de m'écouter."
    call CORRIDOR_NAVIGATION("dortoir") from _call_j17_nav_cafeteria
    $ current_scene_active = None
    jump _17_0_1_1_CAFETERIA_M16_ARRIVEE

label _17_0_1_1_CAFETERIA_M16_ARRIVEE:
    scene bg_cafeteria at adaptive_fullscreen
    play music "music/bgm_world_decline.mp3" fadein 2.0

    if j17_lysa_seen:
        "Lysa a dû transmettre mon message. Presque tout le monde est là. Kael manque à l'appel."
    else:
        "J'arrive au moment du petit-déjeuner. Presque tout le monde est là, sauf Kael. Au moins, je n'aurai pas besoin d'aller les chercher un par un."
    "Sael est debout près d'une table avec le vieux livre des Archives posé devant elle. Elle ne mange pas. Elle attend."

    $ showGroup([("noam", "inquiet"), ("lysa", "blase"), ("ryn", "desaccord"), ("mara", "agace"), ("tomas", "neutre"), ("elen", "joie"), ("julian", "inquietude"), ("iris", "fatigue"), ("nyra", "reflexion"), ("elias", "inquiet"), ("sael", "neutre")])












    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("wide", hold=0)


    elen joie "Salut Noam ! J'allais justement prendre du café. Tu veux que je t'en—"
    $ kd_direct.shot("medium", "noam", hold=0)
    noam inquiet "Attends, Elen. Est-ce que vous pouvez m'écouter deux minutes ? J'ai quelque chose à vous dire."
    mara agace "Si c'est pour le vote, je vais finir de manger d'abord."
    $ kd_direct.shot("close", "noam", hold=0)
    noam "Ça n'a rien à voir avec le vote. Enfin... je sais pas encore. Avant-hier, après vous avoir quittés dans le couloir, je suis allé à l'Observation. Je n'ai plus aucun souvenir de ce qui s'est passé ensuite. Je me suis réveillé hier matin dans ma chambre."
    $ kd_direct.shot("reaction", "iris", hold=0)
    iris surpris "Comment ça, aucun souvenir ?"
    noam inquiet "Rien. Je sais même pas comment je suis rentré. Hier, Kael m'a dit de regarder mon dossier médical et j'ai trouvé une référence à une procédure que je connais pas. Sael l'a aussi."
    $ kd_direct.two_shot("sael", "noam", duration=.32)
    sael neutre "J'ai vérifié dans mon dossier. C'est la même référence."
    ryn desaccord "Et vous avez découvert ça quand ?"
    noam "Hier après-midi, aux Archives. Vous pouvez regarder dans vos dossiers, maintenant. Il y a une partie médicale dans le menu."
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra reflexion "Montre-moi où."
    "Je lui indique le chemin sur sa tablette. Elen pose sa tasse pour faire pareil."
    noam raison "Cherchez M16. Chez moi, c'est indiqué deux fois, les jours dix et quinze."
    $ kd_direct.two_shot("iris", "tomas", duration=.32)
    iris colere "Depuis quand il y a un dossier médical sur moi ?! J'ai pas envie de découvrir qu'on me fiche en permanence !"
    tomas raison "Iris, Kami sait tout sur tout. Ce genre de dossier existait déjà avant notre arrivée. Archive en traitait souvent, tout était inscrit dedans : les soins, les prescriptions, les examens... Tu ne découvrais juste pas forcément ce que Kami conservait."
    iris agace "C'est censé me rassurer, ça ?"
    tomas inquiet "Non, je t'explique d'où viennent ces documents. Avec le dernier vote, on a enfin accès à une partie d'entre eux."
    $ kd_direct.shot("medium", "noam", hold=0)
    noam "Je veux pas qu'on lise les dossiers des autres. Regardez juste si vous trouvez M16 chez vous."
    mara mefiant "Et si je trouve rien ?"
    noam "Dis-le-moi aussi."

    play sound "audio/sfx_beep.mp3" volume .22
    $ kd_direct.shot("close", "elen", hold=0)
    elen inquiet "Je crois que je l'ai."

    "Tout le monde se tourne vers elle."

    elen "M16. C'est marqué ici."

    $ kd_direct.shot("medium", "elias", hold=0)
    elias inquiet "Moi aussi."

    $ kd_direct.shot("medium", "ryn", hold=0)
    ryn desaccord "Pareil."


    $ kd_direct.shot("reaction", "iris", hold=0)
    iris inquiet "... Ouais."

    $ kd_direct.shot("medium", "mara", hold=0)
    mara mefiant "Vous vous foutez de moi..."

    "Mara tourne sa tablette vers nous. La même référence apparaît au milieu de son dossier."

    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra neutre "J'ai la même référence. Gardez vos dossiers ouverts, on va vérifier si elle apparaît chez tout le monde."


    $ kd_direct.two_shot("lysa", "tomas", duration=.32)
    lysa blase "Bon. Super. Génial même."

    tomas inquiet "Moi aussi." id j17_m16_tomas_moi_aussi

    $ kd_direct.shot("reaction", "julian", hold=0)
    julian inquietude "... Pareil."

    $ kd_direct.shot("wide", hold=0)
    stop music fadeout .6
    "Je regarde les tablettes autour de moi. Je n'aurais jamais imaginé qu'autant de personnes aient la même référence."


    noam inquiet "Donc... tous ceux qui sont là l'ont."

    $ kd_direct.two_shot("nyra", "noam", duration=.32)
    nyra reflexion "Et Kael ? Quelqu'un a pu voir son dossier ?"

    noam hesitation "Il a trouvé une référence bizarre dans son dossier. Il m'a envoyé vérifier le mien, mais il m'a pas dit le code."
    nyra raison "Je vais lui demander. On ne compte pas le sien tant qu'il ne nous a pas confirmé la référence."
    play sound "audio/sfx_beep.mp3" volume .15
    "Elle lui écrit sur sa tablette."
    noam "D'accord. Sael, tu peux leur montrer le livre ?"
    $ kd_direct.shot("medium", "sael", hold=0)
    sael neutre "Oui. J'ai retrouvé le nom de la procédure dans un ancien manuel, mais il manque la page qui l'explique."

    play sound "audio/sfx_paper.mp3" volume .3
    "Elle ouvre le livre à la page marquée, le fait pivoter et le pousse au centre de la table."

    sael "J'ai trouvé la référence hier dans les Archives."

    pause .4
    $ kd_direct.shot("wide", hold=0)
    "Pendant une seconde, personne ne dit rien. Puis tout part d'un coup."


    $ kd_direct.shot("reaction", "iris", hold=0)
    iris surpris "Quoi ?!"

    elias colere "Attends, attends... accès à quoi ?"

    $ kd_direct.shot("close", "tomas", hold=0)
    play music "audio/music/bgm_low_tension.mp3" fadein 1.3 volume 0.7
    tomas inquiet "Mnésique. La mémoire."


    mara colere "Merci Tomas, on avait compris !"

    $ kd_direct.two_shot("julian", "tomas", duration=.32)
    julian peur "Attendez, ça peut vouloir dire autre chose, non ? Un examen, un risque neurologique... j'en sais rien. Pas forcément qu'on a fouillé dans nos souvenirs."

    tomas reflechit "C'est possible. Enfin... oui, mais le terme est quand même très précis. 'Accès mnésique', ça veut dire accès direct à la mémoire. Après, ça dit pas ce qu'ils ont fait exactement, ni pourquoi, ni—"


    $ kd_direct.two_shot("iris", "tomas", duration=.32)
    iris colere "Tomas."

    tomas neutre "Oui. J'arrête."

    $ kd_direct.profile("confrontation")
    $ kd_direct.two_shot("ryn", "sael", duration=.32)
    ryn colere "Donc quelqu'un a foutu ses mains dans nos têtes ?"


    sael mefiant "On n'en sait rien."

    ryn "C'est écrit noir sur blanc !"


    sael "C'est un nom de procédure. Pas une explication."

    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa blase "Magnifique. On a donc le choix entre 'quelqu'un a joué avec notre mémoire' et 'quelqu'un a nommé une procédure comme ça juste pour le plaisir'. Je me sens beaucoup mieux."


    $ kd_direct.shot("close", "elen", hold=0)
    elen peur "Mais... si c'est vrai, on devrait s'en souvenir, non ?"

    $ kd_direct.two_shot("noam", "elen", duration=.32)
    noam inquiet "Bah, justement. Si on nous a effacé quelque chose, comment tu veux qu'on s'en souvienne ?"
    play sound "audio/sfx_beep.mp3" volume .26
    "La tablette de Nyra vibre."
    $ kd_direct.shot("close", "nyra", hold=0)
    nyra reflexion "Kael vient de me répondre. Il a M16 lui aussi."
    $ kd_direct.shot("reaction", "elen", hold=0)
    elen peur "Donc... vraiment tous ?"
    nyra neutre "Oui. Mais on ne sait toujours pas si cette procédure modifie réellement les souvenirs."

    $ kd_direct.shot("medium", "mara", hold=0)
    mara colere "Ouais, bah je veux savoir quand on a utilisé ce truc sur moi. Et pourquoi."


    $ kd_direct.two_shot("ryn", "elias", duration=.32)
    ryn "Et par qui."

    elias colere "Et combien de fois."

    $ kd_direct.shot("close", "iris", hold=0)
    iris colere "Attendez... si c'est Kami qui a touché à nos souvenirs, elle a fait comment ?! C'est pas un simple dossier médical, ça !"

    $ kd_direct.shot("wide", hold=0)
    "Les voix commencent à monter. Plusieurs parlent en même temps. Elen essaie de calmer Iris pendant que Ryn demande à Sael si le livre contient d'autres informations."


    $ kd_direct.shot("medium", "sael", hold=0)
    sael desaccord "La page suivante a été arrachée."

    mara colere "Évidemment."

    $ kd_direct.two_shot("tomas", "sael", duration=.32)
    tomas inquiet "T'es sûre qu'il y en a pas une autre quelque part ?"

    sael "J'en ai cherché trois. C'était la seule référence que j'ai trouvée."


    $ kd_direct.shot("medium", "noam", hold=0)
    noam colere "Attendez ! On peut passer la journée à chercher ce que ça veut dire, mais il y a quelqu'un ici qui a accès à ces dossiers."
    $ kd_direct.two_shot("noam", "nyra", duration=.32)
    nyra raison "Noam a raison. On lui demande avant de tirer d'autres conclusions."
    noam "Kami ! Tu nous entends ?"

    ryn "Kami !"

    $ kd_direct.shot("wide", hold=0)
    "Il lève les yeux vers l'écran principal."

    ryn colere "Montre-toi !"

    $ kd_direct.end()
    $ hideGroup()

    pause .25
    play sound "audio/sfx_announce.mp3"
    pause .45
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "Je suis toujours touchée quand vous m'appelez tous avec autant d'enthousiasme."

    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)

    kami "Même si, techniquement, un simple 's'il te plaît' aurait suffi."

    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.12)

    $ bc_show("noam", "inquiet", reaction="hesitate")
    noam inquiet "On a trouvé M16 dans nos dossiers médicaux. Ça veut dire quoi exactement ?"
    $ bc_hide()

    kami "Je ne peux pas répondre à cette question."

    "Le silence est immédiat."

    pause .4
    $ bc_show("mara", "colere", reaction="anger")
    mara colere "Pardon ?"
    $ bc_hide()

    $ bc_show("tomas", "neutre")
    tomas "Alors donne-nous au moins la date. Quand est-ce que ça a été fait ?"
    $ bc_hide()

    kami "Je ne peux pas répondre à cette question."

    $ bc_show("ryn", "colere", reaction="anger")
    ryn colere "Qui l'a ordonnée ?"
    $ bc_hide()

    kami "Je ne peux pas répondre à cette question."

    $ bc_show("iris", "colere", reaction="anger")
    iris colere "Est-ce qu'on nous a effacé des souvenirs ?"
    $ bc_hide()

    kami "Je ne peux pas répondre à cette question."

    $ bc_show("elias", "colere", reaction="anger")
    elias colere "Putain mais tu peux répondre à quoi, exactement ?"
    $ bc_hide()

    scene bg_diffusion_amour at adaptive_fullscreen with Dissolve(.12)

    kami "À énormément de choses ! Essayez de me demander la température de la salle, par exemple."

    $ bc_show("ryn", "colere", reaction="anger")
    ryn colere "Arrête tes conneries !"
    $ bc_hide()

    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.12)

    $ bc_show("nyra", "neutre")
    nyra neutre "Kami, tu refuses de répondre. Très bien, mais dis-nous au moins ce qui t'interdit de le faire."
    $ bc_hide()

    "Kami ne répond pas immédiatement. Pour la première fois depuis le début de l'échange, son silence ressemble presque à une hésitation."

    pause .3
    kami "Mes règles internes."

    $ bc_show("nyra", "reflexion", reaction="hesitate")
    nyra reflexion "C'est lié à un Commandement, ou à une autre règle ?"
    $ bc_hide()

    kami "Aucun."

    $ bc_show("tomas", "surpris", reaction="surprise")
    tomas surpris "Aucun ?"
    $ bc_hide()

    kami "Les Commandements encadrent votre comportement et certaines limites de mon autorité sur le monde extérieur. Ils ne constituent pas l'intégralité de mes règles de fonctionnement."

    $ bc_show("iris", "colere", reaction="anger")
    iris colere "Donc il existe des règles qu'on n'a jamais vues ?"
    $ bc_hide()

    kami "Évidemment."

    $ bc_show("mara", "colere", reaction="anger")
    mara colere "Ah bah oui, évidemment ! Quel jeu de merde ce serait si on connaissait toutes les règles !"
    $ bc_hide()

    $ bc_show("nyra", "colere", reaction="anger")
    nyra colere "Alors comment veux-tu qu'on sache ce qu'on est en train de décider ? On vient de découvrir un truc qui nous concerne tous et tu refuses de nous expliquer pourquoi."
    $ bc_hide()

    kami "Vous n'êtes pas censés modifier mon système."

    "Nyra s'arrête net."

    kami "Le Conclave vous permet de proposer des modifications aux Commandements. Rien de plus."

    $ bc_show("tomas", "raison")
    tomas raison "Tu nous as dit que tu pouvais pas intervenir dans les manigances du Conclave. Si M16 a un rapport avec tout ça, alors tu sais forcément quelque chose."
    $ bc_hide()

    kami "Et je maintiens ce que j'ai dit. Je ne peux prendre part à aucune manigance du Conclave."

    $ bc_show("noam", "colere", reaction="anger")
    noam colere "Donc quelque chose a été fait sur nous tous, et ça a un rapport avec le Conclave !"
    $ bc_hide()
    $ bc_show("noam", "inquiet", reaction="hesitate")
    noam inquiet "Et ma perte de mémoire du quinzième jour, ça a un lien avec ce truc ?"
    $ bc_hide()
    kami "Je ne peux pas répondre à cette question."
    $ bc_show("tomas", "neutre")
    tomas "Donc là encore, tu refuses de nous dire si ça fait partie de tes règles internes."
    $ bc_hide()
    kami "Je ne vous donnerai pas davantage d'informations."

    $ bc_show("ryn", "colere", reaction="anger")
    ryn colere "Tu sais quelque chose."
    $ bc_hide()

    kami "Probablement."

    $ bc_show("ryn", "colere2", reaction="anger")
    ryn colere2 "Alors parle !"
    $ bc_hide()

    kami "Non."

    hide screen kami_broadcast_ui
    $ bc_off()
    scene bg_cafeteria at adaptive_fullscreen with dissolve

    $ showGroup([("noam", "inquiet"), ("lysa", "blase"), ("ryn", "colere2"), ("mara", "colere"), ("tomas", "inquiet"), ("elen", "inquiet"), ("julian", "hesitation"), ("iris", "determine"), ("nyra", "neutre"), ("elias", "neutre"), ("sael", "desaccord")])












    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.two_shot("ryn", "sael", duration=.32)


    $ kd_direct.react("ryn", "anger")
    "Ryn fait un pas vers l'écran comme s'il pouvait atteindre Kami à travers lui. Sael lui attrape le bras avant même qu'il ne réalise ce qu'il fait."

    sael desaccord "Ryn."

    "Il s'arrête, le souffle court."

    $ kd_direct.shot("close", "nyra", hold=0)
    nyra neutre "D'accord. Je ne vais pas lui reposer la question une quatrième fois."

    "Elle ferme sa tablette."

    $ kd_direct.two_shot("nyra", "elias", duration=.32)
    nyra "Si elle refuse de nous donner une réponse, on a un moyen de pression. On peut arrêter de participer."


    $ kd_direct.shot("reaction", "elen", hold=0)
    elen inquiet "Attends... arrêter quoi ?"

    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra "Les votes. Les propositions aussi. On suspend tout."

    $ kd_direct.shot("wide", hold=0)
    "Plusieurs regards convergent vers elle."

    nyra raison "On ne sait même pas ce que M16 veut dire. Si Kami peut nous cacher ça, elle peut nous cacher des informations dont on aurait besoin pour voter."

    tomas inquiet "Nyra..."

    $ kd_direct.two_shot("nyra", "elias", duration=.32)
    nyra "Moi, je ne voterai pas dans ces conditions. Elias, tu en penses quoi ?"


    elias neutre "Plus de votes."

    play sound "audio/sfx_thud.mp3" volume .22
    "Nyra tourne les yeux vers lui. Elias pose sa tasse avec un bruit sec."

    $ kd_direct.shot("close", "elias", hold=0)
    elias colere "Tant qu'on sait pas ce qu'on nous a foutu dans le crâne, je vote plus pour rien."

    $ kd_direct.two_shot("ryn", "mara", duration=.32)
    ryn determine "Moi non plus."

    mara colere "Pareil."


    $ kd_direct.two_shot("iris", "lysa", duration=.32)
    iris determine "Je vais certainement pas continuer à cocher des cases comme si de rien n'était."

    lysa blase "Ça tombe bien, j'avais justement toujours rêvé de faire grève dans l'espace."

    $ kd_direct.two_shot("julian", "tomas", duration=.32)
    julian hesitation "Je suis d'accord, mais... attendez. Si on arrête tout, on balance peut-être notre seule chance de changer quoi que ce soit ici."


    tomas raison "C'est ça qui me fait peur. On devrait peut-être réfléchir deux minutes avant d'en faire une décision pour tout le monde."

    $ kd_direct.two_shot("nyra", "tomas", duration=.32)
    nyra colere "Tomas, si on reprend les votes demain, qu'est-ce qu'on aura comme moyen de lui faire lâcher une réponse ensuite ?"

    tomas "Je n'ai pas dit ça."

    nyra "Alors propose autre chose. Mais j'aimerais qu'on décide aujourd'hui de ce qu'on est prêts à faire."

    $ kd_direct.shot("close", "tomas", hold=0)
    tomas inquiet "J'aimerais déjà qu'on finisse de discuter avant que tout le monde s'engage. Tu vois bien qu'Elias est furieux ! On sait même pas ce qu'elle peut nous retirer si on refuse de continuer. Tu lui as demandé, ça ?"
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra raison "Non. Il faut lui demander, tu as raison. Mais je ne veux pas qu'on abandonne l'idée avant d'avoir sa réponse."


    $ kd_direct.two_shot("ryn", "mara", duration=.32)
    ryn colere "C'est pas de la colère. C'est du bon sens."

    mara mefiant "Pour une fois que je suis d'accord avec lui, notez la date."


    $ kd_direct.shot("reaction", "elen", hold=0)
    elen determine "Non. Nyra a raison."

    "Tout le monde se tourne vers Elen. Elle se lève à son tour."

    elen "Je... je crois que Nyra a raison. Si on continue les votes, pourquoi Kami nous répondrait ? On pourrait arrêter, non ?"

    elias joie "Voilà."

    $ kd_direct.profile("comedy")
    $ kd_direct.shot("medium", "elen", hold=0)
    $ kd_direct.react("elen", "surprise")
    elen joie "Pas de réponses, pas de vote !"

    "Un court silence."

    $ kd_direct.two_shot("iris", "elen", duration=.32)
    iris neutre "... Tu viens vraiment de faire un slogan ?"

    elen joie "Oui !"

    iris "Pourquoi t'as l'air aussi contente ?"

    elen hesitation "Je suis pas contente ! Enfin... j'essaie juste de nous motiver, hein."


    $ kd_direct.two_shot("mara", "elen", duration=.32)
    mara rire "Non, non, laisse-la. Elle est lancée."

    elen determine "Pas de réponses—"

    $ kd_direct.shot("reaction", "elias", hold=0)
    elias fatigue "Non."

    mara rire "Si, attends, moi je veux entendre la suite."

    elen joie "Pas de vote !"


    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa blase "On va tous mourir, mais au moins on aura eu une manif correcte."

    $ kd_direct.shot("wide", hold=0)
    "Même Ryn laisse échapper un bref rire nerveux. La tension retombe à peine quelques secondes, puis Nyra revient vers l'écran."

    $ kd_direct.profile("debate")
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra determine "Kami, tu as entendu ce que plusieurs d'entre nous proposent. Donne-nous une réponse sur M16 et on pourra reprendre les votes."

    $ kd_direct.end()
    $ hideGroup()
    play sound "audio/sfx_announce.mp3"
    show screen kami_broadcast_ui

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "C'est votre droit."

    "La réponse déstabilise tout le monde."

    $ bc_show("nyra", "surpris", reaction="surprise")
    nyra surpris "Tu nous laisses vraiment arrêter les votes comme ça ?"
    $ bc_hide()

    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.12)

    kami "Votre participation au Conclave et le dépôt initial des amendements étaient obligatoires. En revanche, aucun règlement ne vous oblige à assister aux scrutins, à débattre ou à émettre un suffrage. Un bulletin absent compte comme une abstention."
    $ bc_show("tomas", "inquiet")
    tomas "Mais au sixième jour, tu nous avais dit que le vote était obligatoire."
    $ bc_hide()
    kami "Ah, le sixième jour. Vous êtes bien placés pour savoir que les annonces de ce jour-là n'étaient pas toutes conformes à mon règlement."

    $ bc_show("ryn", "desaccord")
    ryn desaccord "C'est tout ?"
    $ bc_hide()

    kami "Pas exactement."

    "Le ton de Kami ne change pas. C'est justement ce qui me déplaît."

    kami "Si les représentants refusent durablement d'exercer leur fonction, la phase finale du Conclave sera annulée."

    $ bc_show("tomas", "inquiet", reaction="hesitate")
    tomas inquiet "Définis 'durablement'."
    $ bc_hide()

    kami "Jusqu'au jour vingt-et-un."
    pause .3

    stop music fadeout 0.4
    pause .35
    "Plus personne ne bouge. Nyra pose sa tablette sur la table."

    $ bc_show("noam", "surpris", reaction="surprise")
    noam surpris "Le jour vingt-et-un ?"
    $ bc_hide()

    kami "Oui. Si votre mouvement de protestation se poursuit jusque-là, le Conclave prendra fin."

    $ bc_show("nyra", "neutre")
    nyra neutre "Attends. Si on reprend les votes avant le vingt-et-un, cette annulation n'a pas lieu ?"
    $ bc_hide()
    kami "Exactement !"
    hide screen kami_broadcast_ui
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("noam","surpris"), ("lysa","blase"), ("ryn","determine"), ("mara","colere"), ("tomas","inquiet"), ("elen","joie"), ("julian","hesitation"), ("iris","inquiet"), ("nyra","raison"), ("elias","neutre"), ("sael","desaccord")])
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("close", "nyra", hold=0)

    nyra raison "Alors personne ne s'engage pour quatre jours. On va d'abord discuter de cette condition."


    $ kd_direct.shot("medium", "elen", hold=0)
    elen joie "Mais quatre jours, ça nous laisse plein de temps pour la faire changer d'avis ! On n'a même pas de vote aujourd'hui !"


    $ kd_direct.two_shot("nyra", "elen", duration=.32)
    nyra colere "Elen, ce n'est pas ce que je viens de dire."


    $ kd_direct.two_shot("ryn", "nyra", duration=.32)
    ryn determine "On va pas déjà lui donner ce qu'elle veut. C'est toi qui nous as dit qu'il fallait arrêter !"



    $ kd_direct.shot("medium", "iris", hold=0)
    iris inquiet "Attends. Il devait durer un mois."


    $ kd_direct.end()
    $ hideGroup()
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.12)
    kami "Il devait pouvoir durer un mois. Nuance."

    $ bc_show("tomas", "colere", reaction="anger")
    tomas colere "Mais c'était écrit nulle part dans les règles que tu nous as données !"
    $ bc_hide()

    kami "Ce mécanisme relève de mes règles internes."

    $ bc_show("mara", "colere", reaction="anger")
    mara colere "Putain, encore elles."
    $ bc_hide()

    kami "La troisième livraison, prévue au jour vingt-et-un, sera remplacée par une navette. Vous serez invités à quitter le Conclave et à retourner dans vos districts."

    $ bc_show("ryn", "colere", reaction="anger")
    ryn colere "Et si on refuse de monter ?"
    $ bc_hide()

    pause 0.5

    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)

    kami "Nous pourrons examiner cette possibilité au jour vingt-et-un."

    "Ryn serre les poings. Personne ne relève la menace, si c'en est une."

    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.12)

    $ bc_show("nyra", "colere", reaction="anger")
    nyra colere "Je veux que tu nous confirmes une chose : si un seul représentant propose de reprendre les votes, est-ce que ça suffit ? Je ne veux pas qu'on décide sous le coup de cette annonce."
    $ bc_hide()

    kami "Je n'ai pas besoin de répondre à votre protestation."
    kami "Vous avez formulé une position. Je vous ai indiqué ses conséquences."
    kami "Enfin, les conséquences... Elles seront plutôt à assumer face aux gens que vous allez retrouver."

    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)
    kami "Vous croyez vraiment que cette excuse marchera pour justifier votre inaction ?"
    kami "Que vous avez préféré abandonner au lieu de changer les règles de ce monde ?"

    scene bg_diffusion_amour at adaptive_fullscreen with Dissolve(.12)
    kami "Quoi qu'il en soit cette question est très intéréssante !"
    kami "Votre mouvement est parfaitement compatible avec les règles du Conclave. Je vous encourage même à le poursuivre aussi longtemps que vous le jugerez nécessaire."

    $ bc_show("mara", "colere", reaction="anger")
    mara colere "Va te faire foutre."
    $ bc_hide()

    kami "Message reçu."

    hide screen kami_broadcast_ui
    $ bc_off()
    scene bg_cafeteria at adaptive_fullscreen with dissolve

    "L'écran s'éteint."
    "Personne ne parle. On pensait enfin tenir quelque chose contre elle. En fait, elle peut juste attendre qu'on craque."

    $ hideGroup()
    jump _17_0_1_1_APRES_PROTESTATION


label _17_0_1_1_APRES_PROTESTATION:

    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music "music/bgm_introspective_atmosphere.mp3" fadein 2.0

    $ showGroup([("noam", "hesitation"), ("lysa", "blase"), ("ryn", "colere"), ("mara", "neutre"), ("tomas", "inquiet"), ("elen", "inquiet"), ("julian", "hesitation"), ("iris", "colere"), ("nyra", "fatigue"), ("elias", "neutre"), ("sael", "neutre")])












    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("close", "tomas", hold=0)


    tomas inquiet "Quatre jours."

    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra neutre "Écoutez-moi. On ne peut pas se permettre de perdre neuf jours de Conclave. J'ai lancé cette proposition sans connaître les conséquences. Maintenant qu'on les connaît, je veux qu'on la revoie."
    $ kd_direct.two_shot("nyra", "elias", duration=.32)
    elias colere "Attends, on va lui céder juste parce qu'elle nous menace ?"
    nyra raison "Je parle de revoir notre décision. Pas d'oublier M16."
    $ kd_direct.two_shot("ryn", "tomas", duration=.32)
    ryn colere "C'est exactement ce qu'elle attend !"
    tomas raison "Non, Ryn, laisse-la finir. On a encore des amendements à défendre."
    $ kd_direct.shot("medium", "elen", hold=0)
    elen determine "Mais on a quatre jours ! Si on reste tous ensemble, elle peut pas nous ignorer éternellement. On peut aller lui demander tous les matins, tous les soirs, jusqu'à ce qu'elle nous réponde."
    $ kd_direct.two_shot("nyra", "elen", duration=.32)
    nyra colere "Elen, elle vient littéralement de dire qu'elle pouvait nous ignorer."
    elen inquiet "Oui, mais si on arrête maintenant, on n'aura même pas essayé !"
    mara "Pour une fois, je suis d'accord avec Elen. On peut pas faire comme si on avait rien découvert."
    $ kd_direct.shot("medium", "iris", hold=0)
    iris colere "Je veux savoir ce qu'on nous a fait. Je ne vais pas voter demain en faisant semblant que tout va bien."
    $ kd_direct.two_shot("julian", "elias", duration=.32)
    julian hesitation "Il y a quand même une différence entre refuser demain et rentrer chez nous le vingt-et-un."
    elias determine "Bah on commence par demain."
    "Elen acquiesce vivement. Ryn et Mara font de même."
    $ kd_direct.shot("close", "nyra", hold=0)
    nyra raison "Non. Ne prenez pas déjà une décision pour demain. Je veux qu'on se réunisse avant le prochain vote. Si vous refusez quand même de reprendre, je ne pourrai pas vous obliger."
    tomas inquiet "C'est ce que j'essayais de dire tout à l'heure."
    nyra fatigue "Je sais."
    $ kd_direct.end()
    call play_stat_dialogue("j17") from _call_play_stat_dialogue_16
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.shot("wide", hold=0)
    elen joie "On va trouver une solution. On a réussi à faire passer des trucs bien plus compliqués que ça !"
    "Nyra ne répond pas. Elle récupère sa tablette pendant qu'Elen commence à expliquer à Elias comment ils pourraient s'organiser."

    $ kd_direct.shot("isolate", "noam", hold=0)
    "Je reste un peu en retrait. Tout le monde discute désormais des quatre jours qui nous restent, de ce qu'on pourrait demander à Kami, de ce qu'on peut encore consulter dans les Archives."
    "Moi, je n'arrive pas à quitter M16 des yeux."

    think "Tout le monde l'a."

    "Je leur ai raconté mon trou de mémoire et ça ne m'a pas rapproché d'une réponse. Maintenant, tout le monde se dispute sur les votes."


    $ kd_direct.shot("medium", "noam", hold=0)
    noam hesitation "Je vais retourner dans ma chambre."

    $ kd_direct.shot("medium", "iris", hold=0)
    iris inquiet "Encore ?"

    noam "J'ai besoin de réfléchir."

    $ kd_direct.two_shot("lysa", "noam", duration=.32)
    lysa blase "Essaie pas trop fort, visiblement ça laisse des traces."

    "Je lui lance un regard. Elle lève immédiatement les mains."

    $ kd_direct.shot("reaction", "lysa", hold=0)
    lysa "Pardon. Mauvais timing."

    noam sourire "Un peu."

    $ kd_direct.leave("noam", fast=True)
    $ kd_direct.end()
    $ hideGroup()
    "Je quitte la cafétéria avant que la discussion reparte."

    jump _17_0_1_1_CHAMBRE_BRUIT


label _17_0_1_1_CHAMBRE_BRUIT:

    $ current_period = "Après-midi"

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_104
    scene couloir_cafeteria at adaptive_fullscreen with dissolve

    "Le couloir paraît presque agréable après le bruit de la cafétéria. Je prends mon temps pour rentrer, en essayant de remettre les événements dans l'ordre."

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_105
    scene couloir_dortoir at adaptive_fullscreen with dissolve

    "M16. Les dossiers. Les règles internes de Kami. La fin du Conclave avancée au jour vingt-et-un. Et au milieu de tout ça, les heures d'avant-hier dont je ne me souviens toujours pas."

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_106
    scene chambre1 at adaptive_fullscreen with dissolve
    play music "music/bgm_cold_metadata.mp3" fadein 2.0

    "Je referme la porte derrière moi et laisse tomber ma tablette sur le bureau."

    noam neutre "Quelle journée..."

    "Je m'assois, puis reste un moment à regarder le plafond sans vraiment réfléchir. Pour une fois, mon cerveau semble avoir atteint sa limite."
    play sound "audio/sfx_metal_creak.mp3" volume .22
    "Un petit bruit métallique me fait relever la tête."

    noam reflexion "... ?"

    stop music fadeout .5
    pause .35
    "J'attends. Rien."

    "Je finis par me lever pour prendre un verre d'eau."
    play sound "audio/sfx_duct_scrape.wav" volume .44
    "Cette fois, je l'entends clairement. Un frottement court, suivi d'un léger choc."
    noam inquiet "C'était quoi, ça ?"

    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.52,.28,1.0,1.075,2.4) with dissolve
    "Le bruit vient du mur, près du plafond."
    "Je m'approche de la bouche d'aération au-dessus du bureau. Jusqu'ici, je n'y avais jamais vraiment prêté attention. Une plaque rectangulaire, presque au ras du mur, rien de particulier."

    pause .6
    "Je reste immobile quelques secondes, l'oreille tendue."

    noam "..." id j17_chambre_silence_noam

    "Rien." id j17_chambre_rien

    "Je pose une main sur la grille et tire doucement. Elle ne bouge pas."

    noam desaccord "Évidemment."

    show chambre3 at adaptive_fullscreen, kd_cg_frame(.52,.23,1.07,1.105,1.5)
    "Je grimpe sur la chaise pour regarder de plus près. La plaque dépasse légèrement sur un côté, mais je ne vois aucun système de fixation."
    noam reflexion "Ça s'enlève comment, ce truc ?"
    "Je passe les doigts sous le bord et tire un peu. Ça résiste. Je n'ose pas forcer davantage."

    play sound "audio/sfx_duct_scrape.wav" volume .26
    "Un nouveau frottement résonne derrière, plus loin cette fois."

    "Je retire immédiatement ma main."

    noam peur "... Il y a quelque chose là-dedans."

    play music "audio/music/bgm_low_tension.mp3" fadein 1.4 volume 0.6
    "La première personne à laquelle je pense est Elias. Puis je repense au matin. M16 dans tous les dossiers qu'on a pu consulter. Des règles que Kami refuse de révéler. Kael barricadé dans sa chambre."
    "Je n'ai aucune envie de courir dans le couloir en criant que quelque chose se déplace dans les murs."

    noam reflexion "Des outils."

    "Si je peux simplement retirer la grille, je saurai au moins si je suis en train de devenir parano ou si ce bruit existe vraiment."

    $ cam_reset(t=0.0)
    jump _17_0_1_1_MARA_MAINTENANCE


label _17_0_1_1_MARA_MAINTENANCE:

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_107
    scene couloir_dortoir at adaptive_fullscreen with dissolve

    "Je sors de ma chambre et referme la porte derrière moi. Je n'ai pas fait trois mètres que quelqu'un débouche du croisement."

    $ showGroup([
        ("noam", "surpris", 0.34),
        ("mara", "surpris", 0.66),
    ])

    mara surpris "Oh !"

    noam surpris "Mara."

    $ showP("noam", "inquiet", 0.34)
    $ showP("mara", "neutre", 0.66)
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("noam", "mara", duration=.32)

    mara mefiant "Pourquoi t'as cette tête ?"

    noam "Quelle tête ?"

    mara agace "La tête du mec qui vient de trouver un cadavre sous son lit."

    $ kd_direct.shot("medium", "noam", hold=0)
    noam desaccord "J'ai entendu un bruit dans ma ventilation."

    "Elle me regarde quelques secondes."

    $ kd_direct.shot("reaction", "mara", hold=0)
    mara mefiant "... Je retire ce que je viens de dire. C'est presque pire."

    noam "Je vais chercher des outils."

    mara "Pourquoi ?"

    $ kd_direct.two_shot("mara", "noam", duration=.32)
    noam "Pour enlever la grille."

    mara agace "Tout seul ?"

    noam "Oui." id j17_maintenance_outils_oui

    $ kd_direct.shot("medium", "mara", hold=0)
    mara rire "Bien sûr. Et après je te retrouve avec un tournevis planté dans la main parce que t'as décidé de faire Elias pendant dix minutes."

    noam desaccord "Je sais utiliser un tournevis."

    mara taquin "C'est exactement ce que disent les gens juste avant de se planter un tournevis dans la main."

    noam "Mara..."

    $ kd_direct.profile("intimate")
    $ kd_direct.shot("close", "mara", hold=0)
    mara neutre "Je viens avec toi."

    noam "C'est pas nécessaire."

    mara "Je sais. C'est pour ça que je viens."

    $ kd_direct.shot("wide", hold=0)
    "Elle me dépasse déjà dans le couloir."

    mara "Salle de maintenance ?"

    noam "Oui." id j17_maintenance_mara_oui

    mara taquin "Allez Sherlock. Montre-moi ton monstre dans les murs."

    "Je lève les yeux au ciel, mais je la suis. Honnêtement, je suis presque soulagé de ne pas y aller seul."

    $ kd_direct.end()
    $ hideGroup()

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_sas") from _call_MAYBE_PLAY_SCRIPTED_DOOR_108
    scene couloir_maintenance at adaptive_fullscreen with dissolve

    $ showGroup([
        ("noam", "hesitation", 0.34),
        ("mara", "neutre", 0.66),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "mara", duration=.32)

    "On traverse le secteur principal sans croiser Elias. Mara jette un regard derrière elle une ou deux fois, moins légère qu'elle essaie de le faire croire."

    mara neutre "Tu crois que ça a un rapport avec ce matin ?"

    noam hesitation "J'en sais rien."

    mara "Bonne réponse."

    noam "Pourquoi ?"

    $ kd_direct.shot("medium", "mara", hold=0)
    mara mefiant "Parce que si tu m'avais sorti une théorie complète après avoir entendu deux bruits dans un mur, je t'aurais ramené à l'infirmerie."

    noam sourire "Rassurant."

    mara taquin "Je prends soin de toi à ma manière."

    $ kd_direct.end()
    $ hideGroup()
    call MAYBE_PLAY_SCRIPTED_DOOR("maintenance", "bg_maintenance") from _call_MAYBE_PLAY_SCRIPTED_DOOR_109
    scene bg_maintenance at adaptive_fullscreen with dissolve

    $ showGroup([
        ("noam", "reflexion", 0.34),
        ("mara", "neutre", 0.66),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("mara", "noam", duration=.32)

    "La salle de maintenance est vide."

    mara neutre "Elias est pas là."

    noam "Il doit être encore avec les autres."

    play sound "audio/sfx_metal_clank.mp3" volume .20
    $ kd_direct.shot("wide", hold=0)
    "Je me dirige vers le panneau d'outils pendant que Mara fouille les tiroirs."

    noam reflexion "Tournevis plat... cruciforme..."

    mara "Prends les deux."

    noam "Pourquoi ?"

    $ kd_direct.shot("medium", "mara", hold=0)
    mara agace "Parce qu'on sait pas comment elle est fixée, ta plaque. Prends aussi un truc plat pour faire levier."

    "Je prends les deux. Elle récupère une petite lampe portative et une pince."

    $ kd_direct.profile("intimate")
    $ kd_direct.shot("reaction", "mara", hold=0)
    mara mefiant "Tiens."

    noam "Quoi ?" id j17_maintenance_noam_quoi

    mara "Regarde le tiroir."

    "Quelques outils sont posés de travers au fond, contrairement aux emplacements parfaitement dessinés sur la mousse."

    $ kd_direct.two_shot("noam", "mara", duration=.32)
    noam "Quelqu'un s'en est servi."

    mara agace "Ou Elias range comme un porc. Ce qui est aussi possible."

    noam reflexion "Tu viens de dire qu'il rangeait mieux que ça."

    $ kd_direct.shot("medium", "mara", hold=0)
    mara taquin "Je refuse que mes propres arguments soient utilisés contre moi."

    "Je remarque quand même une clé absente de son emplacement. Impossible de savoir depuis quand."

    noam "On y va."

    mara "Après toi."

    $ kd_direct.end()
    $ hideGroup()
    jump _17_0_1_1_OUVERTURE_VENTILATION


label _17_0_1_1_OUVERTURE_VENTILATION:

    $ current_period = "Soir"

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_110
    scene couloir_dortoir at adaptive_fullscreen with dissolve

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_111
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music "audio/music/bgm_low_tension.mp3" fadein 1.4 volume 0.7

    $ showGroup([
        ("noam", "neutre", 0.34),
        ("mara", "neutre", 0.66),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("mara", "noam", duration=.32)

    "Mara pose les outils sur le bureau pendant que je remonte sur la chaise."

    mara neutre "Bouge pas. Je tiens la chaise."

    noam "Je vais pas tomber."

    mara agace "C'est fou comme t'as besoin de contester absolument tout aujourd'hui."

    noam desaccord "C'est faux."

    mara "Merci pour la démonstration."

    $ kd_direct.shot("wide", hold=0)
    play sound "audio/sfx_metal_creak.mp3" volume .18
    "Je prends le tournevis plat et cherche un endroit où l'insérer. Mara se penche au-dessus de mon épaule."
    mara mefiant "Attends. Y a même pas de vis."
    noam "Je sais, c'est pour ça que j'essaie de trouver comment ça s'ouvre."
    mara "Passe-moi la plaque."
    noam desaccord "Comment ça, passe-moi..."
    play sound "audio/sfx_metal_clank.mp3" volume .52
    $ kd_direct.react("noam", "surprise")
    "Elle saisit le bord inférieur et tire franchement. La plaque se détache d'un coup avec un claquement sec. Je la rattrape avec elle."
    $ kd_direct.two_shot("mara", "noam", duration=.32)
    mara surpris "Oh."
    noam surpris "Mais attends... C'est des aimants ?"
    "Sur l'envers, quatre fixations aimantées dépassent du cadre. Mara approche la plaque du mur et elle se remet en place toute seule."
    mara rire "On a traversé la station pour deux tournevis."
    noam fatigue "Je vais les garder. On sait jamais."
    mara "Ouais, garde au moins la lampe. Qu'on ait pas fait ça pour rien."
    play sound "audio/sfx_metal_open.mp3" volume .32
    stop music fadeout .4
    "Je saisis de nouveau les bords et tire. Cette fois, la plaque vient sans difficulté, et un souffle d'air froid nous frappe au visage."

    $ kd_direct.profile("horror")
    $ kd_direct.shot("reaction", "mara", hold=0)
    mara surpris "Ah ouais."
    "J'éclaire l'intérieur. De l'extérieur, l'ouverture a l'air petite, mais le passage s'élargit immédiatement derrière le mur."
    noam surpris "Regarde jusqu'au fond ! On pourrait presque se mettre à quatre pattes là-dedans."
    mara reflexion "Même Tomas pourrait rentrer. Il faudrait juste qu'il arrive à passer les épaules à l'entrée."
    noam "Et encore. Il y a largement la place une fois dedans."
    $ kd_direct.two_shot("mara", "noam", duration=.32)
    mara mefiant "Pourquoi ils ont besoin d'un conduit aussi gros ?"
    "Je dirige la lampe vers le premier virage. Je n'en vois pas le bout."

    $ kd_direct.shot("close", "noam", hold=0)
    "Je passe la lampe sur le sol. Une fine couche de poussière recouvre la tôle, sauf à certains endroits où elle semble avoir été frottée."

    noam reflexion "Regarde."

    "Mara se penche."

    $ kd_direct.shot("medium", "mara", hold=0)
    mara mefiant "Ouais."

    noam "Ça ressemble à des traces."

    mara "Ça ressemble surtout à quelque chose qui a frotté là-dedans. Je vais éviter de décider tout de suite que c'était un humain."

    $ kd_direct.two_shot("noam", "mara", duration=.32)
    play music "audio/music/bgm_low_tension.mp3" fadein 1.4 volume 0.45
    mara mefiant "Tu vas quand même pas t'arrêter là."

    noam surpris "Tu veux que j'aille dedans ?"

    mara taquin "Je veux savoir où ça mène. Et comme c'est ta chambre, je te laisse l'honneur."

    noam hesitation "On devrait peut-être chercher Elias d'abord."

    mara agace "Et laisser à la chose qui se balade là-dedans le temps de disparaître ? Très bon plan."

    $ kd_direct.shot("close", "noam", hold=0)
    noam "Tu viens avec moi ?"

    $ kd_direct.shot("medium", "mara", hold=0)
    mara "Quelqu'un doit surveiller l'ouverture. Et tenir la chaise si tu dois ressortir vite."

    noam doute "C'est pratique."

    $ kd_direct.profile("casual")
    $ kd_direct.two_shot("noam", "mara", duration=.32)
    mara rire "Allez, Sherlock. Jusqu'au premier croisement. Tu regardes, tu reviens."

    noam sourire "Et si je réponds plus, tu vas chercher Elias."

    mara colere "C'est censé me rassurer ?"

    noam "Non."

    $ kd_direct.shot("wide", hold=0)
    "Je pose un genou sur le bureau. Mara ne cherche pas à me retenir. Elle rapproche même la lampe de l'ouverture."

    mara colere "Une minute. Pas plus."

    noam "Deux."

    mara "Une minute trente."

    noam "D'accord."

    $ kd_direct.shot("close", "mara", hold=0)
    mara "Et tu réponds quand je t'appelle."

    noam "Oui." id j17_ventilation_noam_oui

    mara colere "Je suis sérieuse."

    noam "Moi aussi."

    $ kd_direct.end()
    $ hideGroup()
    stop music fadeout .6
    "Je prends la lampe et me glisse dans l'ouverture."

    $ hideGroup()
    jump _17_0_1_1_DANS_VENTILATION


label _17_0_1_1_DANS_VENTILATION:

    $ current_period = "Nuit"

    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    $ kd_set_light("night")
    scene bg_conduit_reseau at adaptive_fullscreen, haunted_background with dissolve
    play music "audio/music/bgm_cold_metadata.mp3" fadein 2 volume 0.48
    $ flashlight_on()

    $ investigation_add("traces_conduit")

    # Noam est le point de vue : seul dans le conduit, son sprite reste caché.
    $ showP("mara", "mefiant", 0.72)

    play sound "audio/sfx_duct_scrape.wav" volume .16
    "Le métal est glacé sous mes mains. Je dois avancer sur les coudes pendant les premiers mètres, avec juste assez d'espace au-dessus de moi pour ne pas cogner la tête à chaque mouvement."

    noam reflexion "..." id j17_conduit_silence_noam_1

    "Derrière, la lumière de ma chambre devient rapidement un simple rectangle pâle."

    mara "Noam ?"

    noam "Je suis là."

    $ hideP("mara")
    mara "Je te vois déjà plus."

    noam "Moi non plus, je te vois plus."

    mara "Très drôle."

    "Le conduit tourne légèrement, puis s'élargit. Je peux presque me mettre à quatre pattes."

    show bg_conduit_reseau at adaptive_fullscreen, kd_cg_frame(.58,.47,1.04,1.09,3.0)
    "Quelques mètres plus loin, une lumière faible traverse une grille sur ma droite."

    noam inquiet "Attends..."

    "Je m'approche et coupe ma lampe."

    "À travers les fentes, je reconnais une chambre. Pas la mienne. Le lit est placé de l'autre côté, et une veste sombre est posée sur une chaise."

    noam reflexion "Une autre chambre..."

    "Je rallume ma lampe et continue."

    "Une deuxième grille apparaît quelques mètres plus loin. Puis une troisième."

    "À chaque fois, le même principe : une ouverture vers une chambre différente."

    noam inquiet "Non..."

    mara "Quoi ?"

    noam "Le conduit passe derrière les chambres."

    mara "Toutes ?"

    noam "Je crois."

    show bg_conduit_reseau at adaptive_fullscreen, kd_cg_frame(.52,.50,1.05,1.10,3.2)
    "Je continue malgré le délai qu'on s'était fixé. Les grilles reviennent à intervalles réguliers, exactement comme les portes du couloir des dortoirs."

    "Une, deux, trois..."

    "Je commence à compter."

    "Le passage ne sert pas seulement à distribuer l'air. Il longe tout le secteur. Et surtout, il est assez grand pour qu'une personne puisse aller d'une chambre à l'autre sans jamais mettre un pied dans le couloir."
    $ investigation_add("conduits_chambres")

    stop music fadeout .65
    "Je repense à mon dessin disparu, à la photo de Kael et à ma porte qui était pourtant verrouillée."

    noam panne "..."

    "Quelqu'un aurait pu entrer ici sans utiliser une seule porte."

    "Je chasse la pensée avant d'aller plus loin. Ce n'est encore qu'une possibilité."

    mara "Noam, ça fait plus d'une minute trente !"

    noam "Encore trente secondes !"

    mara "Tu négocies même quand t'es dans un mur ?!"

    "Je souris malgré moi et avance jusqu'au prochain embranchement."

    show bg_conduit_reseau at adaptive_fullscreen, kd_cg_frame(.62,.44,1.03,1.10,3.5)
    "Puis je m'arrête."

    "Le conduit ne suit plus simplement la ligne des chambres. Une dérivation part vers la droite."

    noam reflexion "Ça, c'est pas normal."

    "Je regarde derrière moi. Impossible de voir Mara."

    "Je devrais revenir."

    "J'éclaire la dérivation. Elle est plus étroite, mais praticable. Au bout, à quelques mètres seulement, une nouvelle grille apparaît."

    "Je compte mentalement les ouvertures croisées jusque-là."

    noam inquiet "... Douze."

    "Douze chambres."

    pause .5
    "Et pourtant il y en a une treizième devant moi."

    noam peur "Mara ?"

    mara "Quoi ?"

    noam "Il y a autre chose."

    mara stress "Reviens."

    noam "Attends." id j17_conduit_attends

    mara colere "Noam, reviens maintenant."

    play music "audio/music/bgm_cold_metadata.mp3" fadein 1.8 volume 0.36
    "Je m'approche malgré tout."

    "La treizième grille donne sur une pièce plongée presque entièrement dans le noir. Je distingue des câbles, des conduits, des panneaux métalliques et quelque chose qui ressemble à un ancien support fixé au sol."

    "Ce n'est pas une chambre."

    noam inquiet "Il y a une pièce derrière les dortoirs."

    mara "Une quoi ?"

    noam "Une pièce technique, je crois."

    "Je colle davantage mon visage contre la grille."

    "La lumière de ma lampe glisse sur le sol de l'autre côté."

    "Quelque chose brille brièvement dans la poussière."

    noam reflexion "..." id j17_conduit_silence_noam_2

    "Une marque longue, fraîche, comme si un objet lourd avait été déplacé récemment."

    $ unlock_gallery_image("bg_cg043")
    $ cam_reset(t=0.0)
    # Révélation dans la pénombre : aucun flash plein écran.
    scene bg_cg043 at adaptive_fullscreen with creep_diss
    $ cam_move(fx=0.43, fy=0.43, z=1.14, t=7.0)
    play sound "audio/sfx_duct_scrape.wav" volume 0.82

    "Un frottement résonne derrière moi."

    "Je me retourne si vite que mon épaule heurte la paroi."

    noam peur "Qui est là ?"

    "Ma lampe balaie le conduit."

    "Rien."

    mara "Noam ?!"

    noam "Chut."

    mara "Pourquoi tu me dis chut ?!"

    "J'éclaire le sol."

    "Dans la poussière que je viens de traverser, une trace s'arrête à quelques mètres de moi."

    "Pas une vieille marque."

    "Une traînée nette. Fraîche."
    $ danger_on()

    "Et elle n'était pas là quand je suis passé."

    noam peur "... Mara."

    mara "Quoi ?"

    noam "Va chercher Elias."

    mara stress "Pourquoi ?"


    "Quelque chose heurte doucement la tôle, beaucoup plus loin dans le conduit."

    $ horror_audio_cut(duration=0.46, restore_volume=0.62)
    noam peur "Parce qu'il y a quelqu'un ici."

    $ hideGroup()
    $ cam_reset(t=0.0)
    scene bg_conduit_reseau at adaptive_fullscreen with vpunch
    stop music fadeout 1.0
    $ danger_off()
    $ flashlight_off()
    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    stop sound fadeout .25

    pause 1.0

    pause .55

    call end_day("18") from _call_end_day_18
    jump _18_0_1_1_0_REVEIL_CHAMBRE
