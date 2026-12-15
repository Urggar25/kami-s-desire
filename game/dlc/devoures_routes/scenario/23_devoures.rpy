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
    noam fatigue "Il tient encore un registre, Julian ?"
    lysa blase "Non. Pour l'instant il tient un feutre. C'est l'étape qui précède le registre."
    noam fatigue "Il veut noter combien on boit ?"
    lysa raison "J'en sais rien. Il a fait deux traits sur une feuille et il m'a demandé de pas l'interrompre. Je suis partie."
    noam reflexion "T'as vu les autres ?"
    lysa fatigue "Kael a essayé de dormir dans la salle de repos. Ryn l'a réveillé parce qu'il croyait qu'il s'était évanoui. Kael lui a dit qu'il allait lui en donner un, d'évanouissement."
    noam fatigue "Ils sont où ?"
    lysa neutre "Chacun dans son coin. Mara voulait passer dans la chambre d'Iris pour récupérer un truc qu'elle lui avait prêté, mais elle est pas rentrée."
    noam triste "Quoi comme truc ?"
    lysa fatigue "J'en sais rien. Elle m'a pas demandé de l'accompagner."
    noam fatigue "D'accord."
    lysa raison "Et toi, tu dors quand ?"
    noam agace "Pourquoi tout le monde me demande ça ?"
    lysa blase "Parce que tu ressembles à un mec qui a passé la nuit à se cogner la tête contre un mur."
    noam fatigue "J'ai dormi."
    lysa neutre "Très bien. Je vais pas te demander une attestation."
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
    if devoures_choice == "denoncer":
        lysa raison "Ryn est allé raconter à Julian ce que tu lui as dit. J'ai entendu deux versions avant même de descendre."
        noam colere "Quelles versions ?"
        lysa fatigue "Dans la première, Elen t'aurait demandé de l'aider. Dans la deuxième, elle aurait essayé de te faire manger sans te prévenir."
        noam colere "C'est faux ! Elle me l'a dit avant. Elle a pas essayé de me faire croire que c'était autre chose."
        lysa raison "Alors tu le diras. Parce que je te garantis que Ryn, lui, il va pas faire la différence."
        noam fatigue "J'aurais dû aller chercher Nyra directement."
        lysa raison "Tu l'as dit devant Ryn. Maintenant, ça t'appartient plus."
        noam inquiet "Tu crois qu'il va lui faire du mal ?"
        lysa fatigue "Je crois qu'il a très envie de trouver quelqu'un à qui en vouloir."
    elif devoures_choice == "proteger":
        noam inquiet "T'as parlé à Elen ce matin ?"
        lysa neutre "Non. Pourquoi ?"
        noam hesitation "Pour rien. Je... je voulais savoir si elle était sortie."
        lysa raison "Tu me mens mal. Je sais pas sur quoi, mais tu me mens mal."
        noam fatigue "Il faut que je lui parle avant la réunion."
        lysa inquiet "Elle a fait quelque chose ?"
        noam hesitation "Je veux pas que tu l'apprennes dans le couloir."
        lysa raison "D'accord. Mais tu vas pas me demander de te couvrir, hein. Je sais même pas de quoi on parle."
        noam fatigue "Non."
    else:
        lysa raison "Je vais te poser une question et tu vas me répondre sans me prendre pour une conne. C'était de la nourriture, dans ton bol ?"
        noam culpabilite "Oui."
        lysa inquiet "Tu l'as trouvée où ?"
        noam hesitation "C'est Elen qui..."
        lysa raison "Non. Je te demande où TOI tu l'as trouvée."
        noam culpabilite "À la cafétéria. Je savais ce que c'était."
        pause .5
        lysa inquiet "Noam, qu'est-ce que tu racontes ?"
        noam fatigue "Je vais le dire devant les autres. Je veux pas avoir à le raconter deux fois."
        lysa raison "Je sais pas si j'ai envie de rester à côté de toi."
    menu:
        "Lui demander de rester avec moi pendant la réunion.":
            noam hesitation "Tu veux bien venir avec moi ? Pas pour prendre mon parti. Je crois que je vais avoir du mal à parler dès qu'ils vont tous me regarder."
            lysa fatigue "Je resterai à côté. Je peux pas promettre que je dirai rien si tu racontes une connerie."
            noam neutre "C'est pas ce que je te demande."
        "Lui demander de prévenir Elias.":
            noam raison "Tu peux prévenir Elias qu'on va se réunir ? Je voudrais pas qu'il arrive après tout le monde sans savoir de quoi on parle."
            lysa inquiet "D'accord. Je lui dis de venir. Pour le reste, c'est toi qui parles."
            noam hesitation "Oui."
    $ hideGroup()
    if devoures_choice == "denoncer":
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        $ showGroup([("ryn","colere"),("sael","raison"),("mara","agace"),("noam","fatigue")], instant=True)
        "Devant la chambre d'Elen, Sael s'est interposée entre Ryn et la porte."
        ryn colere "Je veux juste qu'elle nous dise la même chose qu'à Noam. C'est compliqué, ça ?"
        sael raison "Elle va nous parler à la cafétéria. Tu ne rentres pas."
        mara agace "Ça fait combien de temps qu'il est là ?"
        sael fatigue "Depuis avant que je me lève. Il a fait deux allers-retours."
        noam raison "Ryn. On y va tous cet après-midi. Je t'ai dit ce que je savais, j'ai pas demandé qu'on l'empêche de sortir."
        ryn colere "T'aurais préféré que je l'invite à boire un coup ?"
        mara colere "Arrête de faire le con. Si tu lui rentres dedans, on aura deux personnes dont il faudra s'occuper."
        ryn colere "Il y a déjà une personne dont vous vous êtes pas occupés !"
        pause .6
        call reactions([("sael","triste"),("mara","colere"),("noam","triste")]) from _call_devoures23_door_accusation
        sael triste "Tu n'as pas le droit de me dire ça."
        ryn fatigue "C'était pas... J'ai pas parlé de toi."
        sael colere "Tu étais où, toi, quand j'étais avec elle à l'infirmerie ?"
        ryn agace "Sael..."
        noam fatigue "Viens avec moi. On va attendre ailleurs."
        ryn colere "Pourquoi ? Tu veux encore décider à qui je parle ?"
        noam colere "NON ! J'essaie de t'éviter de faire une connerie ! Tu veux qu'on commence à se battre devant sa porte ?"
        "Ryn recule enfin."
        mara raison "Sael, va boire un coup. Je reste ici, s'il faut. Je ne rentrerai pas dans sa chambre."
        sael fatigue "D'accord. Mais tu lui demandes pas de te raconter quoi que ce soit."
        mara fatigue "J'en ai pas envie."
        noam triste "Je vous retrouverai à la cafétéria."
        $ hideGroup()
    elif devoures_choice == "proteger":
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        $ showGroup([("noam","fatigue",.32),("elen","triste",.68)], instant=True)
        "Elen m'attend devant sa porte. Je lui avais promis que je trouverais quelque chose à dire."
        elen triste "T'as parlé à quelqu'un ?"
        noam hesitation "Pas encore. Lysa se doute qu'il y a quelque chose. Nyra veut qu'on se réunisse."
        elen fatigue "J'ai essayé de m'entraîner. J'ai dit le nom d'Iris et après j'ai commencé à expliquer pourquoi j'étais descendue. J'ai pas réussi à finir."
        noam raison "On peut y aller ensemble. Je commence en expliquant que je t'ai trouvée hier."
        elen triste "Et tu vas leur dire que j'ai pas réussi à parler ?"
        noam hesitation "Non. Enfin... je vais leur dire ce qui s'est passé."
        elen triste "Mais tu viens de me dire que je devais parler."
        noam fatigue "Oui. Merde. Je sais pas comment faire."
        elen colere "Moi non plus !"
        pause .45
        elen triste "J'ai passé la nuit à attendre que tu frappes. J'avais envie que tu me dises que je devais aller parler à Sael. Et maintenant j'ai envie que tu me laisses tranquille. Je sais même pas pourquoi je t'attends."
        noam triste "Je peux pas te promettre qu'ils vont comprendre."
        elen fatigue "Je te demande pas ça."
        noam hesitation "Alors qu'est-ce que tu veux que je fasse ?"
        elen triste "Viens avec moi. Mais je veux que tu me laisses finir, même si je raconte des trucs qui servent à rien."
        noam raison "D'accord."
        elen fatigue "Et s'ils te demandent pourquoi tu leur as rien dit ?"
        noam culpabilite "Je leur dirai que c'était mon choix. Je vais pas leur dire que tu m'as obligé."
        elen triste "Merci."
        "Nous partons ensemble. Au bout de quelques mètres, elle me demande de marcher devant."
        $ hideGroup()
    else:
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        $ showGroup([("noam","fatigue",.32),("elen","triste",.68)], instant=True)
        "Elen ouvre sa porte au moment où je passe. Elle me regarde comme si elle allait me demander quelque chose."
        elen triste "Noam... tu te sens bien ?"
        noam culpabilite "Non. Toi ?"
        elen fatigue "Non."
        pause .5
        noam fatigue "J'ai essayé de me laver les dents. J'ai recommencé trois fois."
        elen triste "Moi aussi."
        noam colere "Ne me dis pas ça comme si on venait de découvrir qu'on avait un truc en commun."
        elen triste "Pardon."
        noam culpabilite "Non, c'est pas... putain. Je suis désolé."
        elen fatigue "Tu vas leur dire ce que t'as fait ?"
        noam fatigue "Oui. Je sais pas encore comment."
        elen triste "Je peux leur dire que je t'ai proposé. Je peux leur dire que c'était moi qui..."
        noam colere "Non. J'ai accepté. J'ai eu le temps de réfléchir et j'ai accepté. Je veux pas que tu dises que j'étais pas au courant."
        $ close_up("elen")
        elen triste "Je sais."
        $ release_cam(t=.16)
        noam culpabilite "Je voulais que tu me dises non. Hier, quand j'ai pris la cuillère. Je voulais que tu m'arrêtes."
        elen triste "Je voulais que tu partes."
        pause .65
        noam fatigue "D'accord."
        elen triste "Je peux m'asseoir à côté de toi tout à l'heure ?"
        noam hesitation "Je sais pas. J'ai peur de te regarder quand je vais leur parler."
        elen fatigue "Moi aussi."
        "Elle ferme sa porte. Nous rejoignons la cafétéria séparément."
        $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("sael","fatigue"),("elias","inquiet"),("nyra","raison"),("noam","fatigue"),("ryn","agace"),("lysa","neutre"),("elen","triste")], instant=True)
    "Elen tient un tablier plié sur ses genoux. Je pensais qu'elle resterait dans sa chambre. Elle s'est assise à l'angle de la table, là où mon pied accroche toujours une traverse quand je passe."
    nyra raison "Je veux qu'on parle ici plutôt que dans le couloir. On entend tout dans les chambres de toute façon, et la moitié des gens qui parlent dans le couloir pensent que l'autre moitié est en train d'écouter à la porte."
    nyra raison "Avant que quelqu'un commence, la seule chose que je veux obtenir, c'est une version des faits. Personne ne touche à personne."
    ryn agace "Tu peux arrêter de me regarder quand tu dis ça ?"
    if devoures_choice == "denoncer":
        sael raison "Tu as voulu ouvrir sa chambre ce matin."
        ryn colere "Je voulais savoir où elle était !"
        elen triste "J'étais dedans."
    else:
        sael raison "Elen, dis-le toi-même si tu peux."
        elen triste "Je vais essayer."
        ryn agace "Quelqu'un va m'expliquer pourquoi on est là ?"
    elias inquiet "Je croyais que vous aviez trouvé quelque chose à l'infirmerie."
    lysa fatigue "Laisse-les répondre."
    nyra raison "Elen. Tu peux dire ce que tu as à dire, sans que quelqu'un le fasse pour toi."
    elen triste "Je voudrais bien. Je sais pas par où commencer."
    ryn agace "Par le début, peut-être ?"
    sael colere "Ryn !"
    noam fatigue "Laisse-la parler."
    ryn agace "Ça fait dix minutes qu'on la laisse parler !"
    elias inquiet "Mais elle a même pas commencé !"
    if devoures_choice == "denoncer":
        ryn colere "J'ai une question. Une seule. Est-ce qu'on m'a servi quelque chose hier sans me dire ce que c'était ?"
        noam inquiet "Je t'ai dit ce que je savais hier. Je peux pas te dire ce que tout le monde a fait avant que j'arrive."
        elen triste "J'ai mangé Iris. J'ai préparé un autre bol pour Noam. Il n'y a pas touché. Je lui ai dit ce que c'était."
        ryn agace "Je te demandais pas de me dire bonjour."
        sael raison "Elle te répond. Attends qu'elle finisse."
    elif devoures_choice == "proteger":
        noam fatigue "Hier soir, j'ai trouvé Elen avec de la nourriture. Elle m'a dit d'où elle venait. J'ai attendu qu'elle puisse le dire elle-même. Je crois que je me suis surtout arrangé pour ne pas avoir à parler."
        elen triste "J'allais pas réussir. Je t'ai entendu dire que tu resterais devant la porte et j'étais contente. Pas parce que ça m'aidait à le dire."
        noam hesitation "Non. Je sais."
        elen fatigue "C'était Iris. Je suis désolée. Je sais pas ce que tu veux que je dise d'autre."
    else:
        noam culpabilite "Hier soir, Elen a préparé un repas. C'était Iris. Et moi, j'en ai mangé. Je savais. J'ai pas été forcé, j'ai pas cru que c'était autre chose."
        elen triste "Je savais que t'allais le dire comme ça."
        noam inquiet "Comment ça ?"
        elen triste "Comme si je t'avais demandé de m'aider à porter quelque chose. Tu pouvais partir, Noam. Je voulais que tu partes, après."
    call reactions([("elias","choc"),("sael","inquiet"),("ryn","fatigue")]) from _call_devoures_j23_reactions
    pause .8
    elias choc "Non. Quoi ? Attendez, c'est une façon de parler ?"
    ryn colere "C'est pas une façon de parler, Elias !"
    elias inquiet "Mais... vous étiez avec elle hier ! Vous avez dit qu'elle était à l'infirmerie !"
    sael triste "Elle était morte. Elle est restée seule avec Elen après."
    ryn colere "Et toi, tu lui as ouvert la porte !"
    sael colere "Je ne savais pas ce qu'elle allait faire !"
    $ close_up("elen")
    elen triste "C'est moi. Sael savait rien."
    $ release_cam(t=.16)
    nyra raison "Personne n'a dit que Sael savait."
    ryn colere "Et on fait quoi, maintenant ?! On lui demande si elle a apprécié son repas ?"
    elen triste "Non..."
    ryn colere "J'ai pas envie de te voir ! J'ai pas envie de t'entendre !"
    lysa colere "Alors arrête de lui poser des questions !"
    ryn colere "Tu vas la défendre, toi aussi ?"
    lysa raison "Je vais défendre le droit de sortir de cette pièce avant de vomir."
    elias fatigue "J'ai besoin de savoir un truc. Les bols, ceux qu'on utilise tous les jours... Je veux savoir si c'est les mêmes."
    elen fatigue "Oui."
    elias inquiet "Putain."
    "Il se lève brusquement. Nyra lui demande de rester. Il ne l'écoute pas."
    $ showGroup([("sael","fatigue"),("nyra","raison"),("noam","fatigue"),("ryn","colere"),("lysa","neutre"),("elen","triste")], instant=True)
    nyra raison "Elias ! Reviens, s'il te plaît."
    "Pas de réponse. Quelques secondes plus tard, il revient sur le seuil."
    $ showGroup([("sael","fatigue"),("elias","inquiet"),("nyra","raison"),("noam","fatigue"),("ryn","colere"),("lysa","neutre"),("elen","triste")], instant=True)
    elias fatigue "Je vais m'asseoir de l'autre côté. Je peux rester là. Mais ne me demandez pas de parler."
    if devoures_choice == "denoncer":
        ryn colere "Noam, tu vas me montrer où c'était."
        noam raison "Non. Tu vas pas retourner là-bas pour te mettre encore plus en colère."
        ryn colere "T'as dit que tu l'avais vue !"
        noam colere "Je l'ai vue, oui ! Mais je vais pas t'en faire une visite guidée !"
        elen triste "Je lui ai dit ce que c'était. Il a pas touché au bol."
        ryn agace "Je veux pas t'entendre."
        noam raison "C'est toi qui m'as demandé. Elle vient de répondre."
    elif devoures_choice == "proteger":
        ryn colere "Attends une seconde. Tu savais ça hier soir, Noam ?"
        noam culpabilite "Oui."
        ryn colere "Et tu nous as laissé rentrer dans nos chambres ?!"
        noam fatigue "Je pensais qu'elle arriverait à vous le dire."
        sael triste "Tu savais aussi qu'on cherchait Iris."
        noam culpabilite "Oui."
        sael colere "Tu aurais pu venir me voir ! Même sans les autres ! Tu savais que je l'attendais à l'infirmerie !"
        noam triste "Je sais."
        sael fatigue "Ne me dis pas que tu sais."
    else:
        ryn colere "Et toi ? Tu voudrais qu'on te laisse rentrer après ce que tu viens de dire ?"
        noam culpabilite "Je sais pas."
        ryn colere "T'as mangé Iris ! Dis son nom !"
        noam culpabilite "Iris."
        pause .6
        lysa fatigue "Ça suffit."
        ryn colere "Non ! Il l'a dit comme s'il avait pris un truc au frigo !"
        noam colere "QU'EST-CE QUE TU VEUX QUE JE TE DISE DE PLUS ?!"
        sael triste "Noam. Arrête."
        "Je baisse les yeux. Je ne sais même pas qui vient de me répondre."
    stop music fadeout 0.4
    play sound "audio/sfx_drop.mp3"
    "Sael renverse son verre. Elen se lève par réflexe."
    elen inquiet "J'ai le tablier. Attends, je vais..."
    ryn colere "Laisse-le, ton putain de tablier."
    $ close_up("elen")
    elen triste "Je peux essuyer la table. Je te demande pas de me laisser faire autre chose."
    pause 0.65
    "Sael reprend son verre et l'essuie contre son pantalon. Elen attend que quelqu'un lui dise de se rasseoir. Ça m'énerve de voir ça et je mets une seconde à comprendre que je suis aussi en train d'attendre."
    elias inquiet "Je veux qu'on arrête de parler des bols. Je vais rentrer dans ma chambre après et je vais encore y penser."
    nyra raison "D'accord. On a entendu ce qu'il fallait entendre."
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
    ryn colere "Et on va faire comme si elle avait le choix de rentrer chez elle ?"
    nyra raison "Tu veux proposer quoi ?"
    ryn colere "Qu'on la laisse pas se promener toute seule !"
    lysa raison "Pendant combien de temps ?"
    ryn agace "J'en sais rien ! Jusqu'à ce qu'on parte !"
    sael colere "Il reste sept jours ! Tu vas la laisser enfermée sans savoir si on reçoit à manger ?"
    ryn colere "Et si elle recommence ?"
    elen triste "Je suis là. Je vous entends."
    ryn colere "Tant mieux !"
    $ punch_in()
    nyra colere "Ryn, si tu continues, tu sors."
    ryn agace "C'est moi qui dois sortir ?!"
    nyra raison "Tu as entendu. Tu veux rester, tu la laisses répondre."
    ryn fatigue "Putain... Je reste."
    elen triste "Je veux pas qu'on vienne me chercher tous les matins. Je sais même pas ce que je dois faire de mes affaires."
    sael fatigue "On verra ce soir. Je ne vais pas te demander de régler ça maintenant."
    elias inquiet "Et Iris ? Vous allez faire quoi de ce qui reste à l'infirmerie ?"
    nyra raison "Je vais demander à ce qu'on puisse lui rendre ses affaires et prévenir ses proches. Je ne laisserai personne déplacer quoi que ce soit sans témoin."
    lysa fatigue "Ça va être joli, le message."
    noam triste "Ouais."
    ryn agace "Vous allez lui expliquer comment, à sa famille ?"
    nyra raison "Je ne vais pas l'écrire à votre place."
    "Personne ne répond."
    elias fatigue "J'ai une demande. Ne venez pas tous me chercher demain pour savoir ce que je pense de ce qu'on vient d'entendre. Je sais même pas encore ce que j'en pense."
    sael raison "D'accord. Et on ne va pas envoyer des messages au nom d'Iris sans vérifier à qui on les adresse."
    ryn agace "Vous avez vraiment besoin de me dire ça ?"
    sael raison "Je le dis à tout le monde. Tu n'es pas le seul à être en colère."
    elen triste "Vous pouvez laisser ses notes là où elles étaient ? Elle aimait pas qu'on les range."
    noam triste "Oui. Elle me l'avait demandé aussi."
    nyra raison "On ne va pas ouvrir son dossier personnel. On met seulement ses affaires de côté."
    lysa fatigue "Ça me va. Je veux rentrer."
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
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue",.32),("mara","agace",.68)], instant=True)
    mara agace "J'ai entendu Ryn gueuler depuis le couloir. Je voulais pas rentrer là-dedans."
    noam fatigue "Tu sais ce qui s'est passé ?"
    mara fatigue "Oui. Julian m'a raconté. Puis Kael m'a raconté ce que Julian lui avait raconté. Je sais même plus ce qui est vrai."
    noam raison "Elen a dit ce qu'elle avait fait devant nous."
    mara fatigue "J'ai pas besoin que tu me le redises."
    noam triste "D'accord."
    mara agace "Je suis en train de me demander un truc débile. Hier j'ai mangé le pain qu'elle avait dans sa chambre. Ça me dégoûte maintenant. Alors que je sais très bien que c'était du pain."
    noam fatigue "Mara..."
    mara colere "Je sais ! Je sais que ça a rien à voir ! J'ai pas besoin que tu me l'expliques."
    pause .5
    mara fatigue "Je vais essayer de dormir. Si tu vois Kael, dis-lui que je veux pas jouer."
    noam neutre "Je lui dirai."
    mara fatigue "Non. Dis rien. Je lui écrirai moi-même."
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
    nyra fatigue "J'ai écrit à Kami au sujet d'Iris. Je lui ai demandé de confirmer que sa famille serait prévenue."
    noam inquiet "Elle t'a répondu ?"
    nyra raison "Non. J'ai reçu la confirmation automatique. Encore."
    noam colere "On va vraiment continuer à faire comme si cette station fonctionnait ?"
    nyra raison "Demain, le scrutin aura lieu. Je ne peux pas t'en promettre davantage."
    noam fatigue "On pourrait recommencer le boycott."
    nyra colere "Et après ? Tu veux encore attendre devant un écran pendant qu'elle se moque de nous ?"
    noam colere "Je veux qu'elle nous écoute !"
    nyra raison "Moi aussi ! Mais demain on vote sur le droit à une alimentation suffisante. Si on abandonne encore, on ne saura même pas ce que les autres auraient voté."
    noam fatigue "J'arrive pas à croire qu'on en soit encore là."
    nyra fatigue "Moi non plus. Rentre chez toi avant de tomber. Je vais relire le texte une dernière fois."
    "Elle me demande si je veux repasser par la cafétéria avec elle. Au moment où je dis oui, elle me dit qu'elle va attendre encore un peu. Alors j'attends aussi."
    $ hideGroup()
    stop music fadeout 0.6
    call devoures_day_end(23) from _call_devoures_end_23
    jump devoures_j24
    # Durée estimée : 6 à 8 minutes.
