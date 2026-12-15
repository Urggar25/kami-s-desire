label devoures_j23:
    $ current_day = 23
    $ day_id = 23
    $ roadmap_set_current("day_devoures_23")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_grief_01 fadein 1.0 volume 0.6
    "Quelqu'un a glissé un papier sous ma porte. C'est l'inventaire que Nyra et moi avions fait au début. Au verso, au stylo : « On se rejoint à neuf heures. » Pas de signature."
    "Je regarde l'heure. Il est neuf heures trois. J'enfile mes chaussures sans mettre de chaussettes, puis je les retire. J'avais promis de ramener les siennes à Iris. Je les avais lavées parce qu'elle transpirait beaucoup, et laissées sur le dossier de la chaise."
    "Je les plie. Ça me prend du temps parce qu'elles sont encore humides et que j'essaie de les faire tenir l'une dans l'autre. Je les pose sur mon bureau."
    if devoures_choice == "manger":
        think "Je devrais peut-être avoir mal au ventre. Quelque chose. Ce serait plus facile de savoir quoi faire de ma matinée."
    elif devoures_choice == "proteger":
        think "J'ai dit à Elen de me laisser parler. J'aurais dû réfléchir à la deuxième moitié de la phrase, celle où je lui disais de quoi."
    else:
        think "J'ai dit son nom devant les autres. Si je retourne me coucher, ça va pas faire que je l'ai moins dit."
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue",.30),("lysa","neutre",.70)], instant=True)
    lysa fatigue "Il y a encore de l'eau au robinet près de la cafétéria. Ils ont mis un écriteau dessus pour dire qu'il fallait attendre. J'ai bu quand même, et on m'a expliqué que c'était pour la vaisselle. Je pense qu'ils ont oublié d'écrire la moitié de leur panneau."
    noam fatigue "Qui, ils ?"
    lysa blase "Julian. Il était seul, mais il dit « nous ». J'ai suivi."
    "Je ris un peu trop fort. Lysa se retourne pour voir si quelqu'un est derrière nous, et je regrette d'avoir fait ce bruit."
    if devoures_choice == "denoncer":
        lysa raison "Ryn veut ouvrir la chambre d'Elen. Sael lui a dit qu'elle resterait devant la porte s'il essayait. J'ai cru qu'il allait lui répondre ; il a juste demandé si elle dormirait aussi devant."
        noam inquiet "Est-ce qu'elle a dormi ? Elen."
        lysa neutre "J'en sais rien. Elle a répondu quand j'ai frappé, mais elle a dit que ça irait avant que je parle. Je crois qu'elle répond la même chose à tout le monde."
    elif devoures_choice == "proteger":
        lysa raison "Elias cherchait où on avait laissé Iris pour lui dire au revoir. J'ai dit qu'il fallait te demander. Il me demande pourquoi on lui dit d'aller voir Nyra, puis toi, puis personne."
        noam fatigue "Je vais lui parler."
        lysa reflexion "T'arrêtes pas de dire ça. Je dis pas que tu fais exprès, mais au bout d'un moment, on sait juste que tu nous demandes d'attendre."
    else:
        lysa inquiet "J'ai vu ton bol hier. C'est pas pour te demander ce que t'as mis dedans. C'est parce que quand j'ai voulu le prendre, tu l'as tenu jusqu'à ce que je te regarde."
        noam culpabilite "T'as raison. Je voulais pas que tu y touches."
        lysa raison "Bah je l'ai pas touché. Tu vas me dire pourquoi ? Parce que je peux te laisser me le dire maintenant, ou je peux faire le tour et demander aux autres."
    menu:
        "Lui demander de rester avec moi pendant la réunion.":
            noam hesitation "Tu veux bien venir avec moi ? Pas pour prendre mon parti. Je crois que je vais avoir du mal à parler dès qu'ils vont tous me regarder."
            lysa fatigue "Je resterai à côté. Je peux pas promettre que je dirai rien si tu racontes une connerie."
            noam neutre "C'est pas ce que je te demande."
        "Lui demander de prévenir Elias.":
            noam raison "Avant la réunion, tu peux prévenir Elias ? Il avait déjà cherché de l'eau hier. Il mérite pas de découvrir ça quand il arrive avec son verre."
            lysa inquiet "D'accord. Je lui dis de venir sans le verre, alors."
            noam hesitation "Non, je veux dire... ouais. Fais comme tu le sens."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("sael","fatigue"),("elias","inquiet"),("nyra","raison"),("noam","fatigue"),("ryn","agace"),("lysa","neutre"),("elen","triste")], instant=True)
    "Elen tient un tablier plié sur ses genoux. Je pensais qu'elle resterait dans sa chambre. Elle s'est assise à l'angle de la table, là où mon pied accroche toujours une traverse quand je passe."
    nyra raison "Je veux qu'on parle ici plutôt que dans le couloir. On entend tout dans les chambres de toute façon, et la moitié des gens qui parlent dans le couloir pensent que l'autre moitié est en train d'écouter à la porte."
    ryn colere "J'ai une question. Une seule. Est-ce qu'on m'a servi quelque chose hier sans me dire ce que c'était ?"
    if devoures_choice == "denoncer":
        noam inquiet "Je t'ai dit ce que je savais hier. Je peux pas te dire ce que tout le monde a fait avant que j'arrive."
        elen triste "J'ai apporté un bol. Il est resté là. J'ai cru que si je le posais devant quelqu'un, je pourrais dire n'importe quoi sur ce que c'était. Et puis j'ai pas réussi à dire bonjour."
        ryn agace "Je te demandais pas de me dire bonjour."
        sael raison "Elle te répond. Attends qu'elle finisse."
    elif devoures_choice == "proteger":
        noam fatigue "Personne t'a rien servi, Ryn. Je le sais parce que j'étais là. J'ai attendu qu'Elen puisse le dire elle-même. Je crois que je me suis surtout arrangé pour ne pas avoir à parler."
        elen triste "J'allais pas réussir. Je t'ai entendu dire que tu resterais devant la porte et j'étais contente. Pas parce que ça m'aidait à le dire."
        noam hesitation "Non. Je sais."
        elen fatigue "C'était Iris. Je suis désolée. Je sais pas ce que tu veux que je dise d'autre."
    else:
        noam culpabilite "Non. Moi, j'ai mangé. Je savais. J'ai pas pensé que c'était autre chose, j'ai pas été forcé et... non, attends. Je veux pas que tu demandes ça à Elen et que je reste assis là."
        elen triste "Je savais que t'allais le dire comme ça."
        noam inquiet "Comment ça ?"
        elen triste "Comme si je t'avais demandé de m'aider à porter quelque chose. Tu pouvais partir, Noam. Je voulais que tu partes, après."
    call reactions([("elias","choc"),("sael","inquiet"),("ryn","fatigue")]) from _call_devoures_j23_reactions
    stop music fadeout 0.4
    play sound "audio/sfx_drop.mp3"
    "Le verre de Sael tombe sur la table. Il ne casse pas. Elen se lève aussitôt et cherche autour d'elle de quoi essuyer."
    elen inquiet "J'ai le tablier. Attends, je vais..."
    ryn colere "Laisse-le, ton putain de tablier."
    $ close_up("elen")
    elen triste "Je peux essuyer la table. Je te demande pas de me laisser faire autre chose."
    pause 0.65
    "Sael reprend son verre et l'essuie contre son pantalon. Elen attend que quelqu'un lui dise de se rasseoir. Ça m'énerve de voir ça et je mets une seconde à comprendre que je suis aussi en train d'attendre."
    "Elias recule sa chaise. Elle accroche le rebord d'une dalle et il doit s'y reprendre à deux fois pour se mettre debout."
    elias inquiet "Pardon. C'est pas... C'est pas une façon de vous répondre. Je veux m'asseoir de l'autre côté parce que j'ai la lumière dans les yeux, et si je dis que je veux sortir, vous allez me suivre."
    nyra raison "Personne ne te suit. Ne prends pas la chaise, il y en a une de l'autre côté."
    ryn colere "C'est ça, le problème maintenant ? Où il fout sa chaise ? Y a même pas quelqu'un qui a appelé la famille d'Iris. Je sais pas si elle a quelqu'un, je sais même pas quel âge elle a."
    sael triste "Je peux essayer de trouver à qui écrire. Je le ferai pas aujourd'hui. Je veux pas écrire avec ce que j'ai en tête maintenant."
    elen triste "Elle me l'avait dit. Son âge. Je voulais savoir si elle était plus vieille que moi et j'ai pas osé lui redemander quand j'ai oublié."
    stop music fadeout 0.5
    "Elen pose son tablier sur la table. Personne n'y touche. Elle baisse les yeux, comme si elle venait de s'apercevoir qu'elle était la seule à avoir apporté quelque chose."
    nyra raison "Elen, tu veux rentrer dans ta chambre ou rester ici ? Dans les deux cas, je vais demander que personne ne reste seul avec toi ce soir."
    ryn agace "Pour qu'elle fasse pas quoi, au juste ?"
    nyra raison "Pour que personne n'entre seul dans sa chambre en décidant qu'il a le droit de lui faire payer ce qu'il vient d'apprendre. Et si elle veut parler à quelqu'un, elle choisit."
    elen triste "Sael. Si elle veut bien. Mais on peut faire autre chose que parler ? Tu fais quoi, d'habitude, le soir ?"
    sael fatigue "Je fais des mots croisés sur ma tablette. Je mets très longtemps parce que j'essaie toutes les mauvaises réponses avant d'accepter que je connais pas la bonne."
    elen fatigue "Je peux regarder ?"
    sael neutre "Oui. Évidemment."
    if devoures_choice == "denoncer":
        ryn fatigue "Je vais pas entrer chez toi. Ça t'intéresse peut-être pas de le savoir, mais je vais pas le faire."
        elen fatigue "D'accord. Merci. J'ai pas envie de te remercier, je sais pas pourquoi j'ai dit merci."
    elif devoures_choice == "proteger":
        sael raison "Noam. Si Elen veut que je vienne, je viens. Si elle veut te parler, laisse-la te le demander. T'as pas besoin de décider de ça pour elle aussi."
        noam culpabilite "D'accord. J'allais te dire que j'avais compris mais je crois que j'allais justement lui demander si elle avait besoin de moi."
    else:
        lysa fatigue "Je vais pas rester pour surveiller ton bol, Noam. Je vais juste rentrer. Si t'essaies de venir me raconter une deuxième fois pourquoi tu l'as fait, je te ferme la porte."
        noam triste "Je te demandais pas de l'écouter une deuxième fois."
        lysa raison "Pas encore."
    "Ryn passe dans le couloir. Il ne dit pas au revoir mais revient prendre le verre d'Elias pour le rapporter à sa nouvelle place."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_observation at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 1.0 volume 0.5
    $ showGroup([("nyra","fatigue",.32),("noam","fatigue",.68)], instant=True)
    nyra fatigue "J'ai laissé ma tablette à la cafétéria. J'arrête pas de revenir voir si j'ai reçu une réponse de Kami, et je finis par m'énerver contre quelqu'un qui me parle."
    noam inquiet "À propos du prochain ravitaillement ?"
    nyra raison "Du ravitaillement, d'Iris, de n'importe quelle demande qui a pas reçu de réponse. Il y aura un vote demain. Je ne veux pas qu'il devienne un vote sur Elen. Je n'ai pas la prétention de savoir comment l'empêcher."
    noam fatigue "Ça n'empêchera pas les autres d'y venir avec ça en tête."
    nyra fatigue "Je sais. J'aimerais bien qu'un de vous me dise ce que je suis censée faire demain matin avant qu'on soit tous là."
    menu:
        "Proposer de commencer par lire le texte du vote.":
            noam raison "Lis le texte. Pas ton avis dessus, pas ce que Julian a demandé. Juste le texte. Ça fera déjà une minute pendant laquelle personne parlera à la place des autres."
            nyra raison "D'accord. Et si quelqu'un ne vient pas, je ne vais pas le chercher. On a déjà assez de gens qu'on fait entrer quelque part pour leur expliquer qu'ils avaient le choix."
        "Proposer aux plus épuisés d'écouter depuis le couloir.":
            noam fatigue "Laisse les portes ouvertes jusqu'au début du scrutin. Si quelqu'un prend peur dans la salle ou peut pas rester assis, il pourra entendre le texte sans que douze personnes le regardent."
            nyra raison "Onze. À partir de demain, on doit le dire correctement. Onze."
    "Elle me demande si je veux repasser par la cafétéria avec elle. Au moment où je dis oui, elle me dit qu'elle va attendre encore un peu. Alors j'attends aussi."
    $ hideGroup()
    stop music fadeout 0.6
    call devoures_day_end(23) from _call_devoures_end_23
    jump devoures_j24
    # Durée estimée : 6 à 8 minutes.
