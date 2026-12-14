# =============================================================================
# JOUR 21 — Route 0_1_1_0_0
# Réponse à Kael : "Je reste s'il y a encore une chance de le sortir."
#
# Les Éidons infiltrés choisissent de prolonger le Conclave jusqu'au jour 30.
# Aucun vote n'est annoncé au cours de cette journée.

# =============================================================================

label _21_0_1_1_0_0_REVEIL:
    call show_chapter_title("Début du chapitre 7", "Chapitre 7 — Un semblant de normalité") from _call_show_chapter_title_5
    $ cafeteria_food_level = "null"
    $ current_day = 21
    $ day_id = 21
    $ current_period = "Matin"
    $ j20_kael_depart_choice = "stay"
    $ noam_has_juliette_drawing = False
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ kd_polish_reset()
    $ flashlight_off()
    $ danger_off()
    stop sound fadeout .3
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(2.0,1.0) with fade
    play music kd_ost("music_hope", "music_friendship_01") fadein 1.5 fadeout 0.6 volume 1.0 if_changed
    "Je me réveille avant l'annonce de Kami avec l'impression d'avoir raté quelque chose."
    "Puis je vois le sac contre le bureau."
    think "On rentre."
    "Je l'ai préparé hier soir. J'ai quand même réussi à ranger deux fois le même tee-shirt avant de m'en rendre compte."
    "La grille d'aération est toujours là, au-dessus du bureau. Je la regarde malgré moi."
    think "Quelques heures."
    "Après ça, elle pourra bien faire tous les bruits qu'elle veut."
    "Je récupère mon téléphone, vérifie l'heure et me lève."
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "couloir_dortoir") from _call_j21_stay_door_chambre_couloir
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Dans le couloir, presque toutes les portes sont ouvertes. Des sacs traînent devant les chambres, des voix se répondent d'un bout à l'autre du dortoir et, pour une fois, personne ne parle de Kami."
    $ showGroup([
        ("elen", "joie", 0.22),
        ("tomas", "hesitation", 0.50),
        ("lysa", "blase", 0.78),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("wide", hold=0)
    elen joie "J'ai tout pris ! Enfin... normalement."
    tomas hesitation "Tu viens de dire exactement la phrase qu'on dit juste avant de découvrir qu'on a oublié quelque chose."
    elen rire "Mais non ! J'ai vérifié deux fois."
    lysa blase "Donc t'as probablement oublié deux fois la même chose."
    $ kd_direct.shot("medium", "elen", hold=0)
    elen colere "Vous êtes vraiment incapables d'être positifs cinq minutes."
    tomas hesitation "Moi, je suis positif."
    lysa blase "Ça fait trois fois que tu repasses ta valise en revue."
    tomas surpris "Comment tu—"
    lysa blase "Parce que tu comptes à voix haute."
    $ kd_direct.shot("reaction", "tomas", hold=0)
    "Tomas ferme immédiatement la bouche."
    noam taquin "Bonjour."
    elen joie "Noam ! T'es prêt ?"
    noam fatigue "Normalement."
    tomas reflexion "Voilà. Lui aussi."
    $ kd_direct.shot("medium", "lysa", hold=0)

    "Elle a son sac sur une épaule, à peine rempli. Le mien paraît énorme à côté."
    noam surpris "C'est tout ce que t'as ?"
    lysa blase "J'ai pas emménagé ici."
    elen colere "Moi non plus !"
    $ kd_direct.two_shot("lysa", "noam", duration=.35)
    lysa blase "Ton sac a l'air de contenir un cadavre."
    elen surpris "Il contient pas de cadavre."
    lysa blase "Merci Elen. C'était important de le préciser."
    "Je souris malgré moi."
    think "Ça ressemble presque à un départ normal."
    "Presque."
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()
    # Durée : ~1m40
    # Total : ~1m40

label _21_0_1_1_0_0_SAS:
    $ current_period = "Midi"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "sas1") from _call_j21_stay_door_couloir_sas
    scene sas1 at adaptive_fullscreen with dissolve
    play music audio.music_daily_01 fadein 1.0 fadeout 0.6 volume 1.0 if_changed

    "Quand j'arrive au sas, presque tout le monde est déjà là."
    "Une capsule est déjà amarrée derrière la baie. Mon cœur accélère avant que je voie les marquages sur sa coque."

    think "Livraison."

    "Pas de hublot, pas de sièges. Juste le conteneur automatique qu'on voit arriver tous les quelques jours."

    $ showGroup([
        ("ryn", "fatigue"),
        ("mara", "neutre"),
        ("elias", "neutre"),
        ("iris", "blase"),
        ("kael", "calme"),
        ("tomas", "inquiet"),
        ("julian", "inquiet"),
        ("lysa", "blase"),
        ("nyra", "raison"),
        ("sael", "fatigue"),
        ("elen", "joie"),
        ("noam", "reflexion"),
    ])
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.two_shot("ryn", "elias", duration=.35)

    ryn fatigue "C'est quoi ça ?"
    elias neutre "Une livraison."
    ryn colere "Oui, j'avais vu. Je parle de la navette."
    $ kd_direct.two_shot("mara", "iris", duration=.35)
    mara taquin "Peut-être qu'on rentre dans les cartons."
    iris blase "Je te laisse celui marqué fragile."
    mara "Sympa."
    kael calme "La navette peut encore arriver."
    noam fatigue "Ouais."

    "Personne ne répond vraiment. Au début, les discussions reprennent quand même : Elen parle déjà de ce qu'elle mangera en rentrant, Julian de la première chose qu'il publiera, Tomas vérifie l'heure toutes les deux minutes."

    $ kd_direct.shot("medium", "elen", hold=0)
    elen joie "Moi je vous le dis, premier arrêt : un vrai resto."
    sael fatigue "Tu parles de nourriture depuis ton réveil."
    elen "Parce que c'est important."
    $ kd_direct.two_shot("julian", "elen", duration=.35)
    julian "Je peux difficilement lui donner tort."
    lysa blase "Profitez. Dans dix minutes vous allez parler de vos lits."
    iris "Moi j'y pense déjà."

    $ kd_direct.profile("intimate")
    $ kd_direct.shot("wide", hold=0)
    stop music fadeout 1.0
    "Les minutes passent. Petit à petit, les conversations deviennent plus courtes."

    pause 0.6

    $ kd_direct.two_shot("tomas", "julian", duration=.35)
    tomas inquiet "Elle a combien de retard, là ?"
    julian "Douze minutes."
    tomas "T'as compté aussi ?"
    julian "J'ai regardé l'heure, Tomas."
    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa fatigue "Je vous avoue que je m'attendais un peu à ce qu'il y ait un problème."
    tomas "Pourquoi ?"
    lysa blase "Parce qu'ici, quand quelque chose doit être simple, ça finit rarement simple."
    $ kd_direct.shot("close", "elen", hold=0)
    elen inquiet "Elle va venir quand même."
    $ kd_direct.two_shot("nyra", "elen", duration=.35)
    nyra raison "Elen, assieds-toi si tu veux. On va attendre encore un peu, mais je n'ai aucune confirmation qu'elle arrive."
    elen "Merci Nyra."
    nyra "J'aimerais autant que toi savoir ce qui se passe."

    $ kd_direct.profile("confrontation")
    $ kd_direct.shot("medium", "ryn", hold=0)
    ryn colere "KAMI !"
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    call kd_vn_reaction("ryn", "colere", "#ff9c55")
    "Sa voix claque dans le sas."
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.two_shot("nyra", "ryn", duration=.35)
    nyra raison "Ryn, elle nous entend. Laisse-lui le temps de répondre."
    ryn "Alors qu'elle réponde."
    sael fatigue "Crier changera rien."
    ryn colere "Je sais, Sael."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    play sound sfx_announce
    stop music fadeout 0.5

    scene bg_diffusion_amour at adaptive_fullscreen with fade
    show screen kami_broadcast_ui
    play music audio.music_kami fadein 0.8 fadeout 0.6 volume 1.0 if_changed

    kami "Oooh... vous êtes tous là."

    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)

    kami "Les sacs, les mines impatientes, les petits regards vers le sas..."
    kami "Vous étiez vraiment prêts à me quitter."

    scene bg_diffusion_triste at adaptive_fullscreen with Dissolve(.12)

    kami "Je devrais être vexée."

    scene bg_diffusion_champagne at adaptive_fullscreen with Dissolve(.12)

    kami "Heureusement, j'ai une excellente nouvelle !"
    kami "Vous allez finalement pouvoir profiter encore un peu de ma compagnie."

    scene bg_diffusion_colere at adaptive_fullscreen with Dissolve(.12)

    stop music fadeout .45
    kami "La navette de retour ne viendra pas aujourd'hui."

    $ shake(8, 0.24)

    pause .3
    pause 0.6

    hide screen kami_broadcast_ui
    scene sas1 at adaptive_fullscreen with dissolve

    $ showGroup([
        ("ryn", "fatigue"),
        ("mara", "neutre"),
        ("elias", "neutre"),
        ("iris", "blase"),
        ("kael", "calme"),
        ("tomas", "inquiet"),
        ("julian", "inquiet"),
        ("lysa", "blase"),
        ("nyra", "raison"),
        ("sael", "fatigue"),
        ("elen", "joie"),
        ("noam", "reflexion"),
    ])
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("wide", hold=0)

    ryn colere "QUOI ?!"
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    call kd_vn_reaction("ryn", "colere", "#ff9c55")
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("medium", "ryn", hold=0)
    $ kd_direct.shot("medium", "iris", hold=0)
    iris colere "Non. Non, tu vas pas nous faire ça maintenant."
    $ kd_direct.shot("close", "noam", hold=0)
    noam colere "Pourquoi elle vient pas ?"
    $ kd_direct.shot("medium", "elen", hold=0)
    elen inquiet "Attends, on devait partir aujourd'hui !"
    $ kd_direct.shot("medium", "julian", hold=0)
    julian inquiet "Kami, tout le monde est prêt."

    $ kd_direct.end()
    $ hideGroup()
    $ cam_reset(t=0.0)
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui

    kami "Je sais, je sais."
    kami "Mais vous oubliez un petit détail : le Conclave devait initialement durer trente jours."

    scene bg_diffusion_einstein at adaptive_fullscreen with Dissolve(.12)

    kami "Le départ du jour vingt-et-un n'était qu'une possibilité."
    kami "Une petite faveur, en quelque sorte."

    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)

    kami "Et certains de vos chers collègues m'ont fait savoir qu'ils souhaitaient continuer."

    scene bg_diffusion_fier at adaptive_fullscreen with Dissolve(.12)

    kami "Ils veulent continuer les débats, les votes..."
    kami "Bref, continuer à améliorer le monde !"

    scene bg_diffusion_amour at adaptive_fullscreen with Dissolve(.12)

    kami "Vous voyez ? Il reste encore de vrais passionnés parmi vous."

    hide screen kami_broadcast_ui
    scene sas1 at adaptive_fullscreen with dissolve

    $ showGroup([
        ("ryn", "fatigue"),
        ("mara", "neutre"),
        ("elias", "neutre"),
        ("iris", "blase"),
        ("kael", "calme"),
        ("tomas", "inquiet"),
        ("julian", "inquiet"),
        ("lysa", "blase"),
        ("nyra", "raison"),
        ("sael", "fatigue"),
        ("elen", "joie"),
        ("noam", "reflexion"),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("wide", hold=0)

    mara colere "Qui ?"
    nyra determine "Combien de personnes ont fait cette demande ? Est-ce qu'une seule suffit ?"
    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas inquiet "Et ça suffit pour annuler notre départ ?"
    ryn colere "Donne les noms."
    noam colere "On devait partir ensemble."
    iris colere "Surtout, on nous l'a annoncé. On a préparé nos affaires pour quoi, exactement ?"
    sael colere "Si certains voulaient rester, ils pouvaient au moins nous le dire."
    elen inquiet "Mais... pourquoi quelqu'un voudrait encore voter ?"
    julian inquiet "Ça, j'aimerais bien le savoir aussi."

    $ kd_direct.end()
    $ hideGroup()
    $ cam_reset(t=0.0)
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui

    kami "Oui, Noam."
    kami "Ensemble."

    scene bg_diffusion_fier at adaptive_fullscreen with Dissolve(.12)

    kami "Et regardez comme je respecte parfaitement votre souhait."
    kami "Personne ne part seul."

    scene bg_diffusion_zen at adaptive_fullscreen with Dissolve(.12)

    kami "Quant aux noms..."
    kami "Non."

    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)

    kami "Vous allez encore passer neuf jours ensemble."
    kami "Je ne vais quand même pas vous mâcher tout le travail."

    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.12)

    stop music fadeout .45
    kami "Le Conclave se poursuivra donc jusqu'au jour trente, comme prévu à l'origine."

    scene bg_diffusion_champagne at adaptive_fullscreen with Dissolve(.12)

    kami "Et puisque vous êtes déjà au sas, votre livraison vous attend."
    kami "Je vous laisse ranger tout ça. Ça vous occupera les mains pendant que vous cherchez qui remercier."

    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)

    kami "Allez, courage."
    kami "Neuf jours, ça passe très vite."

    $ cam_reset(t=0.0)
    hide screen kami_broadcast_ui
    stop music fadeout 0.8
    scene sas1 at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 1.0 fadeout 0.6 volume 1.0 if_changed

    $ showGroup([
        ("ryn", "fatigue"),
        ("mara", "neutre"),
        ("elias", "neutre"),
        ("iris", "blase"),
        ("kael", "calme"),
        ("tomas", "inquiet"),
        ("julian", "inquiet"),
        ("lysa", "blase"),
        ("nyra", "raison"),
        ("sael", "fatigue"),
        ("elen", "joie"),
        ("noam", "reflexion"),
    ])
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("wide", hold=0)

    pause 0.4

    $ kd_direct.shot("close", "ryn", hold=0)
    ryn colere "Bon. Qui a demandé ça ?"
    mara colere "Tu crois vraiment que la personne va lever la main maintenant ?"
    ryn "J'en sais rien, mais j'aimerais bien qu'elle assume."
    tomas inquiet "Ryn, on sait même pas combien ils sont."
    ryn "Ça change quoi ?"
    $ kd_direct.two_shot("nyra", "ryn", duration=.35)
    nyra raison "Ryn, je veux aussi savoir qui nous a fait rester. Mais si tu commences à interroger les autres ici, tu vas obtenir des accusations, pas des réponses."
    ryn colere "Quelqu'un vient de nous rajouter neuf jours ici."
    nyra "Oui, j'ai entendu. Et ça m'emmerde autant que toi."
    sael determine "Et gueuler sur tout le monde n'en enlèvera aucun."
    ryn "Vous êtes tous super calmes, ça fait plaisir."
    $ kd_direct.shot("medium", "iris", hold=0)
    iris colere "Je suis pas calme du tout."
    elen triste "Moi non plus."
    julian inquiet "Personne ne l'est."
    lysa fatigue "Je suis énervée. Je suis juste pas surprise."
    noam inquiet "Pas surprise ?"
    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa fatigue "Je pensais pas que ce serait aussi simple, c'est tout."
    noam reflexion "Pourquoi ?"
    lysa blase "Regarde les vingt derniers jours."
    mara "Pour une fois, elle marque un point."
    lysa "Je vais encadrer ça."

    "Ryn souffle bruyamment et récupère son sac."

    ryn fatigue "Moi, je range rien maintenant."

    $ kd_direct.two_shot("nyra", "elen", duration=.35)
    nyra "Laisse ton sac là si tu veux. On s'occupera du rangement plus tard."

    "Il repart sans répondre. Elen reste encore quelques secondes à regarder la baie vide avant de reprendre son sac."

    elen triste "J'avais vraiment cru qu'on rentrait."

    sael fatigue "Nous aussi."

    "Personne ne lui répond. Elen remet son sac sur son épaule, puis le laisse retomber au sol."

    $ kd_direct.profile("casual")
    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa blase "Bon. Les cartons vont pas se ranger tout seuls, et je refuse de passer neuf jours à les regarder."
    noam fatigue "Je t'aide."
    elen "Moi aussi."
    julian "Je viens."
    nyra raison "Elen, Julian, venez avec moi. On va au moins mettre les provisions à l'abri."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()

    # Durée : ~4m40
    # Total : ~6m20

label _21_0_1_1_0_0_LIVRAISON:
    $ current_period = "Après-midi"
    scene bg_stockage at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein 1.0 fadeout 0.6 volume 1.0 if_changed

    "Une demi-heure plus tard, les sacs ont quitté le sas. Les caisses, non."
    "Nyra répartit les tâches sans demander l'avis de personne : transport, ouverture, puis tri vers la cafétéria, l'infirmerie, la maintenance ou le stockage. Personne ne proteste."

    $ showGroup([
        ("nyra", "raison"),
        ("elen", "joie"),
        ("julian", "neutre"),
        ("lysa", "blase"),
        ("noam", "fatigue"),
    ])
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.shot("wide", hold=0)

    nyra raison "Les étiquettes sont prêtes. Elen, tu prends la nourriture. Julian, le médical. Si vous ne savez pas où va quelque chose, laissez-le de côté."
    elen joie "Ça va, je sais faire !"
    lysa blase "Oui, mais ne range pas une seringue avec la soupe, cette fois."
    elen "Je ferai pas ça."
    $ kd_direct.shot("medium", "julian", hold=0)
    julian sourire "Je suis prêt à témoigner en ta faveur si ça arrive."
    elen colere "Vous êtes chiants."
    noam fatigue "On commence ?"
    nyra "Oui. Les caisses douteuses au stockage, je les vérifierai avec Elias."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()

    # Réutilisation du mini-jeu de tri déjà introduit au J7.
    $ cam_reset(t=0.0)
    call rangement_play from _call_rangement_day21_stay
    if _return.get("wrong") == 0 and _return.get("missed") == 0 and _return.get("correct", 0) > 0:
        $ unlock_succes("succes046")

    scene bg_stockage at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein 0.8 fadeout 0.6 volume 1.0 if_changed

    $ showGroup([
        ("elen", "content"),
        ("julian", "sourire"),
        ("lysa", "blase"),
        ("noam", "fatigue"),
        ("elias", "neutre"),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("wide", hold=0)

    elen content "Voilà ! Franchement, on s'en est bien sortis."
    lysa blase "Tu as lancé un câble de maintenance dans la caisse de l'infirmerie."
    elen "Une fois."
    julian sourire "Et elle l'a repris."
    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa "Après avoir été regardée par quatre personnes."
    elen "Ça compte quand même."

    "Julian pousse une caisse pour la cafétéria près de la porte. Elen en ramène une autre. Elle est encore en train de discuter."

    $ kd_direct.two_shot("lysa", "noam", duration=.35)
    "Avec Lysa, je termine les dernières caisses. Elias, lui, est assis un peu plus loin avec le terminal de stock posé sur un genou."

    "Depuis quelques minutes, il ne range presque plus rien."

    noam reflexion "Tu cherches quoi ?"
    $ kd_direct.shot("close", "elias", hold=0)
    elias fatigue "Attends."

    "Il ouvre une caisse, pousse des câbles sur le côté, la referme, puis passe à la suivante."

    lysa blase "Tu viens déjà de regarder là."
    elias fatigue "Je sais."
    lysa "D'accord."

    noam "Elias ?"
    elias ecoute "Les plaques."
    $ kd_direct.two_shot("elias", "noam", duration=.35)
    noam reflexion "Quelles plaques ?"
    elias ecoute "Celles que j'ai utilisées hier dans les dortoirs."
    noam "Les plaques métalliques ?"
    elias "Ouais."

    "Il se relève et regarde encore autour de lui."

    elias fatigue "J'en ai utilisé six."
    lysa "Et elles devaient revenir aujourd'hui ?"
    elias "Ouais. Le Conclave remet automatiquement dans la livraison suivante ce qu'on utilise."
    $ kd_direct.shot("medium", "elias", hold=0)
    noam reflexion "Tout ?"
    elias "Tout ce qui fait partie du stock. Les vis, les forets, les fixations, les câbles... les plaques aussi."

    "Il attrape une petite boîte et me la montre."

    elias "Ça, c'est revenu."
    "Il en montre une autre."
    elias "Ça aussi."
    "Puis une troisième."
    elias colere "Même ça."
    stop music fadeout .45
    $ kd_direct.shot("reaction", "noam", hold=0)
    noam "Mais pas les plaques."
    elias "Voilà."

    lysa blase "Elles sont peut-être au sas."
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    call play_stat_dialogue("j21") from _call_play_stat_dialogue
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("medium", "elias", hold=0)

    elias "J'ai regardé."
    noam "Dans une autre caisse ?"
    elias "Aussi."

    $ kd_direct.shot("close", "elias", hold=0)
    "Il fait défiler le terminal, agacé."

    noam "Le registre dit quoi ?"
    elias fatigue "Que six plaques ont été commandées automatiquement avec le reste."
    noam "Et qu'elles sont arrivées ?"
    elias "J'en sais rien. C'est justement ça que je veux vérifier."

    lysa "Tomas est encore au sas avec les listes."
    elias "Ouais."

    $ kd_direct.shot("wide", hold=0)
    "Elias se lève d'un coup."

    elias colere "Je vais le voir."

    lysa blase "Nous on continue ?"
    elias "Ouais. Il reste trois cartons."

    "Il attrape le terminal et part vers la porte."

    # Retirer Elias du groupe déclenche l'animation de sortie définie par showGroup().
    $ kd_direct.end()
    $ showGroup([
        ("elen", "content"),
        ("julian", "sourire"),
        ("lysa", "blase"),
        ("noam", "fatigue"),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("wide", hold=0)

    "Sa silhouette disparaît dans le couloir."

    elen surpris "Il a perdu quoi ?"
    $ kd_direct.shot("medium", "noam", hold=0)
    noam "Des plaques de métal."
    elen "Ah."
    julian "Et c'est grave ?"
    noam "Surtout agaçant, visiblement."
    lysa blase "Très agaçant."

    "Elen hausse les épaules et reprend un carton."

    elen "Bon. Tant qu'il nous démonte pas les murs."

    $ kd_direct.shot("medium", "julian", hold=0)
    julian rire "Ne lui donne pas d'idée."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()

    # Durée : ~3m20
    # Total : ~9m40

label _21_0_1_1_0_0_MANIFESTE:
    scene sas1 at adaptive_fullscreen with dissolve
    play music audio.music_mystery_02 fadein 1.0 fadeout 0.6 volume 1.0 if_changed

    "Quand je reviens au sas, Elias et Tomas sont penchés sur le bordereau de livraison."

    $ showGroup([
        ("elias", "colere", 0.20),
        ("tomas", "inquiet", 0.46),
        ("noam", "reflexion", 0.72),
        ("nyra", "raison", 0.94),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.two_shot("elias", "tomas", duration=.35)

    elias colere "Là. Regarde."
    tomas hesitation "Je regarde."
    elias "La ligne des plaques."
    tomas "Je l'ai."

    play sound "audio/sfx_beep.mp3" volume .16
    "Tomas agrandit le détail de la livraison."

    noam "Alors ?"
    tomas reflexion "Six plaques de renfort en alliage structurel ont bien été commandées automatiquement."
    elias "Ça je savais."
    tomas "Attends."

    "Il descend un peu plus bas."

    stop music fadeout .45
    $ kd_direct.shot("close", "tomas", hold=0)
    tomas inquiet "Et elles figurent aussi sur le bordereau d'arrivée."
    noam reflexion "Donc elles étaient dans la capsule."
    tomas "Oui. Enfin... le bordereau dit qu'elles sont arrivées avec cette livraison."
    $ kd_direct.shot("medium", "elias", hold=0)
    elias colere "Donc elles sont arrivées."

    $ kd_direct.two_shot("nyra", "tomas", duration=.35)
    nyra raison "Le registre s'arrête à la réception. Si quelqu'un a déplacé les plaques ensuite, on ne le verra pas ici."
    noam "Donc impossible de savoir où elles sont maintenant."
    tomas "Exactement."

    $ kd_direct.shot("close", "elias", hold=0)
    elias "Mais elles étaient là."

    pause 0.4

    $ kd_direct.shot("medium", "noam", hold=0)
    noam "Ça peut être une erreur sur le bordereau ?"
    tomas hesitation "Possible."
    elias colere "Tout le reste est bon."
    tomas "Je sais, mais—"
    $ kd_direct.two_shot("elias", "tomas", duration=.35)
    elias "Les vis sont là. Les fixations sont là. Les câbles sont là. Les forets sont là."
    noam inquiet "Sauf les plaques."
    elias fatigue "Sauf les plaques."

    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra "Même les caisses dont les étiquettes ne correspondaient pas ?"
    elias "Deux fois."
    noam "Trois, pour certaines."
    elias colere "Merci."

    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas reflexion "Une caisse peut avoir été ouverte avant qu'on commence à ranger."
    nyra "Ou quelqu'un a validé un bordereau qui n'était pas exact. Il faut garder cette possibilité."
    $ kd_direct.shot("medium", "elias", hold=0)
    elias "Ou quelqu'un les a prises."
    noam reflexion "Pourquoi quelqu'un ferait ça ?"

    "Elias secoue la tête, déjà agacé de ne pas avoir de réponse."

    $ kd_direct.shot("reaction", "elias", hold=0)
    elias fatigue "J'en sais rien."
    nyra raison "D'accord. Alors ne commençons pas à chercher un voleur avant d'avoir vérifié la livraison."

    "Elle pointe le terminal."

    nyra "Tomas, garde une copie du bordereau. Elias, on va voir si on peut retrouver ces plaques autrement. Pour l'instant, je ne veux pas qu'on annonce qu'elles ont été volées."

    tomas "Oui."

    "Elias souffle, pas convaincu mais incapable de contredire."

    elias colere "Ça change pas mon problème."
    noam reflexion "Les chambres."
    elias "Ouais. Il m'en restait six à fermer aujourd'hui."

    "Je mets une seconde à replacer les choses."

    noam reflexion "Tu peux utiliser autre chose ?"
    elias fatigue "Je peux bricoler."
    tomas surpris "Avec quoi ?"
    $ kd_direct.two_shot("elias", "noam", duration=.35)
    elias "Du métal."
    tomas "Merci, ça aide beaucoup."
    elias colere "Des caches, des panneaux inutilisés, des vieux morceaux de châssis. Je vais trouver."
    nyra raison "Elias, vérifie à quoi servent les pièces avant de les récupérer. Je n'ai pas envie qu'on provoque une autre panne."
    elias fatigue "Oui, maman."
    nyra colere "Je suis sérieuse. Demande à Kael si tu as un doute."
    elias fatigue "Oui. Je vérifierai."

    noam taquin "Donc on démonte le Conclave, mais proprement."
    tomas "C'est exactement ce qu'elle n'a pas dit."
    elias "Vous venez m'aider ou vous continuez à commenter ?"
    noam fatigue "Je viens."
    tomas hesitation "Moi aussi. Principalement pour t'empêcher d'arracher quelque chose d'important."
    elias "Parfait."

    "Nyra nous regarde partir, puis récupère le terminal pour finir de vérifier le reste de la livraison."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()

    # Durée : ~2m40
    # Total : ~12m20

label _21_0_1_1_0_0_RECUPERATION:
    scene bg_maintenance at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein 1.0 fadeout 0.6 volume 1.0 if_changed
    "L'après-midi se transforme en chasse au métal. Pas aux plaques disparues : Elias veut d'abord finir ce qu'il a commencé."
    $ showGroup([
        ("elias", "ecoute", 0.20),
        ("tomas", "reflexion", 0.50),
        ("noam", "fatigue", 0.80),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("wide", hold=0)
    elias ecoute "Ça."
    tomas surpris "Non."
    elias "Pourquoi ?"
    tomas "Parce que c'est le cache d'un répartiteur électrique."
    elias "Il est éteint."
    tomas "Aujourd'hui."
    $ kd_direct.shot("medium", "elias", hold=0)
    elias fatigue "Fait chier."
    "Elias passe au panneau suivant."
    elias "Ça."
    tomas "Oui."
    elias surpris "Sérieux ?"
    $ kd_direct.two_shot("tomas", "elias", duration=.35)
    tomas "C'est une plaque de protection d'un ancien support de stockage. Le support n'existe plus."
    elias "Enfin."
    "Il attrape son tournevis."
    noam "Attends, tu vas vraiment tout démonter ?"
    elias "Pas tout."
    noam "Ça me rassure énormément."
    elias "Tiens ça."
    "Je maintiens la plaque pendant qu'il retire les fixations."
    tomas reflexion "Tu sais que ça sera plus fin que les autres."
    elias "Je doublerai."
    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas "Et les attaches ne sont pas au même entraxe."
    elias "Je reperce."
    tomas "Et—"
    elias colere "Tomas."
    tomas hesitation "Oui ?"
    $ kd_direct.shot("medium", "elias", hold=0)
    elias "Si t'as une solution meilleure, je prends."
    "Tomas ouvre la bouche, réfléchit, puis la referme."
    tomas "Non."
    elias "Alors laisse-moi bricoler."
    tomas "Je te laisse bricoler. J'essaie juste d'éviter que tu transformes une chambre en court-circuit."
    elias "C'est gentil."
    "La plaque se décroche enfin."
    elias sourire "Voilà."
    noam "Une."
    elias fatigue "Il m'en faut au moins dix comme ça."
    $ kd_direct.two_shot("noam", "elias", duration=.35)
    noam "Tu viens de dire qu'il t'en restait six."
    elias "Parce que celle-là est fine. Je double."
    noam "Ah."
    tomas "Je t'avais prévenu."
    elias "Toi, ça va."
    "Tomas sourit malgré lui."
    $ kd_direct.end()
    $ hideGroup()
    scene bg_stockage at adaptive_fullscreen with dissolve

    "On passe par le stockage, puis par une réserve de maintenance que je n'avais jamais vraiment regardée. Elias récupère des panneaux, des chutes de tôle et deux morceaux d'un ancien châssis. Tomas vérifie chaque pièce avant qu'il y touche."

    $ showGroup([
        ("mara", "taquin"),
        ("ryn", "fatigue"),
        ("elias", "fatigue"),
        ("tomas", "reflexion"),
        ("noam", "fatigue"),
    ])
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.shot("wide", hold=0)

    "On croise Mara et Ryn avec une plaque presque aussi large que le couloir."

    mara taquin "Ah. Donc c'est ça, votre solution."
    ryn fatigue "Vous allez faire quoi avec ce truc ?"
    elias "Remplacer les plaques qui manquent."
    mara "Celles de la livraison ?"
    noam "Ouais."
    ryn reflexion "Vous les avez pas retrouvées ?"
    tomas "Non. Elles sont sur le bordereau d'arrivée, mais physiquement on n'a rien."
    ryn "Bizarre."
    elias colere "Merci."
    $ kd_direct.shot("medium", "mara", hold=0)
    mara taquin "Laisse-le, il vit très mal le deuil."
    elias "Vous voulez aider ou juste parler ?"

    "Ryn attrape aussitôt un bord de la plaque."

    $ kd_direct.shot("medium", "ryn", hold=0)
    ryn "Donne."
    noam surpris "Sérieux ?"
    ryn fatigue "Ça pèse rien."

    "Il soulève. Son expression change à peine, ce qui m'agace presque."

    mara taquin "Très bien, monsieur muscles. Moi, je supervise."
    elias "Non."
    mara "Trop tard."

    play sound "audio/sfx_metal_clank.mp3" volume .2
    $ kd_direct.shot("wide", hold=0)
    "À cinq dans le couloir, le transport devient surtout une question de ne pas se marcher dessus."

    elias "Tournez."
    ryn "Je tourne."
    tomas "Pas autant !"
    $ kd_direct.shot("medium", "mara", hold=0)
    mara "Vous êtes catastrophiques."
    noam "Tu peux vraiment aider, sinon."
    mara "Je vous aide moralement."

    ryn colere "Mara, pousse la porte."


    "Elle pousse la porte du stockage avec le pied et nous laisse passer."

    "Une fois la plaque posée contre le mur, Ryn essuie ses mains sur son pantalon."

    ryn "Si vous avez besoin de porter les autres, appelez-moi."
    elias "Ouais."
    mara taquin "Moi aussi."
    elias "Non."

    "Mara sourit et repart avec Ryn."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()

    # Durée : ~2m30

    # Total : ~13m30

label _21_0_1_1_0_0_DORTOIRS:
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play music audio.music_anxiety fadein 1.0 fadeout 0.6 volume 1.0 if_changed
    "En fin d'après-midi, Elias reprend son travail dans les dortoirs."
    "Je l'aide à tenir les plaques improvisées pendant qu'il perce. Tomas reste à côté avec les fixations et un air de contrôleur technique."
    $ showGroup([
        ("elias", "fatigue", 0.18),
        ("tomas", "reflexion", 0.50),
        ("noam", "fatigue", 0.82),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("elias", "noam", duration=.35)
    elias fatigue "Tiens droit."
    noam "Je tiens droit."
    elias "Non."
    noam "Elias..."
    elias colere "Tu tiens droit par rapport au mur ou par rapport à toi ?"
    noam "Au mur."
    tomas "Pas tout à fait."
    noam colere "Merci Tomas."
    tomas hesitation "Pardon."
    elias "Un peu à droite."
    $ kd_direct.shot("medium", "noam", hold=0)
    noam "Comme ça ?"
    elias "Voilà."
    "La perceuse démarre."
    $ kd_direct.shot("wide", hold=0)
    play sound sfx_drill
    "Le métal vibre contre mes paumes."
    "Quand Elias coupe enfin l'outil, il vérifie les attaches une par une."
    elias ecoute "Ça tiendra."
    tomas reflexion "Moins bien que les vraies plaques."
    elias "Oui."
    tomas "Mais ça tiendra."
    stop sound fadeout .3
    $ kd_direct.shot("medium", "elias", hold=0)
    elias "Voilà."
    noam "Il t'en reste combien ?"
    elias fatigue "Trop."
    noam "Réponse précise."
    elias "Quatre chambres si je trouve encore de quoi doubler."
    tomas inquiet "Et si tu trouves pas ?"
    elias "Je trouverai."
    "Il répond tellement vite que Tomas n'insiste pas."
    noam reflexion "Tu veux vraiment finir aujourd'hui ?"
    elias "Ouais."
    $ kd_direct.shot("medium", "noam", hold=0)
    noam "Pourquoi ?"
    elias colere "Parce que j'ai commencé."
    "Il ramasse sa perceuse."
    elias fatigue "Et parce que j'aime pas qu'un truc disparaisse pile quand j'en ai besoin."
    noam "Ça te travaille."
    elias "Évidemment que ça me travaille."
    "Il se tourne vers moi."
    elias ecoute "Je sais ce que j'ai pris. Je sais ce qui devait revenir. Si je commence à accepter que six plaques se volatilisent juste parce que 'bah peut-être', autant arrêter de tenir un stock."
    tomas reflexion "Je peux revérifier les logs ce soir."
    elias "Tu vas trouver la même chose."
    $ kd_direct.two_shot("tomas", "elias", duration=.35)
    tomas "Probablement."
    elias "Alors dors."
    tomas surpris "C'est toi qui me dis ça ?"
    elias "Ouais."
    tomas "Tu comptes dormir, toi ?"
    "Elias regarde la plaque suivante."
    elias "On verra."
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()
    # Durée : ~1m40
    # Total : ~15m10

label _21_0_1_1_0_0_SOIR:
    $ current_period = "Nuit"
    $ kd_set_light("night")
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 1.0 fadeout 0.6 volume 1.0 if_changed
    "Le soir, la cafétéria est plus silencieuse que d'habitude."
    "Les sacs ont disparu du sas. Ils sont retournés dans les chambres, souvent sans être défaits."
    "Je m'assois avec Lysa et Tomas. Elias n'est pas là ; une perceuse résonne encore de temps en temps dans les dortoirs."
    $ showGroup([
        ("lysa", "fatigue", 0.20),
        ("tomas", "hesitation", 0.50),
        ("noam", "fatigue", 0.80),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.shot("wide", hold=0)
    tomas hesitation "À cette heure-ci..."
    lysa "Non."
    tomas surpris "J'ai encore rien dit."
    lysa blase "Je sais exactement ce que t'allais dire."
    noam "Moi pas."
    lysa "Il allait nous rappeler qu'on devrait déjà être dans la navette."
    "Tomas baisse les yeux."
    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas "Oui."
    noam fatigue "Merci."
    tomas inquiet "Désolé."
    lysa "Tu vois ? Même lui regrette déjà."
    "Je laisse échapper un rire bref."
    tomas reflexion "Je comprends toujours pas pourquoi quelqu'un voudrait continuer."
    lysa fatigue "Parce que quelqu'un veut continuer."
    tomas "Oui mais pourquoi ?"
    lysa "Aucune idée."
    tomas "Ça te travaille pas ?"
    $ kd_direct.shot("close", "lysa", hold=0)
    lysa blase "Si. Mais je peux rien en faire."
    noam reflexion "Pour une fois, t'as pas une théorie catastrophique ?"
    lysa "J'en ai douze."
    noam "Et ?"
    lysa "Elles sont toutes probablement fausses."
    "Elle boit une gorgée."
    lysa fatigue "Donc je vais éviter de choisir celle qui me plaît le plus juste pour avoir quelque chose à raconter."
    tomas "C'est étonnamment raisonnable."
    lysa blase "Merci. Ça me dégoûte."
    noam "Et les plaques ?"
    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas reflexion "Je revérifierai demain."
    lysa "Pourquoi ?"
    tomas "Parce que ça m'énerve aussi."
    lysa blase "Ah. Voilà une meilleure raison."
    tomas "Le système dit qu'elles sont là. Elles sont pas là. C'est..."
    noam "Pas normal."
    tomas "Voilà."
    "Une perceuse démarre au loin."
    pause 0.4
    lysa "Et Elias va probablement démonter la station entière avant d'accepter ça."
    $ kd_direct.shot("medium", "noam", hold=0)
    noam "Il a déjà commencé."
    tomas "Techniquement, tout ce qu'il a démonté aujourd'hui était inutilisé."
    lysa blase "Tu vas vraiment défendre ça devant Kami quand il aura arraché un mur porteur ?"
    tomas surpris "Il arrachera pas un mur porteur !"
    lysa "J'espère."
    "La perceuse s'arrête."
    pause 0.5
    noam fatigue "On devait rentrer aujourd'hui."
    "Cette fois, personne ne plaisante."
    tomas inquiet "Ouais."
    $ kd_direct.two_shot("noam", "lysa", duration=.35)
    lysa fatigue "Ouais."
    "Je regarde ma tasse."
    noam "Neuf jours."
    lysa "On en a déjà fait vingt."
    noam "C'est censé me rassurer ?"
    lysa blase "Non. C'est juste des maths."
    tomas "Des maths plutôt déprimantes."
    lysa "C'est les meilleures."
    "On reste encore quelques minutes à parler de la nourriture du lendemain et du rapport que Tomas refuse d'abandonner. Personne ne reparle de la navette."
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()
    # Durée : ~1m50
    # Total : ~17m00

label _21_0_1_1_0_0_FIN_JOURNEE:
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    stop music fadeout 0.8
    "Quand je retourne vers ma chambre, Elias est toujours là."
    $ showGroup([
        ("elias", "fatigue", 0.35),
        ("noam", "fatigue", 0.65),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("elias", "noam", duration=.35)
    "Il est assis par terre devant une plaque fraîchement fixée, la perceuse posée entre ses jambes."
    noam "Tu comptes t'arrêter ?"
    elias fatigue "Ouais."
    noam "Quand ?"
    elias "Bientôt."
    noam "C'est pas une heure."
    elias "Merci Tomas."
    noam taquin "Je prends ça comme un compliment."
    "Il souffle du nez."
    $ kd_direct.shot("medium", "elias", hold=0)
    elias ecoute "J'en ai fait deux de plus."
    noam "Avec les plaques de fortune ?"
    elias "Ouais. C'est moche."
    noam "Ça te ressemble."
    elias colere "Va te coucher."
    noam "D'accord."
    "Je fais deux pas avant de me retourner."
    noam reflexion "Elias."
    elias "Quoi ?"
    noam "Si les vraies plaques réapparaissent demain..."
    $ kd_direct.shot("close", "elias", hold=0)
    elias fatigue "Je vais être très content."
    noam "Et si elles réapparaissent pas ?"
    "Il regarde le morceau de métal devant lui."
    $ kd_direct.two_shot("elias", "noam", duration=.35)
    elias "Je continuerai sans."
    noam "Ça te suffit ?"
    elias ecoute "Non."
    pause 0.3
    elias fatigue "Mais c'est mieux que de rester planté à attendre qu'on me rende ce qu'on m'a pris."
    $ kd_direct.shot("reaction", "noam", hold=0)
    "Je hoche la tête."
    noam "Bonne nuit."
    elias "Ouais."
    "Je rentre dans ma chambre."
    $ kd_direct.end()
    $ hideGroup()
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 1.0 fadeout 0.6 volume 1.0 if_changed
    "Mon sac est toujours contre le bureau. Je prends un tee-shirt propre à l'intérieur, puis je referme la fermeture sans le défaire."
    "Ce matin, je pensais ne passer que quelques heures de plus dans cette pièce. Maintenant, il me reste neuf jours."
    "Je m'allonge sans me changer complètement."
    show bg_chambre at adaptive_fullscreen, kd_cg_frame(0.53,0.28,1.0,1.055,2.2)
    think "Quelqu'un a demandé à continuer les votes."
    "Je ne sais pas qui. Six plaques ont disparu d'une livraison. Je ne sais pas pourquoi."
    "J'essaie de ne pas relier les deux juste parce qu'ils sont arrivés le même jour."
    "Je ferme les yeux."
    "Au loin, la perceuse d'Elias reprend une dernière fois."
    pause 0.8
    "Puis elle s'arrête."
    stop music fadeout 1.5
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ kd_polish_reset()
    $ flashlight_off()
    $ danger_off()
    stop sound fadeout .3
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    call end_day("22", sleeping=True) from _call_j21_stay_end_day_22
    jump _22_0_1_1_0_0_REVEIL
    # Durée : ~1m20
    # Total : ~18m20
