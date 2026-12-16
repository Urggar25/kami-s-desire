label devoures_j16:
    $ current_day = 16
    $ day_id = 16
    $ roadmap_set_current("day_devoures_16")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    $ devoures_provisions = 4 if j15_vote_shared_provisions else 6
    $ devoures_reported_provisions = False
    $ scripted_room_current = "chambre"
    scene bg_chambre at adaptive_fullscreen with fade
    play music audio.music_daily_01 fadein 1.0 if_changed
    play sound "audio/sfx_knock.mp3"
    "Je viens tout juste d'éteindre mon réveil quand quelqu'un frappe. La deuxième série de coups est nettement plus insistante."
    noam fatigue "Deux secondes ! J'arrive."
    "Je me lève pour déverrouiller la porte."
    call PLAY_DOOR_OPEN(renpy.displayable("bg_chambre")) from _call_devoures_j16_lysa_door
    scene bg_chambre at adaptive_fullscreen
    $ showGroup([("noam","fatigue",.32),("lysa","neutre",.68)], instant=True)
    lysa blase "T'aurais pas récupéré ma tablette hier, quand t'étais avec Iris ?"
    noam reflexion "Non... enfin, attends. Celle-là, c'est bien la mienne."
    lysa raison "Merde. J'ai celle de Tomas depuis hier soir. Je voulais la lui rendre, mais il ouvre pas."
    noam surpris "Tu l'as fouillée ?"
    lysa blase "J'ai ouvert l'écran d'accueil. Il a appelé un fichier « définitif 17 ». J'ai failli lui corriger une faute dans le titre."
    noam sourire "Fais pas ça, il saura plus lequel est le bon."
    lysa neutre "Tu comptes aller manger ? Je vais faire un tour en attendant qu'il se réveille."
    noam neutre "Nyra voulait que je passe au stockage. Je sais pas à quelle heure, par contre... Ah, regarde, elle vient justement de m'écrire."
    lysa raison "Dis-lui de me prévenir si elle croise Tomas. Je vais finir par laisser sa tablette devant sa porte, tant pis."
    "Lysa repart avec la tablette sous le bras."
    $ hideGroup()
    call messenger_play("nyra", "nyra", [
        ("nyra", _("Viens directement au stockage quand tu es prêt. Je t'attends ici.")),
        ("nyra", _("Inutile d'aller prendre ton petit-déjeuner, il n'y a plus rien à la cafétéria.")),
        ("noam", _("Plus rien du tout ?")),
        ("nyra", _("Rien à servir. Je compte ce qu'il reste ici. On en parlera quand tu seras là.")),
        ("noam", _("Je me prépare et j'arrive.")),
    ], objective_text=_("Lire les messages de Nyra")) from _call_devoures_j16_nyra_message
    "Je regarde le sac que j'ai laissé sur mon bureau. J'avais prévu de le garder pour les soirs où le repas ne me plairait pas."
    if j15_vote_shared_provisions:
        "Il reste quatre petits paquets. Iris et moi en avons ouvert un chacun hier soir."
    else:
        "Il y en a six. Hier, j'ai dit à Iris que je voulais les garder pour plus tard ; je n'y ai pas touché."
    "J'en prends un, par réflexe, puis le remets avec les autres. Si Nyra m'attend pour faire l'inventaire, autant savoir ce qu'il reste avant de décider quoi en faire."
    $ current_scene_active = "_DEV16_STOCKAGE"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ free_time_active = False
    $ exploration_libre_active = False
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_devoures_j16_exit_room
    call CORRIDOR_NAVIGATION("dortoir") from _call_devoures_j16_nav_stockage
    $ current_scene_active = None
    # Durée estimée : environ 1 minute, hors trajet et messagerie.

    scene bg_devoures_stockage at adaptive_fullscreen with dissolve
    play devoures_ambience "audio/sfx_clim.mp3" loop volume .10 fadein .5
    $ showGroup([("nyra", "raison", .27), ("noam", "fatigue", .69)], instant=True)
    "Nyra a sorti plusieurs bacs des étagères. Elle est en train de déplacer le dernier quand j'arrive."
    nyra raison "Ah, parfait. Pose-le à terre, celui-là. Je n'arrive pas à voir l'étiquette."
    noam surpris "Salut... t'as commencé à quelle heure ?"
    nyra fatigue "Hier soir. Je suis revenue ce matin parce que les chiffres ne collaient déjà pas. Et j'aimerais que tu comptes sans regarder mon relevé."
    noam reflexion "Tout ce qui reste dans les bacs ? Même ceux qui sont ouverts ?"
    nyra raison "Oui. S'il reste quelque chose dans un emballage, montre-le-moi. Ne te fie pas à leur poids, il y a du matériel au fond de certains."
    "Je tire un bac vers moi. Il résiste. Je le soulève et quelque chose glisse contre la paroi."
    play sound "audio/sfx_metal_clank.mp3" volume .24
    "Une grille de métal. Elle recouvre le fond vide."
    noam inquiet "Ah, merde. J'ai cru qu'il y avait encore des trucs dedans."
    nyra raison "Il y en a un autre juste en dessous."
    "Je l'ouvre. Des sachets individuels, enfin. Je les sors par poignées pour les aligner au sol."
    noam reflexion "Six, sept... Attends, je recompte."
    noam inquiet "Douze."
    stop music fadeout .35
    $ close_up("nyra", t=.10)
    pause .50
    nyra inquiet "C'est ce que j'avais."
    noam raison "Non, attends, la caisse à droite ? Celle qui était sur la palette ?"
    nyra raison "Vide. J'ai regardé trois fois."
    $ release_cam(t=.0)
    noam inquiet "Mais on a reçu de quoi tenir jusqu'au vingt-et-un. On n'est que le seize !"
    nyra raison "Je sais. Goumi, répète-moi les quantités de la dernière livraison, s'il te plaît."
    "La voix de Goumi nous répond depuis le module de stockage."
    goumi vide "Dernière livraison : jour quatorze. Lot réceptionné intégralement. Contenu prévu pour douze représentants jusqu'au prochain ravitaillement."
    noam reflexion "Et hier matin, avant le petit-déjeuner, il en restait combien ? Tu peux retrouver ça ?"
    goumi vide "Les retraits individuels n'ont pas fait l'objet d'un pointage complet. Le relevé actuel est très inférieur à la quantité attendue."
    nyra raison "Oui, ça je l'ai entendu hier. C'est pour ça que j'ai demandé à Elias de venir vérifier le lecteur. Je veux savoir si le relevé d'entrée est fiable."
    noam inquiet "Tu crois qu'on nous a livré moins que ce qui était marqué sur les caisses ?"
    nyra neutre "J'aimerais bien. Ce serait plus simple que de devoir retrouver tout ce qui a disparu depuis."
    noam reflexion "Elen a regardé dans la cuisine ? Il y avait des placards pleins, il y a deux jours."
    nyra raison "Elle y est retournée ce matin. Elle a même sorti les casseroles pour regarder derrière. Elle m'a envoyé des photos de placards vides."
    "Elias arrive avec un tournevis et une tasse. Il s'arrête pour en boire une gorgée."
    $ showGroup([("nyra", "raison", .20), ("elias", "surpris", .50), ("noam", "neutre", .80)], instant=True)
    elias surpris "Quoi ? C'est de l'eau. J'en avais pas assez pour faire un café."
    noam neutre "On t'a rien demandé."
    elias agace "Bah arrêtez de regarder ma tasse, alors. Il est où, le truc qui déconne ?"
    nyra raison "Le lecteur. Vérifie le lot du quatorze avant de le démonter, j'ai besoin de savoir si on a bien tout reçu."
    elias reflexion "File-moi la tablette. Non, pas cet écran-là, je veux le numéro sur la caisse. Noam, tu peux la tenir ?"
    "Il s'accroupit près du lecteur et me fait tourner l'étiquette dans tous les sens pour la mettre à la lumière."
    elias raison "C'est bien ça. Et y a pas de caisse manquante sur le journal. Regarde, un identifiant par caisse, elles sont toutes passées devant le lecteur."
    noam inquiet "Et si quelqu'un en avait emporté une après ?"
    elias reflexion "Il le sait pas. Ça bippe quand le lot arrive, pas quand vous vous servez. On aurait dû noter ce qu'on prenait chaque jour, mais enfin... On va pas revenir en arrière."
    nyra raison "Donc impossible de savoir quand ça a disparu. Est-ce qu'on peut au moins vérifier si une panne du froid aurait obligé quelqu'un à jeter de la nourriture ?"
    elias raison "Je peux regarder. Mais si t'as jeté trois caisses de bouffe, tu le dis aux autres, non ? Y aurait bien quelqu'un qui aurait vu passer les sacs."
    noam inquiet "Ça fait quand même énormément de nourriture... On aurait remarqué si tous les autres mangeaient deux fois plus que nous."
    elias agace "Bah j'en sais rien, Noam. On a peut-être déplacé des caisses, y a peut-être un truc qu'on n'a pas vu. Ça me fait pas plaisir non plus, hein."
    nyra raison "On va arrêter de faire des suppositions. Elias, montre-lui ton écran, il pourra noter ce que tu viens de nous expliquer."
    menu:
        "Demander à Elias de montrer le contrôle du lot.":
            noam reflexion "Attends, si une seule caisse avait manqué à l'arrivée, tu l'aurais vu comment ?"
            elias raison "Tiens, regarde. Cette ligne-là aurait été orange au lieu de grise. Et ça, c'est une caisse réceptionnée. Je peux te le montrer dix fois, ça donnera pareil."
            noam neutre "D'accord. Je prends une photo du relevé."
        "Aider Elias à remettre le lecteur en place.":
            "Je tends la tablette à Nyra et ramasse les deux vis qu'Elias a posées par terre."
            elias raison "La courte. Non, l'autre. Attends, je les ai mélangées moi-même..."
            noam sourire "Je te les laisse toutes les deux, va."
    "Elias referme le lecteur, puis le teste avec une des étiquettes. Le bip retentit normalement."
    nyra raison "Très bien. On conserve les douze sachets et on donne un à chacun. Pas de service en libre accès."
    elias inquiet "Et demain ?"
    nyra raison "Demain, je ne sais pas. On a encore toute la journée pour demander aux autres s'ils savent quelque chose."
    noam reflexion "Si on leur dit qu'il n'y a que douze portions, ils vont tous arriver ici en même temps."
    nyra raison "Alors on les appelle à la cafétéria. Je vais demander à Elen de préparer la table. Aide-moi à prendre ce bac."
    menu:
        "Parler à Nyra du sac dans ta chambre.":
            $ devoures_reported_provisions = True
            noam inquiet "Attends... J'ai un sac dans ma chambre. Quelqu'un l'a posé devant ma porte hier, avec des petits paquets dedans. J'en ai gardé pour plus tard."
            nyra reflexion "Tu sais d'où ils viennent ?"
            noam raison "Non. Mais je préfère te le dire maintenant."
            nyra raison "D'accord. Je ne vais pas faire circuler ton nom avec le relevé. On ne sait même pas si ça vient de ces caisses. Si tu trouves le nom de la personne, préviens-moi."
            elias neutre "C'est pas des caisses entières, ton truc ?"
            noam inquiet "Non, c'est un petit sac. Ça tiendrait dans ma poche."
        "Attendre de savoir d'où vient le sac.":
            "Je pense au sac dans ma chambre. Si je leur en parle maintenant, j'ai peur qu'ils me demandent de l'ouvrir devant tout le monde."
            noam raison "D'accord. On apporte les sachets."
    elias reflexion "Je vais regarder les températures avant de vous rejoindre. Gardez-moi le mien, s'il vous plaît."
    nyra raison "Évidemment. Et préviens-moi si tu vois quelque chose, même si tu trouves ça con."
    "Nyra envoie le message au groupe. Je prends le bac ; il est si léger que je n'ai même pas besoin de le tenir à deux mains."
    $ hideGroup()
    $ current_period = "Après-midi"
    stop devoures_ambience fadeout .4
    $ current_scene_active = "_DEV16_CAFETERIA"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_sas") from _call_devoures_j16_exit_stockage
    call CORRIDOR_NAVIGATION("sas") from _call_devoures_j16_nav_cafeteria
    $ current_scene_active = None
    # Durée estimée : environ 2m30, hors trajet.

    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("nyra","raison",.04),("ryn","agace",.15),("elen","inquiet",.27),("sael","neutre",.40),("tomas","reflexion",.52),("noam","neutre",.64),("mara","agace",.76),("julian","neutre",.88),("kael","neutre",.98)], instant=True)
    "Plusieurs représentants ont déjà rejoint Elen. Tomas a amené une pile de feuilles et Julian s'est installé au milieu de la table, là où l'on pose d'habitude le plat principal."
    elen joie "Vous en avez trouvé ! Je commençais à me demander si vous alliez revenir..."
    nyra raison "C'est tout, Elen. Douze sachets. Il n'y aura pas de deuxième service."
    elen inquiet "Ah... Attends, je croyais que c'était juste ce qu'on allait manger à midi."
    ryn colere "Comment ça, tout ?!"
    nyra raison "Le reste du stockage est vide. Noam et moi avons compté séparément, et Elias a vérifié la réception. Le prochain ravitaillement est toujours prévu le vingt-et-un."
    call reactions([("elen", "inquiet"), ("ryn", "colere"), ("tomas", "peur")]) from _call_devoures_j16_reactions
    ryn colere "Mais c'est pas possible, putain ! On mange quoi demain ?"
    tomas reflexion "E-est-ce que vous avez vérifié s'il y avait une réserve pour les urgences ? Pas les caisses, je veux dire, un autre endroit..."
    noam raison "On a regardé au stockage et Elen a fouillé la cuisine. Si quelqu'un sait où il pourrait en rester, on veut bien savoir."
    julian agace "Et Kami ? Depuis quand est-ce qu'elle considère qu'il est facultatif de nourrir ses invités ?"
    mara agace "Depuis qu'on a accepté de monter dans sa putain de station, peut-être. Tu veux lui demander poliment ?"
    julian determine "Oui, figure-toi ! Goumi, je souhaite déposer une réclamation concernant la restauration."
    goumi vide "Précisez le motif de la réclamation."
    julian agace "Il n'y a plus rien à manger avant cinq jours."
    goumi vide "Aucun repas supplémentaire n'est actuellement programmé."
    julian surpris "Ce n'était pas une question."
    mara sourire "Elle est magnifique, ta grève de la faim administrative."
    elen inquiet "Julian, laisse, s'il te plaît. Je vais écrire les noms sur les paquets. Nyra, j'en fais un par personne ? Même si les autres viennent pas tout de suite ?"
    nyra raison "Oui. Il y en a aussi pour Iris, Lysa et Elias. Pose-les sur le côté, qu'on ne les ouvre pas par erreur."
    "Ryn prend un sachet, en regarde le dos et le remet dans le bac."
    ryn agace "Tu vas me dire que c'est avec ça que je dois tenir cinq jours ?"
    sael raison "Elle te dit qu'il y en a un pour toi aujourd'hui. Personne n'a dit que c'était suffisant."
    ryn colere "Non, mais on va pas rester les bras croisés à attendre que les caisses repopent ! On devrait commencer par demander à tout le monde ce qu'ils ont pris depuis hier."
    kael raison "Et si quelqu'un se rappelle pas exactement de ce qu'il a mangé, tu vas faire quoi ?"
    ryn agace "Bah je vais lui demander, Kael, je vais pas le pendre !"
    tomas hesitation "Il manque des informations. On peut... on peut peut-être juste faire la liste des repas préparés, sans demander aux gens combien de portions ils ont prises..."
    ryn colere "On en a rien à foutre de ta liste !"
    call cutin("sael") from _call_devoures_j16_ryn_distribution
    sael colere "ARRÊTE ! Il essaie de t'aider. Tu crois être le seul à avoir déjà manqué de nourriture ?"
    pause .4
    ryn agace "J'ai pas dit ça."
    nyra raison "Ryn, on ne va pas fouiller les chambres sur un soupçon. Par contre, si quelqu'un a des provisions ou a déplacé des cartons, qu'il vienne m'en parler. Je préfère qu'on puisse régler ça sans public."
    mara raison "Et si personne vient ?"
    nyra fatigue "Alors on cherchera autrement. Je ne vais pas inventer une réponse pour te rassurer."
    "Elen se penche au-dessus de la table avec son feutre. Elle pousse un sachet vers Ryn."
    elen inquiet "Je mets ton nom ici, d'accord ?"
    ryn agace "Ouais... Non, attends. Mets-le bien. J'ai pas envie que demain quelqu'un dise que j'en ai pris deux."
    "Elle écrit son prénom. Sael lui tend le suivant pour l'aider."
    noam reflexion "On a au moins de l'eau et les équipements fonctionnent. On pourrait vérifier les équipements aussi, ce soir, histoire de savoir sur quoi on peut compter."
    kael raison "Je demanderai à Elias. Il voulait que je le laisse tranquille aujourd'hui, mais je pense qu'il fera une exception."
    julian reflexion "On ne va quand même pas simplement accepter le silence de Kami. Je vais lui écrire, cette fois avec nos noms."
    mara agace "Pas le mien. Si tu veux faire une déclaration, fais-la en ton nom."
    julian surpris "Mais je viens de demander l'avis de la salle !"
    mara raison "Et je viens de te le donner."
    "Je prends mon sachet. Je ne comprends pas ce que contient le petit dessin imprimé sur l'emballage, mais je l'ouvre avant même de m'asseoir."
    sael neutre "Attends, il y a une encoche ? J'arrive pas à ouvrir le mien."
    noam neutre "Passe-le-moi."
    "Je lui ouvre le paquet et le lui rends. Quand je regarde le mien, je me rends compte que je l'ai déjà terminé."
    $ wide_shot(t=.0)
    "Tomas tente de noter les témoignages pendant que Nyra lui répète que les quantités ne sont pas contestées. Julian a fini par s'éloigner pour rédiger son message. Personne ne lui demande de le lire à voix haute."
    "Mara, Kael, Ryn et Sael quittent peu à peu la table. Nyra repart vérifier les placards avec Tomas et Julian."
    $ showGroup([("elen","inquiet",.30),("noam","neutre",.70)], instant=True)
    elen inquiet "Noam... t'as vu Iris aujourd'hui ? Son paquet est toujours là. Elle a dit qu'elle passerait tout à l'heure, mais ça fait un moment."
    noam reflexion "Non, je l'ai pas vue depuis hier. Je peux lui envoyer un message."
    elen neutre "Si elle le prend pas, je vais lui apporter. Je voudrais pas que quelqu'un se serve en pensant que c'est celui de personne."
    noam neutre "Il y a son nom dessus, mais ouais, garde-le avec toi. Dis-lui de passer me voir si elle a besoin d'un coup de main."
    elen inquiet "J'espère qu'on a vraiment juste oublié un endroit. J'avais fait des menus pour les prochains jours, tu sais... Pff, laisse tomber."
    noam reflexion "On va continuer à chercher. Je te dirai si je trouve quelque chose."
    "Elen récupère le paquet d'Iris et l'emporte avec elle."
    $ hideGroup()
    "Je reste un moment avec ma tablette, à revoir la photo du lot. Les chiffres ne changent évidemment pas. Je me décide à rentrer quand Julian annonce qu'il a envoyé sa réclamation."
    $ current_period = "Soir"
    $ current_scene_active = "_DEV16_CHAMBRE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_devoures_j16_exit_cafe
    call CORRIDOR_NAVIGATION("cafeteria") from _call_devoures_j16_nav_chambre
    $ current_scene_active = None
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_devoures_j16_enter_chambre
    # Durée estimée : environ 3 minutes, hors trajet.

    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout 1.0
    play sound "audio/sfx_knock.mp3"
    "J'ai à peine posé ma tablette qu'on frappe à la porte. Je vais l'ouvrir."
    call PLAY_DOOR_OPEN(renpy.displayable("bg_chambre")) from _call_devoures_j16_iris_door
    scene bg_chambre at adaptive_fullscreen
    "C'est Iris. Elle a une bouteille d'eau et sa portion encore fermée."
    $ showGroup([("iris", "fatigue", .32), ("noam", "neutre", .69)], instant=True)
    iris fatigue "T'es encore sur les chiffres de Nyra ? Elle m'a envoyé un tableau vide. J'ai cru que mon fichier s'était mal téléchargé."
    noam reflexion "Le relevé des caisses est bon. On a surtout aucun moyen de savoir ce qui est parti depuis. Elias a regardé avec nous."
    iris agace "Mouais. Et la réclamation de Julian, elle a donné quoi ? Il nous l'a envoyée en PDF, le con."
    noam sourire "Il a même mis un en-tête."
    iris sourire "Il lui manque juste le tampon. Bon, je peux m'asseoir deux minutes ?"
    noam surpris "Bien sûr. Attends, t'as toujours pas mangé ? Elen s'inquiétait pour toi."
    iris fatigue "J'allais manger. J'ai pas trop faim, là."
    "Elle boit. Le bouchon lui échappe et roule sous le bureau ; elle ne se penche pas pour le ramasser."
    $ close_up("iris", t=.10)
    pause .5
    noam inquiet "Hé, ça va ?"
    iris agace "J'ai mal au ventre, c'est tout. Depuis ce matin. Arrête de me fixer, ça va pas m'aider."
    $ release_cam(t=.0)
    if j15_vote_shared_provisions:
        noam inquiet "Tu penses que c'est les paquets qu'on a mangés hier ?"
        iris reflexion "Toi, t'as mal ? Non ? Alors peut-être, mais j'en sais rien. C'est pas forcément ça."
    else:
        noam inquiet "T'as mangé quoi après être partie hier ?"
        iris fatigue "Je suis passée à la cafétéria. Je saurais même plus te dire ce que j'ai pris."
    noam raison "Tu veux que je te laisse un verre ?"
    iris fatigue "Oui. Merci."
    "Je lui apporte de l'eau, puis récupère le bouchon sous le bureau. En me relevant, je vois qu'elle a ouvert le fichier de Nyra."
    iris neutre "Regarde la colonne là, « moteurs ». Elle a dû reprendre un formulaire de stock de matériel."
    noam sourire "Elle a peut-être prévu qu'on en mange un."
    iris sourire "Vas-y. Tu me diras si ça fait moins mal au ventre que le reste."
    "Je m'assieds à côté d'elle. Sur sa tablette, derrière le relevé, je reconnais le document qu'elle m'avait montré hier."
    noam reflexion "C'était pour tes enfants, ça ? Les sujets de débat ?"
    iris neutre "Ouais. La dernière fois, ils devaient défendre une idée puis son contraire. J'en ai un qui a soutenu qu'il fallait cacher la lune pour qu'il puisse dormir. Il avait un dessin et tout."
    noam sourire "Juliette aurait été complètement de son côté."
    iris sourire "Tu lui fermes mal les rideaux ?"
    noam agace "Mais non. Il y a toujours un espace entre les deux, j'ai changé les rideaux deux fois."
    iris rire "Une pince, Noam. Tu mets une pince à linge dessus."
    noam surpris "Ah... Bah oui, en fait."
    "Elle rit, puis s'interrompt brusquement. Elle repose le verre, les deux mains autour de son ventre."
    $ close_up("noam", t=.0)
    noam inquiet "Iris, sérieusement. On peut faire un tour à l'infirmerie, je viens avec toi."
    iris fatigue "Non, je vais me coucher. Si demain c'est toujours pareil, j'irai demander de l'aide. Là j'ai juste besoin que ça se calme un peu."
    noam raison "Tu m'écris si ça empire, d'accord ? Même si c'est au milieu de la nuit."
    iris neutre "Ouais. Et merci pour l'eau."
    "Elle replie le paquet sans l'ouvrir et le reprend. Je la raccompagne jusqu'à la porte."
    $ hideGroup()
    $ current_period = "Nuit"
    "J'attends d'entendre sa porte se refermer avant d'éteindre. En rangeant ma tablette, j'aperçois le sac dans le tiroir."
    "Je le pousse un peu plus loin, derrière mes affaires. Demain, la cafétéria sera toujours vide."
    call devoures_day_end(16) from _call_devoures_day_end_j16
    jump devoures_j17
    # Durée estimée : environ 2 minutes. Total estimé : 7 à 9 minutes, selon lecture, choix et déplacements.
