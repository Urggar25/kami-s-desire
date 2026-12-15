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
    "On attend un peu. Elias fait rouler son crayon, le rattrape, puis le pose au bord de la table sans le lâcher."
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
    menu:
        "Écrire une phrase pour les proches d'Iris.":
            "Je laisse d'abord le champ vide. Puis j'écris qu'Iris avait un avis sur le vote du quinze, qu'elle avait hésité et s'était arrangée pour me le dire elle-même. Je relis ça. Il n'y a rien à expliquer derrière."
        "Laisser une copie intacte des notes d'origine.":
            "Je fais une copie avec les heures telles qu'on les avait notées, erreurs comprises. Pendant que ça s'enregistre, j'enlève la chaise qui bloque l'allée, puis je la remets exactement au même endroit."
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
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout .8
    "Je cherche à fermer mon sac. Le manteau ne veut pas rentrer. Il reste de la place au fond, si je mets les chaussures dans les manches."
    "Je l'avais fait pour Juliette une fois, parce qu'on partait trop tôt. Elle avait cru que j'avais perdu un pied. Elle a éclaté de rire tellement fort que quelqu'un a toqué dans le mur."
    "Je ne sais même pas quel jour de la semaine on va être en rentrant."
    call devoures_day_end(29) from _call_devoures_end_29
    jump devoures_j30

# Durée cible : 5 à 10 minutes, selon lecture et choix.
