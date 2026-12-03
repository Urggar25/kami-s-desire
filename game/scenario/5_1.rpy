# --------------------------------------------------------------------------------------------
# JOUR 5 — 5_1.rpy
# Vote Jour 4 : OUI (libre commerce — branche 4_1)
# Réécriture THL stricte : VN japonais adapté en français, dialogues actifs, rythme oral.
# Noam = narrateur principal, parle à la première personne.
# --------------------------------------------------------------------------------------------

label _5_1_REVEIL_CHAMBRE:
    $ kd_polish_reset()

    scene bg_cg012 at adaptive_fullscreen, kd_sensory_focus(7.0, 2.3), kd_cg_frame(.5,.5,1.04,1.0,2.3) with dissolve
    play music "music/bgm_quiet_routine.mp3" fadein 2.0
    $ current_day = 5
    $ noam_has_juliette_drawing = True
    $ current_period = "Matin"
    $ kd_set_sensory("fatigue")
    $ cafeteria_food_level = "medium"

    pause 1.0

    $ blink()

    think "Aïe... J'ai l'impression que quelqu'un frappe directement contre mon crâne."

    $ blink()

    think "J'ai la bouche sèche, la nuque bloquée et beaucoup trop de lumière dans les yeux."
    think "Franchement, je l'ai bien mérité."

    # La CG est fixe : le flou subjectif remplace le mouvement de sprite.
    noam fatigue "Plus jamais je ne bois autant..."
    think "Je dis ça maintenant, mais je suis presque sûr d'avoir déjà fait cette promesse."

    $ blink()

    think "Les souvenirs d'hier soir me reviennent peu à peu. Les verres, la musique, puis cette bouteille stupide que Mara avait trouvée."

    think "Et Lysa..."

    think "J'ai vraiment participé à un jeu de la bouteille au beau milieu du Conclave. Et de mon plein gré, en plus..."

    think "Mon estomac se retourne. Il n'avait visiblement pas besoin que je lui rappelle la soirée."

    think "Puis je repense à la table ronde, et la soirée me paraît tout de suite beaucoup moins amusante."
    think "Le prochain vote concernera la libre circulation entre les districts. Elias a essayé d'en parler, Sael s'est braquée et tout est parti en vrille."

    think "Elle est partie en claquant la porte avant même qu'on puisse réellement discuter."

    think "Sael votera contre. Vu son état hier, je ne vois pas ce qui pourrait la faire changer d'avis."

    scene bg_chambre at adaptive_fullscreen, kd_sensory_pain with dissolve

    $ showGroup([("noam", "fatigue", 0.50)])

    think "Je me redresse et une douleur me traverse la nuque jusqu'au milieu du dos."

    $ kd_queue_character_motion("noam", "exhausted")
    noam fatigue "Putain... Je suis complètement cassé."

    think "Le métal froid traverse mes chaussettes."

    think "Au moins, le froid termine de me réveiller."

    think "Je bois un verre d'eau beaucoup trop vite et mon estomac manque de me le faire regretter."

    think "Aujourd'hui, nous sommes au jour cinq. Le vote aura donc lieu demain."

    think "Demain... Ça paraissait encore loin quand Kami a annoncé le sujet. Maintenant, il ne nous reste presque plus de temps."
    think "Sael ne changera pas d'avis toute seule. Je ne suis même pas sûr qu'elle accepte encore de nous écouter."

    noam fatigue "Qu'est-ce que je suis censé faire, moi... ?"

    play sound sfx_announce
    pause 1.0

    show screen kami_broadcast_ui
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    play music "music/bgm_system_override.mp3" fadein 1.0

    kami "Bonjour, mes petits diablotins ! Alors, comment vous sentez-vous ce matin ?"
    kami "Quelques maux de crâne ? Des souvenirs un peu gênants qui commencent à revenir ?"
    kami "Il faut dire que le public a été surpris par certains événements de la soirée !"

    kami "Rassurez-vous, c'est parfaitement normal ! Entre la fatigue, l'alcool, les tensions politiques et ce merveilleux jeu de la bouteille..."
    kami "Franchement, je m'étonnais presque que vous n'ayez pas craqué plus tôt !"

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "Mais assez parlé de vos performances d'hier soir. Il est temps de passer à quelque chose de plus sérieux."
    kami "Oui, je sais, moi aussi ça me déçoit. Mais il faut bien travailler un peu !"

    kami "Cette nuit, une alerte de sécurité a été déclenchée à Orbite. Quelqu'un n'a pas respecté les règles."
    kami "Le complexe C-3 a donc reçu un tout petit rappel au laser !"

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Peut-être même que c'est à cause de vous !"

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "Heureusement, aucun autre mort à déclarer. Seulement quelques personnes dans le coma qui n'ont pas réussi à enfiler leur scaphandre à temps."
    kami "Deux heures d'une ambiance absolument délicieuse !"

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "Le complexe est déjà en cours de réparation. Rien d'irréversible, tout est revenu à la normale."

    scene bg_diffusion_einstein at adaptive_fullscreen with dissolve

    kami "Enfin... À la normale pour eux."

    scene bg_diffusion_colere at adaptive_fullscreen with dissolve
    kami "Pendant que vous êtes bien en sécurité ici, d'autres continuent de risquer leur vie."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Oh, et j'ai repéré une petite poussière morale au milieu de tout ça. Un rien, ou presque."
    kami "Figurez-vous que l'un des représentants d'Orbite n'était même pas au courant de l'alerte !"
    kami "Il dormait tranquillement pendant que son district retenait son souffle."

    kami "C'est drôle, non ? Représenter des gens sans même savoir quand ils manquent presque d'air."

    scene bg_diffusion_einstein at adaptive_fullscreen with dissolve

    kami "Comme quoi... Certaines informations circulent mieux quand on reste sobre."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "La cafétéria est ouverte."
    kami "Continuez à m'amuser ! C'est peut-être la seule chose dans laquelle vous excellez !"

    scene bg_chambre at adaptive_fullscreen with dissolve
    hide screen kami_broadcast_ui
    play music "music/bgm_quiet_routine.mp3" fadein 2.0

    $ showGroup([("noam", "fatigue", 0.50)])

    think "L'écran s'éteint. Kami n'a pas prononcé son nom, mais tout le monde comprendra qu'elle parlait de Kael."

    noam fatigue "Putain... Kael."

    think "Je me lève trop vite. La chambre bascule légèrement et je dois prendre appui contre le mur."

    noam fatigue "Ouais... On va y aller doucement."

    think "Je retrouve mes chaussures et commence à les enfiler avant de réaliser qu'elles sont inversées."
    think "Bon début de journée... Je recommence, cette fois dans le bon ordre."

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_245
    scene couloir_dortoir at adaptive_fullscreen with dissolve

    $ showGroup([("noam", "fatigue", 0.50)])

    think "Une odeur de café flotte dans le couloir. Rien que d'y penser, mon estomac se retourne encore."

    think "Deux voix basses et tendues viennent des chambres."

    nyra raison "Tu ne pouvais pas le savoir."

    think "Je m'arrête."

    think "Je reconnais la voix de Nyra. Elle parle avec Kael, juste à côté de sa chambre."

    jump _5_1_KAEL_NYRA
    
# Durée : 2m15
# Total : 2h 08m 30s

label _5_1_KAEL_NYRA:

    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play music "music/bgm_calm_not_peace.mp3" fadein 2.0

    think "Kael est assis contre le mur, les yeux fixés sur sa tablette. Nyra reste debout près de lui."

    call kd_vn_cg_impact("#e4f0ff")
    scene bg_cg023 at adaptive_fullscreen, kd_cg_frame(.5,.45,1.0,1.065,5.0) with dissolve
    $ unlock_gallery_image("bg_cg023")

    kael triste "Je viens seulement de voir l'alerte dans le relevé de Kami."

    nyra raison "Kael, donne-moi la tablette deux secondes. Tu as relu ce message combien de fois depuis ton réveil ?"

    kael triste "Sept fois. J'aurais dû la voir cette nuit."

    call play_stat_dialogue("d5_1") from _call_stat_dialogue_d5_1

    nyra raison "Tu dormais."

    kael triste "J'aurais dû vérifier avant d'aller me coucher."

    nyra raison "Tu avais besoin de dormir. Et ça ne change rien à ce qui s'est passé là-bas."

    kael triste "Léa a six ans, Nyra. Cette nuit, il y avait une alerte et moi, j'étais là à..."

    kael triste "... jouer à la bouteille."

    nyra raison "Tu as passé une soirée avec nous. Ce n'est pas un crime."

    kael triste "Pendant qu'elle devait peut-être enfiler un scaphandre pour survivre."

    nyra raison "Même si tu avais passé la nuit devant cette tablette, tu n'aurais pas pu intervenir. Arrête de refaire la soirée dans ta tête, ça ne t'aidera pas."

    kael inquiet "Tu sais ce qui se passe quand un sas lâche à Orbite ?"

    nyra raison "Oui. Je le sais."

    kael inquiet "La section est isolée, les portes se verrouillent et tout le monde doit rejoindre un point de confinement."
    kael reflechit "Pour le scaphandre, il faut verrouiller le col, puis la gauche, la droite et le verrou central."
    kael inquiet "Après trente secondes, tu commences déjà à perdre tes forces. Peut-être quarante-cinq si tu es entraîné et que tu ne paniques pas."

    nyra raison "Justement, elle sait le faire. Tu as pris le temps de lui apprendre."

    kael triste "Oui."
    kael triste "C'est justement ça, le problème."

    kael triste "Elle devrait apprendre des chansons idiotes, des blagues ou ses tables de multiplication."
    kael triste "Pas une procédure pour survivre quand l'air disparaît de sa chambre."

    nyra reflechit "Tu lui as appris comment ?"

    kael triste "Comme un jeu, pendant quatre jours cet été. Elle riait chaque fois qu'elle ratait l'attache gauche."
    kael triste "Elle disait que le scaphandre lui faisait une tête de grenouille."

    nyra raison "Si elle a réussi à se protéger, c'est peut-être grâce à toi. Garde ça en tête avant de te reprocher le reste."

    kael triste "Elle a six ans."

    nyra raison "Je sais qu'elle a six ans. C'est pour ça que je veux que tu sois en état de lui parler si on arrive à la joindre."

    think "Nyra ne lui promet pas que tout va bien. Kael ne la croirait pas."

    nyra reflechit "Attends, montre-moi le plan du module C-3. C'est bien celui des logements ?"

    kael triste "Oui. Il est dans le bloc réservé aux familles."

    nyra reflechit "Il y avait combien de personnes dans ce module ?"

    kael triste "Cent quarante."
    kael triste "Dont Léa."

    nyra reflechit "Et si le reste de la station perd de la pression, on peut isoler cette partie ?"

    kael inquiet "Oui. Il y a sept modules : quatre résidentiels, deux de production et un central. Chaque jonction possède ses propres sas."
    kael triste "Si une section est compromise, elle peut rester isolée plusieurs jours."

    nyra raison "D'accord. Au moins, les protections ont fonctionné cette nuit."

    kael triste "Ouais, heureusement. Cette fois."

    nyra neutre "Oui. Cette fois."

    kael triste "Tu vois ? Même toi, tu dis « cette fois »."

    nyra raison "Kael, tu me demandes ce que j'en pense. Je ne vais pas t'inventer une garantie que je n'ai pas."

    $ kd_queue_character_motion("kael", "sigh")
    kael fatigue "Charmant."

    nyra raison "Je peux me taire si tu préfères. Mais tu m'as demandé de rester."

    kael triste "Je pourrai demander à la contacter ce soir."
    kael triste "Pendant les protocoles, les communications sont coupées ou filtrées."

    nyra raison "On va demander un appel à Kami. Elle peut refuser, mais prépare quand même ce que tu veux dire à Léa."

    kael triste "Que je suis désolé."

    nyra raison "Pourquoi ?"

    kael triste "Parce que je n'étais pas là quand elle avait peut-être besoin de moi."

    nyra raison "Tu pouvais réellement réparer le sas d'ici ? Réfléchis avant de me répondre."

    kael triste "Non, évidemment."

    nyra raison "Alors, si on obtient cet appel, demande-lui comment elle va avant de lui parler de tes regrets. Elle sera déjà contente de t'entendre."

    kael triste "..."

    kael triste "Tu pourrais essayer d'être un peu moins dure."

    nyra neutre "Et mange quelque chose. Tu te fais du mal pour rien depuis ce matin."

    think "Kael laisse échapper un petit rire. Il ne va pas mieux, mais au moins il relève enfin les yeux."

    kael triste "J'ai la tête qui tourne."

    nyra taquin "Attends, tu parles de ta cuite ou de la station ?"

    kael fatigue "Les deux."

    nyra taquin "On m'a déjà conseillé de reboire le lendemain. Ne fais surtout pas ça. Je ne me suis jamais sentie aussi mal."

    kael triste "Tu veux me tuer ? Déjà que…"

    think "Kael devient rouge. Visiblement, un autre souvenir de la veille vient de lui revenir."

    kael triste "Rien."

    nyra raison "Ah, ça y est. Je crois que tu te souviens de la soirée."

    kael triste "Ne te moque pas."

    nyra raison "Je ne te reproche rien. J'ai passé un bon moment moi aussi, et je ne vais pas m'en excuser."

    show bg_cg023 at adaptive_fullscreen, kd_cg_frame(.5,.45,1.065,1.0,1.1)
    "Kael se relève lentement."

    scene couloir_dortoir at adaptive_fullscreen with dissolve

    $ showGroup([("kael", "calme", 0.65), ("nyra", "raison", 0.45), ("noam", "neutre", 0.15)])

    kael calme "Bon."
    kael calme "Je vais essayer d'avaler un bout."
    kael calme "Après... je verrai."

    nyra raison "On règle ce qu'on peut régler maintenant. Pour le reste, on verra."

    think "Il passe devant moi sans rien dire. À son regard, je comprends qu'il sait que j'ai tout entendu."

    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.leave("kael")
    $ kd_direct.two_shot("nyra", "noam", duration=.35)

    nyra raison "Noam, depuis combien de temps tu es là ?"

    noam inquiet "Oui."

    nyra neutre "D'accord. Garde ça pour toi, s'il te plaît."

    noam inquiet "Bien ?"

    nyra raison "Oui."
    nyra raison "À Orbite, on apprend vite à ne pas laisser quelqu'un gérer une crise seul. Kael avait surtout besoin qu'on reste avec lui."

    noam inquiet "Tu n'y es pas allée doucement."

    nyra raison "J'aurais pu lui dire que tout allait bien. Il m'aurait demandé de sortir."

    $ kd_direct.leave("nyra")
    $ kd_direct.end()

    think "Nyra suit Kael à quelques mètres. Elle garde un œil sur lui sans le lui faire remarquer."

    think "Cent quarante personnes vivent dans ce module. Et parmi elles, Léa, sa petite sœur de six ans."

    think "Pas étonnant qu'il culpabilise... Nous sommes enfermés ici à décider du monde pendant que nos proches continuent d'en subir les règles."

    $ unlock_codex_page("complexe_c")

    jump _5_1_CAFETERIA_MATIN

# Durée : 3m30
# Total : 2h 12m 00s

label _5_1_CAFETERIA_MATIN:
    call KD_ROUTE_J5_LYSA from _call_optional_kd_route_j5_lysa
    call START_EXPLORATION_LIBRE("_5_1_CAFETERIA_MATIN_ARRIVEE", title="Rejoindre la cafétéria", destination_room="cafeteria") from _call_nav_j5_alt_cafeteria

label _5_1_CAFETERIA_MATIN_ARRIVEE:

    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_248
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music "music/bgm_soft_neon_morning.mp3" fadein 2.0

    $ showGroup([
        ("noam", "fatigue"),
        ("kael", "neutre"),
        ("elen", "fatigue"),
        ("ryn", "blase"),
        ("tomas", "hesitation"),
        ("lysa", "blase"),
        ("iris", "fatigue"),
        ("julian", "detendu"),
        ("sael", "neutre"),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("wide", hold=0)

    think "Dans la cafétéria, tout le monde semble regretter la soirée d'hier. Certains ont à peine touché à leur plateau."

    $ kd_direct.two_shot("elen", "kael")
    $ kd_listen("elen", "kael", "hesitate")
    elen fatigue "Kael..."

    kael triste "Oui. J'ai vu."

    elen inquiet "Je voulais pas... Enfin, hier, personne ne savait et... ça va ?"

    kael triste "Pas vraiment. Mais ça finira par aller."

    ryn blase "Donc non."

    kael triste "Donc j'aimerais manger tranquillement."

    $ kd_queue_character_motion("elen", "nervous")
    elen fatigue "D'accord. Oui. Mange. Je peux te trouver un truc sucré si— non. Mange d'abord."

    ryn blase "Moi, c'est Limen qui me fait flipper."

    elen inquiet "À cause des marchés ?"

    ryn blase "À cause des files. Regarde l'écran, les gens attendent encore devant les anciens centres de distribution."
    ryn blase "Ils pensent toujours qu'on va leur donner quelque chose..."

    elen inquiet "Kami a dit que les marchés commençaient à fonctionner. Il faut peut-être juste leur laisser un peu de temps."
    elen reflexion "Ça va forcément finir par démarrer..."

    ryn blase "Les marchés fonctionnent seulement pour ceux qui ont quelque chose à vendre. Les autres n'ont plus rien."
    ryn blase "On a remplacé les files de rationnement par des files de gens qui ne peuvent rien acheter. Super changement."

    elen inquiet "Ryn… non, il faut juste—"

    ryn blase "Quoi ? C'est vrai, non ?"

    tomas hesitation "Euh... Techniquement, les premières tensions étaient prévisibles."
    tomas hesitation "Quand on remplace un système aussi rapidement, il y a forcément un temps d'adaptation."

    ryn blase "Et ton modèle, il a mangé ce matin ?"

    tomas hesitation "Je... C'est une image ou une vraie question ?"

    ryn blase "Les deux."

    tomas hesitation "Alors... non. Enfin, un modèle ne mange pas."

    ryn blase "Voilà. Sauf que les gens, eux, ont besoin de manger aujourd'hui."

    kael triste "Ryn."

    ryn blase "Quoi ? J'ai pas crié."

    tomas hesitation "Non, mais... l'effet était très proche."

    think "Tomas baisse les yeux. Personne ne cherche à défendre le résultat du vote."

    $ kd_direct.shot("reaction", "noam", hold=0)
    think "Je m'installe avec une ration devant moi. Rien que l'odeur me coupe presque l'appétit."

    lysa blase "Tu as vraiment une sale tête."

    noam taquin "Merci. J'ai préféré ne pas consulter le miroir ce matin."

    $ kd_queue_character_motion("iris", "exhausted")
    iris fatigue "Non, mais vraiment."

    noam taquin "Oui, Iris, j'avais compris le diagnostic."

    lysa blase "Si ça peut te rassurer, Dionysos n'a épargné personne."

    iris fatigue "Parle pour toi."

    lysa blase "Je parlais surtout pour toi."

    iris fatigue "Pff."

    noam taquin "C'est beau, cette solidarité féminine."

    iris fatigue "Solidarité ? Tu parles."
    iris fatigue "Madame n'a pas besoin d'effort pour être belle. Il suffisait de voir sa tête hier soir."

    think "Je préférerais vraiment éviter de repenser à ce qui s'est passé hier soir..."

    $ kd_direct.end()
    show bg_cg019 at memory_fade(1.5, 2.0, 1.5)

    pause 6.0
    hide bg_cg019

    play sound sfx_door volume 0.75

    think "Une porte s'ouvre derrière nous au moment où mon visage commence à chauffer. Ça me donne au moins une excuse pour me retourner."

    julian detendu "Bonjour à tous."

    think "Julian a l'air beaucoup trop en forme par rapport au reste de la pièce."

    julian detendu "Voilà donc comment vous m'accueillez ?"
    julian sourire "J'ai simplement décidé de ne pas me laisser vaincre par une gueule de bois."

    lysa blase "Personne ne transcende rien. Tu fais juste mieux semblant que nous."

    julian detendu "Savoir faire semblant est déjà une compétence politique."

    ryn blase "Ou un défaut."

    julian detendu "Parfois, les deux sont utiles."

    julian detendu "Le vote a lieu demain. On ne va pas passer toute la journée à faire semblant de penser à autre chose."

    iris fatigue "Rends-nous service : tais-toi jusqu'à ce que les antalgiques fonctionnent."

    julian detendu "Je pourrais. Mais je ne le ferai pas."
    julian sourire "S'il faut encore échouer, autant le faire après avoir réellement défendu quelque chose."

    lysa blase "Je préférerais qu'on attende au moins que les antalgiques fassent effet avant de repartir au combat."

    noam taquin "J'aime pas l'admettre, mais Julian n'a pas complètement tort."
    noam inquiet "Demain arrive beaucoup trop vite."

    think "Au bout de la table, Sael reste silencieuse. Elle ne regarde même pas Julian lorsqu'il prononce son nom."

    $ kd_set_sensory()
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("field", "julian", duration=.20, hold=0)
    julian detendu "Sael."

    sael mefiant "Non."

    julian detendu "Je n'ai pas encore posé la question."

    $ kd_direct.shot("reverse", "sael", duration=.20, hold=0)
    sael mefiant "Tu allais encore me demander de changer d'avis. Alors je préfère te répondre tout de suite."
    sael mefiant "Non."

    ryn blase "Au moins ça a le mérite d'être clair."

    julian sourire "Je voulais seulement reprendre la discussion d'hier."

    $ kd_direct.fixed_close("sael", duration=.25)
    sael determine "Je n'ai rien de plus à ajouter."

    elen inquiet "Sael, on peut juste écouter ? Sans crier, sans porte qui claque, sans— enfin, juste écouter ?"

    sael determine "Je vous écouterai si vous avez quelque chose de nouveau à dire. Mais je ne changerai pas d'avis seulement pour vous rassurer."

    julian detendu "Personne ne t'oblige. Mais le collectif mérite—"

    sael determine "Alors n'insiste pas. Répéter les mêmes arguments ne les rendra pas meilleurs."

    $ kd_direct.unlock()
    $ kd_direct.shot("reaction", "julian", duration=.25, hold=0)
    think "Julian conserve son sourire, mais détourne légèrement le regard."

    $ kd_direct.end()
    julian detendu "Très bien."
    julian detendu "Nous reprendrons cette conversation plus tard."

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.leave("julian")

    sael mefiant "Tu pourras parler si tu le souhaites. Ça ne veut pas dire que je te répondrai."

    $ kd_direct.leave("sael")

    lysa neutre "Même notre premier réveil dans le Conclave était plus agréable que ce petit-déjeuner."

    iris taquin "Je regrette presque la bouteille. C'est dire le niveau de catastrophe."

    lysa blase "Vexée de ne pas avoir été choisie ?"

    iris rire "Moi vexée ? Et puis quoi encore."
    iris taquin "Et pour embrasser qui d'abord ?"

    lysa blase "Aucune préférence ? Dommage."
    lysa taquin "Pour information, Noam embrasse mieux qu'il ne répond aux questions. Ce n'est pas très difficile, cela dit."

    noam taquin "Je vais..."
    noam taquin "Très loin."

    iris taquin "Oh ? Il fuit."

    lysa taquin "Il bat en retraite."

    noam taquin "J'ai juste terminé de manger. Et je vais partir avant que ça empire."

    think "Je récupère mon plateau et manque presque de rentrer dans une chaise en m'éloignant. Elles éclatent de rire derrière moi."

    $ kd_direct.end()
    jump _5_1_TEMPS_LIBRE

# Durée : 2m15
# Total : 2h 14m 15s

label _5_1_TEMPS_LIBRE:

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_cafeteria", "couloir_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_249
    scene couloir_cafeteria at adaptive_fullscreen with dissolve

    think "J'ai encore toute la matinée devant moi. Je devrais trouver quelque chose à faire avant que la discussion ne reprenne."

    call START_FREE_TIME("_5_1_INFIRMERIE_KAEL") from _call_START_FREE_TIME_5_1

# Durée : 0m15
# Total : 2h 14m 30s

label _5_1_INFIRMERIE_KAEL:
    $ current_period = "Après-midi"

    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    play music "music/bgm_world_decline.mp3" fadein 1.5

    $ showGroup([
        ("elias", "panique", 0.70),
        ("noam", "inquiet", 0.30),
    ])

    think "Je quitte la cafétéria sans destination. J'avais seulement besoin de ne plus être là."

    think "Sael refuse toujours de discuter et Julian reviendra forcément à la charge. Moi, j'ai trop mal au crâne pour continuer à les écouter."

    think "Des pas rapides me rattrapent."

    elias inquiet "Noam."

    noam inquiet "Elias ?"

    elias inquiet "Viens à l'infirmerie. Vite."

    noam inquiet "Qu'est-ce qui—"

    elias inquiet "Kael."

    noam inquiet "Quoi, Kael ?"

    elias inquiet "Il s'est explosé la main contre un mur. Il y a du sang partout."

    noam inquiet "Merde."

    $ kd_queue_character_motion("elias", "emphasis")
    elias fatigue "Ouais. Viens vite."

    hide elias
    with moveoutright

    "Elias repart ; je le suis."

    call MAYBE_PLAY_SCRIPTED_DOOR("infirmerie", "bg_infirmerie") from _call_MAYBE_PLAY_SCRIPTED_DOOR_251
    scene bg_infirmerie at adaptive_fullscreen with dissolve
    play music "music/bgm_cold_metadata.mp3" fadein 1.0

    $ showGroup([
        ("kael", "triste"),
        ("nyra", "neutre"),
        ("mara", "stress"),
        ("elias", "inquiet"),
        ("noam", "inquiet"),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.shot("wide", hold=0)

    think "L'odeur de désinfectant me donne presque immédiatement la nausée."

    "Kael est assis sur le lit d'examen, la main droite enveloppée d'une compresse rouge."

    think "Mara fouille dans une armoire pendant que Nyra reste près de Kael. Elias, lui, s'est collé contre le mur."

    noam inquiet "Kael."

    kael fatigue "Salut."

    noam inquiet "...Salut ?"

    kael triste "Je n'ai rien trouvé de mieux."

    $ kd_direct.two_shot("mara", "kael", duration=.3)
    mara stress "Le mur, par contre, tu l'as trouvé sans difficulté."

    noam inquiet "Un mur ?"

    mara taquin "Monsieur a frappé dans un mur. Plusieurs fois, parce qu'une seule ne suffisait visiblement pas."
    mara agace "Le mur n'a rien. Sa main, par contre..."

    kael triste "Je te remercie pour cette synthèse."

    mara agace "J'essaie surtout de l'empêcher de foutre du sang partout. Et accessoirement de sauver sa main."

    noam inquiet "Pourquoi tu as fait ça ?"

    kael triste "Kami a refusé ma demande."

    noam inquiet "Quelle demande ?"

    $ kd_direct.fixed_close("kael", duration=.4)
    kael triste "Contacter Léa."

    kael triste "Je ne demandais même pas une vraie conversation. Seulement trente secondes pour savoir si elle allait bien."

    noam inquiet "Et elle a dit non ?"

    kael triste "Communications familiales hors priorités du Conclave. Interdites par le règlement."
    $ unlock_codex_page("communications_familiales", with_notification=False)

    kael triste "Et les représentants doivent éviter les distractions émotionnelles avant un vote important."

    think "Kami a trouvé une règle assez froide pour transformer son inquiétude en simple distraction."

    $ kd_direct.unlock()
    $ kd_direct.shot("reaction", "nyra", duration=.35, hold=0)
    $ kd_listen("elias", "nyra", "suspicion")
    elias inquiet "Il est sorti de la salle de communication et là…"

    kael triste "Et j'ai frappé un mur."

    mara taquin "Et tu as frappé un mur. Bravo."

    kael triste "Ouais. C'était pas la meilleure décision de ma vie."

    "Mara revient avec du désinfectant et retire la compresse."

    $ kd_direct.two_shot("mara", "kael", duration=.22)

    $ kd_queue_character_motion("kael", "recoil")
    kael surpris "Aïe."

    mara taquin "J'ai pas touché."

    $ kd_queue_character_motion("kael", "exhausted")
    kael fatigue "Je prends de l'avance."

    mara agace "Arrête de prendre des initiatives."

    think "Mara commence à nettoyer la plaie. Kael regarde ailleurs et sa main continue de trembler."

    $ kd_direct.fixed_close("kael", duration=.35)
    noam inquiet "Tu penses qu'elle est en danger ?"

    kael triste "Je ne sais pas. Aucune information exploitable."

    noam inquiet "Le module s'est isolé correctement ?"

    kael triste "Oui."
    kael inquiet "Normalement."

    kael triste "Normalement, un sas ne lâche pas en pleine nuit. Et une enfant de six ans ne devrait pas avoir à enfiler un scaphandre en trente secondes."
    kael triste "Je devrais au moins pouvoir lui demander si elle va bien."

    kael triste "Rien de tout ça ne devrait être normal."

    elias inquiet "Si j'ai compris, les modules résidentiels tiennent plusieurs jours isolés."
    elias inquiet "Donc si le protocole a fonctionné, ils ne sont plus en danger immédiat. Au moins, on sait ça."

    kael triste "Je sais."

    $ kd_direct.unlock()
    $ kd_direct.shot("reaction", "elias", duration=.35, hold=0)
    think "Elias se tait brusquement et fixe le plafond. Toute cette histoire semble le mettre particulièrement mal à l'aise."

    $ kd_direct.shot("wide", hold=0)
    mara neutre "Bon."
    mara neutre "Ta main va survivre. Je ne sens pas de fracture et tu n'auras pas besoin de points."
    mara taquin "Par contre, tu vas avoir un bleu énorme."
    mara agace "Ne recommence pas."

    kael triste "Compris."

    mara agace "Mauvaise réponse."

    kael triste "… Pardon ?"

    mara agace "« Compris », ça ne veut rien dire. Je veux t'entendre dire que tu ne recommenceras pas."

    kael triste "Je ne recommencerai pas."

    mara agace "C'est déjà mieux."

    think "Mara serre le bandage. Kael observe sa main sans parvenir à la garder immobile."

    kael triste "Je suis pas sûr d'être utile demain."

    noam inquiet "Pour le vote ?"

    kael triste "Oui."

    kael triste "Je pensais savoir ce que je voulais voter."

    kael triste "Maintenant, je pense à Orbite, à Léa, à Kami... Je n'arrive plus à séparer tout ça du vote."

    kael triste "Si je vote demain, je ne saurai même pas si c'est vraiment mon choix ou seulement ma peur."

    nyra raison "Kael, pose la tablette. Tu peux te reposer avant de décider."

    mara stress "Demain n'est pas exactement la journée idéale pour rester au lit."

    nyra raison "Je n'ai jamais dit que c'était une bonne solution. Je rappelle juste qu'il peut s'abstenir."

    elias inquiet "La participation n'est pas obligatoire ?"

    think "Elias pose la question mécaniquement, puis découvre nos regards."

    nyra raison "Attendez. Regardez les règles sur vos tablettes : un bulletin absent est simplement retiré du décompte."

    kael triste "Mais si je ne vote pas…"

    nyra raison "Kael, ton absence sera enregistrée, mais ce n'est pas un vote contre. Ça revient à t'abstenir."

    mara mefiant "Tu dis ça comme si c'était simple."

    nyra raison "Non, ne me fais pas dire ça."
    nyra raison "Je vous explique la règle. Je ne suis pas en train de choisir à sa place."

    think "Tout le monde se tait. Cette règle n'avait encore jamais semblé aussi importante."

    noam inquiet "Kami demande l'unanimité des votes exprimés."

    think "Je le dis presque pour moi. Si quelqu'un ne participe pas, il ne peut pas empêcher un texte d'être adopté."

    nyra raison "Oui, c'est ce que prévoit le règlement."

    think "Mara réfléchit. Elias baisse les yeux. Kael semble déjà avoir pris sa décision."

    kael calme "Je vais voter."

    nyra raison "Tu veux vraiment le faire venir dans cet état ?"

    kael triste "Oui."

    kael triste "Si je reste dans ma chambre, je passerai la nuit à recalculer l'impossible."
    kael triste "Je préfère être là."

    think "Nyra n'insiste pas. Elle voulait lui rappeler qu'il avait le choix, pas décider à sa place."

    mara agace "Avant de voter, tu dors."
    mara agace "Tu manges. Tu te reposes."
    mara agace "Et par pitié, tu mets cette main au repos."

    kael triste "C'est beaucoup de contraintes."

    mara agace "J'en ai d'autres en réserve si tu veux."

    kael triste "Non. Ça ira."

    think "Kael baisse les yeux vers sa main bandée."

    kael triste "Je veux juste savoir si elle va bien."

    think "Personne ne répond. Mara ferme sa trousse. Nyra reste."

    think "Elias fixe ses lacets depuis plusieurs secondes. Il évite surtout de regarder Kael."

    think "Personne ne peut lui garantir que Léa va bien. Alors personne ne répond."

    elias fatigue "Je…"

    elias fatigue "J'ai laissé un truc allumé. En maintenance."

    think "Personne ne lui offre cette sortie."

    elias fatigue "Un outil. J'ai peut-être laissé un outil allumé."

    mara agace "Elias."

    elias inquiet "Ouais."

    mara agace "T'as l'air vert."

    elias fatigue "Je suis fatigué. C'est tout."

    mara agace "C'est pas la fatigue."

    elias fatigue "Mais l'outil—"

    mara agace "Y'a aucun outil."

    elias fatigue "J'ai dit peut-être."

    kael triste "Elias."

    elias inquiet "Ouais."

    kael triste "Merci d'être venu."

    think "Elias ouvre la bouche puis la referme. Il semble chercher une réponse qui ne vient pas."

    elias fatigue "... C'est rien."

    hide elias
    with moveoutleft

    think "Il quitte la pièce beaucoup trop vite. Mara le suit du regard."

    mara agace "Il fait toujours ça dès que quelqu'un va mal."

    noam inquiet "Il est parti en trente secondes."

    mara agace "Même pas trente secondes. C'est peut-être un record."

    kael triste "Il est quand même venu."

    think "Mara range sa trousse. Malgré ses remarques, elle paraît soulagée que Kael n'ait rien de grave."

    mara agace "Noam."

    noam inquiet "Ouais."

    mara agace "Viens."

    noam inquiet "Où ?"

    mara agace "Dehors."
    mara agace "Avant qu'on invente un cinquième problème."

    $ kd_direct.end()
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_infirmerie", "couloir_infirmerie") from _call_MAYBE_PLAY_SCRIPTED_DOOR_252
    scene couloir_infirmerie at adaptive_fullscreen with dissolve
    play music "music/bgm_calm_not_peace.mp3" fadein 1.5

    $ showGroup([("mara", "stress", 0.35), ("noam", "neutre", 0.65), ("elias", "fatigue", 0.15)])

    think "La porte se referme sur Kael et Nyra."

    think "Elias est adossé au mur, les bras croisés. Il respire lentement et son visage a encore perdu quelques couleurs."

    noam inquiet "Ça va ?"

    elias inquiet "Ouais."

    noam inquiet "T'es blanc."

    elias fatigue "Je suis toujours pâle."

    noam inquiet "Non."

    elias inquiet "… Non."

    mara agace "Rentre te coucher Elias."

    elias inquiet "J'allais—"

    mara agace "Elias."

    elias fatigue "… Ouais. D'accord."

    hide elias
    with moveoutleft

    think "Mara le regarde partir et souffle."

    mara agace "J'aime pas cette journée."

    noam inquiet "Moi non plus."

    mara agace "Kael qui se blesse."
    mara agace "Kami qui refuse trente secondes de communication."
    mara agace "Elle pouvait faire une exception à ses foutues règles. Il demandait seulement trente secondes pour parler à sa sœur."

    mara agace "Kael devrait se reposer. Mais je comprends aussi qu'il veuille être là demain."
    mara agace "Je n'avais jamais fait attention au fait qu'une absence était simplement retirée du décompte..."

    think "Elle s'arrête là, mais nous pensons visiblement à la même chose."

    mara agace "Je retourne vérifier qu'il tape pas dans un deuxième mur."

    noam inquiet "Bonne idée."

    mara agace "Et je refuse de lui refaire un bandage demain. S'il refrappe dans un mur, je le laisse se débrouiller."

    hide mara
    with moveoutright

    think "Mara retourne auprès de Kael. Je récupère de quoi manger, puis regagne ma chambre."

    jump _5_1_CHOIX_CHAMBRE

# Durée : 4m00
# Total : 2h 18m 30s

label _5_1_CHOIX_CHAMBRE:

    $ current_period = "Soir"
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_253
    scene bg_chambre at adaptive_fullscreen with dissolve

    think "Je retrouve enfin ma chambre et son silence. Après cette journée, c'est exactement ce qu'il me faut."

    think "Je laisse mes affaires sur le bureau et file sous la douche."

    scene bg_cg011 at adaptive_fullscreen, kd_cg_frame(.5,.5,1.0,1.045,4.0) with dissolve

    pause 1.0

    think "L'eau chaude détend lentement ma nuque. C'est bien la seule chose qui fonctionne correctement aujourd'hui."

    think "J'y reste beaucoup plus longtemps que nécessaire."

    think "Je repense à la main bandée de Kael, à Elias dans le couloir, puis au vote qui nous attend demain."

    scene bg_chambre at adaptive_fullscreen with dissolve

    think "Je m'habille et m'apprête à m'effondrer sur le lit."

    think "Et puis je le vois."

    play sound "audio/sfx_paper.mp3" volume 0.6
    "Un papier plié en deux a été glissé sous la porte."

    think "Je le ramasse."

    think "Une seule phrase a été imprimée dessus. Il n'y a ni nom ni signature."

    $ cam_move(fx=.5, fy=.55, z=1.12, t=.45)
    "« Sont retirés des bulletins exprimés les abstentions et les absences au vote. »"

    think "Je la relis plusieurs fois pour être certain d'en comprendre le sens."

    think "La phrase est tirée mot pour mot du règlement. Quelqu'un l'a choisie puis l'a glissée sous ma porte sans se montrer."

    think "Qui a fait ça ? Et pourquoi me l'envoyer à moi ?"

    think "Plus je la regarde, moins elle ressemble à un simple rappel du règlement."

    think "Une personne absente ne vote ni pour ni contre. L'unanimité ne concerne que ceux qui participent réellement au vote."

    think "Je pose le papier sur le bureau, mais l'idée est déjà là."

    think "Sael votera contre. Elle nous l'a dit clairement et rien ne semble pouvoir la faire changer d'avis."

    think "Mais si elle ne participe pas au vote, son opposition ne comptera pas."

    think "C'est simple. Beaucoup trop simple. Et quelqu'un voulait clairement que j'arrive à cette conclusion."

    think "Je reprends le papier et relis la phrase une nouvelle fois. Elle ne dit rien de plus, évidemment."

    think "Aucune signature. Aucune explication. Seulement une manière d'empêcher Sael de voter."

    think "L'infirmerie se trouve à deux couloirs d'ici. Je pourrais peut-être y trouver de quoi retenir Sael dans sa chambre demain..."

    think "Je repose le papier et m'assieds au bord du lit. Est-ce que je suis réellement en train d'envisager ça ?"


    $ cam_reset(t=.25)
    menu (screen="critical_choice", noam_expr="hesitation", cc_targets={"Aller à la pharmacie.":{"label":"_5_1_PHARMACIE","pack":"origine"},"Aller se coucher.":{"label":"_5_1_FIN_JOURNEE","pack":"origine"}}):
        "Que devrais-je faire ?"

        "Aller à la pharmacie.":
            jump _5_1_PHARMACIE

        "Aller se coucher.":
            jump _5_1_FIN_JOURNEE

# Durée : 0m45
# Total : 2h 19m 15s

label _5_1_PHARMACIE:
    $ current_period = "Nuit"
    $ kd_set_light("night")

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_infirmerie", "couloir_infirmerie") from _call_MAYBE_PLAY_SCRIPTED_DOOR_255
    scene couloir_infirmerie at adaptive_fullscreen with dissolve

    think "Le couloir est vide. Les lumières bleues au sol sont les seules à rester allumées pendant la nuit."

    think "Je marche lentement pour éviter de faire du bruit. À cette heure-ci, la moindre porte pourrait réveiller quelqu'un."

    think "Si je croise quelqu'un, je dirai que je n'arrive pas à dormir et que je cherche seulement un somnifère."

    think "Ce n'est même pas totalement faux. Pourtant, j'ai déjà l'impression de préparer un mensonge."

    think "Je traverse le couloir B, puis le C, sans croiser personne."

    call MAYBE_PLAY_SCRIPTED_DOOR("infirmerie", "bg_infirmerie") from _call_MAYBE_PLAY_SCRIPTED_DOOR_256
    scene bg_infirmerie at adaptive_fullscreen with dissolve

    think "L'infirmerie est plongée dans la pénombre. L'odeur de désinfectant est toujours aussi forte."

    think "Le lit est vide et la compresse ensanglantée a disparu. Mara a dû tout nettoyer avant de partir."

    think "Les quatre armoires vitrées sont fermées, mais pas verrouillées. Il faut pouvoir les ouvrir rapidement en cas d'urgence."

    think "Et moi, je suis sur le point de profiter de cette sécurité."

    think "La première armoire contient des antalgiques, des anti-inflammatoires et des antihistaminiques. Rien qui puisse m'aider."

    think "Dans la deuxième, je trouve des antispasmodiques, des antibiotiques et du Zolpidem."

    think "Voilà mon somnifère. J'en prends un comprimé pour pouvoir réellement dormir ce soir."

    think "Je pourrais m'arrêter là et retourner dans ma chambre. Pourtant, j'ouvre l'armoire suivante."

    think "Elle contient plusieurs traitements digestifs. Les boîtes se ressemblent presque toutes."

    think "Je commence à lire les étiquettes."

    think "Un anti-diarrhéique en gélules. Juste à côté, un laxatif présenté exactement sous la même forme."

    think "Je pose les deux boîtes côte à côte. Même taille, mêmes gélules. Seule l'étiquette permet de les différencier."

    think "Si quelqu'un prenait du Bisacodyl en pensant avaler du Lopéramide..."

    think "Demain matin, quelques heures avant le vote, cette personne serait incapable de quitter sa chambre."

    scene bg_cg024 at adaptive_fullscreen, kd_night_cg, kd_cg_frame(.5,.5,1.0,1.08,3.5) with dissolve
    $ unlock_gallery_image("bg_cg024")

    think "Je commence à échanger le contenu des deux boîtes."

    think "Je le fais lentement, en vérifiant chaque gélule. Je ne veux laisser aucune trace."

    think "Je referme les boîtes et les replace exactement au même endroit."

    scene bg_infirmerie at adaptive_fullscreen with dissolve

    think "Avant de refermer l'armoire, mon regard s'arrête sur plusieurs sachets de poudre soluble."

    think "Ce serait beaucoup plus facile à verser dans une boisson que les gélules."

    think "Il faudra encore trouver comment l'utiliser demain, et surtout à quel moment."

    think "Je prends deux sachets et les glisse dans ma poche avec le somnifère."

    think "Je referme l'armoire."

    think "Une fois l'armoire refermée, tout paraît exactement comme avant."

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_infirmerie", "couloir_infirmerie") from _call_MAYBE_PLAY_SCRIPTED_DOOR_258
    scene couloir_infirmerie at adaptive_fullscreen with dissolve

    think "Le couloir est toujours vide lorsque je quitte l'infirmerie."

    think "Je rentre dans ma chambre sans croiser personne."

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_259
    scene bg_chambre at adaptive_fullscreen with dissolve

    think "Je pose les sachets à côté du papier. Ce qui n'était qu'une idée est maintenant réellement possible."

    think "Je les regarde."

    think "Quelqu'un savait peut-être que je finirais par fouiller l'infirmerie en pleine nuit."

    think "Qui ?"

    think "Je n'en sais rien. Mais je finirai bien par le découvrir."

    think "J'avale le somnifère, m'allonge et fixe le plafond."

    think "Pour une fois, je dors."

    $ kd_polish_reset()
    call end_day("6", sleeping=True) from _call_end_day_8
    jump _6_1_1_REVEIL_CHAMBRE

# Durée : 2m30
# Total : 2h 21m 45s

label _5_1_FIN_JOURNEE:

    scene bg_chambre at adaptive_fullscreen with dissolve

    think "Je reste dans ma chambre. Le papier est toujours posé sur le bureau, devant moi."

    think "Je le regarde encore."

    think "« Sont retirés des bulletins exprimés les abstentions et les absences au vote. »"

    think "Je le repose face contre le bureau."

    think "Quelqu'un voulait que je comprenne comment écarter Sael du vote."

    think "Je ne vais pas le faire."

    think "Sael votera contre. D'autres aussi, peut-être. Le texte ne passera probablement pas."

    think "À vrai dire, son rejet est presque certain."

    think "Mais empêcher quelqu'un de voter ne rendrait pas le résultat plus juste. Cela permettrait seulement d'obtenir celui que je veux."

    think "À quoi servirait de défendre la liberté de circulation si je commence par retirer sa voix à quelqu'un ?"

    think "Je me déshabille et m'allonge."

    think "Je fixe le plafond."

    think "Demain, chacun votera comme il le souhaite. Même si cela signifie encore échouer."

    think "Dans le noir, j'entends seulement le bourdonnement de la station à travers les murs."

    think "Léa a six ans et elle sait enfiler un scaphandre en trente secondes. C'est le genre de chose que notre monde apprend à ses enfants."

    think "Je retourne le problème dans tous les sens, mais aucune réponse ne me paraît vraiment acceptable."

    $ blink()

    think "Je ferme les yeux."
    $ blink()

    $ kd_polish_reset()
    call end_day("6", sleeping=True) from _call_end_day_9

    #jump patreon_ending

    jump _6_1_0_REVEIL_CHAMBRE

# Durée : 13m
# Total J0-J4 : 1h49
