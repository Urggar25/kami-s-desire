# Bonus du DLC, indépendants de la progression narrative.

label bonus_succes046:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LES RÉSERVES{/size}"
    $ kd_music_cue(audio.music_comedy_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("elen", "neutre", 0.27), ("elias", "neutre", 0.73)])
    elen "Attends, ne mets pas les pommes avec les autres fruits. J'ai fait une petite catégorie pour ce qu'on peut manger sans avoir besoin de couteau."
    elias "Mais les poires aussi, on peut les manger sans couteau."
    elen "Oui, mais celles-là sont tellement dures que j'ai failli me faire mal aux dents hier. Je vais les laisser mûrir un peu."
    elias "Et les biscuits, pourquoi ils sont avec les compotes ?"
    elen "C'est pour le goûter. J'ai demandé à Goumi de nous préparer des petites portions, sinon il sort toujours des paquets entiers."
    elias "Ah, c'est bien, ça. Je peux prendre un biscuit ?"
    elen "Oui, bien sûr ! Mais prends celui du paquet ouvert, sinon je vais devoir recommencer mon inventaire."
    elias "D'accord. Euh, Elen... Tu as prévu une catégorie pour les choses que personne ne veut manger ?"
    elen "Non. Pourquoi ?"
    elias "Parce que je viens de retrouver trois boîtes de quelque chose qui ressemble à des épinards. Tu les veux ?"
    elen "Oh. Mets-les... avec les poires."
    elias "À faire mûrir ?"
    elen "À oublier pour le moment."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes047:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LES DEUX POINGS{/size}"
    $ kd_music_cue(audio.music_friendship_01, fadein=1.2, fadeout=0.6)
    scene black
    "Juliette avait déplacé les coussins du canapé jusque sur le tapis."
    "« Montre-moi comment on fait quand quelqu'un veut nous embêter. »"
    noam "Qu'est-ce que tu veux dire, t'as eu un problème à l'école ?"
    "« Non ! C'est pour jouer. Regarde, je fais comme ça avec mes mains. »"
    noam "Ah, d'accord. Mais tu vas surtout apprendre à m'appeler si quelqu'un te fait du mal. Je préfère que tu me racontes ce qui se passe plutôt que de te retrouver avec des problèmes."
    "« Et si t'es pas là ? »"
    noam "Tu vas voir un adulte, ou tu pars retrouver quelqu'un en qui t'as confiance. Tu peux aussi crier très fort, tu sais faire ça mieux que moi."
    "Elle avait aussitôt poussé un cri qui m'avait fait sursauter."
    noam "Mais pas maintenant ! On va encore avoir droit à une remarque des voisins."
    "« Alors je peux taper dans les coussins ? »"
    noam "Vas-y. Mais on range tout après, d'accord ?"
    "Elle avait déjà commencé à empiler les coussins sur mes jambes."
    noam "Attends, je suis pas un coussin !"
    "« C'est toi le monstre ! »"
    noam "Ah. Ça change tout."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes048:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LES RESPONSABILITÉS{/size}"
    $ kd_music_cue(audio.music_politics, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("nyra", "neutre", 0.27), ("tomas", "neutre", 0.73)])
    tomas "Quand tu étais sur Orbite, on te demandait souvent de prendre des décisions pour des personnes que tu ne connaissais pas ?"
    nyra "Ça arrivait. Pourquoi ?"
    tomas "Je me demandais comment tu faisais pour ne pas y penser toute la journée. Quand quelqu'un me confiait une demande aux Archives, je savais parfois que je ne pourrais pas lui donner satisfaction avant des semaines."
    nyra "Je lui expliquais le délai, quand je le connaissais. Et je faisais en sorte qu'il puisse me recontacter si sa situation changeait."
    tomas "Tu n'avais pas envie de lui promettre quelque chose pour qu'il reparte rassuré ?"
    nyra "Si. Mais il aurait fallu que je tienne cette promesse."
    tomas "Oui. J'ai déjà fait cette erreur. Je pensais vraiment que je pourrais régler le problème et puis, quelques jours plus tard, la personne était revenue avec ses enfants."
    nyra "Qu'est-ce que tu as fait ?"
    tomas "Je lui ai expliqué que je m'étais trompé. Elle m'a demandé de vérifier quand même une dernière fois."
    nyra "Et tu l'as fait."
    tomas "Évidemment. Enfin, ça n'a rien changé, mais je crois que c'était important pour elle."
    nyra "Tu sais, Tomas, je ne pense pas qu'elle te demandait uniquement de trouver le document. Elle voulait aussi savoir si quelqu'un s'occupait encore de sa demande."
    tomas "... Je n'avais jamais envisagé ça."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes049:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE BOUTON{/size}"
    $ kd_music_cue(audio.music_comedy_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "neutre", 0.27), ("sael", "neutre", 0.73)])
    iris "Une fois, j'avais un patient qui refusait de faire son examen tant qu'on lui avait pas expliqué à quoi servait chaque bouton de la machine."
    sael "Il était inquiet ?"
    iris "Pas spécialement. Il réparait des appareils électriques et il voulait savoir pourquoi le panneau de commande était aussi mal conçu."
    sael "Ah. Ça ressemble à Elias."
    iris "Exactement ! Au bout de dix minutes, il m'a demandé si j'avais accès à la notice technique. J'avais six personnes qui attendaient derrière lui."
    sael "Tu as pu lui faire passer son examen ?"
    iris "Oui, après lui avoir promis que je transmettrais sa remarque. Le lendemain, il était revenu avec un dessin du panneau qu'il aurait installé à la place."
    sael "Tu l'as gardé ?"
    iris "Bien sûr que non."
    sael "Iris."
    iris "Bon, si. Il avait quand même pensé à faire des boutons assez gros pour qu'une personne âgée puisse les utiliser sans ses lunettes."
    sael "C'était une bonne idée."
    iris "Oui, mais j'aurais préféré qu'il me la donne après l'examen."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes050:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LES RÉSULTATS{/size}"
    $ kd_music_cue(audio.music_anxiety, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "neutre", 0.27), ("sael", "neutre", 0.73)])
    iris "Tu peux me laisser les images de l'examen ? J'aimerais les regarder à nouveau avant de lui en parler."
    sael "Tu as remarqué quelque chose ?"
    iris "Non, justement. J'avais presque envie de trouver une petite anomalie, quelque chose qui expliquerait au moins une partie de ce qu'il nous raconte."
    sael "On n'a pas terminé toutes les vérifications."
    iris "Je sais. Mais il s'attend à ce que je lui donne une réponse et j'ai l'impression qu'il va ressortir d'ici encore plus inquiet qu'en arrivant."
    sael "Tu peux lui expliquer ce qu'on a éliminé. Ça ne veut pas dire que ses symptômes n'existent pas."
    iris "C'est ce que je vais faire. J'aimerais aussi qu'il arrête de passer ses nuits à chercher une explication tout seul."
    sael "Est-ce que tu lui as demandé ce qu'il faisait avant de dormir ?"
    iris "Oui. Il me répond toujours qu'il lit des documents et qu'il regarde l'heure de temps en temps."
    sael "On pourrait lui proposer de revenir demain, même s'il n'a rien de nouveau à nous raconter."
    iris "... Oui. Au moins, il saura qu'on ne l'a pas laissé tomber."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes051:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE SIMPLE PHRASE{/size}"
    $ kd_music_cue(audio.music_politics, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("tomas", "neutre", 0.27), ("julian", "neutre", 0.73)])
    julian "On pourrait écrire que les documents sont rendus accessibles dans un délai raisonnable. Tout le monde comprend ce que ça veut dire."
    tomas "Mais si la personne qui attend le document et celle qui doit le transmettre n'ont pas la même définition d'un délai raisonnable, on fait comment ?"
    julian "On fixe un nombre de jours."
    tomas "À partir du dépôt de la demande ou de sa réception par le service compétent ?"
    julian "Du dépôt. Ça paraît assez évident."
    tomas "D'accord. Et si elle est déposée en dehors des heures d'ouverture ?"
    julian "Tomas, je t'ai demandé de m'aider à écrire une phrase. On en est à quatre paragraphes."
    tomas "Oui, mais je préfère qu'on règle ces questions maintenant. Sinon on devra revenir dessus au prochain vote."
    julian "Très bien. Lis-moi la version que tu as préparée."
    tomas "Sous réserve des dispositions applicables aux demandes dont la date de réception..."
    julian "Non. Arrête. On va d'abord aller manger."
    tomas "Tu veux que je continue pendant que tu manges ?"
    julian "Je veux que tu manges aussi."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes052:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — VOTER CONTRE{/size}"
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("tomas", "neutre", 0.27), ("noam", "neutre", 0.73)])
    noam "Ça t'arrive de regretter un vote avant même de connaître le résultat ?"
    tomas "Oui. Surtout quand j'ai l'impression d'avoir compris ce que les autres veulent obtenir, mais que je ne suis pas certain que le texte le permettra."
    noam "Et tu votes contre quand même ?"
    tomas "Parfois. Ce qui me gêne, c'est quand les gens pensent que je refuse leur objectif. Je peux être d'accord avec eux et ne pas vouloir de la solution qu'on me propose."
    noam "Mais si c'est la seule occasion qu'on a de changer quelque chose ?"
    tomas "C'est justement ce qui me fait hésiter. Je n'ai pas envie de bloquer tout le monde pendant trois jours pour un détail qui pouvait être réglé autrement."
    noam "Tu te fais beaucoup de mal pour prendre une décision."
    tomas "Je sais. J'aimerais pouvoir dire que ça devient plus facile avec l'habitude, mais depuis qu'on est ici, c'est plutôt l'inverse."
    noam "Tu veux qu'on relise le texte ensemble ?"
    tomas "Oui, volontiers. Mais si je commence à te parler de la ponctuation, tu as le droit de m'arrêter."
    noam "Merci de me prévenir."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes053:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — APRÈS LE SCRUTIN{/size}"
    $ kd_music_cue(audio.music_friendship_01, fadein=1.2, fadeout=0.6)
    scene black
    "Dans une version des événements, Elen avait apporté des boissons à la table où les représentants s'étaient réunis après le vote. Elle en avait gardé une pour Tomas, qui était arrivé le dernier."
    "« Tu veux t'asseoir ? On parlait justement du texte. »"
    "Tomas avait accepté et s'était installé près de Nyra. Julian avait proposé de noter les premières questions à transmettre à Kami."
    $ kd_music_cue(audio.music_sadness, fadein=1.2, fadeout=0.8)
    "Dans une autre version, la même table était restée presque vide. Elen avait posé les boissons sans parvenir à trouver un endroit où s'asseoir."
    "« Tomas, tu viens manger avec nous ? »"
    "Il lui avait répondu qu'il devait finir un document. Elle n'avait pas insisté, mais elle était revenue quelques minutes plus tard pour déposer un verre près de sa tablette."
    "« Je le laisse là. Bois-le avant qu'il soit chaud. »"
    "Il avait levé les yeux pour la remercier. Elen était déjà repartie."
    "Dans les deux cas, le lendemain, les représentants devaient encore se retrouver autour de la même table."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
