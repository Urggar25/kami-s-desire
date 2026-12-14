# JOUR 29 — LE PRIX D'UNE PLACE
# Route secrète / choix Julian du J28. Nuit du 28 au 29, puis matin, après-midi et soir.
# Noam reste l'original ; ses interlocuteurs du laboratoire le prennent pour son double.
# La création du double de Julian ne restaure pas l'original.
define zero_j29 = Character("Noam ?", color="#bdc9e8", image="dg_noam")
define zero_nyra_j29 = Character("Nyra ?", color="#bdc9e8", image="nyra")
default j29_julian_original_dead = False
default j29_julian_double_awake = False
default j29_zero_offer_heard = False
default j29_julian_syringe_choice = None
default j29_julian_syringe_qte_success = False
default j29_julian_syringe_swapped = False

label _29_0_1_1_0_0_1_1_REVEIL:
    $ current_day = 29
    $ day_id = 29
    $ current_period = "Nuit"
    $ cafeteria_food_level = "null"
    $ j29_julian_original_dead = False
    $ j29_julian_double_awake = False
    $ j29_zero_offer_heard = False
    $ j29_julian_syringe_choice = None
    $ j29_julian_syringe_qte_success = False
    $ j29_julian_syringe_swapped = False
    scene bg_laboratoire at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 1.0 fadeout 0.7 volume 1.0 if_changed
    "Je regarde encore ma tablette. Iris a dit oui à mon double. J'ai essayé de lui répondre au moins quatre fois, mais j'ai tout effacé."
    "Je la pose sur la banquette. Un bruit me fait lever la tête. La grille du laboratoire vient de s'ouvrir."
    $ showGroup([("mara", "fatigue", 0.18), ("sael", "mefiant", 0.43), ("noam", "inquiet", 0.79)])
    mara fatigue "Ah, t'es encore debout ? Tant mieux, on te cherchait."
    noam reflexion "Pourquoi ? Il est quelle heure ?"
    mara neutre "Presque minuit. Tu viens ? Kael veut qu'on se retrouve."
    noam inquiet "Maintenant ?"
    sael raison "Oui. Il faut qu'on parle de Julian."
    "Je remets aussitôt la tablette dans ma poche."
    noam hesitation "Quoi, Julian ? On devait pas attendre demain ?"
    mara agace "Demain, c'est le départ. Il nous reste même pas une journée entière, Noam. Tu veux qu'on fasse ça quand ?"
    noam inquiet "Vous avez trouvé ses affaires ?"
    sael neutre "Nyra s'en charge. Viens, on t'explique."
    $ hideGroup()
    "Je les suis jusqu'à la table. Elias est déjà là, penché sur les pièces qu'on a ramenées. Kael parle avec Nyra devant le terminal."
    $ showGroup([("kael", "calme", 0.12), ("elias", "fatigue", 0.35), ("nyra", "neutre", 0.59), ("noam", "inquiet", 0.84)])
    kael calme "Bon. On fait deux équipes. Elias, Nyra et moi, on reste ici pour préparer la fabrication."
    elias fatigue "Et avant qu'on me demande : non, ça sera pas prêt dans dix minutes. J'ai encore tout un tas de vérifications à faire."
    nyra raison "D'accord, Elias. Termine tes vérifications. Je m'occupe de retrouver l'objet personnel."
    elias agace "Oui, je sais ce qu'il me reste, merci."
    noam reflexion "Et nous ?"
    kael neutre "Toi, Mara et Sael, vous vous occupez de Julian."
    noam surpris "Comment ça, on s'en occupe ?"
    kael reflexion "Le départ approche. On a moins d'une journée pour tout préparer et réagir si quelque chose tourne mal."
    noam inquiet "Je pensais que vous vouliez juste fabriquer son double d'abord."
    nyra raison "Noam, il faudra quand même résoudre le problème de l'original. On ne pourra pas les laisser se retrouver face à face."
    noam colere "Attends, mais vous avez dit hier qu'on préparerait le plan ! Pas qu'on irait le tuer cette nuit !"
    kael calme "Noam, baisse d'un ton."
    noam colere "Je sais qu'on a pas le temps ! Mais Julian a rien fait, il était encore avec tout le monde à la cafétéria !"
    elias fatigue "Hé, crie pas, putain. On est juste derrière les conduits."
    nyra reflexion "On en a discuté pendant que tu dormais. J'aurais dû venir te chercher."
    noam colere "Vous avez décidé sans moi ?"
    kael raison "On s'est organisés. On voulait te prévenir avant de bouger."
    noam agace "Ah, merci ! Sympa de me prévenir."
    "Kael regarde Elias, puis Nyra. Il a compris que je ne suis pas prêt à laisser passer ça."
    kael calme "Tu peux ne pas y aller. Personne va te forcer à tenir Julian."
    noam inquiet "Mais Mara et Sael vont quand même y aller ?"
    kael neutre "Oui."
    noam colere "Donc ça change rien !"
    elias fatigue "Noam, je suis pas plus ravi que toi, mais on a plus de temps."
    noam raison "Mais il pourrait juste rester ici, non ? Il prendrait pas la navette, il ferait de mal à personne !"
    nyra raison "Et si Kami le retrouve ici après notre départ ? On n'a aucun moyen de savoir ce qu'elle fera à ce moment-là."
    noam hesitation "J'en sais rien, mais..."
    kael calme "On n'a pas une solution pour tout. Là, il faut qu'on avance."
    "Je regarde leurs visages. Aucun n'a l'air heureux de ce qu'on prépare. Aucun n'a l'air décidé à arrêter non plus."
    noam fatigue "D'accord... J'y vais avec elles."
    kael surpris "T'es sûr ?"
    noam raison "Oui. Je veux être là."
    kael neutre "Comme tu veux. Mais écoute Sael si elle te demande quelque chose."
    $ hideGroup()
    # Durée estimée du bloc : 3 min.

label _29_0_1_1_0_0_1_1_PREPARATION:
    scene bg_laboratoire at adaptive_fullscreen with dissolve
    "Sael étale son matériel sur une table libre. Mara ferme la grille et vérifie que personne ne se trouve dans le couloir."
    $ showGroup([("sael", "reflexion", 0.21), ("mara", "neutre", 0.48), ("noam", "inquiet", 0.80)])
    sael raison "Il faut que ça se passe sans bruit. C'est le seul point sur lequel tout le monde est d'accord."
    mara neutre "Et sans qu'on se retrouve avec quelqu'un qui hurle dans les dortoirs, tant qu'à faire."
    noam inquiet "Tu comptes faire quoi, exactement ?"
    "Sael sort un torchon plié, un petit flacon et une seringue contenant un liquide transparent."
    noam surpris "C'est quoi, ça ?"
    sael neutre "Un produit anesthésiant, et autre chose pour l'empêcher de se débattre."
    noam peur "La seringue ?"
    sael raison "Du curare. Avec l'anesthésiant, il ne sentira rien. Je suis sûre qu'il n'aura pas mal."
    mara reflexion "Mais il sera endormi avant, non ?"
    sael raison "Il dormira déjà... C'est horrible, je sais. Mais au moins, il ne sentira rien."
    noam inquiet "Alors pourquoi tu prépares ça ?"
    sael raison "Parce que je préfère qu'il ne souffre pas, plutôt que de laisser quelqu'un lui tomber dessus avec un couteau. C'est pas que ça me fait plaisir, Noam."
    mara agace "Bon, c'est bon, j'ai compris. Tu crois que je suis contente ?"
    sael neutre "Non. Je veux juste qu'on sache ce qu'on fait."
    noam colere "Mais vous parlez de tuer Julian ! C'est pas un colis qu'on doit déplacer !"
    mara colere "Tu vas me le répéter combien de fois ? On a tous compris !"
    noam colere "Bah j'ai pas l'impression !"
    mara agace "C'est toi qui l'as choisi hier !"
    noam peur "J'ai choisi Julian parce que je voulais pas qu'on s'en prenne à Iris ! Je pensais qu'on aurait encore le temps de réfléchir !"
    mara fatigue "Eh ben non. On l'a plus, ce temps-là."
    "Mara appelle Sael pour lui montrer une grille qui ferme mal. Toutes les deux s'éloignent en laissant le matériel sur la table."
    mara neutre "Sael, viens voir deux secondes !"
    sael fatigue "J'arrive !"
    "Je reste seul devant la table. Personne me regarde."
    think "Je peux peut-être empêcher ça... Mais si elles me surprennent, ma couverture est foutue."
    $ hideGroup()
    $ kd_ending_checkpoint("j29_syringe")
    menu (screen="critical_choice", noam_expr="hesitation", cc_targets={"Ne rien faire":{"label":"_29_0_1_1_0_0_1_1_SERINGUE_NE_RIEN_FAIRE"},"Remplacer le curare par de l'eau":{"label":"_29_0_1_1_0_0_1_1_SERINGUE_SABOTER"}}):
        "ESSAYER DE SAUVER JULIAN ?"
        "Ne rien faire":
            $ j29_julian_syringe_choice = "leave"
            jump _29_0_1_1_0_0_1_1_SERINGUE_NE_RIEN_FAIRE
        "Remplacer le curare par de l'eau":
            $ j29_julian_syringe_choice = "water"
            jump _29_0_1_1_0_0_1_1_SERINGUE_SABOTER

label _29_0_1_1_0_0_1_1_SERINGUE_NE_RIEN_FAIRE:
    "Je fixe la seringue, puis je détourne les yeux. Si elles reviennent maintenant, elles vont comprendre."
    jump _29_0_1_1_0_0_1_1_APRES_SERINGUE

label _29_0_1_1_0_0_1_1_SERINGUE_SABOTER:
    "J'essaie de remplacer discrètement la préparation dangereuse par de l'eau, sans laisser le temps aux autres de me surprendre."
    # QTE abstrait de tracés : aucune manipulation réelle détaillée.
    call screen trace_qte(path_type="curve_left", time_limit=2.4, wait_time=0.25, tolerance=65, max_errors=3, anchor_x=960, anchor_y=540)
    $ j29_julian_syringe_qte_success = bool(_return.get("success", False))
    if j29_julian_syringe_qte_success:
        call screen trace_qte(path_type="s_curve", time_limit=2.5, wait_time=0.25, tolerance=65, max_errors=3, anchor_x=960, anchor_y=540)
        $ j29_julian_syringe_qte_success = bool(_return.get("success", False))
    if j29_julian_syringe_qte_success:
        call screen trace_qte(path_type="vertical_down", time_limit=2.2, wait_time=0.25, tolerance=65, max_errors=3, anchor_x=960, anchor_y=540)
        $ j29_julian_syringe_qte_success = bool(_return.get("success", False))
    $ j29_julian_syringe_swapped = j29_julian_syringe_qte_success
    if j29_julian_syringe_swapped:
        $ unlock_succes("succes062")
    if j29_julian_syringe_swapped:
        "Je finis juste avant d'entendre leurs pas. Je retire les mains et m'écarte de la table."
        think "Putain... J'espère que ça a marché."
    else:
        "J'entends les filles revenir beaucoup trop tôt. Je m'écarte avant d'avoir terminé."
        think "Merde. C'est raté."
    jump _29_0_1_1_0_0_1_1_APRES_SERINGUE

label _29_0_1_1_0_0_1_1_APRES_SERINGUE:
    $ showGroup([("sael", "reflexion", 0.21), ("mara", "neutre", 0.48), ("noam", "inquiet", 0.80)])
    "Sael revient chercher son matériel. Je regarde ailleurs."
    "Sael referme sa trousse et nous regarde."
    sael raison "Noam, si tu viens, tu fais ce que je te dis. Je veux pas que ça parte en bagarre dans sa chambre."
    noam inquiet "Je veux pas qu'il meure."
    sael fatigue "Moi non plus, j'ai pas envie de faire ça."
    noam colere "Mais tu vas le faire !"
    sael raison "Oui."
    "Elle ne cherche pas à se justifier davantage. Ça m'énerve presque plus que si elle s'était mise à crier."
    mara neutre "Bon. On y va ou on passe encore une heure ici ?"
    noam reflexion "Il dort où, Julian, cette nuit ?"
    mara raison "Dans sa chambre. Il a dit à Elen qu'il était crevé après le dîner."
    sael mefiant "Et il est seul ?"
    mara neutre "J'ai vérifié. Elen est retournée dans son dortoir."
    noam peur "Vous l'avez surveillé depuis tout à l'heure ?"
    mara agace "Bah oui. Tu voulais qu'on se pointe sans savoir s'il est là ?"
    sael neutre "On passe par les conduits. On n'ouvre pas sa porte depuis le couloir."
    "Je connais déjà le réseau : Elias a condamné les accès aux chambres des filles, mais les grilles des garçons sont encore ouvertes."
    noam inquiet "Sa grille est toujours accessible, alors ?"
    mara neutre "Oui, comme celles des autres garçons. C'est par là qu'on passera."
    sael raison "Alors on y va. Et pas un mot dans les couloirs."
    "Pendant que Mara récupère sa lampe, je sors discrètement ma tablette et ouvre la messagerie."
    think "S'il est encore réveillé, il peut au moins se barrer."
    call messenger_play("julian", "julian", [("noam", "Julian, réveille-toi. C'est sérieux. Ne reste pas dans ta chambre."), ("noam", "Réponds-moi, putain.")], objective_text="Prévenir Julian") from _call_messenger_play_8
    "J'attends quelques secondes. Aucun message en retour. Mara me fait signe d'avancer."
    think "Allez, Julian... regarde ta tablette."
    $ hideGroup()
    scene bg_conduit_reseau at adaptive_fullscreen with dissolve
    $ flashlight_on(0)
    "Mara avance la première. Sael suit avec sa trousse, et je rampe derrière elles."
    "Au bout de quelques mètres, Mara s'arrête pour dégager son pied d'un câble."
    mara agace "Putain, je déteste ces trucs."
    sael mefiant "Moins fort."
    mara neutre "Oui, maman."
    noam inquiet "On pourrait encore faire demi-tour."
    mara fatigue "Noam..."
    noam raison "Je dis juste qu'on peut."
    sael raison "Je sais."
    "Elles continuent. Moi aussi, parce que je veux encore croire que je vais réussir à les arrêter."
    $ flashlight_off()
    # Durée estimée du bloc : 3 min.

label _29_0_1_1_0_0_1_1_JULIAN:
    scene bg_conduit_reseau at adaptive_fullscreen with dissolve
    $ flashlight_on(0)
    "On arrive devant une grille. De l'autre côté, il y a une chambre plongée dans le noir."
    "Je distingue Julian sur son lit. Il dort sur le côté, un bras sorti de sa couverture."
    mara neutre "C'est bon. Il dort."
    sael mefiant "Attends. Je vérifie qu'on n'entend personne."
    "Je voudrais lui dire de se réveiller et de courir, et qu'on oublie tout ça."
    think "Je lui ai écrit avant de partir du labo. Rien. Il dort sûrement, la tablette posée quelque part hors de portée."
    noam inquiet "Sael..."
    sael fatigue "Quoi ?"
    "Je pourrais essayer de le réveiller, lui expliquer ce qui se passe, lui demander de nous suivre. Mais il me faudrait aussi expliquer pourquoi je vis avec les doubles, et ma couverture ne tiendrait pas deux minutes."
    noam inquiet "On peut encore faire demi-tour."
    mara fatigue "Noam, on a déjà eu cette discussion. Il reste presque plus de temps."
    noam fatigue "Ouais. Je sais."
    sael mefiant "Stop. Pas ici."
    "Mara ouvre discrètement la grille. Je me retrouve à l'intérieur sans avoir le temps de trouver une nouvelle excuse."
    $ flashlight_off()
    scene bg_chambre at adaptive_fullscreen with dissolve
    $ showGroup([("sael", "mefiant", 0.18), ("mara", "inquiet", 0.47), ("noam", "peur", 0.83)])
    "Julian respire profondément. Il a laissé un livre ouvert sur le bord de son lit."
    "Sael avance. Mara reste près de la grille."
    noam inquiet "Attends."
    sael mefiant "Noam, pas maintenant."
    noam inquiet "Tu es sûre qu'il dort ?"
    sael mefiant "Oui. Laisse-moi travailler."
    "Je voudrais lui dire de se réveiller et de courir, mais Mara et Sael sont là. Si je l'avertis, elles comprendront aussitôt que je suis l'original, pas leur complice."
    "Sael me fait signe de rester près de la grille et s'approche du lit."
    "Je la regarde sortir le torchon. Julian bouge un peu dans son sommeil."
    noam peur "Sael, non."
    "Je m'avance et lui attrape le poignet."
    sael colere "Lâche-moi."
    noam colere "Arrête. S'il te plaît, arrête."
    mara inquiet "Noam, putain, lâche-la !"
    noam raison "Arrête, merde ! C'est Julian, pas un appareil que vous pouvez débrancher !"
    sael fatigue "Je sais."
    noam colere "Alors pourquoi tu fais ça ?!"
    "Julian remue dans son lit. Il ouvre les yeux à moitié."
    julian fatigue "Hein... ?"
    "Je lâche Sael. Julian essaie de se redresser."
    julian surpris "Noam ? Qu'est-ce que tu fais là ?"
    noam peur "Julian..."
    julian fatigue "C'est quoi, cette heure ? Il se passe un truc ?"
    "Son regard passe de moi à Mara, puis à Sael."
    julian inquiet "Attendez... qui est là ?"
    mara peur "Merde."
    julian inquiet "Noam, réponds-moi !"
    noam colere "Julian, bouge pas !"
    "Julian tente de reculer. Sael intervient avant qu'il puisse atteindre le bord du lit."
    scene black with vpunch
    "Je me jette vers eux, mais Mara me retient par le bras. Je me débats et je lui demande de me lâcher."
    noam peur "LÂCHE-MOI !"
    call kd_vn_reaction("noam", "peur", "#ff9c55")
    mara colere "Arrête de bouger !"
    julian peur "Qu'est-ce que vous faites ?! Noam !"
    "J'entends sa voix, puis des bruits étouffés. Sael me tourne le dos."
    "Je cherche à me dégager. Mara serre les dents. Je finis par la repousser."
    # CG de l'exécution de Julian ; conserver un décor de secours si l'asset est absent.
    if renpy.loadable("images/background/cg/bg_cg073.png"):
        $ unlock_gallery_image("bg_cg073")
        scene bg_cg073 at adaptive_fullscreen with dissolve
    else:
        scene bg_chambre at adaptive_fullscreen with dissolve
    "Sael est penchée sur Julian. La seringue est dans sa main. Elle ne me regarde pas."
    noam peur "Non, non, non..."
    "Julian ne bouge presque plus. Ses yeux restent ouverts."
    noam colere "Sael ! Fais quelque chose !"
    sael peur "Noam, recule."
    noam colere "Mais aide-le !"
    sael triste "Je peux pas."
    noam peur "Quoi ? Comment ça, tu peux pas ?!"
    "Je me penche vers Julian. Il essaie de bouger une main. Puis plus rien."
    noam peur "Julian ? Hé, Julian ! Regarde-moi !"
    "Sael m'écarte doucement. Elle vérifie son état, longtemps."
    if j29_julian_syringe_swapped:
        think "Je sais pas si ce que j'ai fait a suffi. Il bouge plus, mais je peux pas me trahir maintenant."
    mara inquiet "Sael ?"
    sael triste "C'est terminé."
    mara peur "T'es sûre ?"
    sael fatigue "Oui."
    "Je fixe Julian. Il a toujours le même visage que tout à l'heure, quand il m'a demandé pourquoi j'étais là."
    noam colere "Vous l'avez tué."
    mara fatigue "Noam..."
    noam colere "Vous l'avez tué devant moi !"
    mara colere "Arrête de crier !"
    noam colere "Tu veux que je fasse quoi, Mara ? Que je te dise bravo ?!"
    "Mara ouvre la bouche, puis détourne les yeux."
    sael triste "Il faut qu'on ramène Julian au laboratoire. Avec les autres."
    noam agace "Avec les autres ?! Vous allez vraiment parler de lui comme d'un truc qu'on range ?"
    mara fatigue "Noam, pas maintenant. Aide-nous à dégager le passage."
    noam colere "Vous voulez que je le transporte après ce que vous venez de faire ?!"
    sael raison "Alors passe devant et surveille le conduit. Mara et moi, on s'en charge."
    "Elles enveloppent le corps de Julian dans sa couverture avant de le soulever ensemble. Je dégage le passage sans me retourner."
    noam fatigue "Il m'a reconnu. Il m'a demandé ce que je faisais là."
    mara triste "Je sais."
    noam colere "Non, tu sais pas."
    mara fatigue "Si, Noam. J'étais là."
    "Je voudrais encore dire quelque chose. J'arrive pas."
    $ hideGroup()
    scene bg_conduit_reseau at adaptive_fullscreen with dissolve
    $ flashlight_on(0)
    "Sur le chemin du retour, personne ne parle. Mara et Sael progressent lentement avec le corps de Julian pendant que je dégage les passages."
    "Je garde les yeux devant moi. Je repense à la voix de Julian quand il s'est réveillé."
    $ flashlight_off()
    # Durée estimée du bloc : 4 min.

label _29_0_1_1_0_0_1_1_RETOUR_NUIT:
    scene bg_laboratoire at adaptive_fullscreen with dissolve
    play music audio.music_despair fadein 0.6 fadeout 0.7 volume 1.0 if_changed
    "On revient au laboratoire avec Julian. Mara et Sael conduisent son corps derrière une cloison, auprès des autres corps. Elias s'est assoupi sur sa chaise. Kael et Nyra attendent près de la machine."
    $ showGroup([("kael", "calme", 0.17), ("sael", "triste", 0.39), ("mara", "fatigue", 0.61), ("noam", "colere", 0.85)])
    kael inquietude "C'est fait ?"
    sael fatigue "Oui."
    noam colere "Tu peux être un peu plus précis, Kael ? Tu veux savoir s'il est mort ? Oui, il est mort !"
    kael inquietude "Noam..."
    noam colere "Il s'est réveillé. Il m'a parlé. Et elles l'ont tué pendant que j'étais juste à côté."
    mara colere "Arrête de dire ça comme si on l'avait fait pour s'amuser !"
    noam colere "J'ai pas dit que vous vous amusiez ! Ça change quoi ?!"
    nyra raison "Noam, assieds-toi un peu. Je veux bien t'écouter, mais je ne sais pas quoi te dire pour l'instant."
    noam colere "Non, Nyra ! On va pas discuter de ça demain !"
    "Elias se réveille d'un coup."
    elias fatigue "Putain... qu'est-ce qui se passe ?"
    mara fatigue "C'est bon, Elias. Julian..."
    elias inquiet "Ah. Merde."
    noam agace "C'est tout ce que t'as à dire ?"
    elias fatigue "Tu veux que je dise quoi ?!"
    noam colere "J'en sais rien ! Quelque chose !"
    "Sael pose sa trousse sur la table. Elle garde les mains dessus."
    sael triste "Laissez-le. Il a raison d'être en colère."
    mara agace "Et toi, tu vas t'y mettre aussi ?"
    sael fatigue "J'ai dit qu'il avait raison d'être en colère. J'ai pas dit qu'on pouvait revenir en arrière."
    kael calme "On arrête. On est tous crevés. Elias, tu pourras lancer le programme au matin ?"
    elias fatigue "Ouais. Si Nyra m'a rapporté ce qu'il faut."
    nyra neutre "Je l'aurai avant le matin."
    noam inquiet "Son corps, vous allez en faire quoi ?"
    "Personne ne répond immédiatement."
    sael raison "Mara et moi, on l'a mis derrière la cloison, avec les autres. Il est déjà là."
    noam colere "D'accord. Donc on le cache et après on fabrique un autre Julian, c'est ça ?"
    kael calme "C'est ce qu'on avait prévu."
    noam fatigue "Ouais. Je sais."
    "Je vais m'asseoir sur la banquette. Je crois que je pourrais dormir, mais chaque fois que je ferme les yeux, je revois Julian me regarder."
    $ j29_julian_original_dead = not j29_julian_syringe_swapped
    $ hideGroup()
    scene black with dissolve
    pause 0.6
    # Durée estimée du bloc : 2 min.

label _29_0_1_1_0_0_1_1_MATIN:
    $ current_period = "Matin"
    scene bg_laboratoire at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein 0.8 fadeout 0.7 volume 1.0 if_changed
    "Quand je relève la tête, il fait jour. Je me suis assoupi assis, sans même enlever mes chaussures."
    "Mara parle avec Elias devant la machine. Sael n'est plus là."
    $ showGroup([("mara", "fatigue", 0.20), ("elias", "reflechit", 0.46), ("noam", "fatigue", 0.80)])
    elias fatigue "Non, cette pièce-là va à gauche. Si tu la branches de l'autre côté, ça va juste me faire recommencer."
    mara agace "Bah tu me l'as donnée sans rien me dire !"
    elias fatigue "Parce que je pensais que tu savais lire les marques."
    mara neutre "Et moi je pensais que tu savais dire gauche et droite."
    "Elias me voit et pose son outil."
    elias neutre "Hé. T'as dormi un peu ?"
    noam fatigue "Je sais pas."
    mara fatigue "Sael est partie se reposer un peu. Elle reviendra pour la création."
    noam inquiet "Elle est partie comme ça ?"
    mara reflexion "Tu voulais qu'elle reste assise devant la machine à attendre ?"
    noam agace "Des choses à vérifier ?"
    mara fatigue "Noam, j'ai pas envie de repartir là-dessus maintenant."
    noam raison "Et moi j'ai pas envie qu'on fasse comme si rien s'était passé."
    elias fatigue "Personne fait comme si rien s'était passé."
    noam colere "Vous êtes en train de vous engueuler parce que Mara a mal branché un câble !"
    mara colere "Parce que si on le monte mal, tout ce qu'on a fait aura servi à rien !"
    noam peur "Tu parles de Julian ?"
    mara fatigue "Ouais, je parle de Julian !"
    "Elle se passe une main sur les yeux."
    mara triste "J'ai pas dormi. J'arrête pas de repenser à sa tête. Mais là, Elias a besoin que je l'aide et j'essaie juste de faire un truc utile."
    noam fatigue "..."
    elias neutre "On va y arriver. Enfin... normalement."
    noam reflexion "Et Nyra ?"
    elias raison "Nyra est passée par les conduits. Les grilles des chambres des garçons sont toujours accessibles."
    noam inquiet "Donc elle est retournée dans la chambre de Julian ?"
    mara neutre "Oui. Elle a pas besoin de passer par la porte."
    noam colere "Même mort, vous pouvez pas lui foutre la paix."
    elias fatigue "Noam, je te comprends, mais..."
    noam colere "Non, arrête. J'ai pas envie d'entendre un 'mais'."
    "Elias acquiesce. Pour une fois, il ne trouve rien à répondre."
    $ hideGroup()
    "Je prends ma tablette. Aucun nouveau message d'Iris. Elle doit être avec mon double."
    "Je pense à Julian, qui plaisantait avec eux hier soir, puis je range l'écran."
    if j29_julian_syringe_swapped:
        think "Je sais pas s'il est vivant. J'ai même pas pu vérifier."
    # Durée estimée du bloc : 2 min.

label _29_0_1_1_0_0_1_1_PREPARATION_MACHINE:
    $ current_period = "Midi"
    scene bg_laboratoire at adaptive_fullscreen with dissolve
    "Vers midi, Nyra revient avec un petit objet enveloppé dans du tissu."
    $ showGroup([("kael", "calme", 0.08), ("nyra", "neutre", 0.26), ("elias", "reflechit", 0.45), ("tomas", "reflexion", 0.64), ("noam", "inquiet", 0.87)])
    nyra raison "Elias, j'ai retrouvé son objet."
    elias joie "Ah, enfin ! C'est bien à lui ?"
    nyra neutre "Oui. Je l'avais déjà vu le porter, et je l'ai retrouvé dans sa chambre."
    noam inquiet "C'est quoi ?"
    "Elle ouvre le tissu. À l'intérieur, il y a un accessoire personnel de Julian, celui qu'il avait souvent avec lui."
    noam reflexion "Et tu l'as pris où, exactement ?"
    nyra raison "Dans ses affaires, près du lit."
    noam agace "Parce qu'hier encore il aurait pu te demander de pas y toucher."
    tomas fatigue "Noam..."
    noam raison "Non, je sais, je sais. Vous allez me dire que c'est trop tard."
    nyra neutre "Je sais que ça te met mal à l'aise. Je n'ai rien à te répondre qui rendra ça plus acceptable."
    kael raison "Pose-le près du lecteur, Nyra. Je vais m'occuper de la procédure, comme les autres fois."
    elias neutre "Moi, je finis de brancher le matériel."
    tomas raison "Je peux vérifier la correspondance des données avant le démarrage."
    kael neutre "Vérifie, mais c'est moi qui lancerai l'opération. J'ai déjà fait ça plusieurs fois."
    "Tomas s'installe. Il me lance un regard, mais ne me pose pas de questions."
    noam reflexion "Vous êtes sûrs qu'il va se souvenir de tout ?"
    kael raison "Je connais le processus. On crée d'abord le corps, puis l'objet réveille la personnalité et les souvenirs enregistrés."
    noam inquiet "Et les derniers jours ?"
    kael calme "On les ajoutera ensuite, dans la machine. Je m'occupe de tout."
    nyra raison "Tomas, regarde les données avant le démarrage. Kael, si tu as besoin de lui pour les vérifier, demande-lui."
    noam raison "Et quand il va demander où il est ?"
    tomas fatigue "On lui expliquera."
    noam colere "Comme vous avez expliqué à Julian qu'il allait mourir ?"
    "Tomas baisse les yeux vers son écran."
    tomas raison "Non. Pas comme ça."
    kael fatigue "Écoutez... j'ai encore du travail. Vous pouvez vous engueuler dehors ?"
    nyra neutre "D'accord. Excuse-moi, Kael."
    elias agace "Bah ça y ressemble vachement."
    "Je recule et les laisse travailler."
    $ hideGroup()
    "Pendant un moment, je reste près de la grille. Les autres passent avec des outils, des câbles, des documents. Personne ne me demande d'aider."
    # Durée estimée du bloc : 2 min.

label _29_0_1_1_0_0_1_1_NAISSANCE:
    $ current_period = "Après-midi"
    scene bg_laboratoire at adaptive_fullscreen with dissolve
    play music audio.music_mystery_02 fadein 0.7 fadeout 0.7 volume 1.0 if_changed
    "Kael nous appelle en début d'après-midi. La première phase est terminée."
    $ showGroup([("kael", "calme", 0.12), ("nyra", "reflexion", 0.35), ("mara", "inquiet", 0.58), ("noam", "inquiet", 0.83)])
    call play_stat_dialogue("j29") from _call_play_stat_dialogue_8

    kael raison "Bon. Le corps est prêt. Personne ne touche aux commandes tant que j'ai pas fini."
    mara surpris "Il est là ?"
    kael calme "Oui. Mais il va être un peu perdu tant qu'on n'aura pas activé sa personnalité."
    noam inquiet "Et si ça marche pas ?"
    kael raison "Ça va marcher, Noam. C'est moi qui ai géré les autres créations, tu te souviens ?"
    "Le panneau s'ouvre. Julian est debout au milieu de la chambre de fabrication. Ses yeux sont ouverts, mais il ne regarde personne en particulier."
    $ showGroup([("kael", "calme", 0.08), ("nyra", "reflexion", 0.29), ("julian", "neutre", 0.53), ("noam", "peur", 0.86)])
    noam peur "Putain... c'est vraiment lui."
    kael raison "Julian, tu m'entends ?"
    julian neutre "..."
    nyra raison "Julian ? Regarde de ce côté, tu nous entends ?"
    julian surpris "...?"
    "Il tourne doucement la tête, puis fixe Nyra sans comprendre."
    julian inquiet "...?!"
    noam inquiet "Il a peur, là ?"
    julian peur "...!"
    kael calme "C'est normal. Il ne reconnaît encore rien."
    "Julian essaie de tendre la main vers nous."
    julian reflexion "...?"
    kael raison "Nyra, donne-lui son objet."
    "Nyra approche l'objet pris dans la chambre de Julian. Celui-ci l'examine, puis finit par l'attraper."
    julian neutre "..."
    "Ses doigts se resserrent sur l'objet. Son regard change d'un coup."
    julian surpris "...!"
    "Il relève la tête et se redresse."
    julian surpris "Mais... qu'est-ce que vous fichez tous là ?!"
    mara surpris "Ah ! Il parle !"
    julian taquin "Et personne ne dit bonjour ? Bon, très bien. Charmant accueil."
    noam inquiet "Julian, attends..."
    julian surpris "Noam ? Nyra ? Bon, vous pouvez m'expliquer où on est ?"
    "Il examine les murs et le plafond. Son sourire disparaît."
    julian inquiet "Mais... je connais pas cette salle."
    julian reflexion "Attendez, c'est une émission ? Il y a des caméras quelque part ?"
    "Il se replace les cheveux et prend une pose devant le plafond."
    julian sourire "Mes chers téléspectateurs, je vous prie d'excuser cette petite interruption..."
    "Il cherche un objectif sur les murs, puis derrière nous."
    julian inquiet "Euh... Où est la caméra ?"
    nyra raison "Non, Julian. Assieds-toi une minute, on a besoin de te parler."
    julian surpris "Comment ça, pas de caméra ? On est dans le Conclave, non ?!"
    noam inquiet "Julian, tu te souviens de quoi ? C'est quand, ton dernier souvenir ?"
    julian reflexion "Bah ce matin ! Le petit-déjeuner, cette histoire avec Elias... Pourquoi ?"
    noam raison "Quel jour, Julian ?"
    julian taquin "Le cinquième, Noam. Faut suivre un peu !"
    mara inquiet "Le jour cinq ?"
    julian agace "Oui, le jour cinq. Vous allez tous me poser la question ?"
    kael calme "C'est normal. Les souvenirs déclenchés par l'objet s'arrêtent au matin du jour cinq."
    julian peur "Attendez. Qu'est-ce que ça veut dire ?"
    noam fatigue "On est au jour vingt-neuf."
    julian surpris "QUOI ?!"
    julian colere "Mais non ! Vous vous foutez de moi ?!"
    kael raison "On a une seconde phase. Il faut compléter tes souvenirs, c'est tout."
    julian inquiet "C'est tout ?! Il me manque trois semaines et tu dis 'c'est tout' ?!"
    "Sael se rapproche de lui. Elle évite de croiser mon regard."
    $ showGroup([("kael", "calme", 0.10), ("sael", "raison", 0.31), ("julian", "inquiet", 0.55), ("noam", "inquiet", 0.85)])
    sael raison "Julian, viens t'allonger dans la machine. On va te rendre les souvenirs des derniers jours."
    julian inquiet "Mais vous me demandez de retourner dans ce machin ?!"
    sael raison "Oui. Je sais que c'est flippant, mais ça ne prendra pas longtemps."
    julian agace "Vous pourriez au moins m'expliquer ce qui se passe !"
    noam fatigue "Je sais, Julian. Je sais."
    julian inquiet "Noam, toi aussi tu sais ce qu'ils font ?"
    noam hesitation "Pas tout. Mais là, écoute Sael, d'accord ?"
    "Julian regarde chacun de nous, puis se laisse guider vers la machine."
    scene bg_laboratoire at adaptive_fullscreen with dissolve
    sael raison "Allonge-toi là. Voilà."
    julian inquiet "Je vous préviens, après ça, j'exige une explication. Une vraie."
    kael calme "On lance la restitution. Elias, surveille les indicateurs."
    "Kael referme la chambre et démarre la procédure. Nous attendons plusieurs minutes en regardant l'écran."
    kael neutre "C'est terminé. On peut ouvrir."
    "Julian se redresse. Sael l'aide à s'asseoir."
    $ showGroup([("kael", "calme", 0.08), ("sael", "reflexion", 0.29), ("julian", "fatigue", 0.53), ("noam", "inquiet", 0.86)])
    julian fatigue "Oh... putain, j'ai mal à la tête."
    noam inquiet "Ça va ?"
    julian reflexion "Attends... Le vote... Iris, Elen... Et hier, à la cafétéria..."
    julian surpris "Ah oui ! Le baby-foot ! Je me souviens !"
    noam fatigue "Ouais."
    julian inquiet "Mais je comprends toujours pas ce que je fais ici. Hier soir je suis allé me coucher."
    sael fatigue "On va t'expliquer. Mais il faut que tu nous écoutes jusqu'au bout."
    julian inquiet "Vous m'inquiétez vraiment, là."
    "Nyra lui demande de s'asseoir et commence à lui expliquer qu'il est un double."
    $ hideGroup()
    "Je reste à l'écart pendant qu'elle parle. Julian proteste, rit nerveusement, pose des questions, puis finit par arrêter de sourire."
    $ showGroup([("julian", "inquiet", 0.27), ("nyra", "neutre", 0.54), ("noam", "fatigue", 0.80)])
    julian inquiet "Attends. Tu veux dire que je suis pas... l'autre ?"
    nyra raison "Oui. Je comprends que tu aies l'impression qu'on te raconte n'importe quoi, mais tu viens d'être créé ici et tu as les souvenirs de Julian."
    julian reflexion "Et lui, il est où ?"
    "Nyra ne répond pas immédiatement."
    julian inquiet "Hé. Je vous demande où il est."
    noam peur "..."
    julian colere "Noam ? Tu le sais, toi ?"
    noam fatigue "Julian..."
    julian peur "Quoi ? Qu'est-ce qu'il y a ?"
    nyra neutre "Il ne pourra pas venir te voir, Julian."
    julian inquiet "Comment ça, plus là ?"
    noam raison "Il est mort."
    if j29_julian_syringe_swapped:
        think "Enfin, c'est ce qu'ils croient. J'ai touché à la seringue, mais je ne sais pas si ça a marché. Surtout, ne rien laisser paraître."
    "Julian ne bouge plus."
    julian peur "Quoi ?"
    noam fatigue "Il est mort cette nuit."
    julian inquiet "Mais... je me souviens d'être rentré dans ma chambre hier. C'est pas possible !"
    nyra raison "Je suis désolée. Je ne sais pas comment te l'expliquer autrement."
    julian colere "Arrête de me dire ça comme si j'allais tout comprendre !"
    "Nyra reste silencieuse. Julian regarde l'objet qu'il a toujours dans la main."
    julian peur "Je me souviens même de l'avoir posé avant de dormir ! C'était moi !"
    noam inquiet "Je sais."
    julian peur "Mais si je me souviens de ça, et que lui est mort... ça veut dire qu'il savait même pas..."
    noam fatigue "Non."
    julian neutre "..."
    julian triste "D'accord."
    "Il se met à fixer le sol."
    noam reflexion "Tu veux qu'on te laisse un peu tranquille ?"
    julian fatigue "Ouais. S'il te plaît."
    "Je recule. Je suis pas capable de rester devant lui plus longtemps."
    if j29_julian_syringe_swapped:
        think "Lui, il ignore que j'ai essayé de sauver son original. J'ignore même si j'ai réussi."
    $ j29_julian_double_awake = True
    $ hideGroup()
    # Durée estimée du bloc : 5 min.

label _29_0_1_1_0_0_1_1_APRES_NAISSANCE:
    scene bg_laboratoire at adaptive_fullscreen with dissolve
    play music audio.music_anxiety fadein 0.7 fadeout 0.7 volume 1.0 if_changed
    "Dans un coin du laboratoire, Tomas me rejoint. Il a suivi toute la scène sans intervenir."
    $ showGroup([("tomas", "fatigue", 0.32), ("noam", "inquiet", 0.69)])
    tomas raison "Noam, tu peux venir deux minutes ?"
    noam fatigue "Pour quoi faire ?"
    tomas neutre "J'ai juste envie de te parler."
    noam agace "Si c'est pour me dire que c'était nécessaire, garde ça pour toi."
    tomas fatigue "Non. C'est pas ce que j'allais dire."
    noam raison "Alors quoi ?"
    tomas reflexion "L'autre Julian... j'ai appris ce qui s'est passé. Je voulais savoir si ça allait."
    noam colere "Tu crois que ça va ?"
    tomas triste "Non. Question con, désolé."
    noam fatigue "..."
    tomas raison "Je sais que tu voulais pas faire ça. Je l'ai dit hier aux autres."
    noam agace "Et ça a servi à quoi ?"
    tomas fatigue "À rien, visiblement."
    "Il baisse les yeux."
    tomas reflexion "Au début, je savais même pas que Keyper existait. J'avais juste la trouille de rester coincé ici, sur le Conclave, pendant que les autres rentraient chez eux. C'est seulement ces derniers jours qu'on a découvert les transferts."
    noam raison "Et maintenant ?"
    tomas fatigue "Maintenant, j'ai peur de m'être raconté n'importe quoi pour arriver à dormir."
    noam inquiet "Mais t'as quand même laissé faire."
    tomas triste "Ouais."
    noam reflexion "Tu comptes faire quoi avec le nouveau Julian ?"
    tomas raison "Je vais lui parler. Lui dire ce qu'on sait sur Keyper. Après... faudra lui laisser un peu de temps."
    noam colere "Du temps ? Il reste quoi, une journée ?"
    tomas fatigue "Je sais, Noam."
    "Je le regarde repartir vers le terminal."
    "Je ne suis pas sûr de lui en vouloir moins. Mais au moins il ne me demande pas d'être content."
    $ hideGroup()
    # Durée estimée du bloc : 2 min.

label _29_0_1_1_0_0_1_1_SOIR:
    $ current_period = "Soir"
    scene bg_conduit_reseau at adaptive_fullscreen with dissolve
    $ flashlight_on(0)
    "Je quitte le laboratoire et repasse par les conduits jusqu'aux dortoirs. Je vérifie deux fois que le couloir est vide."
    $ flashlight_off()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Je me faufile dans ma chambre et referme la porte derrière moi."
    scene bg_chambre at adaptive_fullscreen with dissolve
    iris neutre "Noam ?"
    "Je sursaute. Iris est debout près du lit. Je ne l'avais même pas vue."
    $ showGroup([("iris", "neutre", 0.38), ("noam", "peur", 0.70)])
    noam peur "Iris ?!"
    iris inquiet "Ça va ? Tu m'as fait peur !"
    noam hesitation "Oui, oui... Je pensais pas que tu serais ici."
    iris reflexion "Je t'ai écrit. T'as pas répondu. Alors je suis venue voir."
    noam hesitation "J'avais... enfin, j'ai dû régler un truc."
    iris neutre "T'as une sale tête."
    noam peur "Ouais. J'ai presque pas dormi."
    iris neutre "Viens. Regarde-moi."
    "Elle s'approche et me touche le bras."
    noam inquiet "Iris, attends..."
    "Sous mes yeux, la main posée sur mon bras change de forme. Je recule."
    scene bg_chambre at adaptive_fullscreen with vpunch
    $ showGroup([("noam", "inquiet", 0.33), ("dg_noam", "neutre", 0.69)])
    "Iris se transforme, ses traits et sa silhouette bougent, jusqu'à laisser apparaître mon propre visage."
    noam peur "PUTAIN !"
    "Je recule jusqu'au lit."
    noam colere "C'est quoi ce truc ?!"
    zero_j29 neutre "Je sais que ça fait peur. Désolé, j'aurais dû me montrer autrement."
    noam peur "T'es qui ?! Pourquoi t'as pris la tête d'Iris ?"
    zero_j29 neutre "Pour être sûr que tu t'arrêtes. J'avais peur que tu partes en courant."
    noam colere "Bah c'est réussi !"
    zero_j29 neutre "Je m'appelle Zero."
    noam inquiet "Zero ? Le Zero de Kael ?"
    zero_j29 neutre "Oui."
    noam peur "Et t'es venu me faire quoi ?"
    zero_j29 neutre "Rien. Je veux juste parler."
    noam colere "Ouais, ben c'est ce qu'ils disaient aussi pour Julian !"
    "Zero ne répond pas tout de suite."
    zero_j29 neutre "Je sais pour Julian."
    noam colere "Ah, tu sais ? Super ! Alors tu sais qu'ils l'ont tué dans son lit cette nuit !"
    zero_j29 neutre "Oui."
    noam agace "Et tu vas me dire que c'était nécessaire, c'est ça ?"
    zero_j29 neutre "Non. Je vais pas te demander de trouver ça normal."
    noam colere "Mais c'était ton plan !"
    zero_j29 neutre "Oui, c'était mon plan. Je savais qu'il y aurait des morts. Je l'ai accepté parce que je pensais que c'était le seul moyen de sortir les autres de Keyper."
    zero_j29 fatigue "Ça ne rend pas la mort de Julian moins grave. Mais je ne vais pas te mentir en prétendant que je n'avais pas prévu ce risque."
    noam colere "Julian est mort. Il s'en fout de ce que ça leur coûte !"
    zero_j29 neutre "Je sais. Et je porte cette décision. Si tu me détestes pour ça, je comprends."
    noam surpris "..."
    zero_j29 neutre "Je suis pas venu pour que tu me pardonnes."
    noam inquiet "Alors pourquoi tu viens me voir ?"
    zero_j29 neutre "Parce que je sais qui tu es."
    noam peur "Quoi ?"
    zero_j29 neutre "T'es pas le double de Noam. T'es Noam."
    "Je sens mes jambes se raidir."
    noam hesitation "Je vois pas de quoi tu parles."
    zero_j29 neutre "Je l'ai compris en touchant ton bras. Pour copier un humain, il me faut son ADN. Les Éidons, eux, n'ont pas d'ADN : ils ont une empreinte encodée différemment."
    noam inquiet "Donc tu viens de te transformer en moi en me touchant le bras ?"
    zero_j29 neutre "Non. Les Éidons n'ont pas d'ADN humain. Leur empreinte est encodée autrement. Quand j'ai touché ton bras, j'ai tout de suite reconnu une empreinte humaine."
    noam peur "Et ça t'a suffi pour comprendre ?"
    zero_j29 neutre "Oui. Je sais maintenant que c'est toi, l'original."
    noam colere "Et t'as rien dit à Kael ?"
    zero_j29 neutre "Non."
    noam inquiet "Pourquoi ?"
    zero_j29 neutre "Parce que je voulais te parler avant que quelqu'un décide à ta place."
    noam agace "Tu peux arrêter avec ça ? Je sais même pas si je peux te croire."
    zero_j29 neutre "Je te demande pas de me croire sur parole."
    noam raison "Déjà, commence par arrêter de porter ma tête."
    zero_j29 neutre "D'accord."
    "Il ouvre la main. Entre ses doigts, quelques cheveux sombres."
    noam inquiet "Qu'est-ce que c'est ?"
    zero_j29 neutre "Des cheveux de Nyra. Je les ai gardés après l'avoir touchée."
    "Il serre les cheveux dans sa main, et sous mes yeux son visage devient celui de Nyra."
    $ showGroup([("noam", "inquiet", 0.33), ("nyra", "neutre", 0.69)])
    zero_nyra_j29 neutre "Voilà. C'est un peu moins gênant de discuter comme ça, non ?"
    noam agace "Je te garantis que non."
    "Je reste à distance."
    noam inquiet "T'es quoi, au juste ?"
    zero_nyra_j29 neutre "Un Éidon. Mais je suis pas fait exactement comme les autres."
    noam reflexion "C'est pour ça que tu peux changer de tête ?"
    zero_nyra_j29 neutre "Pour les humains, je dois entrer en contact avec leur ADN. Pour les Éidons, c'est une empreinte encodée différente."
    noam raison "Et Kael ? C'est vraiment toi qui l'as créé ?"
    zero_nyra_j29 neutre "Oui. C'était le premier qui a réussi à vivre sans que j'aie besoin de le maintenir ici."
    noam inquiet "Tu l'as envoyé tuer son original ?"
    zero_nyra_j29 neutre "Je lui ai demandé de prendre une place parmi les représentants. Je savais ce que ça pouvait impliquer."
    noam colere "Tu savais très bien, alors."
    zero_nyra_j29 neutre "Oui."
    noam raison "Bon. Dis-moi ce que tu veux, et après tu me laisses tranquille."
    zero_nyra_j29 neutre "D'accord. Mais il faut que je t'explique Keyper."
    noam reflexion "Qu'est-ce qu'il y a là-bas ? Tomas a trouvé des registres."
    zero_nyra_j29 neutre "Il y a des milliers d'Éidons. Kami les utilise pour produire une partie des ressources dont la Terre a besoin."
    noam surpris "Quelles ressources ?"
    zero_nyra_j29 neutre "Des matières premières, de l'énergie, des produits dont on a besoin tous les jours. Les installations changent, les gens qui y travaillent restent coincés là-bas."
    noam inquiet "Ils sont prisonniers ?"
    zero_nyra_j29 neutre "Ils peuvent pas choisir leur travail. Ils peuvent pas choisir de partir. Et s'ils refusent, Kami les remplace."
    noam colere "Pourquoi ?"
    zero_nyra_j29 neutre "Parce qu'ils coûtent moins cher à produire que des machines complexes, et qu'elle les considère comme du matériel."
    noam inquiet "Mais elle sait qu'ils comprennent ce qu'on leur dit ?"
    zero_nyra_j29 neutre "Bien sûr qu'elle le sait."
    noam raison "Et sur Terre, personne sait ?"
    zero_nyra_j29 neutre "Personne sur Terre ne sait que les Éidons existent. Sinon, on aurait déjà des réponses à donner."
    noam fatigue "Putain..."
    zero_nyra_j29 neutre "Kael, Mara, Elias, les autres... ils ont les mêmes peurs que toi. Ils veulent pas mourir. Ils veulent juste avoir une vie à eux."
    noam colere "Ouais, sauf que pour ça, ils ont tué des gens !"
    zero_nyra_j29 neutre "Je sais. Je t'ai pas dit que c'était juste."
    noam agace "On dirait un truc que tu répètes pour que j'arrête de t'engueuler."
    zero_nyra_j29 neutre "Non. Je veux juste que tu saches pourquoi ils ont accepté."
    noam raison "Et ceux de Keyper, ils ont demandé tout ça ?"
    zero_nyra_j29 neutre "Non. Ils veulent rentrer chez eux, voir les gens qu'ils aiment, ou simplement arrêter de travailler. Ils ont peur, ils se disputent, ils font des erreurs. Certains regrettent ce qu'ils ont fait pour survivre."
    noam fatigue "Comme Elias..."
    zero_nyra_j29 neutre "Oui. Comme Elias."
    noam reflexion "Et tu veux les libérer ?"
    zero_nyra_j29 neutre "Oui. C'est pour ça que j'ai créé Kael, et que j'ai demandé aux autres de rejoindre les districts."
    noam raison "Pourquoi les districts ?"
    zero_nyra_j29 neutre "Parce que si on veut ouvrir Keyper et obliger Kami à lâcher ceux qu'elle exploite, il nous faudra des gens capables d'agir sur Terre. Pas juste une poignée de doubles qui crient dans une station."
    noam reflexion "Donc les remplacements, c'était pour avoir des gens placés partout ?"
    zero_nyra_j29 neutre "Oui. Je croyais que c'était le seul moyen d'avoir assez de monde. J'ai peut-être eu tort."
    noam colere "T'as 'peut-être' eu tort ? Julian est mort !"
    zero_nyra_j29 neutre "Je sais. Et je peux pas te le rendre."
    "Je m'appuie contre le mur. J'ai envie de partir, mais je veux aussi comprendre."
    noam inquiet "Et moi, qu'est-ce que je viens faire là-dedans ?"
    zero_nyra_j29 neutre "J'ai besoin de ton aide."
    noam surpris "De mon aide ?"
    zero_nyra_j29 neutre "Je voudrais que tu laisses ton double rejoindre la Terre."
    noam colere "Pardon ?"
    zero_nyra_j29 neutre "Et que tu viennes avec moi sur Keyper."
    noam colere "Mais t'es malade !"
    zero_nyra_j29 neutre "Je sais que c'est énorme. Et je ne sais pas du tout si on pourra revenir."
    noam colere "Énorme ? Tu me demandes de laisser quelqu'un prendre ma vie et d'aller sur une planète où Kami fait travailler des gens de force !"
    zero_nyra_j29 neutre "Oui."
    noam peur "Et tu crois que je vais faire ça pourquoi ? Parce que tu m'as raconté que t'avais de bonnes intentions ?"
    zero_nyra_j29 neutre "Non. Parce que tu as vu ce qui s'est passé ici et que tu sais maintenant ce que Kami fait là-bas."
    noam colere "Ça veut pas dire que je te dois quoi que ce soit !"
    zero_nyra_j29 neutre "Tu me dois rien, Noam."
    noam inquiet "Alors pourquoi moi ? T'as Kael, Tomas, tout ton groupe !"
    zero_nyra_j29 neutre "Parce qu'eux, Kami peut toujours dire qu'ils sont du matériel. Toi, t'es un représentant humain. Si tu vois Keyper de tes propres yeux, personne pourra prétendre que seuls les Éidons ont inventé tout ça."
    noam raison "Et comment je témoigne sur Terre si je reste là-bas ?"
    zero_nyra_j29 neutre "Il faudrait rouvrir les communications, peut-être trouver un départ. Mais je sais pas si on pourra revenir et je peux encore moins te promettre que tu reverras ta famille. Sans aide humaine, on a encore moins de chances."
    noam colere "Tu peux rien me promettre, en fait."
    zero_nyra_j29 neutre "Non."
    noam reflexion "Tu sais au moins si on peut revenir ?"
    zero_nyra_j29 neutre "Je sais même pas si on pourra revenir. Je sais pas si tu reverras ta famille. Et je veux pas te mentir là-dessus."
    noam fatigue "Super..."
    zero_nyra_j29 neutre "Je te demande pas de sacrifier ta vie sur une promesse. C'est à toi de décider, et je t'obligerai à rien."
    noam peur "J'ai une famille, moi."
    zero_nyra_j29 neutre "Je sais."
    noam colere "Non, tu sais pas ! J'ai une petite sœur ! Juliette ! Je lui ai promis que je serais là pour son anniversaire !"
    "Zero ne répond pas. Je continue avant qu'il puisse dire quoi que ce soit."
    noam fatigue "Je lui ai promis. Elle m'a fait répéter, même. Elle avait peur que je parte encore et que je trouve une excuse."
    zero_nyra_j29 neutre "Elle a quel âge ?"
    noam inquiet "C'est pas..."
    "Je baisse les yeux."
    noam fatigue "Elle est encore jeune. Elle compte sur moi."
    zero_nyra_j29 neutre "D'accord."
    noam agace "C'est tout ce que tu trouves à dire ?"
    zero_nyra_j29 neutre "Je vais pas te dire que c'est pas grave. Ça l'est."
    noam colere "Si je pars avec toi, je la reverrai peut-être jamais."
    zero_nyra_j29 neutre "Oui."
    noam inquiet "Et si je rentre, je laisse tous ces gens sur Keyper."
    zero_nyra_j29 neutre "Tu peux rentrer. C'est ton droit. Je te demande d'y réfléchir, pas de me répondre maintenant."
    noam colere "Pourquoi tu m'obliges pas ? Tu sais très bien que t'en es capable."
    zero_nyra_j29 neutre "Parce que j'en ai assez qu'on décide à notre place. Je vais pas commencer par décider à la tienne."
    noam raison "C'est facile à dire après Julian."
    zero_nyra_j29 neutre "Oui. Je comprends que tu me le reproches."
    "Je le regarde encore. Il n'essaie pas de s'approcher."
    noam reflexion "Et mon double, il sait que tu veux m'envoyer là-bas ?"
    zero_nyra_j29 neutre "Non. Il n'est même pas au courant qu'on discute. Je suis venu sans lui en parler."
    noam inquiet "Tu lui as demandé de me contacter au jour 26 ?"
    zero_nyra_j29 neutre "Oui."
    noam agace "Donc depuis le début, vous avez tout organisé."
    zero_nyra_j29 neutre "J'avais besoin que tu voies les Éidons autrement que comme des gens qui te veulent du mal. Mais je pouvais pas prévoir ce que tu penserais d'eux."
    noam colere "Bah j'ai vu Julian mourir. Je te garantis que ça aide pas."
    zero_nyra_j29 neutre "Je sais."
    noam fatigue "Arrête de dire ça."
    zero_nyra_j29 neutre "D'accord."
    "Un long moment passe. J'entends un bruit dans le couloir, mais personne n'arrive."
    noam reflexion "Je dois te répondre quand ?"
    zero_nyra_j29 neutre "Avant le départ. Demain."
    noam inquiet "Et si je dis non ?"
    zero_nyra_j29 neutre "Je te laisserai partir. Tu fais ton choix, pas le mien."
    noam raison "Tu le promets ?"
    zero_nyra_j29 neutre "Oui."
    noam agace "Je sais même pas si je peux croire ça."
    zero_nyra_j29 neutre "Je comprends."
    "Zero recule vers la porte de ma chambre."
    zero_nyra_j29 neutre "Je vais te laisser. Tu as assez vécu de choses pour aujourd'hui."
    noam reflexion "Attends."
    zero_nyra_j29 neutre "Oui ?"
    noam inquiet "Les gens sur Keyper... ils savent que tu essaies de les aider ?"
    zero_nyra_j29 neutre "Quelques-uns. Pas tous."
    noam raison "Ils attendent depuis combien de temps ?"
    zero_nyra_j29 neutre "Trop longtemps."
    "Cette fois, je ne lui demande rien d'autre."
    "Il sort discrètement de ma chambre et referme la porte. Je reste seul au milieu de la pièce."
    $ j29_zero_offer_heard = True
    # Durée estimée du bloc : 7 min.

label _29_0_1_1_0_0_1_1_FIN:
    $ current_period = "Nuit"
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 0.8 fadeout 0.7 volume 1.0 if_changed
    "Une fois Zero parti, je m'assois sur mon lit. Ça fait plusieurs jours que je n'ai pas dormi ici."
    "Je sors ma tablette. Le dernier message d'Iris est toujours là."
    "Je commence à lui écrire que je vais bien, puis j'efface. Elle ne m'écrit que quand elle est loin de mon double : il n'a pas de tablette, et elle ne le sait même pas."
    "Je retrouve le dessin de Juliette dans mes affaires. Elle me l'avait donné avant de partir."
    think "Je lui ai promis que je rentrerais pour son anniversaire."
    "Je reste un moment à regarder le dessin. Je sais même pas comment lui expliquer ce qui se passe ici."
    "Je repense à Julian. À celui qui s'est réveillé cette nuit. Et à celui qui s'est réveillé cet après-midi, avec exactement la même voix."
    if j29_julian_syringe_swapped:
        think "Et si l'original était encore vivant ? Je dois trouver un moyen de le vérifier demain."
    think "Et si je rentre... ça veut dire quoi pour ceux qui restent sur Keyper ?"
    "Je pose la tablette sur la table de nuit et je m'allonge, sans éteindre la lumière."
    "Demain, il faudra que je réponde à Zero."
    "J'ai envie de revoir Juliette."
    "J'ai aussi envie de savoir si ce qu'il m'a raconté sur Keyper est vrai."
    "Pour l'instant, je sais pas ce que je vais faire."
    stop music fadeout 1.5
    call end_day("30", sleeping=True) from _call_j29_julian_secret_end_day_30
    if j29_julian_syringe_swapped:
        jump _30_0_1_1_0_0_1_0_REVEIL
    else:
        jump _30_0_1_1_0_0_1_1_REVEIL
