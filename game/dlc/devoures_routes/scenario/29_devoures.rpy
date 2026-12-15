# Les Dévorés — jour 29
label devoures_j29:
    $ current_day = 29
    $ day_id = 29
    $ roadmap_set_current("day_devoures_29")
    $ current_period = "Matin"
    scene couloir_cafeteria at adaptive_fullscreen
    play music audio.music_mystery_02 fadein .8 volume .40
    $ showGroup([("noam","fatigue"),("kael","neutre"),("julian","agace")], instant=True)
    "Ils se disputent pour un sac. Un vieux sac plié, vide. Julian l'a ramassé et Kael lui demande depuis combien de temps il l'a."
    julian agace "Je ne l'ai pas pris en cachette. Je l'ai pris parce que je me demandais comment j'allais transporter un manteau, deux cahiers et des chaussures sans avoir l'air d'un type qui a volé un manteau, deux cahiers et des chaussures."
    kael reflexion "Il était près du banc. Ça fait une semaine que je le laisse là. Je pensais pouvoir le retrouver au même endroit."
    julian agace "Il n'y avait pas ton nom dessus. Tu peux le reprendre. D'ailleurs, je te le rends depuis le début de la conversation."
    "Il a une main pleine et l'autre posée sur la poche du sac. Kael lui tire le coin. Julian lâche enfin."
    noam reflexion "Tu as vraiment deux paires de chaussures ?"
    julian agace "Une paire. Deux chaussures. Merci pour cette ouverture sur le monde fascinant de l'arithmétique."
    kael reflexion "J'ai rien contre lui. Dès que je lui pose une question, par contre, il parle comme si j'étais les trois premiers rangs."
    julian agace "Les trois premiers rangs auraient pris le sac avant la fin de ma phrase. Tiens, je te laisse le bout de ficelle, avec. Je sais pas à quoi ça sert."
    kael raison "Tu sais quoi ? Garde-le. Je vais mettre mes trucs dans le sac de Noam."
    noam surpris "Pardon ?"
    kael sourire "Je viens de trouver une solution."
    julian neutre "Une excellente solution. Je vous laisse la mettre en œuvre."
    noam agace "Non, attends ! J'ai déjà du mal à fermer le mien !"
    kael neutre "C'est juste un pull. Et deux livres."
    noam raison "T'as pris des livres en papier ?"
    kael fatigue "Un seul. L'autre, je l'ai récupéré chez Elias. Je pensais avoir terminé le premier avant de rentrer."
    julian reflexion "Et de quoi traite cet ouvrage ?"
    kael neutre "D'un type qui trouve un chien dans sa cuisine."
    julian surpris "C'est tout ?"
    kael colere "Mais non, c'est pas tout ! J'en suis au moment où le chien s'en va avec un voisin."
    noam sourire "Ah. Ça avance."
    kael fatigue "J'ai lu vingt pages depuis hier. Je vais peut-être découvrir ce que fout le chien avant d'arriver sur Terre."
    julian neutre "Dans ce cas, je vous offre mon sac. Je me sentirais coupable de retarder cette aventure."
    kael sourire "Merci."
    "Julian lui rend le sac."
    noam neutre "Ça fait cinq minutes que je vous regarde vous rendre le même sac."
    julian sourire "Nous avons le mérite de parvenir à un accord."
    kael fatigue "Tu vas la fermer, maintenant ?"
    julian agace "Très bien."
    noam fatigue "Venez. Nyra nous attend."
    $ hideGroup()
    stop music fadeout .65
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue"),("nyra","raison"),("elias","fatigue"),("mara","neutre"),("tomas","reflexion"),("kael","neutre"),("julian","agace")], instant=True)
    "Nyra a essayé les sorties du compte rendu sur le terminal. On peut enregistrer un texte dans sa tablette et le montrer à qui on veut après l'atterrissage. On ne peut pas faire sortir les vidéos du Conclave avec. Elias lui montre le bouton grisé pour la troisième fois."
    elias fatigue "Là. C'est pas un problème de format. Il y a aucun lien derrière. Je peux te le redire plus fort, mais…"
    nyra raison "Je regardais l'heure. C'est bon. On a fini avec les vidéos."
    elias fatigue "Tu veux que je laisse aussi la photo de l'inventaire ? Les deux dernières caisses font deux services de plus. On a compté avec Tomas, il y a bien vingt-deux portions. Ça tient jusqu'à l'embarquement."
    kael inquiet "Garde la photo. Si plus personne ne pose la question, tant mieux. Hier j'ai pas réussi à finir mon bol et j'arrive encore pas à m'empêcher de regarder combien il en reste."
    tomas raison "J'ai regardé trois fois avant de fermer. C'était les mêmes numéros, les mêmes emballages. C'est pas grave, mais faut pas qu'on commence à se relayer pour vérifier ce que l'autre vient de vérifier."
    noam reflexion "T'as pu comparer le journal du vingt avec celui d'hier ?"
    elias raison "Oui. J'ai retrouvé le changement de calendrier. Le même écran qu'on avait ouvert le vingt et un, mais j'ai pu dérouler les détails de l'événement."
    nyra raison "Dis exactement ce que tu as trouvé."
    elias raison "La modification date bien du dix-huit. Elle vient du service de planification de la station. Il n'y a pas de confirmation d'un représentant."
    mara colere "Donc personne ici a demandé qu'on avance le ravitaillement ?"
    elias raison "Je peux pas te dire que personne l'a demandé. Je peux te dire que notre validation n'apparaît nulle part."
    tomas reflexion "Et les notifications ?"
    elias inquiet "Il n'y a aucune notification adressée aux terminaux des représentants pour cette correction. J'ai vérifié dans l'historique qu'on peut consulter."
    $ close_up("noam")
    noam colere "Elle a changé l'heure le jour du boycott. Et elle nous a laissés attendre."
    $ release_cam(t=.16)
    julian fatigue "Ah. Voilà une manière particulièrement élégante de répondre à notre déclaration."
    nyra raison "Ce que nous avons, c'est une modification non annoncée. On ne connaît pas la raison de cette modification."
    mara colere "Tu vas encore me dire qu'il s'agit d'une coïncidence ?"
    nyra colere "Je vais te dire que je refuse d'écrire ce que je ne peux pas démontrer !"
    kael raison "On peut quand même dire que nous n'avons pas été prévenus. Ça, c'est déjà énorme."
    elias raison "Oui. Et il y a une différence entre le journal d'hier et celui du vingt. Hier, Nyra et Tomas ont signé notre relevé après avoir sorti les caisses. Le vingt, on n'a aucun relevé humain."
    tomas reflexion "Le statut « réception confirmée » est une affirmation du système. Ce n'est pas le témoignage d'une personne."
    noam fatigue "Et le sas s'est vidé ?"
    elias fatigue "C'est ce que Kami nous a dit. Sans les vidéos, je ne peux pas vérifier ce que ça signifie."
    julian agace "Nous avons donc passé des heures à fouiller les chambres sur la foi d'une phrase qu'elle refuse de nous laisser vérifier."
    mara colere "Putain."
    call reactions([("mara","colere"),("nyra","inquiet"),("elias","fatigue")]) from _call_devoures29_log_react
    kael raison "Noam, t'as entendu un bruit cette nuit-là, non ?"
    noam reflexion "Oui. J'en ai entendu un. Ryn aussi. Je peux pas jurer que ça venait du sas."
    tomas raison "Alors on garde ça dans les témoignages. On ne met pas « bruit du sas » dans la chronologie."
    elias fatigue "Et le premier lot ? Le quatorze, il était déclaré complet. Là aussi, on ne sait pas ce qui a été fait après."
    nyra raison "On écrit les deux anomalies. Pour le deuxième lot, nous avons au moins la preuve que le créneau a changé sans avis aux représentants dans l'historique accessible."
    mara raison "Et le sac que Noam avait dans sa chambre ?"
    noam hesitation "Je sais toujours pas qui l'a laissé. Je peux vous montrer l'emballage qui reste, mais il n'y a pas de numéro de lot lisible."
    elias raison "On peut le joindre au dossier. Ça ne nous permettra pas de dire d'où il vient."
    julian fatigue "Je voulais une réponse. J'aurais même préféré une réponse qui me déplaise."
    noam triste "Moi aussi."
    nyra raison "Il nous reste une journée. Je ne laisserai pas ces informations disparaître parce qu'on n'a pas la dernière pièce du puzzle."
    $ close_up("nyra")
    nyra raison "Tu noteras une vérification, pas trois. Pas parce qu'on doit cacher les deux autres. Parce que je veux pas que quelqu'un lise ça et pense qu'on a rouvert la caisse trois fois."
    tomas reflexion "On peut encore indiquer ce que quelqu'un est prêt à confirmer. Sans écrire « onze témoins » tout en bas comme s'ils étaient tous d'accord."
    mara raison "Mets que j'ai fouillé chez Elen. J'ai ouvert les tiroirs. Elle me l'avait pas demandé. Te donne pas la peine de me faire passer pour quelqu'un de prudent."
    if devoures_choice == "denoncer":
        mara raison "Et mets que Noam a parlé en premier. Je veux pas lire dans six mois que tout le monde avait compris et qu'il manquait juste quelqu'un pour le dire."
        noam fatigue "J'ai surtout parlé parce que j'arrivais plus à être seul avec ça."
    elif devoures_choice == "proteger":
        noam fatigue "Il y a un moment où j'ai choisi de me taire. Mets-le aussi. Je pensais pouvoir éviter que tout le monde se précipite sur elle. Je sais pas ce que j'attendais, en fait."
        mara raison "Ne décide pas pour elle de ce que ton silence lui a fait. Pour le reste, écris ce que tu savais. Pas ce que tu penses maintenant que t'aurais dû savoir."
    else:
        noam fatigue "Je vais l'écrire moi-même, pour le repas. J'ai pas envie que tu prennes ma phrase et que tu la rendes moins moche pour me faire plaisir."
        tomas reflexion "Je ne vais pas la corriger. Il faudra quand même que tu la signes, si tu veux qu'elle soit dans le dossier sous ton nom."
    play sound "audio/sfx_paper.mp3" volume .18
    $ close_up("noam")
    noam fatigue "Mets juste qu'Iris est morte ici. Pas au milieu d'un paragraphe sur les pertes du Conclave. Pas avec « il s'est passé des choses ». J'en ai assez entendu, des choses."
    pause .75
    pause .5
    julian determine "Je voudrais que nous demandions formellement à Kami de conserver les images. Il ne suffit pas d'écrire qu'elle a refusé de nous les donner."
    nyra raison "Je l'ai demandé. Je vais recommencer avant le départ."
    mara raison "Et quand elle nous dira que c'est enregistré ?"
    julian agace "Alors nous écrirons qu'elle l'a dit ! Il faut bien commencer quelque part."
    tomas raison "Il faut aussi distinguer les jours où l'on a demandé un ravitaillement des jours où l'on a demandé une assistance pour Iris."
    elias fatigue "J'ai les messages. Certains ont la même heure parce que j'ai appuyé plusieurs fois."
    noam fatigue "Laisse-les. On expliquera pourquoi."
    kael raison "Et les trucs que vous avez notés sur nous ? Ça va aussi repartir avec les comptes rendus ?"
    nyra raison "Pas les informations personnelles qui n'ont aucun rapport avec les événements."
    mara raison "Le café d'Elias, par exemple. Ça m'étonnerait que quelqu'un ait besoin de connaître la marque."
    elias neutre "C'est même pas du bon café."
    julian reflexion "Attends. Tu m'as laissé croire pendant deux semaines que tu gardais du café exceptionnel ?"
    elias agace "J'ai jamais dit ça ! Je voulais juste pas t'en donner !"
    kael sourire "Ah."
    julian agace "Je suis profondément blessé."
    mara fatigue "Tu lui demanderas pardon sur Terre. Avec un paquet de café."
    elias neutre "Ça me va."
    noam fatigue "Vous avez conscience que vous venez de trouver le premier truc sur lequel vous êtes tous d'accord depuis deux semaines ?"
    tomas neutre "C'est une proposition de café. Rien de plus."
    julian sourire "Je propose qu'on la soumette à l'unanimité."
    nyra fatigue "Non."
    "Julian se tait. Mara éclate de rire."
    if devoures_policy == "collectif":
        tomas reflexion "Chaque personne écrit ce qu'elle a vu, puis on joint les oppositions au même document. Pas d'accord final obligatoire. Il peut aussi n'y avoir rien sous certains noms."
        julian agace "Avec leurs refus en annexe. Un très beau moyen de faire lire le titre à tout le monde et la suite à personne."
        nyra raison "Alors les refus seront sur la même page. Je veux voir qui essaiera de les pousser derrière, Julian. Moi comprise."
    elif devoures_policy == "autorite":
        nyra raison "On joint la chronologie et les décisions. Pas les photos des chambres. Un registre, oui. Une collection de choses volées, non."
        kael reflexion "Qui décide si ma façon de raconter ta décision est un document ou quelque chose que j'ai volé ?"
        nyra raison "La version qui sortira sous nos noms doit être une version qu'on peut défendre. La tienne reste à toi."
        julian agace "À condition de pouvoir sortir avec elle. C'est fascinant comme vous vous laissez toujours ce petit bout de phrase pour la fin."
    else:
        kael reflexion "Je veux le mien sur ma tablette, pas sur celle d'une personne qui a le droit de me retirer de la liste quand je l'énerve."
        tomas reflexion "Quelqu'un devra vérifier qu'on n'a pas tous changé le jour, l'heure, le nom…"
        mara raison "Non. Si je dis que je sais pas l'heure, j'écris que je sais pas l'heure. Arrête de vouloir me corriger avant que j'aie commencé."
    if devoures_policy == "collectif":
        elias raison "Je peux joindre le relevé que j'ai fait ce matin. Mais je veux que vous gardiez la version où j'ai écrit que je ne sais pas qui a déplacé les caisses."
        noam raison "On la garde."
        julian reflexion "Et mon hypothèse sur le boycott ?"
        tomas raison "On la met comme hypothèse. Pas dans les faits."
        julian agace "Très bien. Avec mon nom."
        mara raison "Je veux aussi écrire que j'ai cru qu'Elen avait caché quelque chose. C'était pas vrai, et je l'ai quand même accusée."
        nyra raison "On joint les deux. Chacun relit sa partie."
        kael raison "Si je ne suis pas d'accord avec la conclusion, je peux prendre le dossier quand même ?"
        noam raison "Oui. Tu n'as pas à signer la conclusion pour lire le reste."
        kael fatigue "D'accord. Alors j'en veux une copie."
    elif devoures_policy == "autorite":
        noam raison "Je veux que les documents qui servent de preuves restent ensemble. Sinon on va perdre le lien entre un témoignage et la décision qu'il concerne."
        elias raison "Je peux te donner une copie. Pas l'unique fichier."
        noam raison "D'accord. Mais on ne modifie pas la chronologie une fois qu'elle est validée."
        kael colere "Et qui la valide ?"
        noam raison "Nyra et moi. Tomas vérifie les dates."
        mara colere "T'as pas demandé à Elias ce qu'il voulait."
        noam fatigue "Il vient de dire qu'il nous donnait une copie."
        elias inquiet "Une copie. Pas le droit de décider si ce que j'écris après est valable."
        nyra raison "Elias peut conserver son fichier, Noam."
        noam raison "Oui. Mais s'il y a une version officielle, je veux qu'on puisse la distinguer des autres."
        julian fatigue "Voilà. Il nous faut maintenant un document pour savoir quels documents ont le droit d'être crus."
    else:
        kael raison "J'ai déjà enregistré ma version."
        julian agace "Et vous allez raconter quoi ? Qu'on nous a privés de nourriture exprès ?"
        kael raison "Je vais raconter ce que j'ai vu. Je ne vais pas te demander d'approuver chaque phrase."
        elias fatigue "J'ai envoyé les captures du terminal à Noam. Je peux aussi les envoyer à ceux qui les veulent."
        nyra raison "Je voudrais que tu me les donnes."
        elias raison "Oui. Mais je ne veux pas que quelqu'un me dise après que je suis responsable de la manière dont il les utilise."
        mara raison "C'est un risque. On va entendre des gens raconter n'importe quoi sur nous."
        noam fatigue "Je sais. Et si je veux les contredire, je pourrai. Je n'ai pas besoin de mettre leur nom sur une liste."
        julian fatigue "Tu dis ça aujourd'hui. Attends qu'on te prête des paroles que tu n'as jamais prononcées."
        noam raison "On verra quand ça arrivera."
    $ wide_shot(t=.14)
    menu:
        "Écrire une phrase pour les proches d'Iris.":
            "Je laisse d'abord le champ vide. Puis j'écris qu'Iris avait un avis sur le vote du quinze, qu'elle avait hésité et s'était arrangée pour me le dire elle-même. Je relis ça. Il n'y a rien à expliquer derrière."
        "Laisser une copie intacte des notes d'origine.":
            "Je fais une copie avec les heures telles qu'on les avait notées, erreurs comprises. Je vérifie que la copie est bien enregistrée."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ showGroup([("sael","fatigue",.18),("elen","triste",.46),("noam","fatigue",.78)], instant=True)
    "Sael a une petite boîte dans les bras. Elen la suit. Elle tient le couvercle à deux mains alors que Sael porte le reste."
    noam inquiet "Vous rangez les affaires d'Iris ?"
    elen triste "J'ai retrouvé un truc dans la salle de repos. Le petit élastique qu'elle mettait au bout de ses notes. C'est bête, il y a plein d'élastiques ici, mais je sais que celui-là vient d'elle."
    sael raison "On va le laisser avec le reste si personne n'a d'objection."
    $ close_up("elen")
    "Elen soulève le couvercle. Elle s'arrête. Elle le repose sans déposer l'élastique."
    elen triste "J'ai un peu peur qu'on dise que je l'ai volé aussi."
    if devoures_choice == "denoncer":
        noam fatigue "Je n'ai pas dit que tu lui avais pris ses affaires. Je n'ai pas dit ça."
    elif devoures_choice == "proteger":
        noam culpabilite "Elen, je t'ai demandé d'attendre avant d'en parler. Je t'aide pas en décidant ce que tu as le droit de garder."
    else:
        noam culpabilite "Tu sais que je vais pas te demander de t'expliquer encore devant moi."
    sael raison "On met l'élastique dans la boîte si tu le souhaites, Elen. Ce n'est pas un interrogatoire."
    pause .55
    "Elle souffle un coup et s'accroupit pour le faire tomber dedans. Sael pose la boîte à côté de ses pieds, attend qu'elle se relève, puis la reprend."
    elen fatigue "Vous savez quoi ? J'aimerais bien qu'on me demande autre chose quand on va rentrer."
    noam hesitation "Quoi, par exemple ?"
    elen fatigue "Si j'ai encore mes affaires. Si j'ai perdu un truc dans la navette. J'en sais rien. Un truc débile comme ça."
    "Elle me regarde."
    noam fatigue "T'as perdu ton chargeur, hier."
    elen surpris "Ah ! Oui. Je l'ai pas retrouvé. Merci de me le rappeler."
    "Sael lève le couvercle de la boîte pour vérifier qu'il est bien clipsé."
    sael neutre "Allez. On retourne chercher le reste de ses affaires. On va perdre encore un truc si on laisse tout dans le couloir."
    elen fatigue "Vous allez lui rendre sa tablette aussi ?"
    sael raison "Oui. On ne va pas l'ouvrir."
    elen triste "Elle avait des trucs pour les enfants dessus. J'aimerais bien qu'ils les aient. Mais je sais pas qui doit décider."
    noam triste "Les gens qui l'attendent. On leur dira qu'il y a des documents dessus."
    elen fatigue "D'accord."
    sael fatigue "Je crois que j'ai oublié un de ses pulls. Celui avec les manches un peu longues."
    noam inquiet "Lysa l'avait cherché le vingt-deux."
    sael raison "Je vais lui demander."
    elen triste "Je peux lui demander moi ?"
    sael neutre "Si tu veux."
    elen fatigue "Bon. Et si elle me répond pas, je vais pas aller frapper à sa porte. Je lui laisserai le message."
    noam raison "D'accord."
    "Sael se dirige vers les chambres."
    $ showGroup([("elen","triste",.32),("noam","fatigue",.68)], instant=True)
    elen fatigue "Noam, tu crois que les gens vont me reconnaître quand on sera dehors ?"
    noam hesitation "Je sais pas. Peut-être."
    elen triste "J'ai essayé d'imaginer la première fois où quelqu'un me proposera de manger chez lui. J'arrive pas à imaginer ce que je vais lui répondre."
    noam fatigue "Tu n'es pas obligée de le savoir aujourd'hui."
    elen triste "Je sais. Mais j'arrête pas d'essayer."
    noam triste "Moi non plus, j'arrive pas à imaginer comment je vais rentrer chez Juliette."
    elen inquiet "Elle t'attend ?"
    noam fatigue "J'espère."
    elen triste "Tu lui diras bonjour de ma part ? Enfin, non. C'est bizarre. Laisse tomber."
    noam hesitation "Je lui parlerai de toi."
    elen fatigue "D'accord."
    "Elle rejoint Sael."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout .8
    "Je cherche à fermer mon sac. Le manteau ne veut pas rentrer. Il reste de la place au fond, si je mets les chaussures dans les manches."
    "Je l'avais fait pour Juliette une fois, parce qu'on partait trop tôt. Elle avait cru que j'avais perdu un pied. Elle a éclaté de rire tellement fort que quelqu'un a toqué dans le mur."
    "Je ne sais même pas quel jour de la semaine on va être en rentrant."
    scene bg_observation at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue",.32),("tomas","fatigue",.68)], instant=True)
    tomas fatigue "Tu sais, j'ai encore le texte du vingt-quatre sur ma tablette. J'ai essayé de le reformuler."
    noam reflexion "Tu veux le proposer une deuxième fois ?"
    tomas raison "Pas ici. On n'a plus de scrutin pour ça. Mais je ne veux pas rentrer en prétendant que j'ai fini de réfléchir à ce que j'ai fait."
    noam fatigue "Tu vas le montrer à Ryn ?"
    tomas fatigue "Pas ce soir. Il ne veut toujours pas me parler."
    noam raison "Tu peux lui laisser une copie. Il la lira s'il en a envie."
    tomas neutre "C'est probablement ce que je ferai."
    noam fatigue "Tu l'as appelé comment ?"
    tomas reflexion "Le fichier ?"
    noam neutre "Ouais."
    tomas fatigue "Définitif vingt-trois."
    pause .5
    noam triste "Putain."
    tomas inquiet "Quoi ?"
    noam sourire "Rien. Iris aurait gagné."
    tomas reflexion "Elle aurait gagné quoi ?"
    noam triste "Un pari. Je te raconterai."
    "Il ne me demande pas d'expliquer. Je reste un moment avec lui."
    $ hideGroup()
    call devoures_day_end(29) from _call_devoures_end_29
    jump devoures_j30

# Durée cible : 5 à 10 minutes, selon lecture et choix.
