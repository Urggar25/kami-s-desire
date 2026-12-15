label devoures_j19:
    $ current_day = 19
    $ day_id = 19
    $ roadmap_set_current("day_devoures_19")
    $ current_period = "Matin"
    $ cafeteria_food_level = "empty"
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(6.0,1.3) with dissolve

    "J'ai cassé le bord de mon gobelet en dormant. Je l'avais laissé par terre à côté du lit. Je mets le doigt dessus trois fois en buvant, comme si à la troisième le plastique allait être moins coupant."
    "J'entends deux personnes rire dans le couloir. J'essaie de reconnaître l'une des voix en reposant le gobelet."
    play sound "audio/sfx_door.mp3" volume .24
    "La porte claque avant que j'y arrive."
    "Je prends le sac du bureau et je vais voir Iris."

    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    play music audio.music_friendship_02 fadein 1.4 volume .42 if_changed
    $ showGroup([("iris", "fatigue", .32), ("noam", "inquiet", .68)], instant=True)
    iris fatigue "T'as une gueule affreuse. J'aurais aimé que ça vienne de l'éclairage, mais t'es encore pire avec la porte ouverte."
    noam neutre "On peut fermer la porte si ça t'aide à supporter ma gueule."
    iris fatigue "Non, laisse. Ça fait du bien, un peu d'air. Tu peux mettre la carafe là ? Pas dessous, Noam. Sur la chaise. Si je me penche, j'ai envie de vomir."
    "Je dépose la carafe sur la chaise. Les manches de son pull dépassent sous la couverture. Elle n'a même pas défait ses lacets."
    noam inquiet "Ça t'a réveillée cette nuit ? Le truc au ventre."
    iris fatigue "Toute la nuit. J'ai réussi à m'endormir quand je me suis dit que j'allais devoir me lever. Ça, mon cerveau sait très bien faire."
    iris colere "Et non, je veux pas que tu demandes à Elen de venir. Elle était là à six heures avec un bol vide, elle savait plus quoi mettre dedans. Ça lui a fait du mal de me voir et j'ai pas su quoi lui dire."
    noam inquiet "Je peux lui dire que tu dors."
    iris fatigue "Tu peux lui dire que je suis de mauvaise humeur. Elle te croira plus facilement."
    $ close_up("iris", z=1.62)
    iris fatigue "Tu peux rester encore deux minutes, toi. Seulement si t'as rien à faire. Et arrête de regarder mes mains comme ça, il fait froid."
    "Je prends une des deux couvertures pliées au pied du lit. Il n'y a presque plus de place sur la chaise."
    if devoures_provisions > 0:
        if devoures_provisions == 1:
            "Il reste un sachet au fond. Le bruit du plastique suffit pour qu'Iris ouvre les yeux."
        else:
            "Je vide les [devoures_provisions] sachets sur le bureau. Un d'eux glisse sous la carafe ; Iris me le montre sans bouger la tête."
        menu:
            "Proposer les derniers sachets à Iris et à ceux qui en ont besoin.":
                noam raison "J'ai gardé ça de l'autre jour. Dis-moi si tu veux en goûter un, n'importe lequel. Le reste, je l'emmène à la cafétéria. J'en peux plus de les compter tous les matins."
                iris fatigue "Laisse-m'en un fermé. Pas le truc que t'as mis près de la carafe, il est mou. Ça, à gauche. Merci. J'ai dit merci, pas la peine de recommencer à me regarder."
                $ devoures_provisions -= 1
                if devoures_provisions > 0:
                    "Je donne les derniers à Sael en sortant. Elle les ouvre devant Ryn ; ils partagent avec les gens qui attendent près de la cuisine."
            "Garder les derniers sachets pour moi.":
                "Je replie les sachets dans le sac. Iris détourne la tête pour essayer de boire, et je pourrais lui en parler à ce moment-là. Je ne le fais pas."
                "Plus tard, je mange les derniers au cours de la journée, par petits bouts, dans ma chambre. Je garde les emballages sur le bureau jusqu'au soir, sans savoir pourquoi."
        $ devoures_provisions = 0
    else:
        "Il n'y a que des miettes dans le sac. Je me demande pourquoi je l'ai pris. Iris me voit le poser, mais elle ne demande rien."
        iris fatigue "On peut se dire qu'on en reparle demain ? J'ai envie de fermer les yeux cinq minutes sans avoir besoin de répondre à quelqu'un."
    "Je reste le temps qu'elle essaie une gorgée. Elle me fait signe de sortir quand elle voit que je ne sais plus où mettre mes mains."
    $ hideGroup()
    stop music fadeout .8

    $ current_period = "Après-midi"
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 1.0 volume .42 if_changed
    $ showGroup([("noam", "fatigue"), ("mara", "inquiet"), ("ryn", "colere"), ("sael", "raison"), ("elen", "fatigue"), ("nyra", "raison"), ("lysa", "neutre")], instant=True)
    "Je suis encore dans l'encadrement quand je comprends qu'on se dispute à propos d'une casserole. Mara la tient par le manche, et Ryn a les deux mains sur la table."
    ryn colere "Je l'ai vue la ranger sur l'étagère du haut, hier. Aujourd'hui elle est sous ton tablier. Tu veux que je te demande quoi, en fait ?"
    elen fatigue "C'est pas mon tablier. Je l'avais posé là pour pas que le manche cogne contre le bac quand on ferme. Je peux te montrer, ça fait un bruit horrible."
    mara raison "On va pas essayer de reproduire le bruit. Ryn, la casserole est vide. J'ai regardé dedans avant de te la montrer."
    ryn colere "Bah oui, elle est vide maintenant. Quand on nous dit qu'il y a rien à manger, je veux pas entendre quelqu'un passer la soirée à faire la vaisselle derrière la porte."
    lysa neutre "Si quelqu'un avait mangé de la soupe hier soir, tu sentirais la soupe dedans. Là, ça sent le chiffon."
    ryn colere "Tu veux que je sente le chiffon aussi ? Prends-le, on va faire le tour de la pièce avec. Putain, je vous demande juste une fois de pas me prendre pour un con."
    sael raison "Elen a fait de l'eau chaude. Elle m'en a apporté. J'ai bu dans mon bol et j'ai rincé mon bol, c'est peut-être aussi moi que t'as entendue."
    play sound "audio/sfx_metal_clank.mp3" volume .28
    $ wide_shot(t=.10)
    "Mara pose la casserole. Le fond rebondit une fois sur la table. Ryn se décale par habitude pour que Sael puisse s'asseoir, sans quitter Elen des yeux."
    elen fatigue "C'est ça. C'est ce bruit-là. Je l'avais mise dans le tablier pour plus que ça fasse ça."
    "Elle n'a pas parlé à Ryn. C'est à Mara qu'elle dit ça, et Mara attend trop longtemps avant d'acquiescer."
    elen fatigue "Je peux arrêter de venir ici, si ça vous arrange. De toute façon je fais rien. Je pose des bols."
    noam raison "Non. Tu nous aides. Ça fait du bien, de pas avoir à aller chercher tout seul de quoi boire quand on est au fond de son lit."
    ryn colere "Alors dis-le comme ça, Elen. Je vais pas te reprocher de faire boire quelqu'un. J'en sais rien, moi, de ce que vous faites tous enfermés depuis deux jours."
    nyra raison "Mara, repose le manche. Laisse la casserole là. Si l’un de vous trouve à manger, venez me le montrer. Je viens de recompter des étagères vides, je veux pas y retourner parce que quelqu’un a entendu de la vaisselle."
    ryn colere "Et si c'est toi qui en trouves ? On vient te voir avec ton prénom ?"
    call cutin("nyra") from _call_devoures19_nyra_rule
    nyra colere "Oui. S'il y a un endroit où je planque à manger, tu me le montres devant tout le monde. Tu me laisses pas partir dormir en pensant que t'as réglé le problème parce que tu m'as insultée."
    "Elen replie le tablier en quatre. Puis elle le déplie pour remettre les coins à la même hauteur."
    mara fatigue "Est-ce qu'on peut sortir d'ici ? J'arrête pas d'ouvrir la bouche comme si j'allais demander un verre. J'ai de l'eau dans ma chambre. Je sais même pas pourquoi je reste assise devant ces trucs."
    lysa fatigue "Parce que dans ta chambre personne ne t'empêche d'y penser."
    "Ryn ouvre la bouche. Il se frotte les yeux à la place."
    ryn fatigue "Le vingt et un au matin. On va ouvrir le frigo et vous allez m'entendre dire pardon à la casserole. Ça vous va ?"
    elen fatigue "Pas à la casserole. À moi, ce serait bien."
    ryn fatigue "D'accord. À toi."
    "Il ne le fait pas tout de suite. Il rentre son tabouret sous la table et attend que quelqu'un d'autre bouge."
    $ hideGroup()

    $ current_period = "Soir"
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    stop music fadeout 1.0
    $ showGroup([("noam", "fatigue", .32), ("lysa", "fatigue", .70)], instant=True)
    "Lysa passe avec une deuxième couverture sous le bras et me la donne pendant qu'elle change sa carafe de main. Elle a plié la couverture sur la longueur, comme si elle allait la faire passer par l'entrebâillement d'une porte."
    noam inquiet "Ça fait longtemps que t'es avec elle ? Je peux venir prendre le relais. Ce matin au moins elle arrivait encore à me disputer."
    lysa fatigue "Elle m'a mise dehors. Elle voulait s'habiller toute seule. Je lui ai dit de ne pas se lever et je crois que j'ai dû ressembler à quelqu'un qu'elle connaît, parce qu'elle a tiré la couverture sur sa tête jusqu'à ce que je sorte."
    noam inquiet "C'est peut-être juste qu'elle en a marre d'avoir des gens qui lui disent comment s'asseoir dans sa propre chambre."
    lysa raison "Moi aussi j'en aurais marre. Je vais quand même lui apporter ça. Il y a quelqu'un qui a dit qu'elle faisait semblant de pas manger pour être servie la première quand ça arrivera. Je m'étais promis de pas lui répondre, et je lui ai répondu. J'ai dit qu'il fallait être vraiment con. J'étais pas plus avancée après."
    noam colere "Qui a dit ça ?"
    $ close_up("lysa", z=1.60)
    lysa raison "Je vais pas te donner un nom pour que tu te charges de la deuxième manche. La carafe d'Iris était pleine ce matin. Elle l'est toujours. Tu veux faire quelque chose d'utile, est-ce que tu peux aller me chercher le petit gobelet, dans la cafétéria ? Celui avec une anse. Il traîne près des autres."
    "Je lui ramène le gobelet. Lysa le prend par l'anse, puis essaie elle-même de lever le poignet comme Iris devrait le faire dans le lit. Elle change de prise."
    lysa fatigue "C'est lourd, une carafe. Je m'étais pas rendu compte jusqu'à ce que j'essaie de lui en verser sans déplacer la chaise. Je lui en laisse un peu ici et je reviens remplir, au lieu de lui laisser tout le poids sur les genoux."
    noam inquiet "Tu veux que je rentre avec toi ?"
    lysa raison "Pas tout de suite. On va être deux dans sa chambre et elle pourra plus regarder nulle part sans tomber sur quelqu'un qui demande si ça va. Je viens te chercher si elle veut te voir."
    "Elle me laisse tenir la porte pendant qu'elle prend les deux choses. Ensuite je rentre chez moi."
    $ hideGroup()
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je pose le sac vide sous le bureau. Quand j'éteins, je vois toujours très bien où il est."
    call devoures_day_end(19) from _call_devoures19_day_end
    jump devoures_j20

# Durée estimée : 6 à 8 minutes.
