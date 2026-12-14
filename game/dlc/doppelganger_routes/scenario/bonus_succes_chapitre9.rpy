# Bonus du DLC, indépendants de la progression narrative.

label bonus_succes062:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — CE QU'IL RESTE À FAIRE{/size}"
    $ kd_music_cue(kd_ost("music_hope", "music_friendship_01"), fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "neutre", 0.27), ("noam", "neutre", 0.73)])
    noam "Tu comptes reprendre exactement la même vie quand on sera rentrés ?"
    julian "J'aimerais d'abord savoir ce qu'il en reste. On est partis avec des informations assez limitées sur ce qui se passait chez nous."
    noam "Tu vas continuer à t'occuper de politique ?"
    julian "Probablement. J'avais plusieurs projets en cours et je n'ai pas eu le temps de prévenir correctement les gens avec qui je travaillais."
    noam "Tu pourrais prendre quelques jours pour toi, quand même."
    julian "Oui. J'aimerais bien revoir certaines personnes sans avoir à leur parler d'un dossier ou d'une réunion."
    noam "Ça te ressemble pas vraiment."
    julian "Je t'assure que je suis capable de passer une soirée entière sans évoquer un amendement."
    noam "On devrait essayer, tiens."
    julian "Quand on sera rentrés, je te proposerai un café. Et si tu commences à me poser des questions sur les votes, je changerai de sujet."
    noam "D'accord. Je vais m'en souvenir."
    julian "J'espère bien."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes063:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — AVANT LE CONCLAVE{/size}"
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "neutre", 0.5)])
    "Iris avait laissé le formulaire ouvert sur son écran pendant toute la soirée."
    iris "Trente jours... Ils auraient quand même pu nous dire un peu plus clairement ce qu'on allait faire là-haut."
    "Elle relit les conditions de participation, revient à la première page et ouvre la messagerie."
    iris "Je vais devoir trouver quelqu'un pour reprendre mes patients pendant mon absence."
    "Elle commence une liste, puis s'interrompt au milieu d'un nom."
    iris "Non, lui, il faut que je l'appelle directement. Il va encore croire qu'on lui change son rendez-vous parce qu'il a fait quelque chose de mal."
    "Elle reprend le formulaire. L'espace réservé aux motivations est beaucoup plus grand que ce qu'elle avait imaginé."
    iris "Je veux pouvoir poser des questions. Et je veux qu'on me réponde autrement qu'en me renvoyant vers une procédure."
    "Elle efface la phrase, en rédige une version plus précise, puis ajoute un dernier paragraphe consacré aux soins."
    "Le formulaire est envoyé peu avant minuit."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes064:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE MONTAGE{/size}"
    $ kd_music_cue(audio.music_comedy_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("kael", "neutre", 0.17), ("elias", "neutre", 0.52), ("noam", "neutre", 0.87)])
    kael "On va commencer avec quelque chose de simple. Tu vois les différentes pièces sur l'établi ? Je voudrais que tu les ranges dans l'ordre où tu les as retirées."
    noam "Pourquoi ? Tu veux que je remonte le truc ensuite ?"
    kael "Oui. Ça évite de se retrouver avec une pièce dont on ne sait plus quoi faire."
    elias "Ah, c'est pour ça que tu ranges toujours les vis dans des petits récipients."
    kael "Entre autres."
    noam "Attends, il y a deux pièces qui se ressemblent exactement."
    kael "Regarde-les de côté."
    noam "Ah, d'accord, celle-là est légèrement plus épaisse."
    elias "Moi, je les pose sur un papier et je dessine un cercle autour de chaque pièce. Comme ça je peux même savoir si quelqu'un m'en a pris une."
    kael "C'est une bonne méthode."
    elias "Tu vois, Noam ? Il vient de dire que j'avais une bonne méthode !"
    noam "Oui, j'ai entendu."
    kael "Maintenant, si vous pouviez arrêter de célébrer et terminer l'exercice..."
    elias "Attends, je vais chercher un papier."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes065:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE CAFÉ DE JULIAN{/size}"
    $ kd_music_cue(audio.music_grief_02, fadein=1.2, fadeout=0.6)
    scene black
    "Julian reste devant sa tasse jusqu'à ce que le café ait refroidi."
    julian "Je lui avais dit qu'on irait en boire un ensemble. C'est idiot, je ne me souviens même plus de la dernière fois où on a eu une conversation normale."
    "Il ouvre un document vierge. Il commence par inscrire les noms des personnes auxquelles il doit parler, puis s'arrête."
    julian "Il va falloir que je leur explique ce qui s'est passé. Je ne peux pas leur raconter seulement la partie qui m'arrange."
    "Il laisse une ligne vide avant de reprendre sa liste."
    julian "Je ne sais pas encore comment je vais m'y prendre. Mais je vais essayer."
    play sound "audio/sfx_beep.mp3" volume 0.2
    "Un message arrive. Il regarde le nom de l'expéditeur et repose la tasse."
    "Cette fois, il répond immédiatement."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes066:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LA MAISON{/size}"
    $ kd_music_cue(audio.music_sadness, fadein=1.2, fadeout=0.6)
    scene black
    "Juliette avait décidé de déplacer une petite plante du rebord de la fenêtre jusque sur la table."
    noam "Pourquoi tu la mets là ? Elle va plus avoir autant de lumière."
    "« Parce que je veux la voir quand je mange. »"
    noam "D'accord, mais tu la remettras à sa place après. Sinon elle va finir toute triste."
    "« Les plantes, ça peut être triste ? »"
    noam "Je sais pas. Disons qu'elle sera moins en forme si elle a pas assez de lumière."
    "Elle avait réfléchi un moment avant de la remettre près de la fenêtre."
    "« Alors on peut déplacer la table ? »"
    noam "... Tu veux vraiment qu'on déplace la table pour pouvoir manger à côté de la plante ?"
    "« Oui ! »"
    noam "Bon. On va plutôt rapprocher ta chaise, d'accord ?"
    "Elle avait accepté et s'était installée avec son assiette."
    "J'avais oublié cette histoire pendant longtemps. Ce n'est que plus tard que je me suis souvenu de la petite plante, de sa chaise et de la lumière qui entrait par la fenêtre."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes067:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UN JOUR SUR KEYPER{/size}"
    $ kd_music_cue(audio.music_mystery_01, fadein=1.2, fadeout=0.6)
    scene black
    "Extrait d'un journal de service — Keyper-IIB."
    "La relève a été retardée ce matin. Plusieurs personnes ont attendu dans le réfectoire alors que leur secteur était encore fermé."
    "Une demande concernant l'éclairage d'une salle a été enregistrée. Le responsable a demandé de conserver les anciennes lampes jusqu'à l'arrivée du matériel de remplacement."
    "À midi, une personne a signalé qu'il manquait des gobelets au distributeur. La réserve en contenait pourtant plusieurs cartons."
    "Le problème a été transmis au service concerné."
    "En fin de journée, les horaires du lendemain ont été affichés. Plusieurs lignes du document d'origine ne figurent pas dans cette copie."
    "Un commentaire est resté lisible au bas de la page : « Prévenir les personnes concernées avant de modifier leur affectation. »"
    "Fin de l'enregistrement."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes068:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE ANCIENNE DISCUSSION{/size}"
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2, fadeout=0.6)
    scene black
    "Nyra relit un message reçu avant son départ pour le Conclave."
    "« Tu pourrais au moins me dire ce que tu comptes faire si tu ne parviens pas à obtenir ce que tu veux. »"
    nyra "Je ne peux pas te donner de réponse tant que je ne connais pas les autres représentants."
    "« Tu as toujours besoin de connaître les gens avant de prendre une décision ? »"
    nyra "Quand leur accord est nécessaire, oui. Je voudrais aussi comprendre ce qu'ils attendent de cette réunion."
    "« Et si leurs intérêts sont incompatibles avec les tiens ? »"
    nyra "Alors je devrai déterminer ce que je peux accepter et ce que je ne peux pas accepter. Je n'ai pas prévu de leur demander de me faire confiance sans raison."
    play sound "audio/sfx_beep.mp3" volume 0.18
    "Elle relit sa réponse avant de l'envoyer. Un second message arrive presque immédiatement."
    "« Fais attention à toi, quand même. »"
    nyra "... Je sais."
    "Elle ferme la conversation, puis la rouvre quelques secondes plus tard pour ajouter une réponse plus longue."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes069:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LES AUTRES VIES{/size}"
    $ kd_music_cue(audio.music_kami, fadein=1.2, fadeout=0.6)
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Quatorze fins. Tu as vraiment pris le temps de retourner voir ce qui se passait lorsque tu changeais une décision."
    kami "J'imagine que tu as une version de cette histoire que tu préfères. Peut-être celle où tu as obtenu ce que tu voulais, peut-être celle qui t'a donné le plus de mal."
    kami "Ce qui m'amuse, c'est que tu as probablement commencé certaines parties en sachant très bien ce que tu allais provoquer. Tu voulais voir jusqu'où les conséquences iraient."
    kami "Et parfois, tu as dû te rendre compte que tu avais mal compris la question."
    kami "Les représentants, eux, n'ont pas eu la possibilité de revenir à leur décision précédente. C'est un privilège assez intéressant, celui que tu possèdes."
    kami "Mais je ne vais pas te demander de choisir laquelle de leurs vies était la bonne. Tu as déjà passé suffisamment de temps à prendre des décisions à leur place."
    kami "Alors, qu'est-ce que tu vas faire maintenant ?"
    kami "Relancer une partie ? Revoir une scène ? Ou simplement fermer cette tablette et aller chercher quelque chose à manger ?"
    kami "Personnellement, je vote pour une petite pause. Tu m'as donné beaucoup de travail."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
