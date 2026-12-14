label _10_1_0_0_REVEIL:

    $ current_day = 10
    $ current_period = "Matin"
    $ cafeteria_food_level = "high"

    scene black with fade
    play music audio.music_daily_01 fadein 2.5 fadeout 0.7 volume 1.0 if_changed

    $ blink()

    pause 0.8

    "Je me réveille avec cette impression désagréable d'avoir à peine fermé les yeux."

    scene bg_chambre at adaptive_fullscreen with Fade(1.5, 0.0, 2.0)

    "Pendant quelques secondes, je reste allongé sans bouger, jusqu'à ce que les souvenirs d'hier reviennent les uns après les autres."

    think "Ryn. Les conteneurs. Les questions qu'il posait à Anya. Et cette annonce de Kami sur les nouveaux contrôles."

    noam reflexion "..."

    "Je me tourne sur le côté et attrape ma tablette. Aucun message."

    think "Évidemment."

    "Nyra avait raison sur un point : Ryn aurait pu dénoncer Anya depuis longtemps."

    think "Il ne l'a pas fait."

    "Ça ne suffit pourtant pas à me rassurer."

    noam fatigue "Bon..."

    "Je me redresse et commence à m'habiller."

    think "J'ai faim. Et réfléchir le ventre vide ne va probablement pas me rendre plus intelligent."

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_10_1_0_0_1
    scene couloir_dortoir at adaptive_fullscreen with dissolve

    play music audio.music_daily_01 fadein 2.0 fadeout 0.7 volume 1.0 if_changed

    "Le Conclave est déjà bien réveillé. Quelques portes sont ouvertes, plusieurs voix résonnent dans le couloir et quelqu'un passe devant moi avec une tasse beaucoup trop pleine."

    think "Une matinée normale. Enfin, notre version de normale."

    jump _10_1_0_0_CAFETERIA


label _10_1_0_0_CAFETERIA:

    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_10_1_0_0_2
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_daily_01 fadein 1.5 fadeout 0.7 volume 1.0 if_changed

    "La cafétéria est déjà bien remplie."

    $ showGroup([
        ("elen", "joie", 0.10),
        ("julian", "sourire", 0.28),
        ("mara", "neutre", 0.46),
        ("tomas", "neutre", 0.64),
        ("iris", "fatigue", 0.82),
    ])

    elen joie "Je vous préviens, je commence officiellement à préparer mon festival."

    mara reflexion "Tu n'as aucun budget."

    elen sourire "Détail."

    julian taquin "Aucun lieu."

    elen "Détail."

    tomas reflexion "Aucune autorisation."

    elen desaccord "Mais on vient littéralement de voter pour ça !"
    call kd_vn_reaction("elen", "desaccord", "#ff9c55")

    mara "On a voté pour autoriser les regroupements, pas pour te nommer ministre des festivals."

    elen joie "Pas encore."

    iris fatigue "Il est beaucoup trop tôt pour cette conversation."

    julian sourire "Il est toujours trop tôt pour les ambitions politiques d'Elen."

    "Je récupère un plateau et m'installe avec eux."

    noam sourire "Bonjour."

    iris fatigue "Toi, t'as mieux dormi que moi."

    noam taquin "C'était difficile de faire pire."

    iris desaccord "Ne recommence pas."

    noam sourire "Je n'ai rien dit."

    "Elle continue de me fixer. Je baisse les yeux vers mon assiette."

    tomas reflexion "Anya va mieux ?"

    "Iris lui répond presque immédiatement, sans baisser la voix plus que nécessaire."

    iris fatigue "Mon problème de plomberie ? Oui, il va très bien."

    pause 0.4

    tomas surpris "..."

    noam gene "..."

    mara reflexion "Quel problème de plomberie ?"

    iris desaccord "Ma douche."

    mara "Ah."

    iris fatigue "Elle fait du bruit toute la nuit."

    julian taquin "Ça arrive aux vieilles installations."

    iris colere "Julian."

    julian sourire "Je parle de la douche."

    "Je baisse légèrement les yeux vers mon plateau pour éviter de sourire."

    think "On devient beaucoup trop mauvais pour cacher ça."

    $ hideGroup()

    play sound sfx_announce

    stop music fadeout 0.8

    show screen kami_broadcast_ui
    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    play music audio.music_kami fadein 1.0 fadeout 0.7 volume 1.0 if_changed

    kami "Oh, quelle adorable petite scène ! Le petit-déjeuner en famille."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "Profitez bien de vos conversations privées tant que vous le pouvez."

    pause 0.5

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "Parce que justement, le prochain vote concernera un sujet qui devrait particulièrement vous intéresser."

    scene bg_diffusion_einstein at adaptive_fullscreen with dissolve

    kami "L'autorisation des dispositifs de brouillage."
    $ unlock_dossier_chapter(4)

    "Plusieurs conversations s'arrêtent immédiatement."

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "Vous connaissez déjà ces merveilleux petits appareils. Certains d'entre vous en possèdent dans leurs chambres. Ils permettent de perturber localement mes systèmes de surveillance audio et vidéo."

    scene bg_diffusion_triste at adaptive_fullscreen with dissolve

    kami "Une invention profondément vexante."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "Imaginez : moi, privée de vos conversations les plus intimes. Vos petites disputes. Vos secrets."

    scene bg_diffusion_amour at adaptive_fullscreen with dissolve

    kami "Vos déclarations d'amour maladroites."

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "Le vote déterminera donc si leur utilisation peut officiellement être autorisée dans les districts. Mais évidemment, j'aime la cohérence."

    pause 0.5

    scene bg_diffusion_colere at adaptive_fullscreen with dissolve

    kami "Si une seule personne vote contre leur autorisation..."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "Alors je considérerai qu'il serait particulièrement incohérent de laisser ces dispositifs actifs ici."

    pause 0.5

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "Tous les brouilleurs présents dans les chambres des représentants seront donc désactivés et retirés."

    "Mon corps se raidit immédiatement."

    think "Merde."

    scene bg_diffusion_amour at adaptive_fullscreen with dissolve

    kami "Après tout, vous n'allez pas demander à vos citoyens de vivre sous surveillance tout en vous réservant un petit espace privé, n'est-ce pas ?"

    scene bg_diffusion_zen at adaptive_fullscreen with dissolve

    kami "Ce serait terriblement hypocrite."

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "Vous aurez jusqu'à demain pour réfléchir."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "Bonne journée, mes petits cachottiers."

    hide screen kami_broadcast_ui

    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_politics fadein 1.5 fadeout 0.7 volume 1.0 if_changed

    $ showGroup([
        ("mara", "reflexion", 0.10),
        ("tomas", "reflexion", 0.28),
        ("iris", "inquiet", 0.46),
        ("noam", "inquiet", 0.64),
        ("nyra", "neutre", 0.82),
    ])

    "Pendant quelques secondes, personne ne parle."

    mara reflexion "Bon."

    tomas reflexion "Ça va être un vote compliqué."

    iris inquiet "Ouais."

    "Son regard rencontre le mien une fraction de seconde, à peine assez longtemps pour être remarqué. Nyra, elle, le remarque."

    nyra reflexion "Noam, tu as une minute ?"

    noam inquiet "Hm ?"

    nyra raison "Viens avec moi, j'ai quelque chose à te dire."

    mara "Vous avez fini de manger ?"

    nyra "Non. Garde-moi mon assiette, s'il te plaît."

    "Elle se lève pourtant immédiatement."

    noam "Je reviens."

    $ hideGroup()

    jump _10_1_0_0_NYRA


label _10_1_0_0_NYRA:

    scene couloir_principal at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 1.0 fadeout 0.7 volume 1.0 if_changed

    $ showGroup([
        ("noam", "inquiet", 0.32),
        ("nyra", "raison", 0.70),
    ])

    "Nyra attend que la porte de la cafétéria se referme derrière nous avant de ralentir."

    nyra raison "Écoute, il faut qu'on parle du vote. J'ai vu la tête que tu as faite tout à l'heure."

    noam desaccord "J'ai bien compris ce qui va se passer si les brouilleurs deviennent interdits."

    noam inquiet "Mais tu crois vraiment qu'on peut pas faire autrement ?"

    nyra raison "Sans les brouilleurs, Kami récupère le son et l'image dans toutes les chambres. Il ne suffira pas de débrancher une caméra."

    noam "Et Anya tient probablement moins d'une heure."

    nyra "Je ne prendrais même pas le risque de compter sur une heure."

    "Elle garde son calme, mais ses bras sont croisés beaucoup plus fermement que d'habitude."

    noam reflexion "On peut peut-être la déplacer."

    nyra raison "Tu as déjà un endroit en tête ?"

    noam "Je sais pas."

    nyra "J'y ai pensé aussi. Les salles communes, l'infirmerie, les couloirs... Sans brouilleur, je ne vois pas où on pourrait la laisser."

    nyra "Et même si on trouve une pièce pour quelques heures, il faudra bien la nourrir et lui permettre de dormir."

    noam fatigue "D'accord."

    nyra reflexion "Je ne veux pas qu'on passe toute la journée à chercher une cachette qui n'existe peut-être pas."

    noam surpris "Pardon ?"

    nyra determine "Il faut qu'on fasse passer le vote."

    noam inquiet "Donc il nous faut l'unanimité."

    nyra determine "C'est ça. Et je ne veux pas découvrir au dernier moment qu'un seul d'entre nous est contre."

    pause 0.5

    noam inquiet "Tu crois que quelqu'un votera contre ?"

    nyra raison "Il faut partir du principe que oui."

    noam surpris "Qui ?"

    nyra "Je ne vais pas te donner un nom au hasard."

    noam desaccord "Très rassurant."

    nyra reflexion "Tomas et Elias tiennent à la sécurité. Ryn aussi, même si ce n'est pas forcément pour les mêmes raisons. Mara voudra savoir ce qui empêche quelqu'un de brouiller une caméra pendant une agression."

    nyra "Sael, elle, risque de s'inquiéter de ce qu'on pourrait faire aux gens sans que personne le voie. Il faut qu'on ait une réponse pour chacun."

    noam "Donc pratiquement tout le monde."

    nyra "Oui. Et ils ne sont pas idiots, Noam. Ils ont de bonnes raisons d'hésiter."

    "Elle s'approche légèrement."

    nyra raison "Ils ne savent pas qu'on cache Anya. On ne pourra pas leur demander de voter pour nous rendre service."

    noam reflexion "Et pour nous, il décide si Anya survit."

    nyra "Oui, mais je ne veux pas qu'on leur révèle ça."

    noam inquiet "On peut pas leur dire."

    nyra "Non, on ne peut pas."

    "Elle soupire doucement."

    nyra reflexion "On va donc partir de leurs objections. Si on répond à ce qui les inquiète vraiment, certains changeront peut-être d'avis."

    noam "Tu penses pouvoir le faire ?"

    "Nyra me regarde avec une expression parfaitement neutre."

    nyra taquin "Je vais essayer. Je ne peux pas te promettre les douze voix."

    noam "T'as déjà une idée de ce que tu vas leur dire ?"

    nyra "Oui, au moins pour Tomas et Elias. Je veux qu'ils expliquent eux-mêmes à quoi servent les caméras."

    pause 0.4

    noam sourire "Et ensuite ?"

    nyra raison "Laisse-les terminer avant d'intervenir. J'aimerais mener cette partie de la discussion."

    noam surpris "C'est tout ?"

    nyra "Si quelqu'un défend les caméras, laisse-le faire. On n'a pas besoin de lui donner tort pour défendre les brouilleurs."

    noam reflexion "Pourquoi ?"

    nyra taquin "Parce que s'ils trouvent eux-mêmes quelque chose qui leur convient, ils auront moins de raisons de voter contre."

    "Elle tourne déjà les talons."

    noam reflexion "D'accord. Mais si tu racontes n'importe quoi, je te le dirai."

    nyra "Je compte sur toi."

    $ hideGroup()

    jump _10_1_0_0_TEMPS_LIBRE


label _10_1_0_0_TEMPS_LIBRE:

    $ current_period = "Après-midi"

    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein 1.5 fadeout 0.7 volume 1.0 if_changed

    "Le reste de la matinée passe lentement et, à l'heure du déjeuner, les conversations tournent déjà presque toutes autour du prochain vote."

    think "Pour une fois, je préférerais que personne n'y réfléchisse trop."

    call START_FREE_TIME("_10_1_0_0_DEBAT") from _call_START_FREE_TIME_10_1_0_0


label _10_1_0_0_DEBAT:
    call KD_ROUTE_J10_JULIAN from _call_optional_kd_route_j10_julian
    # Navigation libre vers l'objectif avant la scène scénarisée.
    call START_EXPLORATION_LIBRE("_10_1_0_0_DEBAT_ARRIVEE", title="Rejoindre la salle commune", destination_room="repos") from _call_exploration__10_1_0_0_DEBAT

label _10_1_0_0_DEBAT_ARRIVEE:

    call MAYBE_PLAY_SCRIPTED_DOOR("salle_commune", "bg_repos") from _call_MAYBE_PLAY_SCRIPTED_DOOR_10_1_0_0_3
    scene bg_repos at adaptive_fullscreen with dissolve
    play music audio.music_politics fadein 1.5 fadeout 0.7 volume 1.0 if_changed

    "En milieu d'après-midi, plusieurs représentants se retrouvent naturellement dans la salle commune. Personne n'avait réellement prévu de débat ; il commence simplement lorsque Tomas pose une question."

    $ showGroup([
        ("tomas", "raison", 0.08),
        ("elias", "reflechit", 0.25),
        ("mara", "reflexion", 0.42),
        ("nyra", "neutre", 0.58),
        ("noam", "reflexion", 0.75),
        ("iris", "neutre", 0.92),
    ])

    tomas raison "Vous voulez vraiment autoriser n'importe qui à bloquer complètement les caméras ? Je comprends l'argument de la vie privée, mais on oublie un peu vite pourquoi elles ont été installées."

    iris reflexion "Tu penses vraiment qu'elles empêchent tant de choses que ça ?"

    tomas raison "Pas tout, évidemment. Mais une agression dans une rue, quelqu'un qui s'effondre, un incendie, un accident... Quand il y a des caméras, on peut comprendre plus vite ce qui s'est passé et parfois intervenir avant que ça empire."

    elias reflechit "Je suis assez d'accord avec lui. J'aime pas l'idée d'être observé en permanence, mais la surveillance, c'est pas seulement du contrôle. Ça peut aussi protéger les gens."

    mara reflexion "Donc vous seriez contre les brouilleurs ?"
    noam reflexion "Attendez, on mélange la surveillance et la possibilité de l'interrompre. Ce n'est pas la même chose."
    call refutation_run("j10_brouilleurs")
    if _return[0] == "success":
        call play_noam_interupt
        nyra raison "Noam a raison. Tomas, on peut garder les caméras dans la rue et autoriser des brouilleurs dans certaines situations. Ce sont deux décisions différentes."
    else:
        nyra raison "Attends, Tomas. Personne n'a proposé de retirer les caméras de la rue. On parle du droit d'utiliser un brouilleur."

    tomas inquiet "Je sais pas encore. Je dis juste qu'en les autorisant partout, on crée aussi des zones où quelqu'un peut faire n'importe quoi sans laisser de trace."
    $ unlock_dossier_arg("p4_preuves")

    elias "C'est surtout ça qui me gêne."

    nyra raison "Je suis d'accord avec vous sur la sécurité. Une caméra peut permettre de retrouver quelqu'un après une agression. Je ne veux pas qu'on supprime ça."

    "Tomas se redresse légèrement, déjà prêt à répondre, mais Nyra enchaîne avant qu'il puisse reprendre son argument."

    nyra "Elias, imagine qu'on installe une caméra dans ta chambre et que je te dise qu'elle peut te protéger. Tu la laisserais ? Même quand tu te changes ou que tu reçois quelqu'un ?"

    elias reflexion "Évidemment que non, mais ce sont des espaces privés. Une rue, c'est différent."

    nyra raison "D'accord. Mais une consultation médicale dans un bâtiment public, c'est aussi une situation privée. Mara, tu serais d'accord pour que Kami écoute une conversation entre un avocat et son client juste parce qu'ils sont dans un local public ?"

    mara reflexion "Là-dessus, elle a raison. On ne peut pas simplement décréter que tout ce qui n'est pas chez toi appartient à la surveillance."

    tomas raison "D'accord, mais un brouilleur peut aussi être utilisé volontairement dans la rue pour masquer un crime. Ce risque existe toujours."

    nyra "C'est vrai, Tomas. Et il faut répondre à ce risque. Est-ce qu'il te suffirait qu'on interdise leur utilisation dans certains lieux, ou tu veux vraiment interdire l'appareil partout ?"

    mara "On peut réglementer son utilisation. Mais je veux savoir qui fixe les limites."

    nyra sourire "C'est justement plus facile si les appareils sont légaux. On peut alors imposer des normes aux fabricants, les contrôler et savoir ce qu'ils vendent."

    elias reflechit "Donc tu voudrais autoriser les brouilleurs mais définir des endroits où ils resteraient interdits."

    nyra raison "C'est ce que je propose. On garde des restrictions dans les lieux où la surveillance est indispensable, comme les hôpitaux ou les zones de sécurité. Ensuite, il faudra voir avec Kael et Iris ce qu'on peut réellement limiter sur les appareils."

    tomas reflexion "Ça règle une partie du problème, mais si tu légalises ces appareils, tu vas forcément en multiplier le nombre."

    nyra "Oui, et leur fabrication ferait travailler du monde. Il faut extraire les matériaux, les transporter, assembler les appareils, les tester et les réparer."

    elias reflexion "Donc beaucoup d'emplois."

    nyra "Entre autres. Et tu pourrais acheter un appareil qui respecte des normes, au lieu de devoir le trouver sur un marché clandestin. Ça ne supprime pas tous les abus, mais au moins on peut contrôler ce qu'on vend."

    iris taquin "Je crois que Nyra vient de transformer un débat sur la surveillance en politique industrielle."

    julian sourire "Et personne n'a réussi à l'arrêter."

    "Tomas soupire en regardant Nyra, plus amusé qu'agacé."

    tomas desaccord "Attends, Nyra. Tu nous fais construire ton argument depuis tout à l'heure. Je n'ai pas encore dit que j'étais d'accord avec toi."

    nyra taquin "Je sais. Tu as raison, j'ai un avis sur le sujet. Mais je veux quand même savoir quelle garantie te ferait changer d'avis."

    noam sourire "Elle avait prévu le coup. Tomas aussi, visiblement."

    tomas reflexion "Je reste convaincu qu'on sous-estime le rôle protecteur des caméras."

    nyra raison "Je ne te demande pas de renoncer à ça. Si tu veux protéger les endroits où les caméras sont utiles, je suis prête à discuter des restrictions avec toi."

    "Elle marque une courte pause avant de regarder successivement Tomas puis Elias."

    nyra "Ce que je ne veux pas, c'est qu'on interdise aux gens toute possibilité de parler ou de vivre un moment sans être observés. On peut autoriser les brouilleurs et encadrer leur usage. Si certaines restrictions vous manquent, dites-le maintenant."
    $ unlock_dossier_arg("p4_intimite")

    "Cette fois, Tomas ne répond pas immédiatement. Elias baisse les yeux, réfléchit quelques secondes puis se redresse."

    elias reflechit "Présenté comme ça, je voterais probablement pour l'autorisation, à condition qu'il y ait des restrictions claires sur certains lieux."

    tomas reflexion "Je vais y réfléchir. Mais ne considère pas mon silence comme un oui, Nyra."

    iris sourire "Ça ressemble beaucoup à une victoire."

    nyra taquin "Non. On n'a pas encore l'unanimité, et Tomas a raison de vouloir relire le texte."

    "La phrase paraît parfaitement innocente pour les autres. Pour moi, elle signifie tout autre chose."

    think "Et elle le sait très bien."

    $ hideGroup()

    jump _10_1_0_0_ARCHIVES


label _10_1_0_0_ARCHIVES:

    $ current_period = "Fin d'après-midi"

    scene couloir_principal at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 1.5 fadeout 0.7 volume 1.0 if_changed

    "En fin d'après-midi, je traverse les couloirs sans destination particulière."

    "Le débat tourne encore dans ma tête."

    think "Si Nyra arrive à convaincre Tomas, on devrait pouvoir faire passer le vote. Devrait."

    "Je ralentis devant la salle des archives."

    think "Je ne viens pratiquement jamais ici."

    "La porte est légèrement entrouverte et une lumière bleutée passe par l'ouverture."

    noam reflexion "..."

    "Je m'approche."

    # Remplacer bg_archives si l'identifiant exact de la salle diffère dans le projet.
    call MAYBE_PLAY_SCRIPTED_DOOR("archives", "bg_archive") from _call_MAYBE_PLAY_SCRIPTED_DOOR_10_1_0_0_4
    scene bg_archive at adaptive_fullscreen with dissolve
    play music audio.music_mystery_02 fadein 1.5 fadeout 0.7 volume 1.0 if_changed

    "La salle est presque vide ; des rangées de terminaux longent les murs, mais un seul est allumé, celui devant lequel Ryn est assis."

    $ showGroup([
        ("ryn", "reflexion", 0.68),
    ])

    "Il ne m'a pas entendu entrer."

    "Son écran affiche plusieurs fenêtres disposées en mosaïque."

    "Des images de hangars."

    "Des quais."

    "Des camions."

    "Des conteneurs filmés depuis différents angles."

    think "Des caméras."

    "Je reste près de l'entrée."

    "Ryn ouvre une fiche."

    "Numéro de conteneur."

    "Origine."

    "Destination."

    "Scellé."

    "Statut."

    "Il fait défiler plusieurs images, puis clique sur une option."

    "\"CONTRÔLE NON PRIORITAIRE\""

    "Une nouvelle fiche apparaît."

    "Encore quelques secondes."

    "\"CONTRÔLE NON PRIORITAIRE\""

    "Puis une troisième."

    "\"INSPECTION RECOMMANDÉE\""

    "Ryn s'arrête."

    "Il consulte les images plus attentivement."

    "Zoom sur une paroi."

    "Zoom sur un scellé."

    "Puis il change manuellement le statut."

    "\"DESTRUCTION — ANOMALIE STRUCTURELLE\""

    think "Qu'est-ce que..."

    "Un autre conteneur."

    "\"CONTRÔLE NON PRIORITAIRE\""

    "Encore un."

    "\"CONTRÔLE NON PRIORITAIRE\""

    "Encore."

    "\"CONTRÔLE NON PRIORITAIRE\""

    think "Il valide presque tout."

    "Je reste encore un moment à l'observer et, plus je regarde, moins la scène ressemble à un simple contrôle administratif."

    "Ryn examine chaque conteneur suffisamment longtemps pour savoir exactement ce qu'il fait."

    "Mais il en écarte énormément des inspections physiques."

    think "Comme s'il essayait de faire passer quelque chose."

    "Ou quelqu'un."

    "Je quitte enfin l'ombre de l'entrée."

    noam "Tu bosses ?"

    "Ryn sursaute brutalement."

    $ showGroup([
        ("noam", "neutre", 0.28),
        ("ryn", "surpris", 0.72),
    ])

    ryn surpris "Putain !"

    "Il se retourne immédiatement."

    ryn colere "Noam ?!"

    noam gene "Désolé."

    ryn desaccord "Tu fais quoi ici ?"

    noam "Je pourrais te poser la même question."

    "Il jette un coup d'œil vers l'écran puis se détend légèrement."

    ryn reflexion "Personne ne vient jamais ici à part Tomas de temps en temps. Je participe aux missions rémunérées annoncées par Kami."

    noam reflexion "Les contrôles de cargaison ?"

    ryn neutre "Oui. Je vérifie les signalements automatiques avant qu'un conteneur parte en inspection physique."

    noam "Les contrôles de cargaison."

    ryn "Oui."

    noam reflexion "Je pensais que c'était destiné aux habitants des districts."

    ryn "Rien n'interdit aux représentants d'y participer."

    noam "Et tu fais quoi exactement ?"

    ryn raison "Je vérifie les signalements automatiques. Les caméras analysent les conteneurs avant leur inspection physique. Déformation. Scellé endommagé. Poids incohérent. Température. Données de trajet."

    noam reflexion "Et tu décides lesquels doivent être contrôlés."

    ryn "En partie."

    noam "Ou détruits."

    ryn "S'ils présentent un risque."

    noam reflexion "Et lesquels ne doivent surtout pas être ouverts."

    "Il tourne lentement la tête vers moi."

    ryn reflexion "..."

    "Je regarde l'écran."

    noam "T'en valides beaucoup."

    ryn desaccord "Le système automatique fait beaucoup de faux positifs."

    noam "Hm."

    ryn "Quoi ?"

    noam "Rien."

    "Je m'approche du bureau."

    "Ryn se raidit légèrement."

    noam reflexion "Ça paie suffisamment bien pour que tu passes ton après-midi ici ?"

    ryn reflexion "Correctement. Mais ce n'est pas vraiment pour l'argent que je fais ça."

    "Je regarde encore l'écran."

    "Une nouvelle cargaison apparaît."

    "Limen."

    "Destination : Nexus."

    "Ryn la sélectionne."

    "Une alerte jaune s'affiche."

    "\"MASSE INCOHÉRENTE\""

    "Il observe les images quelques secondes."

    "Puis clique."

    "\"CONTRÔLE NON PRIORITAIRE\""

    pause 0.5

    "Je m'approche encore."

    noam "Ryn."

    ryn "Quoi ?"

    "Je baisse la voix au minimum."

    noam "{i}Je sais pour Anya.{/i}"

    pause 1.0

    "Son visage se vide complètement."

    $ showGroup([
        ("noam", "determine", 0.30),
        ("ryn", "peur", 0.70),
    ])

    ryn peur "{i}...{/i}"

    "Ses yeux quittent immédiatement les miens."

    "Écran."

    "Porte."

    "Caméra au plafond."

    "Puis moi."

    ryn inquiet "{i}Ne dis pas ce nom ici.{/i}"

    noam determine "{i}Il n'y a personne.{/i}"

    ryn colere "{i}J'ai dit : ne dis pas ce nom ici.{/i}"

    "Je me penche un peu plus près."

    noam "{i}Je sais que tu l'as vue.{/i}"

    "Ryn ne répond rien."

    noam "{i}Elle m'a raconté.{/i}"

    ryn desaccord "{i}Alors pourquoi tu viens me confronter ici ?{/i}"

    noam "{i}Parce que je voulais comprendre.{/i}"

    ryn "{i}Comprendre quoi ?{/i}"

    noam "{i}Pourquoi tu l'as aidée.{/i}"

    "Il me fixe."

    noam "{i}Tu aurais pu appeler Kami.{/i} {i}Tu aurais pu la dénoncer.{/i} {i}Tu ne l'as pas fait.{/i}"

    "Ryn serre légèrement la mâchoire."

    noam "{i}Et depuis tout à l'heure, tu marques la moitié des conteneurs comme ne devant pas être contrôlés.{/i}"

    ryn reflexion "{i}...{/i}"

    noam "{i}Je sais qu'Anya est cachée.{/i} {i}Je lui ai permis de rester.{/i}"

    "Son expression change une nouvelle fois."

    "Cette fois, ce n'est plus de la peur que je lis sur son visage, mais de la surprise."

    ryn surpris "{i}Toi ?{/i}"

    noam "{i}Avec Iris, Nyra et Tomas.{/i}"

    ryn "{i}...{/i}"

    noam "{i}Kami n'est pas au courant.{/i}"

    ryn desaccord "{i}Évidemment.{/i}"

    noam "{i}Et peu de représentants le savent.{/i}"

    "Ryn passe une main sur son visage."

    ryn fatigue "{i}Putain.{/i}"

    noam reflexion "{i}Quoi ?{/i}"

    ryn fatigue "{i}Je pensais qu'elle était arrivée ici par accident et qu'Iris avait simplement décidé de la cacher.{/i}"

    noam "{i}C'est plus ou moins ça.{/i}"

    ryn "{i}Et toi, tu participes.{/i}"

    noam "{i}Oui.{/i}"

    ryn reflexion "{i}Nyra aussi.{/i}"

    noam "{i}Oui.{/i}"

    ryn "{i}Tomas ?{/i}"

    noam "{i}Oui.{/i}"

    pause 0.5

    ryn fatigue "{i}...{/i}"

    noam "{i}Alors maintenant, tu peux me répondre.{/i}"

    ryn reflexion "{i}À quoi ?{/i}"

    noam "{i}Pourquoi tu fais ça.{/i}"

    "Je désigne l'écran."

    "Ryn reste silencieux longtemps."

    "Il regarde la fiche du conteneur Limen-Nexus."

    "Puis le statut qu'il vient lui-même de modifier."

    ryn triste "{i}Parce que j'en ai marre.{/i}"

    noam reflexion "{i}De quoi ?{/i}"

    ryn triste "{i}De voir les frontières.{/i}"

    "Sa voix est basse."

    ryn "{i}De voir des gens attendre derrière.{/i} {i}De voir des familles séparées.{/i} {i}Des gens qui essaient de passer et qu'on repousse.{/i} {i}Ou pire.{/i}"

    "Il baisse les yeux."

    ryn triste "{i}J'ai passé des années à les empêcher de traverser.{/i}"

    noam reflexion "{i}Quand tu étais gardien.{/i}"

    ryn "{i}Oui.{/i}"

    "Il laisse échapper un rire très court, sans amusement."

    ryn triste "{i}On nous disait qu'on protégeait les districts.{/i} {i}Qu'on empêchait les trafics.{/i} {i}Les passages clandestins.{/i} {i}Les menaces.{/i} {i}Et je l'ai cru.{/i}"

    "Ses doigts se referment légèrement autour de la souris."

    ryn colere2 "{i}J'ai arrêté des gens qui voulaient juste rentrer chez eux.{/i} {i}J'ai renvoyé des familles.{/i} {i}J'ai obéi à des ordres stupides parce que c'était mon travail.{/i}"

    noam inquiet "{i}Ryn...{/i}"

    ryn "{i}Et maintenant les frontières sont encore pires qu'avant.{/i} {i}Sauf que cette fois, il n'y a même plus besoin de gardiens.{/i}"

    "Il désigne les caméras."

    ryn desaccord "{i}Tout est automatisé.{/i} {i}Chaque conteneur.{/i} {i}Chaque camion.{/i} {i}Chaque anomalie.{/i} {i}Chaque mouvement.{/i}"

    pause 0.5

    ryn triste "{i}Alors quand Kami a proposé ces missions...{/i}"

    noam reflexion "{i}Tu t'es inscrit.{/i}"

    ryn "{i}Oui.{/i} {i}Au début, juste pour voir.{/i}"

    "Il ouvre l'historique."

    "Des dizaines de validations apparaissent."

    ryn reflexion "{i}Puis j'ai compris que le système faisait confiance aux contrôleurs humains pour une partie des décisions.{/i}"

    noam "{i}Et tu as commencé à laisser passer certains conteneurs.{/i}"

    ryn "{i}Ceux qui me semblent suspects pour les bonnes raisons.{/i}"

    noam reflexion "{i}Les bonnes raisons ?{/i}"

    ryn "{i}Une masse légèrement supérieure.{/i} {i}Une modification thermique.{/i} {i}Une trace sur un scellé.{/i} {i}Des choses qui peuvent vouloir dire qu'une personne est cachée à l'intérieur.{/i}"

    noam inquiet "{i}Tu peux savoir ça juste avec les images ?{/i}"

    ryn "{i}Pas toujours.{/i} {i}Mais après des années à travailler aux frontières...{/i}"

    "Il hausse légèrement les épaules."

    ryn fatigue "{i}Tu reconnais certains signes.{/i}"

    noam reflexion "{i}Et les conteneurs que tu marques pour destruction ?{/i}"

    ryn "{i}Ceux qui risquent réellement de tuer quelqu'un.{/i}"

    noam surpris "{i}Comment ça ?{/i}"

    ryn "{i}Conteneur frigorifique.{/i} {i}Ventilation défectueuse.{/i} {i}Produits chimiques.{/i} {i}Trajet trop long.{/i} {i}Si quelqu'un s'est caché dedans, il faut provoquer une inspection avant le départ.{/i}"

    noam "{i}Donc tu ne détruis pas vraiment le conteneur.{/i}"

    ryn "{i}Le statut oblige les équipes à le retirer de la ligne.{/i} {i}Il est ouvert avant destruction.{/i}"

    noam reflexion "{i}Et si quelqu'un est dedans ?{/i}"

    ryn "{i}Alors avec un peu de chance, il a le temps de partir avant que le signalement remonte plus haut.{/i}"

    "Je regarde l'écran autrement."

    "Je pensais qu'il faisait juste le tri dans les dossiers."

    think "Il espère qu'il y a des gens là-dedans. Des gens comme Anya."

    noam "{i}C'est pour ça que tu posais toutes ces questions à Anya.{/i}"

    ryn "{i}Oui.{/i}"

    noam "{i}Tu voulais comprendre comment son réseau fonctionnait.{/i}"

    ryn "{i}Je voulais savoir quels signes le système pouvait détecter.{/i}"

    noam reflexion "{i}Pour mieux les masquer.{/i}"

    ryn "{i}Ou pour ne pas les signaler.{/i}"

    pause 0.6

    ryn triste "{i}Je peux pas rouvrir les frontières.{/i} {i}Je peux pas annuler ce que j'ai fait avant.{/i} {i}Mais ça...{/i}"

    "Il montre l'écran."

    ryn "{i}Ça, je peux le faire.{/i}"

    noam "{i}Ta façon de te rattraper.{/i}"

    ryn "{i}Appelle ça comme tu veux.{/i} {i}Moi j'appelle surtout ça arrêter d'être inutile.{/i}"

    "Un silence s'installe."

    "Puis Ryn ouvre une autre fenêtre."

    ryn reflexion "{i}Tu veux m'aider ?{/i}"

    noam surpris "{i}Quoi ?{/i}"

    ryn "{i}Les missions sont ouvertes à plusieurs personnes.{/i} {i}Je peux te montrer comment ça fonctionne.{/i}"

    noam "{i}Tu veux que je participe aux contrôles ?{/i}"

    ryn "{i}Pas aux contrôles.{/i}"

    "Il désigne le bouton de validation."

    ryn "{i}À ce qui passe entre.{/i}"

    noam reflexion "{i}...{/i}"

    ryn "{i}Plus nous sommes nombreux à traiter les dossiers, plus je peux couvrir de routes.{/i} {i}Et plus il devient difficile de voir qu'une seule personne valide systématiquement certains profils.{/i}"

    noam inquiet "{i}Si Kami comprend ce que tu fais...{/i}"

    ryn "{i}Je sais.{/i}"

    noam "{i}On risque quoi ?{/i}"

    ryn "{i}Je sais pas.{/i}"

    noam desaccord "{i}Très rassurant.{/i}"

    ryn "{i}Tu voulais la vérité.{/i}"

    "Il me regarde droit dans les yeux."

    ryn determine "{i}Je ne vais pas te mentir maintenant.{/i}"

    pause 0.5

    ryn "{i}Alors ?{/i}"

    menu (screen="critical_choice", noam_expr="hesitation", cc_targets={"Participer aux contrôles.":{"label":"_10_1_0_0_AIDER_RYN","pack":"origine"},"Ne pas participer.":{"label":"_10_1_0_0_REFUSER_RYN","pack":"origine"}}):
        "Aider Ryn à faire passer des conteneurs ?"

        "Participer aux contrôles.":
            jump _10_1_0_0_AIDER_RYN

        "Ne pas participer.":
            jump _10_1_0_0_REFUSER_RYN


label _10_1_0_0_AIDER_RYN:

    scene bg_archive at adaptive_fullscreen with dissolve
    play music kd_ost("music_hope", "music_friendship_01") fadein 1.0 fadeout 0.7 volume 1.0 if_changed

    $ showGroup([
        ("noam", "determine", 0.30),
        ("ryn", "reflexion", 0.70),
    ])

    noam determine "{i}D'accord. Je t'aide.{/i}"

    ryn surpris "{i}Tu es sûr ?{/i}"

    noam "{i}Non. Mais je préfère aider en sachant ce qu'on fait plutôt que faire semblant de ne rien voir.{/i}"

    "Ryn laisse échapper un léger rire."

    ryn fatigue "{i}Au moins, t'es honnête.{/i}"

    noam reflexion "{i}Je veux juste une règle.{/i}"

    ryn "{i}Laquelle ?{/i}"

    noam determine "{i}On ne joue pas avec la vie des gens.{/i} {i}Si un conteneur est réellement dangereux, on le fait ouvrir.{/i} {i}Même si ça signifie que quelqu'un risque d'être découvert.{/i}"

    ryn raison "{i}Évidemment.{/i}"

    noam "{i}Et si tu as un doute...{/i}"

    ryn "{i}Je bloque.{/i}"

    noam "{i}D'accord.{/i}"

    "Ryn déplace légèrement sa chaise et m'indique la place à côté de lui."

    ryn "{i}Alors assieds-toi.{/i}"

    noam gene "{i}Maintenant ?{/i}"

    ryn "{i}Tu pensais que la révolution attendait demain ?{/i}"

    noam sourire "{i}Dit comme ça...{/i}"

    "Je prends place."

    ryn raison "{i}Première règle : ne valide jamais uniquement à partir du poids.{/i} {i}Deuxième règle : regarde toujours la température.{/i} {i}Troisième règle...{/i}"

    "Je regarde les dizaines de dossiers qui attendent encore."

    think "Je suis vraiment en train d'aider des gens à franchir clandestinement les frontières."

    pause 0.5

    think "Il y a encore quelques jours, j'aurais probablement trouvé cette idée complètement folle."

    "Une fiche apparaît."

    "Limen."

    "Destination : Nexus."

    "Alerte mineure."

    "Ryn me regarde."

    ryn reflexion "{i}Celui-là ?{/i}"

    "Je me penche vers l'écran."

    noam reflexion "{i}Montre-moi.{/i}"

    $ ryn_border_help = True

    jump _10_1_0_0_SOIR


label _10_1_0_0_REFUSER_RYN:

    scene bg_archive at adaptive_fullscreen with dissolve
    play music audio.music_anxiety fadein 1.0 fadeout 0.7 volume 1.0 if_changed

    $ showGroup([
        ("noam", "inquiet", 0.30),
        ("ryn", "reflexion", 0.70),
    ])

    noam inquiet "{i}Non. Je comprends pourquoi tu le fais, mais je ne veux pas participer directement.{/i}"

    "Ryn acquiesce immédiatement, sans chercher à discuter."

    ryn "{i}D'accord. Je vais pas essayer de te culpabiliser pour ça.{/i}"

    "Il revient vers son écran."

    noam reflexion "{i}Je comprends pourquoi tu le fais.{/i}"

    ryn "{i}Mais tu veux pas le faire toi-même.{/i}"

    noam "{i}Pas comme ça.{/i}"

    ryn reflexion "{i}Je comprends aussi.{/i}"

    noam "{i}Je dirai rien.{/i}"

    "Ryn s'arrête."

    ryn "{i}Même à Nyra ?{/i}"

    noam reflexion "{i}...{/i}"

    ryn "{i}Je demande pas une promesse.{/i}"

    noam "{i}Je vais réfléchir.{/i}"

    ryn "{i}Ça me va.{/i}"

    noam "{i}Et Anya ?{/i}"

    "Il se tourne légèrement vers moi."

    ryn raison "{i}Son secret reste un secret.{/i}"

    noam "{i}Merci.{/i}"

    ryn fatigue "{i}Ne me remercie pas.{/i}"

    "Il sélectionne une nouvelle fiche."

    ryn "{i}J'aurais dû commencer à faire ça bien avant.{/i}"

    $ ryn_border_help = False

    jump _10_1_0_0_SOIR


label _10_1_0_0_SOIR:

    $ current_period = "Soir"

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_10_1_0_0_5
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 2.5 fadeout 0.7 volume 1.0 if_changed

    "Lorsque je quitte finalement les archives, le Conclave est déjà beaucoup plus calme."

    "Je marche lentement vers ma chambre."

    think "Ce matin, je pensais surtout que Ryn cachait quelque chose. J'avais raison."

    "Je repense aux conteneurs."

    "Aux validations."

    "À tous ces numéros qui représentaient peut-être quelqu'un comme Anya."

    think "Je ne sais pas encore si ce qu'il fait est courageux ou complètement irresponsable. Probablement un peu des deux."

    "Je passe devant la chambre d'Iris."

    "Aucune voix."

    "Aucun bruit."

    think "Et demain, tout dépendra du vote."

    "Si une seule personne vote contre..."

    "Je regarde machinalement la caméra au bout du couloir."

    think "Plus de brouilleur. Plus de cachette. Plus d'Anya."

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_10_1_0_0_6
    scene bg_chambre at adaptive_fullscreen with fade

    "Je m'allonge sur le lit sans même allumer la lumière."

    think "Nyra doit convaincre Tomas. Elias. Tous les autres."

    pause 0.5

    think "Une seule voix. C'est tout ce qu'il faut pour tout foutre en l'air."

    "Je ferme les yeux."

    scene black with fade
    stop music fadeout 4.0

    call end_day("11", sleeping=True) from _call_end_day_10100
    #jump _11_1_0_0_REVEIL

    jump patreon_ending
