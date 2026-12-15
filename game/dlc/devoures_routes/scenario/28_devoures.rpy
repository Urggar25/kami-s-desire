# Les Dévorés — jour 28
label devoures_j28:
    $ current_day = 28
    $ day_id = 28
    $ roadmap_set_current("day_devoures_28")
    $ current_period = "Matin"
    scene bg_sas at adaptive_fullscreen
    play music audio.music_mystery_01 fadein .5 volume .24
    $ showGroup([("noam","fatigue"),("elias","fatigue"),("tomas","raison"),("nyra","raison"),("ryn","agace")], instant=True)
    "Elias a calé une feuille dans le cadre du terminal. Une ligne à la main : « Ne pas confondre l'heure annoncée avec l'ouverture de la porte. » En dessous il y a un dessin qui pourrait être un chien. Je ne lui demande pas."
    elias fatigue "Ça fait dix minutes que je fais des colonnes et il m'en manque encore une. Si y a des caisses de dimensions différentes, vous allez me dire que c'est ma faute."
    tomas reflexion "Fais un trait par caisse. Je t'aide pour le détail après. C'est pour ça que j'ai apporté un deuxième crayon."
    elias fatigue "Ça c'est le mien. Je te l'avais prêté. Bon, garde-le, après tu vas me dire qu'il s'est passé un truc compliqué avec."
    ryn reflexion "Si y a des conserves, on mange avant de faire des colonnes ? Je peux manger froid. J'ai déjà mangé de la soupe froide. C'est dégueulasse, mais on s'en remet."
    nyra raison "Pas avant qu'on sache qu'il y en a pour tout le monde. Donnez-moi un quart d'heure sans vous précipiter. Juste ça."
    ryn agace "Tu viens de dire dix minutes, Elias. On va être à quarante à la fin de la conversation."
    elias reflexion "Je parlais du temps que j'ai passé à écrire. Tu veux lire par-dessus mon épaule ? Non, pas avec ta main sur la feuille, bon sang."
    play sound "audio/sfx_metal_clank.mp3" volume .24
    "Le bruit me fait relever la tête. Personne ne dit rien. Le terminal passe à « Réception en cours », comme si c'était arrivé tous les matins."
    stop music fadeout .5
    pause .7
    nyra raison "Personne ne passe encore. Attendez l'ouverture complète."
    "Je cherche où je dois aller. Ça fait tellement de fois que j'attends devant un endroit vide que je ne suis même pas sûr d'avoir compris qu'il y a vraiment quelque chose de l'autre côté."
    play sound "audio/sfx_metal_open.mp3" volume .31
    $ punch_in()
    "La première caisse apparaît. Ryn avance un pied, puis le retire. Elias me tend son crayon et passe les mains sous la poignée, avec Tomas."
    call reactions([("ryn","surpris"), ("elias","inquiet"), ("nyra","inquiet")]) from _call_devoures_28_caisses
    play sound "audio/sfx_metal_clank.mp3" volume .16
    tomas reflexion "Pose-la. Par terre, ça va. Doucement. Non, de ce côté-là. L'étiquette est dessous."
    elias fatigue "Six caisses. Attends. Ouais, six. Je vois la dernière. Quatre besoins immédiats, ici. Deux avec une étiquette de stockage."
    ryn agace "C'est pas des besoins, c'est de la nourriture. Tu peux dire nourriture. T'as le droit maintenant."
    menu:
        "Compter les caisses à voix haute avec Elias.":
            noam fatigue "La sixième est là. On la laisse où elle est le temps que je lise. Trois… non, deux caisses qui vont au froid. Elias, écris les numéros de scellé maintenant."
            elias fatigue "Déjà fait. J'ai mis les deux derniers chiffres dans le mauvais ordre, je vais barrer, pas arracher la feuille. On la garde comme ça."
        "Faire reculer la file pour laisser passer Tomas.":
            noam fatigue "Ryn, laisse de la place à Tomas. Je sais, c'est chiant, mais il peut pas passer avec la caisse et quelqu'un de dos juste devant lui."
            ryn reflexion "Je suis pas en train de la lui prendre. Là. Ça suffit comme place ?"
            tomas reflexion "Oui. Merci. Tu peux prendre le coin du bas, si tu veux. C'est moins lourd à deux."
    nyra raison "Trente-trois portions scellées dans les quatre premières. Trois services de onze. Les deux autres caisses restent scellées jusqu'au prochain inventaire, je ne peux pas vous dire combien il y en a dedans."
    tomas inquiet "Quand on ouvre, mangez doucement. J'ai avalé deux bouchées de pain avant-hier et j'ai passé le reste de la soirée à serrer les dents. Gardez une partie de votre portion si ça ne passe pas."
    elias ecoute "Garde ton doigt dessus. Là, sur les trente-trois. J'ai peur de recommencer à compter juste parce qu'il y a rien qui m'empêche de le faire."
    tomas inquiet "Je le garde. Tu veux lire à côté ou tu préfères regarder autre chose ?"
    elias fatigue "Regarde ailleurs, toi, deux secondes. On verra si ça se remet à bouger quand on a le dos tourné."
    ryn inquiet "Je pensais que j'allais pouvoir tout manger dès que je le verrais. Là, j'arrive même pas à décider ce que je prends en premier."
    $ close_up("ryn")
    ryn triste "Iris aurait voulu du sucré."
    "Il ne s'adresse à personne. Je baisse les yeux."
    if devoures_policy == "rupture":
        "Nyra tourne la clé dans sa main. J'ai encore voulu chercher la mienne dans ma poche quand j'ai vu les caisses. Je lui ai rendue hier et pourtant, je continue à la chercher."
    else:
        "J'ai la clé dans la main depuis si longtemps que je peux compter ses dents dans ma paume."
    $ hideGroup()
    $ cafeteria_food_level = "low"
    $ current_period = "Après-midi"
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_friendship_02 fadein 1.0 volume .41
    $ showGroup([("noam","fatigue"),("elen","inquiet"),("lysa","blase"),("sael","raison")], instant=True)
    "Elen est devant la table, sans rien dedans. Lysa lui pousse un bol propre. Je ne sais pas qui l'a lavé. Il reste une goutte, juste sur le bord."
    elen reflexion "Est-ce que le bol bleu était à quelqu'un ? Ils étaient tous pareils avant. Celui-là, on dirait que quelqu'un l'a fait avec… enfin, regarde le dessous."
    lysa blase "C'est marqué lave-vaisselle."
    elen fatigue "Non, à côté. Il y a un S."
    sael raison "C'est à moi. Il n'y a pas besoin de me le rendre, j'en ai un autre. J'ai signé après que quelqu'un a apporté le mien dans sa chambre et oublié d'enlever sa cuillère."
    lysa blase "Histoire épouvantable. Tu me la raconteras quand on aura des desserts."
    "Elen le retourne de nouveau. Elle ne s'assoit pas. Sael lui apporte la portion de sa place et revient sans son bol."
    sael raison "La tienne n'est pas différente. Je l'ai prise avec les autres parce que tu n'étais pas dans la file. Ne l'ouvre pas si tu ne veux pas, mais elle est à toi."
    if devoures_policy == "autorite":
        lysa blase "J'ai vu la colonne à côté des portions. La ligne des gens qui ont un appel. Sael, ils vont te le faire payer, d'avoir pris la sienne."
        sael raison "Je lui ai apporté un bol. Si on me demande ce que j'ai fait, je dirai exactement ça."
    elif devoures_policy == "collectif":
        sael raison "J'ai signé devant Tomas et devant Elias. Si quelqu'un s'imagine que j'en ai pris deux pour moi, il peut aller regarder."
        lysa blase "Et il peut venir te parler aussi, hein. On n'est pas obligés de remplacer les gens par du papier."
    else:
        sael raison "On m'a demandé de choisir une file. J'ai pris la plus courte. Il n'y en aura peut-être plus demain."
        lysa blase "C'est fou. Onze personnes et l'occasion de faire deux queues."
    stop music fadeout .65
    $ close_up("elen")
    elen inquiet "Je vais manger quand elles seront parties. C'est pas à elles que je dois demander, hein ? C'est juste… Je suis pas très bien quand les gens me regardent ouvrir un truc."
    noam fatigue "Personne ne te demande de le faire ici."
    elen fatigue "D'accord. Je vais le faire ailleurs, alors. Je pense que je peux."
    pause .7
    lysa fatigue "Si la porte de ta chambre se ferme pas, tu la laisses comme ça. J'ai plus envie de savoir à qui appartient chaque porte."
    elen triste "Elle se ferme. Mais… merci."
    "Elle emporte le bol bleu. Sael ouvre la bouche, puis renonce. Je pensais qu'elle allait le lui réclamer malgré tout."
    $ hideGroup()
    scene bg_repos at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein .8 volume .35
    $ showGroup([("kael","fatigue",.20),("mara","fatigue",.47),("noam","fatigue",.77)], instant=True)
    "Kael est allongé de travers sur le canapé. Il a mis un sachet fermé sur son ventre, puis l'a retiré quand Mara est venue s'asseoir."
    mara fatigue "T'inquiète pas, je vais pas te le prendre."
    kael fatigue "C'est pas pour ça."
    mara raison "Ben pourquoi tu l'as pris dans ta main comme ça ?"
    kael reflexion "Parce que je savais même plus qu'il était là. J'ai fini par croire que si je m'endormais, y aurait plus rien quand je me réveillerais."
    "Mara tire le coussin qui lui écrase le coude."
    mara fatigue "Merde. On devait faire la partie dont tu parlais avant le vote des archives."
    kael surpris "La partie de quoi ?"
    mara raison "Le truc où tu m'as dit que je savais pas jouer parce que j'avais mis le pied sur le bouton."
    kael reflexion "Ah. Le jeu de course. C'était pas ton pied le problème."
    mara sourire "T'es gonflé. Tu m'as fait recommencer trois fois."
    "Il rit en se redressant. Il s'arrête pour reprendre son souffle. Je lui tends mon verre et il boit avant de me regarder."
    kael fatigue "Bon. On va régler ça demain, alors. Là, j'arrive même pas à relever les jambes."
    menu:
        "Lui proposer la revanche quand il sera remis.":
            noam sourire "Je veux être là quand tu perdras, Kael. Je connais pas les règles mais je veux bien regarder."
            mara sourire "Merci. Enfin quelqu'un qui a un peu de goût."
        "Rester un moment avec eux.":
            noam fatigue "On attend un peu ici ? J'ai pas grand-chose à faire dans ma chambre."
            kael neutre "Ouais. Si tu touches pas au coussin de gauche, il est à Mara."
            mara agace "Ah, t'avais compris."
    "Je m'assieds. Je sens encore mon cœur battre trop vite quand je me penche en avant. J'espérais que le premier repas ferait disparaître tout ça."
    "Il y a deux jours, j'aurais donné n'importe quoi pour pouvoir finir un bol. Maintenant qu'on en a un, Kael, Mara et moi n'avons même plus envie de nous lever pour aller chercher le nôtre."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout .9
    "Il me reste la moitié de ma portion. Je la garde pour plus tard, pas pour l'échanger, pas parce que quelqu'un doit m'en faire la remarque. Au bout de quelques bouchées j'ai dû m'allonger. Mon ventre se serre encore quand je pense à l'autre moitié."
    call devoures_day_end(28) from _call_devoures_end_28
    jump devoures_j29

# Durée cible : 5 à 10 minutes, selon lecture et choix.
