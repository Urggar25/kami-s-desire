default j12011_sael_route_seen = False
default j12011_julian_route_seen = False
# Positions exprimées pendant le débat, distinctes du verdict de PARADOX.
default j12011_debate_stance = "neutral"
default j12011_debate_first = "neutral"

transform j12_bed_suspense:
    subpixel True
    xalign 0.50
    yalign 0.76
    zoom 1.0
    ease 1.5 zoom 1.20

transform j12_room_light_on:
    matrixcolor BrightnessMatrix(-0.26)
    easeout 0.35 matrixcolor BrightnessMatrix(0.22)

label _12_0_1_1_REVEIL_CHAMBRE:
    $ cafeteria_food_level = "low"
    $ current_period = "Nuit"
    $ current_day = 12
    $ kd_polish_reset()
    $ kd_set_light("night")
    $ j12011_sael_route_seen = False
    $ j12011_julian_route_seen = False
    $ noam_has_juliette_drawing = False
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(3.0,1.0) with fade
    stop music fadeout 0.25
    play sound sfx_creak volume 0.6
    "Un frottement me réveille. Ça vient de la chambre, tout près du lit."
    $ investigation_add("bruits_chambre")
    noam faible "Y a quelqu'un ?"
    stop music fadeout .65
    "Rien. La ventilation tourne et le couloir reste silencieux."
    "Je reste assis au bord du lit, sans bouger. Je distingue les meubles avec la faible lumière des veilleuses."
    noam hesitation "J'ai pourtant bien entendu quelque chose..."
    pause .3
    "Je me lève pour vérifier la chambre, sans allumer le plafonnier."

    $ pnc_room = "chambre_j12"
    $ pnc_flags = {}
    $ room_scene_indices["chambre"] = 1
    jump _12_0_1_1_PNC_BOUCLE


    # Durée : 0m45 + exploration


label _12_0_1_1_PNC_BOUCLE:
    # Un seul écran appelé à la fois ; aucune interaction ne reste empilée.
    scene bg_chambre at adaptive_fullscreen
    call screen pnc_chambre_j12()
    if isinstance(_return, str) and _return in ("_12_0_1_1_aeration", "_12_0_1_1_sous_lit", "_12_0_1_1_tiroir_lit", "_12_0_1_1_television", "_12_0_1_1_placard", "_12_0_1_1_bureau", "_12_0_1_1_salle_de_bain", "_12_0_1_1_brouilleur", "_12_0_1_1_tablette", "_12_0_1_1_photo_juliette", "_12_0_1_1_recoucher"):
        jump expression _return
    jump _12_0_1_1_PNC_BOUCLE

screen pnc_chambre_j12():
    modal True
    zorder 200
    use room_scene_background("chambre")
    use daily_exploration_hotspot("chambre")
    $ j12_targets = {
        "chambre1_aeration": "_12_0_1_1_aeration",
        "chambre1_lit": "_12_0_1_1_sous_lit",
        "chambre1_television": "_12_0_1_1_television",
        "chambre1_tiroir": "_12_0_1_1_tiroir_lit",
        "chambre2_armoire": "_12_0_1_1_placard",
        "chambre2_porte_dehors": "_12_0_1_1_recoucher",
        "chambre2_porte_sdb": "_12_0_1_1_salle_de_bain",
        "chambre3_brouilleur": "_12_0_1_1_brouilleur",
        "chambre3_photo_juliette": "_12_0_1_1_photo_juliette",
        "chambre3_tablette": "_12_0_1_1_tablette",
    }
    for key, path in room_interaction_files("chambre"):
        $ label_name = room_interaction_label("chambre", key)
        $ target_label = j12_targets.get(label_name)
        if target_label and renpy.has_label(target_label):
            imagebutton:
                idle room_interaction_null()
                hover automatic_scene_lighting(room_interaction_hover_with_overlays(path, "chambre"))
                focus_mask room_interaction_layer(path, "chambre", "art")
                xpos 0
                ypos 0
                action Return(target_label)
    if room_scene_stem("chambre") == "chambre3" and not noam_has_juliette_drawing:
        $ missing_photo_path = "images/background/interact/chambre/chambre3/photo_juliette.png"
        imagebutton:
            idle room_interaction_null()
            hover room_interaction_null()
            focus_mask room_interaction_layer(missing_photo_path, "chambre", "art")
            xpos 0 ypos 0
            action Return("_12_0_1_1_photo_juliette")
    if room_scene_has_variants("chambre"):
        use room_scene_navigation_band("chambre", -1, 0)
        use room_scene_navigation_band("chambre", 1, config.screen_width - ROOM_SCENE_NAV_WIDTH)
    frame:
        xalign 0.5 yalign 0.04
        background Solid("#071722DC")
        padding (18, 10)
        text _("FOUILLER LA CHAMBRE  ·  [len(pnc_flags)]/3 INDICES MINIMUM") size 18 color "#DCEFFC"


label _12_0_1_1_aeration:
    $ pnc_flags["aeration"] = True
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(0.5,0.2,1.0,1.08,1.6) with dissolve
    "Le souffle de la grille est régulier. Je reste quand même l'oreille collée au métal."
    noam fatigue "Allez. Fais juste ton boulot."
    pause .3
    "Pas de pas. Pas de frottement. Rien derrière le bruit du ventilateur."
    think "Elias serait fier. Une machine fonctionne et personne n'a besoin de taper dessus."
    jump _12_0_1_1_PNC_BOUCLE



label _12_0_1_1_sous_lit:
    $ pnc_flags["lit"] = True
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(0.5,0.76,1.0,1.12,1.6) with dissolve
    stop music fadeout .4
    "Je soulève la couverture et regarde le bord du matelas. Rien n'a bougé."
    jump _12_0_1_1_PNC_BOUCLE


label _12_0_1_1_tiroir_lit:
    $ pnc_flags["tiroir_lit"] = True
    scene bg_chambre at adaptive_fullscreen
    stop music fadeout 0.45
    "Je m'accroupis devant le tiroir du lit. Il est suffisamment grand pour qu'on y range une couverture."
    think "Personne ne se cacherait là-dessous. C'est impossible... Enfin, je crois ?"
    window hide
    show bg_chambre at adaptive_fullscreen, j12_bed_suspense
    $ renpy.pause(1.3, hard=True)
    play sound sfx_creak volume 0.45
    $ renpy.pause(0.35, hard=True)
    window auto
    "Je tire doucement le tiroir. Il n'y a que du linge et une vieille chaussette."
    noam fatigue "Putain... Il n'y a personne."
    scene bg_chambre at adaptive_fullscreen with dissolve
    # Le silence se prolonge après le tiroir : pas de reprise musicale à chaque clic.
    jump _12_0_1_1_PNC_BOUCLE


label _12_0_1_1_television:
    $ pnc_flags["television"] = True
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(0.4,0.34,1.0,1.08,1.6) with dissolve
    "L'écran mural est froid. Aucun voyant, aucune annonce."
    noam fatigue "Pour une fois, reste éteint."
    jump _12_0_1_1_PNC_BOUCLE



label _12_0_1_1_placard:
    $ pnc_flags["placard"] = True
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(0.75,0.5,1.0,1.08,1.6) with dissolve
    play sound "audio/sfx_metal_clank.mp3" volume .24
    with hpunch
    "J'ouvre le placard d'un coup. Les cintres claquent et je sursaute comme un idiot."
    noam colere "Putain..."
    "Un sweat dépasse de l'étagère. À côté, la poussière porte une trace de paume."
    "Je compare avec ma main. Même taille, peut-être. Impossible de me rappeler quand j'ai touché cette étagère."
    think "Je sais même pas si c'est ma trace. Ça va encore m'empêcher de dormir."
    jump _12_0_1_1_PNC_BOUCLE



label _12_0_1_1_bureau:
    $ pnc_flags["bureau"] = True
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(0.55,0.55,1.0,1.07,1.6) with dissolve
    "La tablette est là. Mon badge aussi, face contre le bureau."
    noam reflexion "Je l'avais remis comme ça ?"
    "Je le retourne, puis je m'arrête."
    think "Parfait. Demain, je ne saurai plus dans quel sens je l'ai laissé."
    noam fatigue "Bravo, Noam."
    jump _12_0_1_1_PNC_BOUCLE



label _12_0_1_1_salle_de_bain:
    $ pnc_flags["salle_de_bain"] = True
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(0.25,0.48,1.0,1.06,1.6) with dissolve
    "La salle de bain est vide. J'ai les yeux rouges. Je me penche vers le miroir pour mieux regarder."
    noam taquin "Très rassurant."
    "Je me passe de l'eau sur le visage. En ressortant, je vérifie quand même derrière la porte."
    jump _12_0_1_1_PNC_BOUCLE



label _12_0_1_1_brouilleur:
    $ pnc_flags["brouilleur"] = True
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(0.65,0.42,1.0,1.08,1.6) with dissolve
    play sound "audio/sfx_beep.mp3" volume .16
    "Le voyant du brouilleur pulse normalement."
    noam reflexion "Sept jours pour revoir une chambre..."
    "Le boîtier n'a pas été forcé. Il protège la chambre de Kami et il protège aussi celui qui entre."
    think "On doit voter là-dessus dans quelques heures. Évidemment."
    jump _12_0_1_1_PNC_BOUCLE



label _12_0_1_1_tablette:
    $ pnc_flags["tablette"] = True
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(0.5,0.63,1.0,1.08,1.6) with dissolve
    play sound "audio/sfx_beep.mp3" volume .20
    "L'historique de la tablette ne montre aucune activité pendant la nuit."
    noam fatigue "Ça aurait été trop simple."
    "J'ouvre la conversation avec Elias, puis je referme avant d'écrire."
    think "Je vais pas le réveiller pour lui dire que j'ai entendu du bruit. Il va me demander d'où ça venait. J'en sais rien."
    jump _12_0_1_1_PNC_BOUCLE



label _12_0_1_1_photo_juliette:
    $ pnc_flags["photo_juliette"] = True
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(0.54,0.56,1.0,1.07,1.6) with dissolve
    stop music fadeout .4
    "L'emplacement du dessin de Juliette est toujours vide. Je passe un doigt sur le bord du cadre."
    noam faible "Je vais le retrouver."
    think "Cette fois, je la tiens."
    jump _12_0_1_1_PNC_BOUCLE



label _12_0_1_1_recoucher:
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(0.45,0.48,1.0,1.08,1.6) with dissolve
    play sound "audio/sfx_door.mp3" volume .18
    "J'appuie sur la poignée. La porte est toujours verrouillée. Je vérifie le voyant : rien d'anormal."
    if len(pnc_flags) < 3:
        think "Je vais encore vérifier quelques trucs avant de sortir."
        jump _12_0_1_1_PNC_BOUCLE

    stop music fadeout 0.7
    "Je reste debout devant la porte. Je tends l'oreille, mais je n'entends plus rien."
    window hide
    $ renpy.pause(1.35, hard=True)
    window auto
    "Je n'ai plus envie de me recoucher. Tant pis, je vais prendre un café."
    $ kd_polish_reset()
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen, j12_room_light_on
    window hide
    $ renpy.pause(0.45, hard=True)
    window auto
    "J'allume les lumières. Je m'habille et déverrouille la porte."
    if all(pnc_flags.get(k) for k in ("aeration", "lit", "television", "tiroir_lit", "placard", "salle_de_bain", "brouilleur", "photo_juliette", "tablette")):
        $ unlock_succes("succes028")
    jump _12_0_1_1_CAFETERIA

label _12_0_1_1_CAFETERIA:
    $ current_period = "Matin"
    play music audio.music_daily_01 fadein 2.0 fadeout 0.6 volume 1.0 if_changed
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_52
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Je vais à la cafétéria. Un café me fera du bien."
    $ current_scene_active = "_12_0_1_1_ROUTE_CAFETERIA"
    $ free_time_active = False
    $ free_time_next_label = None
    $ exploration_libre_active = True
    $ exploration_libre_next_label = "_12_0_1_1_CAFETERIA_ARRIVEE"
    $ exploration_libre_seen_rooms = []
    $ exploration_libre_required_visits = 0
    $ exploration_libre_allowed_rooms = ["cafeteria"]
    $ exploration_libre_title = _("Rejoindre la cafétéria")
    $ exploration_libre_destination_room = "cafeteria"
    $ exploration_libre_last_room = None
    $ corridor_current = "dortoir"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ sync_character_links_from_persistent()
    jump START_EXPLORATION_LIBRE_MAP

# Anciens points de retour conservés pour les sauvegardes.
label _call_nav_j12_cafeteria:
    jump _12_0_1_1_CAFETERIA_ARRIVEE

label _12_0_1_1_CAFETERIA_ARRIVEE:
    $ current_scene_active = None
    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_53
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play sound sfx_door
    $ showGroup([("noam", "fatigue", 0.50)])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("medium", "noam", hold=0)
    goumi vide "Bonjour, Noam. Tu arrives avant le service."
    noam fatigue "C'est interdit ?"
    goumi vide "Non. C'est inhabituel."
    noam taquin "Donc je suis suspect ?"
    goumi vide "Je n'ai pas dit cela."
    noam fatigue "Tant mieux. J'ai eu ma dose d'interrogatoires."
    "Derrière le comptoir, Goumi range des assiettes d'un bras et aligne des tranches de pain de l'autre."
    goumi vide "Que souhaites-tu manger ?"
    noam neutre "Du pain, des œufs, ce que tu as."
    goumi vide "Des œufs, oui. Pour le pain, une tranche."
    noam taquin "Une seule ? C'est une punition ?"
    $ kd_direct.shot("reaction", "noam", hold=0)
    goumi vide "Non. Le stock est anormalement bas."
    noam reflechit "Anormalement ?"
    $ kd_direct.end()
    $ hideGroup()
    scene cafeteria2 at adaptive_fullscreen, kd_cg_frame(.54,.42,1.0,1.065,1.8) with dissolve
    goumi vide "Les réserves ont diminué plus vite que prévu. J'ai réduit les portions jusqu'à la livraison du jour quatorze."
    $ investigation_add("manque_nourriture")
    noam inquiet "On est toujours douze."
    goumi vide "Je sais compter les représentants. Je ne connais pas la cause de l'écart."
    noam taquin "Tu veux que je mène une enquête sur les tranches de pain ?"
    goumi vide "Je ne possède pas de protocole d'enquête sur les tranches de pain."
    noam fatigue "C'était une blague."
    goumi vide "Souhaites-tu que j'en crée un ?"
    noam surpris "Non !"
    goumi vide "Compris."
    pause .35
    "Je regarde les étagères derrière lui. Deux compartiments sont presque vides."
    think "Un dessin, une photo, des batteries, des vidéos. Maintenant de la nourriture."
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue",.5)])
    noam neutre "Une tranche, ça ira."
    goumi vide "Très bien. Avec un verre d'eau. Sael m'a demandé d'y veiller."
    noam taquin "Même les robots me surveillent maintenant."
    goumi vide "Je surveille ton plateau. Pas tes pensées."
    noam fatigue "Ça nous change."
    "Je m'assieds avec mon plateau."
    elen joie "GOUUUUMI !"
    "Je sursaute si fort que ma fourchette tape contre l'assiette."
    $ showGroup([("noam", "fatigue", 0.55), ("elen", "rire", 0.25)])
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.two_shot("noam", "elen", duration=.32)
    play music audio.music_comedy_01 fadein 2.0 fadeout 0.6 volume 1.0 if_changed
    elen joie "Noam ?! Mais tu fais quoi debout à cette heure ?"
    noam fatigue "Je mange."
    elen taquin "Je vois ça ! Je veux dire : VOLONTAIREMENT ?"
    noam taquin "Apparemment, je suis devenu une attraction."
    elen rire "Une attraction qui s'est écroulée en plein Conclave, oui !"
    $ kd_direct.shot("reaction", "elen", hold=0)
    "Son sourire disparaît dès qu'elle entend sa propre phrase."
    elen hesitation "Pardon. C'était nul."
    noam neutre "Un peu."
    elen fatigue "Tu vas mieux ?"
    noam sourire "Je tiens debout. C'est déjà pas mal."
    $ kd_direct.shot("medium", "elen", hold=0)
    elen joie "Tant mieux ! Goumi, je peux avoir des œufs et deux tranches de pain, s'il te plaît ?"
    goumi vide "Une seule tranche de pain. Les réserves ont diminué."
    elen surpris "Encore ?! Mais hier déjà, tu m'en as donné moins !"
    noam neutre "On devrait être ravitaillés au cours du quatorzième jour. Il faut juste tenir jusque-là."
    elen inquiet "Ne me dis pas que c'est à cause de moi ??!"
    noam sourire "J'ai pas dit ça, Elen."
    elen desaccord "Non mais je ne mange pas tant que ça... Enfin, ça dépend des jours, mais je suis pas la seule à demander du rab !"
    $ kd_direct.shot("close", "elen", hold=0)
    goumi vide "D'après mes relevés, tu es effectivement la représentante qui mange le plus du Conclave."
    elen surpris "QUOI ?!"
    elen triste "Oh non... Il faut que je fasse attention à ne pas trop grossir. Goumi, pourquoi tu me l'as jamais dit avant ?"
    goumi vide "Tu ne me l'avais pas demandé."
    "Elen s'assied en face de moi et regarde son assiette."
    elen hesitation "Tiens, prends ma portion. T'étais malade hier, tu dois en avoir plus besoin que moi."
    play sound "audio/sfx_j12_stomach.wav"
    $ kd_direct.react("elen", "surprise")
    pause .35
    elen hesitation "..."
    noam rire "Non, mange ! J'ai largement assez, et visiblement ton ventre est pas d'accord."
    elen hesitation "Il était pas obligé de faire autant de bruit..."
    "Elle récupère son assiette et commence à manger."

    $ kd_direct.profile("intimate")
    $ kd_direct.two_shot("noam", "elen", duration=.32)
    "Elle tient trois bouchées avant de reposer sa fourchette."
    elen inquiet "Noam ?"
    noam neutre "Oui ?"
    $ kd_direct.shot("close", "elen", hold=0)
    elen hesitation "Tu es fâché contre nous ?"
    noam inquiet "Pourquoi tu dis ça ?"
    elen fatigue "Parce que tu nous évites. Et quand je te demande comment ça va, tu réponds toujours « ça va »."
    noam fatigue "Je suis juste fatigué."
    elen desaccord "Tu vois ?"
    $ kd_direct.shot("medium", "noam", hold=0)
    $ kd_listen("noam", "elen", "recoil")
    noam desaccord "Elen, j'ai pas envie d'en parler. Tu peux pas me tirer les mots de la bouche."
    "Elle recule légèrement sur sa chaise."
    $ kd_direct.shot("reaction", "elen", hold=0)
    stop music fadeout .65
    elen triste "Je voulais juste t'aider."
    noam inquiet "Je sais. Mais..."
    elen fatigue "D'accord. Je vais pas insister."
    "Elle se remet à couper un morceau d'œuf déjà trop petit."
    $ kd_direct.two_shot("noam", "elen", duration=.32)
    noam fatigue "Je suis pas fâché contre toi."
    elen neutre "D'accord."
    noam hesitation "J'arrive juste pas à expliquer ce qui se passe dans ma tête."
    elen neutre "Alors explique pas. On peut juste manger."
    noam sourire "Ouais. Ça, je sais faire."

    $ kd_direct.profile("casual")
    play music audio.music_comedy_02 fadein 1.4 fadeout 0.6 volume 1.0 if_changed
    elen taquin "Au fait, tu sais ce que j'ai rêvé cette nuit ?"
    noam fatigue "Je vais regretter de demander ?"
    elen rire "Kami était un cupcake géant. Elle nous faisait voter pour choisir qui aurait le droit de la manger."
    noam surpris "Hein ?"
    elen joie "J'ai voté pour tout le monde. Je voulais pas qu'on se dispute."
    noam taquin "Et ça s'est terminé comment ?"
    elen triste "Elle m'a mangée, moi."
    "Elle rit toute seule, puis voit ma tête."
    elen neutre "C'était qu'un rêve."
    noam sourire "Ouais."
    "On finit par parler de la station de recyclage."
    $ kd_direct.shot("medium", "elen", hold=0)
    elen joie "Au fait, tu sais comment ça marche, leur truc pour laver le linge ? J'ai jamais mis mes affaires à laver et elles reviennent toujours propres !"
    noam reflexion "Attends, tu les mets où quand elles sont sales ?"
    $ kd_direct.shot("close", "elen", hold=0)
    $ kd_listen("elen", "noam", "surprise")
    elen neutre "Dans ma chambre, je les laisse sur la chaise ou dans le panier. Quand je reviens, elles sont propres et pliées ! Au début je pensais que Goumi s'en occupait, mais ma porte est tout le temps fermée."
    $ kd_direct.shot("reaction", "noam", hold=0)
    stop music fadeout .4
    noam inquiet "Tu es sûre de ne jamais les avoir apportées au recyclage ?"
    elen determine "Mais oui ! J'y suis même jamais allée. Je me demandais justement comment ils faisaient pour les récupérer."
    noam reflexion "C'est bizarre. Il faudra qu'on demande à Goumi."
    $ investigation_add("linge_disparu")
    $ unlock_dossier_arg("p4_linge_disparu")
    $ kd_direct.two_shot("noam", "elen", duration=.32)
    elen sourire "Bonne idée. Parce que si ça marche comme ça ici, j'ai envie du même système chez moi !"

    $ kd_direct.end()
    $ hideGroup()
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_54
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    stop music fadeout 0.7
    play sound sfx_announce
    stop music fadeout 0.25
    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "BONJOUR, mes petits représentants ! Debout, debout. Nous avons une liberté individuelle à disséquer."
    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.10)
    kami "J'espère que vous avez bien dormi ! Depuis que vous utilisez vos brouilleurs, je ne peux même plus vous souhaiter bonne nuit individuellement. Quelle ingratitude."
    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.10)
    kami "Le vote sur les brouilleurs aura lieu aujourd'hui à QUATORZE HEURES précises."
    $ unlock_dossier_chapter(4)
    $ unlock_dossier_prop("p4_vote_brouilleurs")
    kami "Ne me forcez pas à venir vous chercher. J'ai douze adultes à surveiller et, bizarrement, aucun ne se comporte comme tel."
    scene bg_diffusion_zen at adaptive_fullscreen with Dissolve(.10)
    kami "Vous pouvez débattre. Vous pouvez même m'expliquer pourquoi ne pas être observé serait un besoin essentiel. J'adore quand vous rebaptisez vos privilèges."
    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.10)
    kami "Si le texte est rejeté, les zones qui utilisent encore ces appareils seront sanctionnées. Pas les appareils. Les zones. Je préfère éviter les malentendus après coup."
    scene bg_diffusion_amour at adaptive_fullscreen with Dissolve(.10)
    kami "Quatorze heures. Soyez à l'heure, soyez beaux et essayez de ne pas vous détester avant le scrutin. Gardez-en un peu pour après."
    hide screen kami_broadcast_ui
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 2.0 fadeout 0.6 volume 1.0 if_changed
    think "Quatorze heures. Il faut que j'arrive à me concentrer d'ici là."
    $ kd_set_sensory("pain")
    "La douleur derrière mes yeux revient. Je prends le couloir de l'infirmerie."
    call MAYBE_PLAY_SCRIPTED_DOOR("infirmerie", "bg_infirmerie") from _call_MAYBE_PLAY_SCRIPTED_DOOR_56
    scene bg_infirmerie at adaptive_fullscreen, kd_sensory_focus(3.0,1.2) with dissolve
    $ showGroup([("noam", "fatigue", 0.27), ("sael", "neutre", 0.73)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "sael", duration=.32)
    sael surpris "Noam ? Tu cherches quelque chose ?"
    noam fatigue "J'ai encore un peu mal à la tête. Je pensais prendre quelque chose pour me rebooster avant le vote."
    sael reflechit "Tu as mangé ce matin ?"
    noam neutre "Oui. Et j'ai bu de l'eau."
    $ kd_direct.shot("medium", "sael", hold=0)
    sael neutre "Très bien. Je peux te donner un complexe de plusieurs vitamines. Ça peut t'aider à récupérer si tu manges moins en ce moment, mais ça ne remplacera pas le repos."
    "Elle prend une boîte dans l'armoire et me la tend."
    $ kd_direct.two_shot("noam", "sael", duration=.32)
    sael determine "Respecte la dose indiquée. Si tu as de nouveau des vertiges ou de la fièvre, tu viens me voir, d'accord ?"
    noam fatigue "D'accord, merci. Je vais essayer de dormir un peu avant le vote."
    sael neutre "Bonne idée. Mets une alarme pour ne pas avoir à surveiller l'heure."
    $ kd_direct.end()
    $ kd_set_sensory()
    $ hideGroup()
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_57
    scene bg_chambre at adaptive_fullscreen with fade
    "Je m'allonge sans réussir à fermer les yeux. Le vote approche. Quelqu'un sait peut-être ce que j'ai vu et, dans quelques heures, on va décider s'il peut continuer à se cacher."
    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.53,.55,1.0,1.06,2.0) with dissolve
    "J'ouvre la conversation d'Elen, puis je regarde le cadre vide."
    noam fatigue "Pas maintenant."
    scene bg_chambre at adaptive_fullscreen with dissolve
    call show_custom_title("Peu avant quatorze heures") from _call_j12_before_vote
    $ current_period = "Après-midi"
    "Il est presque quatorze heures. Je vais devoir y aller."
    $ current_scene_active = "_12_0_1_1_ROUTE_VOTE"
    $ free_time_active = False
    $ free_time_next_label = None
    $ exploration_libre_active = True
    $ exploration_libre_next_label = "_12_0_1_1_ATTENTE_VOTE"
    $ exploration_libre_seen_rooms = []
    $ exploration_libre_required_visits = 0
    $ exploration_libre_allowed_rooms = ["conclave"]
    $ exploration_libre_title = _("Rejoindre le vote")
    $ exploration_libre_destination_room = "conclave"
    $ exploration_libre_last_room = None
    $ corridor_current = "dortoir"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ sync_character_links_from_persistent()
    jump START_EXPLORATION_LIBRE_MAP

label _call_optional_kd_route_j12_julian:
    jump _12_0_1_1_ATTENTE_VOTE

label _call_offer_exploration_j12:
    jump _12_0_1_1_ATTENTE_VOTE

    # Durée : 4m10 + rencontre optionnelle et exploration

# Compatibilité des sauvegardes créées avant la navigation par destination.
# Ces deux points étaient générés par les anciens appels de porte du J12 et
# peuvent encore se trouver dans la pile de retour d'une partie en cours.
label _call_MAYBE_PLAY_SCRIPTED_DOOR_59:
    jump _12_0_1_1_ATTENTE_VOTE

label _call_MAYBE_PLAY_SCRIPTED_DOOR_60:
    jump _12_0_1_1_ATTENTE_VOTE

label _12_0_1_1_ATTENTE_VOTE:
    $ current_scene_active = None
    $ current_period = "Après-midi"
    $ j12011_debate_stance = "neutral"
    $ j12011_debate_first = "neutral"
    scene bg_conclave at adaptive_fullscreen with fade
    $ trial_session_resume(KDTS_RING[:12])
    play music audio.music_politics fadein 2.0 fadeout 0.6 volume 1.0 if_changed
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_kd_trial_intro_12_0_1_1
    "Il reste une place entre Mara et Lysa. Julian a posé sa tablette dessus."
    $ trial_session_group([
        ("elias", "fatigue"), ("mara", "stress"),
        ("noam", "fatigue"), ("lysa", "inquiet"),
        ("julian", "hesitation"), ("iris", "inquiet"),
        ("tomas", "raison"), ("elen", "inquiet"),
        ("kael", "calme"), ("nyra", "raison"),
        ("ryn", "colere"), ("sael", "mefiant"),
    ])
    $ kd_direct.begin("comedy", auto=False)
    $ trial_session_two_shot("noam", "julian", duration=.32)
    noam neutre "Julian, tu peux enlever ta tablette ?"
    julian hesitation "Attends, je relis un passage. Je te la rends dans une seconde."
    mara taquin "C'est la place qu'il veut. Pas ta tablette."
    julian surpris "Ah. Pardon."
    "Je m'assieds pendant qu'il récupère ses affaires. Il a aussi laissé un gobelet à moitié plein."
    noam fatigue "C'est à toi, ça aussi ?"
    julian hesitation "Non, je crois que c'est celui d'Elias."
    $ trial_session_shot("medium", "elias", hold=0)
    elias fatigue "Le mien est vide. Mais je veux bien le prendre s'il est à personne."
    iris desaccord "Tu vas vraiment boire un truc qui traîne depuis ce matin ?"
    elias reflechit "C'est de l'eau, Iris."
    iris colere "J'en sais rien, moi, ça pourrait être n'importe quoi. Sens-le au moins !"
    $ trial_session_two_shot("elias", "mara", duration=.32)
    "Elias prend le gobelet et le sent. Mara se met à rire."
    elias fatigue "C'est du café. Ah, c'est dégueulasse."
    mara taquin "Mais le bois pas !"
    elias fatigue "Je l'ai pas bu..."
    $ kd_direct.profile("debate")
    $ trial_session_shot("medium", "ryn", hold=0)
    ryn colere "On commence quand ? Ça fait un quart d'heure que j'attends ici."
    tomas raison "Il reste quelques minutes. J'ai justement une question sur la version du texte qu'on a reçue ce matin."
    ryn colere "Non, attends. Tu vas pas nous refaire le coup de la dernière fois. On a tous le même texte, on sait de quoi on parle."
    elen inquiet "Moi, je l'ai pas lu en entier. Je pensais qu'on allait en parler ensemble."
    sael neutre "Alors laisse Tomas terminer."
    "Tomas fait défiler son document. Je profite du silence pour boire un peu d'eau."
    $ trial_session_two_shot("iris", "noam", duration=.32)
    iris inquiet "Noam, ça va mieux depuis ce matin ?"
    noam fatigue "Un peu. J'ai encore la tête qui tourne quand je me lève trop vite, mais ça va."
    iris reflechit "Reste assis, alors. Et si t'as besoin de sortir cinq minutes, tu me le dis."
    $ trial_session_shot("medium", "lysa", hold=0)
    lysa reflechit "Il est capable de demander lui-même, tu sais."
    iris colere "Je lui parle, à lui."
    $ kd_direct.end()
    play sound sfx_announce
    $ hideGroup()
    if not kd_trial_live():
        show screen kami_broadcast_ui
    if kd_trial_live():
        $ trial_kami("amour")
    else:
        scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    stop music fadeout 0.25
    kami "Bonjour, mes petits représentants ! Je vois que vous êtes tous là. Même Elias, qui a encore du café sur le menton."
    if kd_trial_live():
        $ trial_kami("professeur")
    else:
        scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.10)
    kami "Aujourd'hui, vous vous prononcerez sur la libre possession, fabrication et utilisation des dispositifs de brouillage, dans les limites des autres Commandements."
    kami "Comme d'habitude, il suffit d'un vote contre pour que le texte soit rejeté. Les abstentions ne bloquent pas son adoption et vos bulletins restent secrets."
    if kd_trial_live():
        $ trial_kami("taquin")
    else:
        scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.10)
    kami "Je vous laisse en discuter. Essayez de ne pas me rappeler toutes les deux minutes, je suis occupée."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    play music audio.music_politics fadein 1.0 fadeout 0.6 volume 1.0 if_changed
    $ trial_session_group([
        ("elias", "fatigue"), ("mara", "stress"),
        ("noam", "fatigue"), ("lysa", "inquiet"),
        ("julian", "hesitation"), ("iris", "inquiet"),
        ("tomas", "raison"), ("elen", "inquiet"),
        ("kael", "calme"), ("nyra", "raison"),
        ("ryn", "colere"), ("sael", "mefiant"),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("wide", hold=0)
    $ trial_session_shot("medium", "mara", hold=0)
    mara stress "Bon, je vous préviens, moi je vais pas négocier ma salle de bain. J'ai pas envie qu'elle puisse me regarder quand je me douche."
    elen inquiet "Même quand on parle... Hier, j'étais dans ma chambre et je me suis surprise à chuchoter. J'étais toute seule, en plus."
    $ unlock_dossier_arg("p4_intimite")
    $ trial_session_shot("medium", "iris", hold=0)
    iris reflechit "Ce que j'aimerais bien savoir, c'est si Kami détecte quand on utilise un brouilleur. Elle ne reçoit plus les images en direct, d'accord, mais est-ce qu'elle sait exactement à quel moment ça arrive ?"
    mara agace "Iris, qu'est-ce que ça change pour ma salle de bain ?"
    iris desaccord "Bah, si elle peut repérer l'appareil, c'est pas la même chose que de disparaître complètement de son réseau."
    elias reflechit "Pour les images, on sait déjà qu'il y a un délai. On l'a vu avec Kael."
    $ trial_session_shot("close", "kael", hold=0)
    $ kd_listen("kael", "mara", "hesitate")
    kael fatigue "Sept jours. Et je suis toujours en train d'attendre."
    "Mara s'appuie contre la table. Elle ne répond pas tout de suite."
    kael calme "Je vous demande pas de voter contre. Mais si quelqu'un avait pris autre chose que ma photo, quelque chose de dangereux, on serait au même point aujourd'hui."
    $ unlock_dossier_arg("p4_voleur")
    $ trial_session_two_shot("ryn", "kael", duration=.32)
    ryn colere "C'est pas parce qu'il y a un voleur qu'on doit retirer les brouilleurs à tout le monde. Et puis t'avais fermé ta porte, non ?"
    kael triste "Oui, Ryn. Je l'avais fermée."
    noam reflexion "On devrait plutôt chercher comment quelqu'un est entré. Même si on enlève les brouilleurs demain, on sait toujours pas comment il a fait. Et si c'était la serrure ?"
    kael calme "J'ai vérifié le verrou. Je veux bien regarder avec toi, mais j'ai rien trouvé."
    elias reflechit "Je peux venir aussi. Il y a peut-être un historique local, je sais pas."
    $ trial_session_shot("medium", "tomas", hold=0)
    tomas raison "Pour le vol, on peut continuer à chercher. Pour le vote, je voudrais être sûr que tout le monde comprend que les autres Commandements continueront de s'appliquer."
    nyra raison "Les preuves sont une question différente. Il est possible de rechercher les auteurs d'une infraction sans enregistrer en permanence la vie privée de tout le monde."
    $ unlock_dossier_arg("p4_preuves")
    $ trial_session_shot("medium", "elias", hold=0)
    elias fatigue "Mais si on peut pas les récupérer tout de suite, qu'est-ce qu'on fait pendant les sept jours ? On demande gentiment au type d'attendre ?"
    tomas raison "C'est bien sept jours pour accéder aux images bloquées. Elles ne sont pas détruites."
    $ unlock_dossier_arg("p4_delai")
    $ trial_session_two_shot("sael", "ryn", duration=.32)
    sael mefiant "Sept jours, ça peut être trop long. Si quelqu'un disparaît, je veux pouvoir agir le jour même."
    ryn colere "Tu vas pas te mettre à défendre Kami, toi aussi ?"
    sael determine "Je parle de retrouver quelqu'un, Ryn. Tu m'as très bien comprise."
    $ trial_session_shot("medium", "noam", hold=0)
    noam reflexion "Et les couloirs ? Si le brouilleur est dans la chambre, ça ne devrait pas empêcher de voir quelqu'un sortir dans le couloir, si ?"
    kael calme "Pas forcément. Ça dépend du dispositif et de sa portée. Il faudrait mesurer."
    $ trial_session_two_shot("iris", "noam", duration=.32)
    iris inquiet "Pourquoi ? T'as remarqué quelque chose ?"
    noam hesitation "Je voulais juste savoir. On parle beaucoup des chambres, mais on y entre bien par quelque part."
    lysa reflechit "Ouais..."
    "J'aurais pu leur parler des images à ce moment-là. Kael avait déjà assez de soucis avec les siennes et je ne savais pas comment lui expliquer ce que j'avais vu."
    $ trial_session_shot("medium", "tomas", hold=0)
    tomas inquiet "Je voudrais aussi qu'on évite de s'engager devant les autres. On va finir par voter pour ne pas vexer quelqu'un."
    ryn colere "Si t'as un avis, tu peux le dire, Tomas. Je vais pas te frapper."
    tomas raison "Je sais. C'est pas ce que je voulais dire."
    $ kd_direct.end()
    call play_stat_dialogue("j12") from _call_play_stat_dialogue_11
    $ j12011_debate_first = getattr(store, "_stat_choice_id", "neutral")
    $ kd_direct.begin("debate", auto=False)
    if j12011_debate_first == "risque":
        $ trial_session_two_shot("elias","noam", duration=.32)
        elias reflechit "Merci. J'arrive pas à expliquer ça sans qu'on croie que je veux des caméras dans les toilettes."
        mara stress "C'est surtout que personne nous dit ce qu'on ferait à la place."
        noam reflexion "J'ai pas de solution toute faite. Mais je préfère qu'on se pose la question maintenant plutôt que le jour où quelqu'un aura vraiment besoin d'aide."
    elif j12011_debate_first == "prive":
        $ trial_session_two_shot("elen","noam", duration=.32)
        elen inquiet "Même pour appeler quelqu'un, sur Terre, j'aurais besoin de savoir que personne n'écoute."
        noam neutre "Oui. Et on devrait pas avoir à raconter ce qu'on veut faire en privé pour que les autres acceptent de nous laisser tranquilles."
        kael fatigue "Je suis d'accord avec ça. Pour moi aussi, ma chambre, c'est important."
    elif j12011_debate_first == "nuance":
        $ trial_session_two_shot("elias","noam", duration=.32)
        elias reflechit "Ah, oui. Bloquées, pas effacées. J'avais oublié la différence."
        noam reflexion "C'est pas un détail. Dans un cas, on peut encore espérer trouver quelque chose. Dans l'autre, non."
        "Je regrette d'avoir dit ça aussi vite. Iris me regarde."
    else:
        $ trial_session_two_shot("noam","mara", duration=.32)
        noam fatigue "On s'engueule alors que je suis même pas sûr qu'on ait des avis si différents. Kael veut retrouver sa photo, Mara veut être tranquille. On pourrait commencer par voir ce qui les gêne vraiment."
        mara stress "Bah, moi j'ai été assez claire."
        tomas raison "Oui. Laisse-moi juste reprendre le texte."
    $ trial_session_shot("medium", "tomas", hold=0)
    "Tomas essaie de retrouver le paragraphe sur sa tablette. Il remonte trop loin et se met à faire défiler le document dans l'autre sens."
    julian hesitation "Passe-la-moi, je l'ai sous les yeux."
    tomas inquiet "Non, c'est bon, je l'ai."
    ryn fatigue "Mais on va vraiment lire les douze pages ?"
    sael mefiant "Si tu l'avais lu avant, tu saurais qu'il n'y en a que trois."
    ryn colere "Je l'ai lu !"
    $ trial_session_shot("reaction", "kael", hold=0)
    "Je regarde Kael. Il n'a pas touché à son gobelet depuis le début. J'ai envie de lui parler du couloir, mais Ryn vient de relancer la dispute."
    noam inquiet "Attendez, je voudrais quand même revenir sur ce qu'a dit Elias. Si quelqu'un peut nous faire du mal et qu'on ne s'en rend compte que sept jours plus tard..."
    $ trial_session_two_shot("lysa", "noam", duration=.32)
    lysa reflechit "Noam, on peut pas partir du principe que c'est déjà arrivé. Tu sais quelque chose ou tu nous demandes juste d'imaginer ?"
    noam hesitation "Non, c'est... C'est une question."
    "Elle me regarde encore un moment. Je baisse les yeux vers ma tablette."
    $ kd_direct.end()
    jump _12_0_1_1_DEBAT_VOTE


label _12_0_1_1_DEBAT_VOTE:
    $ hideGroup()
    play sound sfx_announce
    stop music fadeout 0.5
    scene bg_diffusion_champagne at adaptive_fullscreen with fade
    show screen kami_broadcast_ui
    play music audio.music_kami fadein 0.8 fadeout 0.6 volume 1.0 if_changed
    kami "Toc toc ! J'ai fini ce que j'avais à faire. Et vous, toujours pas ?"
    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.10)
    kami "Je vous ai préparé un petit exercice. Trois manches, toutes en rapport avec votre vote. Il n'y a aucun risque pour vos personnes, même si vous perdez."
    scene bg_diffusion_fier at adaptive_fullscreen with Dissolve(.10)
    kami "Voici {k}PARADOX{/k}. Je lui ai donné les arguments que vous utilisez pour défendre votre intimité et ceux que vous utilisez pour justifier la surveillance."
    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.10)
    kami "Noam, à toi de jouer !"
    $ bc_show("noam", "surpris")
    noam surpris "Hein ? Pourquoi moi ? On était en train de discuter."
    $ bc_hide()
    scene bg_diffusion_zen at adaptive_fullscreen with Dissolve(.10)
    kami "Tu as l'air d'avoir beaucoup de mal à choisir. Et tu interromps régulièrement tes camarades pour ne rien leur dire. Alors je vais t'aider."
    scene bg_diffusion_amour at adaptive_fullscreen with Dissolve(.10)
    kami "Les autres pourront regarder. Ne vous inquiétez pas, votre vote se fera toujours après, comme prévu."
    hide screen kami_broadcast_ui
    stop music fadeout 0.8
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    play music kd_ost("music_refutation", "music_politics") fadein 1.0 fadeout 0.6 volume 1.0 if_changed
    $ trial_session_group([
        ("elias", "fatigue"), ("mara", "stress"),
        ("noam", "fatigue"), ("lysa", "inquiet"),
        ("julian", "hesitation"), ("iris", "inquiet"),
        ("tomas", "raison"), ("elen", "inquiet"),
        ("kael", "calme"), ("nyra", "raison"),
        ("ryn", "colere"), ("sael", "mefiant"),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("wide", hold=0)
    "Un hexagone apparaît au centre de la table. Il y a un œil dedans. Il me suit quand je décale ma chaise."
    $ trial_session_shot("medium", "ryn", hold=0)
    ryn colere "Elle est sérieuse ? On doit regarder Noam jouer à un truc maintenant ?"
    iris reflechit "Attends, je veux voir comment il fonctionne."
    $ trial_session_two_shot("noam", "iris", duration=.32)
    noam fatigue "Tu veux prendre ma place ? Je te la laisse."
    iris inquiet "Ah non. Elle t'a choisi, toi."
    mara taquin "T'as même pas essayé de refuser."
    noam desaccord "Et vous, vous allez faire quoi ? Me regarder rater ?"
    $ trial_session_shot("medium", "elen", hold=0)
    elen inquiet "On peut t'aider, non ?"
    julian hesitation "Je pense qu'il vaut mieux éviter de lui crier tous en même temps ce qu'il doit faire."
    $ trial_session_shot("medium", "noam", hold=0)
    "Je rapproche la console. Le bouton de départ est déjà allumé."
    noam fatigue "Bon, d'accord. Mais si je défends un argument, ça veut pas dire que je suis d'accord avec tout ce que la personne a dit."
    $ kd_direct.end()
    $ trial_end()
    call j12_paradox_begin from _call_j12_paradox_begin
    $ trial_end()
    call j12_paradox_phase1 from _call_j12_paradox_phase1
    $ j12011_p1 = _return

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    $ trial_session_group([
        ("elias", "fatigue"), ("mara", "stress"),
        ("noam", "fatigue"), ("lysa", "inquiet"),
        ("julian", "hesitation"), ("iris", "inquiet"),
        ("tomas", "raison"), ("elen", "inquiet"),
        ("kael", "calme"), ("nyra", "raison"),
        ("ryn", "colere"), ("sael", "mefiant"),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("wide", hold=0)
    if j12011_p1["sec"] > j12011_p1["lib"] + 1:
        $ trial_session_two_shot("ryn","noam", duration=.32)
        ryn colere "T'en as gardé pas mal, des arguments pour les caméras. Je pensais que t'en avais marre, de Kami."
        noam fatigue "J'en ai marre. Ça veut pas dire que je veux qu'on puisse entrer chez moi sans que personne ne le sache."
        elias reflechit "Ouais, c'est ça. J'aimerais bien qu'on puisse vérifier au moins qui est passé dans le couloir."
        mara stress "Mais pourquoi vous partez tous du principe qu'il faut enlever ce qu'on a dans les chambres ?"
        noam reflexion "C'est justement ce que j'essaie de comprendre. Si on retire les appareils, au moins on aura des images tout de suite, non ?"
        kael calme "Dans les chambres, oui. Si rien d'autre ne bloque la consultation."
        $ trial_session_shot("medium","tomas", hold=0)
        tomas inquiet "Je pensais qu'on aurait le temps de retrouver les preuves, même avec le délai. Je suis moins certain maintenant."
        ryn colere "Tomas, te laisse pas embarquer là-dedans."
        tomas raison "Je réfléchis, Ryn."
    elif j12011_p1["lib"] > j12011_p1["sec"] + 1:
        $ trial_session_two_shot("ryn","noam", duration=.32)
        ryn rire "Voilà ! Tu vois, quand tu dois choisir pour toi, c'est quand même pas pareil."
        kael triste "Je comprends ce que tu veux. J'aimerais juste pouvoir récupérer ma photo."
        $ trial_session_two_shot("noam","kael", duration=.32)
        noam reflexion "Kael, je voudrais pas que tu sois obligé de faire surveiller ta chambre pour qu'on prenne ton vol au sérieux. C'est à nous de chercher avec toi."
        kael calme "C'est gentil, mais je veux pas que vous veniez tous fouiller chez moi non plus."
        elias reflechit "On pourrait regarder les accès depuis la maintenance. Sans entrer dans les chambres."
        noam neutre "Voilà. On commence par ça. Et si on trouve rien, on se revoit, on cherche autre chose. On n'est pas obligés de régler ça en supprimant les brouilleurs."
        tomas raison "Ça me paraît raisonnable. Je veux bien aider aussi, Kael."
        kael fatigue "D'accord. Pas tous à la fois, par contre."
    else:
        $ trial_session_two_shot("mara","noam", duration=.32)
        mara taquin "T'as réussi à finir sans choisir ? Je croyais que c'était le but du truc."
        noam fatigue "Je sais. Mais y avait des trucs qui me semblaient vrais des deux côtés."
        iris reflechit "Normal. On peut très bien vouloir des preuves et de l'intimité."
        elias reflechit "Ouais, sauf que le texte, lui, on peut pas le couper en deux."
        $ trial_session_two_shot("noam","kael", duration=.32)
        noam reflexion "Justement. Si on garde les brouilleurs, il faut qu'on fasse autre chose pour éviter de laisser Kael attendre tout seul. Je veux bien commencer par les accès."
        kael calme "T'as pas besoin de me promettre ça devant tout le monde."
        noam hesitation "Je sais. Désolé."
    $ trial_session_shot("medium", "noam", hold=0)
    if j12011_p1["clue"]:
        "Un dossier supplémentaire apparaît sur la console. Je l'ouvre, mais son contenu est encore verrouillé."
    else:
        "La console passe à la manche suivante. J'aurais bien aimé avoir une minute de plus."
    "Deux grilles apparaissent. Je reconnais le jeu avant d'avoir fini de lire les instructions."
    $ trial_session_shot("reaction", "tomas", hold=0)
    tomas surpris "De la bataille navale ?"
    $ trial_session_two_shot("elen", "julian", duration=.32)
    elen rire "Oh, j'adore ça ! Enfin, la version sur papier, normalement."
    julian taquin "Elen, tu places tous tes bateaux sur les bords ?"
    elen surpris "Non ! Enfin, ça dépend."
    mara taquin "Pourquoi tu lui demandes ça ? Tu veux jouer contre elle après ?"
    $ trial_session_shot("medium", "iris", hold=0)
    iris reflechit "Regardez, il a deux caméras pour inspecter une partie de la grille. Il ne sait pas encore où sont tes bateaux."
    elias fatigue "Ah. Bon bah, c'est pas la même partie."
    noam desaccord "Et moi, je peux utiliser les miennes si je veux savoir où chercher ?"
    $ trial_session_shot("medium", "nyra", hold=0)
    nyra raison "Oui. Tu peux aussi jouer sans les activer. Je suppose qu'elle veut voir ce que tu vas choisir."
    noam fatigue "D'accord. Évitez de me dire où tirer, j'ai déjà assez de trucs à lire."
    $ kd_direct.end()
    $ trial_end()
    call j12_paradox_phase2 from _call_j12_paradox_phase2
    $ j12011_p2 = _return

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    $ trial_session_group([
        ("elias", "fatigue"), ("mara", "stress"),
        ("noam", "fatigue"), ("lysa", "inquiet"),
        ("julian", "hesitation"), ("iris", "inquiet"),
        ("tomas", "raison"), ("elen", "inquiet"),
        ("kael", "calme"), ("nyra", "raison"),
        ("ryn", "colere"), ("sael", "mefiant"),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("wide", hold=0)
    if j12011_p2["uses"]["camera"] > 0:
        $ trial_session_two_shot("ryn","noam", duration=.32)
        ryn colere "T'as utilisé ses caméras ! Elle te donne un avantage et tu le prends direct."
        noam desaccord "Ryn, j'essayais de gagner. Lui aussi pouvait utiliser deux caméras. Je voulais savoir où chercher."
        lysa reflechit "Je comprends. Mais si c'était une vraie caméra et qu'elle te montrait la chambre de Mara ?"
        noam hesitation "C'est pas la même chose. Là j'avais besoin de savoir où étaient ses bateaux."
        $ trial_session_shot("medium","mara", hold=0)
        mara stress "Et chez moi, tu chercherais quoi ?"
        noam fatigue "Rien ! Je voudrais pas regarder chez toi pour le plaisir. S'il y avait eu un vol et qu'on savait à quelle heure, là oui, j'aimerais bien vérifier."
        elias reflechit "Ça, ça me va. Si on pouvait récupérer uniquement ce dont on a besoin..."
        $ trial_session_shot("medium","nyra", hold=0)
        nyra raison "Le texte ne nous garantit pas cet usage limité. Il faut en tenir compte."
        noam reflexion "Oui. Je me rends compte que j'ai pas envie de lui donner toutes les images juste parce que j'en cherche une."
    elif j12011_p2["used"] == 0 and j12011_p2["win"]:
        $ trial_session_two_shot("elen","noam", duration=.32)
        elen rire "T'as gagné ! J'étais sûre que le dernier était dans le coin."
        iris sourire "Sans activer un seul avantage. Pas mal."
        noam fatigue "J'ai eu du bol sur deux tirs. Enfin, trois, peut-être."
        ryn rire "Et ça prouve qu'on n'a pas besoin de tout savoir."
        noam reflexion "Ça prouve surtout qu'on peut essayer autrement. Si on avait demandé à Kael de nous laisser regarder toutes ses affaires pour trouver la photo, ça aurait été facile, mais franchement..."
        $ trial_session_shot("medium","kael", hold=0)
        kael calme "J'aurais refusé."
        noam neutre "Voilà. Alors on cherche les accès, on compare les heures. Même si ça nous prend plus de temps."
        tomas raison "Je veux bien qu'on essaie cette méthode avant de renoncer aux brouilleurs."
    elif j12011_p2["used"] == 0:
        $ trial_session_two_shot("tomas","noam", duration=.32)
        tomas inquiet "Ça t'a pas aidé de refuser les avantages."
        noam fatigue "Non. J'ai cru que j'allais pouvoir m'en sortir, mais j'ai passé la moitié de la partie à tirer à côté."
        elias reflechit "Tu pouvais juste prendre les caméras une fois."
        noam reflexion "Ouais. Mais ça me faisait chier de lui donner ce qu'elle voulait. Et franchement, si je pouvais recommencer, je saurais toujours pas quoi faire."
        $ trial_session_shot("medium","lysa", hold=0)
        lysa reflechit "Au moins, t'as essayé. Lui, il pouvait chercher avec ses caméras, toi t'as fait sans."
        noam hesitation "C'est ce qui me gêne. Je veux pas devoir accepter un truc parce que Kami a décidé que j'allais perdre autrement."
        elias fatigue "Je comprends. Enfin, je suis pas convaincu que ça suffise dans la vraie vie."
    else:
        $ trial_session_two_shot("mara","noam", duration=.32)
        mara taquin "T'as fini par utiliser ses trucs, quand même."
        noam fatigue "Oui. J'ai vu qu'il restait plus beaucoup de bateaux et j'ai tenté autre chose."
        iris reflechit "Tu n'as pas forcément besoin des caméras pour utiliser les autres avantages."
        noam reflexion "C'est ça. On parle comme si on pouvait soit tout regarder, soit rien faire. Mais si on peut sécuriser les portes, chercher les accès ou s'entraider, on devrait au moins en discuter."
        $ trial_session_shot("medium","sael", hold=0)
        sael neutre "Je serais prête à regarder ces possibilités. Mais pas à les présenter comme des garanties avant de les avoir testées."
        noam neutre "D'accord."
    if not j12011_p2["win"]:
        "Le dossier de l'épreuve suivante s'affiche sans l'historique des déplacements."
    $ trial_session_shot("medium", "elen", hold=0)
    stop music fadeout .5
    "Elen me demande si elle peut regarder la dernière grille. Je tourne un peu la console vers elle, puis l'écran change. Il y a un corps sur le plan."
    elen inquiet "Oh... c'est quoi, ça ?"
    $ trial_session_shot("close", "julian", hold=0)
    julian surpris "Attendez. Pourquoi j'ai ma photo à côté du cadavre ?"
    mara taquin "Regarde, j'y suis aussi."
    julian hesitation "Oui, je vois très bien. Ça ne me rassure pas."
    $ trial_session_two_shot("ryn", "iris", duration=.32)
    ryn colere "On va encore avoir droit à une histoire de meurtre ?"
    iris reflechit "C'est une simulation. Les salles ne correspondent même pas au vrai plan de la station."
    $ trial_session_shot("medium", "noam", hold=0)
    "Je lis le constat médical. Cette fois, personne ne me demande de tourner la console."
    noam reflexion "Je vais devoir retrouver où ils étaient. Vous pouvez me laisser lire les indices ?"
    kael calme "Vas-y."
    $ kd_direct.end()
    $ trial_end()
    call j12_paradox_phase3 from _call_j12_paradox_phase3
    $ j12011_p3 = _return
    if j12011_p1.get("rank") == "S" and j12011_p2.get("win") and j12011_p3.get("win") and j12011_p3.get("errors", 1) == 0 and j12011_p3.get("hints", 1) == 0:
        $ unlock_succes("succes029")

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    $ trial_session_group([
        ("elias", "fatigue"), ("mara", "stress"),
        ("noam", "fatigue"), ("lysa", "inquiet"),
        ("julian", "hesitation"), ("iris", "inquiet"),
        ("tomas", "raison"), ("elen", "inquiet"),
        ("kael", "calme"), ("nyra", "raison"),
        ("ryn", "colere"), ("sael", "mefiant"),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("wide", hold=0)
    $ trial_session_two_shot("julian", "mara", duration=.32)
    julian colere "Je proteste. Je n'ai même pas de ceinture avec mon initiale."
    mara taquin "T'as une boucle avec un J, je l'ai vue."
    julian surpris "Où ça ?"
    mara stress "Dans tes affaires... Enfin, non, attends. C'était peut-être la boucle de ton sac."
    julian colere "Mais pourquoi tu regardes dans mes affaires ?!"
    mara agace "Il était ouvert, ton sac ! Tu l'avais laissé sur le canapé."
    "Julian récupère sa tablette et vérifie son sac. Mara le regarde faire."
    $ trial_session_two_shot("noam", "julian", duration=.32)
    noam fatigue "Julian, c'est pas toi. C'est un personnage avec ta photo."
    julian hesitation "Je sais, merci. C'est tout de même assez désagréable de regarder ça."
    $ trial_session_shot("medium", "tomas", hold=0)
    tomas raison "Au moins, on a pu éliminer les autres personnes avec les indices."
    if len([n for n in j12011_p3.get("opened", []) if n > 2]) > 0:
        $ trial_session_two_shot("noam","elias", duration=.32)
        noam reflexion "Les relevés de surveillance m'ont aidé. Je vais pas dire le contraire. Mais il y avait aussi des témoignages et des objets qui permettaient de vérifier les positions."
        elias reflechit "Ouais, sans les relevés, j'aurais probablement mis plus de temps."
        noam neutre "Moi aussi. La question, c'est ce qu'on accepte de faire pour les obtenir."
    else:
        $ trial_session_two_shot("noam","kael", duration=.32)
        noam reflexion "J'ai pas eu besoin de consulter les relevés de surveillance pour trouver la solution. Les témoignages et les objets suffisaient."
        kael calme "Dans le jeu, oui. Dans ma chambre, je n'ai pas tous ces indices."
        noam hesitation "Je sais. Je te dis pas qu'on va trouver aussi facilement. Mais je veux pas qu'on arrête de chercher parce qu'une caméra nous manque."
    if j12011_p3.get("hints", 0) > 0:
        noam fatigue "Et j'ai eu un peu d'aide pour placer les gens, aussi. Tout n'était pas évident."
    $ trial_session_shot("medium", "nyra", hold=0)
    nyra raison "Ce qui me gêne, c'est que Kami a choisi ce qui était accessible et ce qui ne l'était pas. Elle aurait très bien pu écrire une enquête impossible à résoudre sans surveillance."
    iris reflechit "Ou l'inverse."
    noam reflexion "Oui. On savait même pas si elle nous donnait tous les éléments avant de commencer."
    $ trial_session_shot("reaction", "noam", hold=0)
    "Je repense au terminal du couloir. J'aurais préféré que cette histoire-là soit aussi simple."
    $ kd_direct.end()
    call reactions([("julian", "surpris"), ("ryn", "colere"), ("elen", "inquiet")]) from _call_kd_reactions_12_paradox
    stop music fadeout .4
    $ trial_end()
    call j12_paradox_verdict from _call_j12_paradox_verdict

    $ hideGroup()
    play sound sfx_announce
    stop music fadeout 0.5
    scene bg_diffusion_fier at adaptive_fullscreen with fade
    show screen kami_broadcast_ui
    stop music fadeout 0.25
    if j12011_wire_result == "security":
        kami "D'après PARADOX, tu privilégies la sécurité, Noam. Je te montrerai le détail si tu veux vérifier."
        scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.10)
        kami "Oh, Ryn ! Tu fais une de ces têtes. Ce n'est pas encore un bulletin, tu sais."
    else:
        kami "D'après PARADOX, tu privilégies la liberté, Noam. Vous avez vu ? Je sais aussi accepter les mauvaises nouvelles."
        scene bg_diffusion_triste at adaptive_fullscreen with Dissolve(.10)
        kami "Je pensais pourtant avoir été très gentille avec toi."
    scene bg_diffusion_amour at adaptive_fullscreen with Dissolve(.10)
    kami "Vous avez encore quelques minutes avant l'ouverture du vote. Profitez-en."
    hide screen kami_broadcast_ui
    stop music fadeout 0.8
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    jump _12_0_1_1_DEBAT_TRAITRE


label _12_0_1_1_DEBAT_SECURITE:
    # Compatibilité des anciennes sauvegardes : les débats alternatifs
    # rejoignent désormais la confrontation commune.
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    play music audio.music_politics fadein 1.5 fadeout 0.6 volume 1.0 if_changed
    $ trial_session_group([
        ("noam", "fatigue", 0.18), ("kael", "calme", 0.42),
        ("mara", "stress", 0.66), ("nyra", "raison", 0.88),
    ])
    noam inquiet "Si on dit oui, les caméras serviront encore à quelque chose ?"
    kael triste "Pas pour ma chambre. Pas tout de suite."
    mara stress "Et si on dit non, ça veut dire que Kami pourra nous écouter quand elle veut."
    noam desaccord "Je sais ! C'est ça qui m'énerve."
    nyra raison "Je ne peux pas te promettre que tu retrouveras ton dessin si on vote contre. Et si on vote pour, je ne peux pas non plus te promettre que personne ne recommencera."
    noam fatigue "Super. On est bien avancés."
    "Mara ouvre la bouche, regarde Kael et renonce à sa plaisanterie."


    jump _12_0_1_1_DEBAT_TRAITRE

    # Durée : 0m35


label _12_0_1_1_DEBAT_LIBERTE:
    # Compatibilité des anciennes sauvegardes : conserver ce label.
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    play music audio.music_politics fadein 1.5 fadeout 0.6 volume 1.0 if_changed
    $ trial_session_group([
        ("noam", "fatigue", 0.18), ("ryn", "colere", 0.42),
        ("sael", "mefiant", 0.66), ("lysa", "inquiet", 0.88),
    ])
    ryn colere "J'ai pas signé pour que Kami me regarde dormir !"
    sael mefiant "Et les personnes à qui l'on a volé quelque chose, elles ont signé pour qu'on ne cherche jamais ?"
    ryn colere "J'ai pas dit ça."
    noam reflexion "Moi non plus, je sais plus où mettre la limite."
    lysa blase "Ça nous change des gens qui savent tout."
    "Ryn lui lance un regard noir. Elle ne baisse pas les yeux."


    jump _12_0_1_1_DEBAT_TRAITRE

    # Durée : 0m30


label _12_0_1_1_DEBAT_TRAITRE:
    play music audio.music_suspicion fadein 1.0 fadeout 0.6 volume 1.0 if_changed
    $ trial_session_group([
        ("elias", "fatigue"), ("mara", "stress"),
        ("noam", "fatigue"), ("lysa", "inquiet"),
        ("julian", "hesitation"), ("iris", "inquiet"),
        ("tomas", "raison"), ("elen", "inquiet"),
        ("kael", "calme"), ("nyra", "raison"),
        ("ryn", "colere"), ("sael", "mefiant"),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("wide", hold=0)
    "Tomas a laissé sa tablette ouverte sur le texte. Il se penche vers Kael, mais Ryn intervient avant qu'il puisse lui parler."
    $ trial_session_shot("medium", "ryn", hold=0)
    ryn fatigue "Bon. On a fait son jeu, on a vu son résultat. On vote ?"
    tomas inquiet "J'aimerais bien être certain qu'on sait ce qu'on va faire si le texte passe. On ne va pas juste laisser les choses comme elles sont."
    mara stress "On va continuer à chercher nos affaires. Ça fait une heure que je vous le dis."
    elias reflechit "Oui, mais comment ? Si on trouve rien, on pourra pas revenir demain et dire qu'on a changé d'avis."
    $ trial_session_shot("medium", "noam", hold=0)
    noam reflexion "Je crois qu'il faut arrêter de parler de tout ça en même temps. Enfin... je vais essayer de vous dire ce que j'en pense."
    menu:
        "Je veux qu'on garde les brouilleurs. On peut chercher autrement.":
            $ j12011_debate_stance = "freedom"
            $ trial_session_two_shot("noam","kael", duration=.32)
            noam reflexion "Kael, je comprends que tu veuilles voir les images maintenant. Moi aussi, j'ai besoin de vérifier quelque chose. Mais si on fait retirer tous les brouilleurs, demain on sera tous surveillés et on n'aura toujours pas récupéré nos affaires."
            kael calme "Non, ça, c'est vrai."
            noam neutre "Elias, tu peux m'aider à vérifier les accès avec lui ? Même si on doit y passer plusieurs heures. Je préfère essayer ça d'abord."
            elias reflechit "Oui. On peut regarder. Si je trouve rien, je te le dirai, hein."
            $ trial_session_two_shot("noam","tomas", duration=.32)
            noam neutre "Bien sûr. Et Tomas, tu voulais qu'on se mette d'accord sur ce qu'on fait après le vote. On peut commencer par ça, non ?"
            tomas raison "Oui... Ça me rassure déjà un peu. J'avais surtout peur qu'on laisse tomber après."
            mara stress "Moi aussi je viendrai. Je veux retrouver le dessin."
        "Je ne veux pas prendre le risque d'attendre sept jours si ça recommence.":
            $ j12011_debate_stance = "security"
            $ trial_session_two_shot("noam","elen", duration=.32)
            noam inquiet "Je suis désolé, Elen. Je sais ce que ça représente pour toi. Mais je suis en train de me demander ce qu'on fera si demain c'est pas une photo qu'on cherche. Si c'est quelqu'un."
            elen inquiet "On peut appeler les autres, non ? Enfin, on est douze..."
            noam reflexion "Et si on sait pas où la personne est passée ? J'aimerais au moins qu'on puisse vérifier tout de suite au lieu d'attendre. Je dis pas que Kami va tout régler, mais j'ai peur de ce qu'on pourrait rater."
            elias reflechit "Je me dis la même chose depuis hier. J'ai juste pas envie de lui laisser accès à ma chambre."
            $ trial_session_two_shot("ryn","elias", duration=.32)
            ryn colere "Alors pourquoi tu l'écoutes ?!"
            elias colere "Parce que ça m'inquiète aussi ! Je peux finir ?"
            "Ryn se recule dans son siège."
            tomas inquiet "Je comptais voter assez sereinement avant de venir. Là... je vais relire encore une fois les conditions."
            noam fatigue "Je voudrais que vous y pensiez. C'est tout."
        "Je veux qu'on décide sans faire comme si on avait toutes les réponses.":
            $ j12011_debate_stance = "neutral"
            $ trial_session_shot("medium","noam", hold=0)
            noam reflexion "J'aimerais pouvoir vous dire qu'il faut garder les brouilleurs, ou les retirer, et que ça ira mieux. Mais on a pas de garantie dans les deux cas."
            kael fatigue "Oui, on a compris."
            noam hesitation "Attends, je voulais dire autre chose. On devrait pas se promettre que les caméras vont régler les vols. Et on devrait pas non plus se promettre que les brouilleurs sont sans risque. Il faut qu'on continue à chercher, quel que soit le résultat."
            $ trial_session_shot("medium","tomas", hold=0)
            tomas raison "Ça, je suis d'accord. On peut au moins s'engager là-dessus."
            elias reflechit "Je veux bien. Mais j'ai toujours pas résolu mon problème avec le vote."
            noam fatigue "Moi non plus."
    $ trial_session_shot("medium", "mara", hold=0)
    mara stress "Bon, pour le dessin, tu m'avais dit qu'on devait revoir les images..."
    $ trial_session_shot("close", "noam", hold=0)
    noam inquiet "Attends, Mara. Justement. Il y a quelque chose que je vous ai pas dit."
    "Je pose ma tablette sur la table. Je cherche le dossier alors que je sais très bien qu'il n'y a rien à montrer."
    iris inquiet "Qu'est-ce qu'il y a ?"
    noam reflexion "Hier, je suis allé voir les images des caméras, près de l'infirmerie. Vous vous souvenez que je vous ai dit que j'avais cru voir quelqu'un dans le couloir ?"
    kael calme "Oui."
    noam inquiet "J'ai retrouvé l'heure. Enfin, à peu près. Et quand j'ai ouvert le fichier, il était marqué supprimé."
    $ trial_session_shot("reaction", "tomas", hold=0)
    tomas surpris "Supprimé ? Pas inaccessible ?"
    noam desaccord "Non. Supprimé. J'ai vérifié plusieurs fois. J'ai même demandé à Kami."
    lysa reflechit "Et elle t'a dit quoi ?"
    noam inquiet "Que ça venait d'un accès autorisé. Que c'était pas elle."
    $ trial_session_shot("reaction", "nyra", hold=0)
    "Nyra pose sa tablette. Elias se tourne vers Kael."
    $ trial_session_two_shot("elias", "kael", duration=.32)
    elias reflechit "Un accès autorisé, ça peut être une console de maintenance. Il faudrait voir si..."
    kael calme "Oui, il y a plusieurs accès possibles. Tu te souviens de l'heure exacte ?"
    noam fatigue "Je vous la donnerai. Mais vous comprenez pourquoi ça me pose problème ? C'est pas bloqué pendant sept jours, c'est supprimé. Je pourrai pas vérifier."
    nyra raison "Il faudrait d'abord vérifier que le message de Kami correspond bien à ce qui s'est passé. Et voir si une trace de la suppression existe toujours."
    $ trial_session_shot("medium", "noam", hold=0)
    noam desaccord "Oui, mais... Ça a disparu juste à cet endroit, au moment où je suis passé."
    $ trial_session_shot("medium", "julian", hold=0)
    julian inquiet "Noam, tu ne sais pas si c'est lié à toi."
    noam inquiet "Je sais. Mais si quelqu'un l'a effacé exprès ?"
    ryn fatigue "Bah, on cherche qui a accès aux caméras. T'aurais dû nous le dire avant, ça."
    $ trial_session_shot("medium", "elen", hold=0)
    elen inquiet "Pourquoi tu nous l'as pas dit hier ?"
    noam hesitation "Parce que je savais pas si j'avais vraiment vu quelqu'un. J'avais peur de raconter n'importe quoi."
    $ trial_session_two_shot("iris", "noam", duration=.32)
    iris inquiet "Tu aurais pu venir me voir."
    noam desaccord "Je suis pas venu parce que j'avais pas envie que tu me demandes encore si j'avais bien dormi !"
    iris colere "Je te demande ça parce que tu tiens à peine debout depuis deux jours ! Ça veut pas dire que je crois pas ce que tu racontes."
    noam fatigue "Je sais. Laisse-moi finir, s'il te plaît."
    $ trial_session_shot("medium", "elias", hold=0)
    "Elle ne dit plus rien. Je regarde Elias. Il a déjà ouvert une page sur sa tablette."
    elias reflechit "Kael, je crois que je peux récupérer la liste des accès depuis..."
    $ kd_direct.profile("confrontation")
    $ trial_session_shot("close", "noam", hold=0)
    $ kd_listen("noam", "elias", "shock")
    stop music fadeout .35
    noam colere "ELIAS ! Lâche ta putain de tablette !"
    with vpunch
    play sound sfx_metal_clank
    "Je me lève si vite que ma chaise tombe. Elias sursaute et manque de faire tomber sa tablette."
    $ trial_session_two_shot("elias", "noam", duration=.32)
    elias colere "Mais je cherche tes images ! Tu veux que je fasse quoi, exactement ?"
    noam colere "Arrête de faire semblant ! Toi et Kael, vous savez très bien comment ça marche, ces caméras. Ça fait combien de jours que vous nous racontez que vous allez regarder ?"
    $ trial_session_two_shot("kael", "noam", duration=.32)
    kael colere "Pardon ? Tu crois que j'ai passé la semaine à me tourner les pouces ?"
    noam colere "Et ta photo, hein ? C'est pratique, ça, de te la faire voler. Comme ça, personne va venir te demander si t'as quelque chose à voir avec le reste."
    $ trial_session_shot("close", "kael", hold=0)
    kael surpris "Qu'est-ce que tu viens de dire ?"
    $ trial_session_two_shot("iris", "noam", duration=.32)
    iris colere "Noam, ça suffit. Tu sais très bien ce que cette photo représente pour lui."
    noam colere "Oh, toi, me parle pas de ça ! À chaque fois que j'essaie de vous dire quelque chose, tu veux me renvoyer dans mon lit !"
    $ trial_session_shot("medium", "elen", hold=0)
    elen inquiet "Attends, Noam, viens t'asseoir..."
    $ trial_session_two_shot("noam", "elen", duration=.32)
    $ kd_listen("noam", "elen", "recoil")
    noam colere "NE ME TOUCHE PAS !"
    with hpunch
    "J'écarte le bras d'Elen d'un geste sec. Elle recule et heurte le dossier de sa chaise."
    $ trial_session_shot("medium", "mara", hold=0)
    $ kd_direct.react("elen","recoil")
    mara colere "Hé ! T'as un problème avec elle, maintenant ?"
    $ trial_session_shot("close", "noam", hold=0)
    noam colere "J'ai un problème avec vous tous ! Y en a un ici qui se fout de notre gueule depuis le début et vous faites RIEN !"
    $ trial_session_shot("medium", "sael", hold=0)
    sael determine "Recule de la table, Noam."
    $ kd_direct.end()
    call cutin("noam") from _call_kd_cutin_12_noam
    play music kd_ost("music_anger", "music_suspicion") fadein .4 fadeout 0.6 volume 1.0 if_changed
    noam colere "Il y a un traître parmi nous ! Quelqu'un a effacé ces images et je suis censé croire que c'est un putain de hasard ?!"
    pause 0.6
    call reactions([("mara", "stress"), ("ryn", "colere"), ("julian", "inquiet")]) from _call_kd_reactions_12_accusation
    $ kd_direct.begin("confrontation", auto=False)
    $ trial_session_two_shot("ryn", "noam", duration=.32)
    ryn colere "Un traître ? Vas-y, regarde-moi quand tu dis ça !"
    noam colere "Pourquoi ? Tu te sens visé ?"
    ryn colere "Répète un peu !"
    $ trial_session_shot("medium", "sael", hold=0)
    sael determine "Ryn, reste où tu es."
    $ trial_session_two_shot("julian", "noam", duration=.32)
    julian colere "Tu n'as aucune preuve, Noam. Tu viens d'accuser Kael d'avoir organisé le vol de sa propre photo !"
    noam colere "Et alors ? Tu vas me dire que c'est impossible ? T'en sais quoi, toi ?!"
    $ trial_session_two_shot("elias", "noam", duration=.32)
    elias colere "Tu veux voir ce que j'ai fait depuis hier ? Tiens ! Regarde !"
    "Il pousse sa tablette vers moi. Je la repousse sans même regarder l'écran."
    noam colere "Tu peux me montrer n'importe quoi avec ça ! Je sais même pas ce que vous avez le droit de modifier !"
    $ trial_session_shot("close", "elias", hold=0)
    elias fatigue "Ah... d'accord."
    $ trial_session_shot("close", "kael", hold=0)
    kael colere "Ne me demande plus de t'aider. Pas après ce que tu viens de dire."
    noam colere "Bah tant mieux ! Je me débrouillerai sans vous !"
    $ kd_direct.profile("intimate")
    $ trial_session_shot("close", "lysa", hold=0)
    stop music fadeout .5
    lysa inquiet "Noam, écoute-moi. Est-ce que tu sais vraiment qui a supprimé le fichier ?"
    $ trial_session_shot("medium", "noam", hold=0)
    noam colere "Non ! Mais si j'attends que vous me donniez une preuve, je peux attendre longtemps !"
    lysa inquiet "Tu te rends compte de ce que tu viens de dire à Kael ?"
    noam colere "Putain, même toi..."
    $ trial_session_shot("close", "elen", hold=0)
    elen triste "Je voulais juste que tu te rassois."
    pause .3
    "Je regarde son bras. Elle l'a ramené contre elle. J'ai envie de lui dire que je ne voulais pas lui faire mal, mais Ryn s'est déjà levé."
    $ trial_session_two_shot("ryn", "noam", duration=.32)
    ryn colere "Dégage. Si c'est pour venir nous traiter de traîtres, on a pas besoin de toi ici."
    tomas inquiet "On doit encore voter. Ryn, s'il te plaît..."
    noam colere "Votez sans moi ! Je m'en fous ! De toute façon, à quoi ça sert de discuter avec quelqu'un qui nous ment depuis des jours ?"
    $ trial_session_shot("medium", "nyra", hold=0)
    nyra raison "Noam. Tu vas sortir. On discutera de tes accusations quand tu seras capable de répondre aux questions."
    noam colere "J'ai rien à vous dire !"
    $ trial_session_shot("wide", hold=0)
    "Je récupère ma tablette et quitte la salle. Personne ne me retient."
    $ kd_direct.leave("noam", fast=True)
    $ kd_direct.end()
    jump _12_0_1_1_APRES_EXPLOSION


label _12_0_1_1_APRES_EXPLOSION:
    stop music fadeout 0.25
    # Vote secret : l'absence de Noam compte comme une abstention.
    # La route historique ne comporte qu'un vote contre. Le dernier argument
    # de Noam peut faire basculer le représentant encore hésitant.
    python:
        _j12_data = dict(getattr(store, "j12011_vote_data", None) or {})
        _j12_paradox_result = _j12_data.get("paradox_result", _j12_data.get("result", getattr(store, "j12011_wire_result", None))) or "security"
        _j12_margin = float(_j12_data.get("security", 0.0)) - float(_j12_data.get("freedom", 0.0))
        if not _j12_data:
            _j12_margin = 0.0 if _j12_paradox_result == "security" else -1.0
        _j12_first_effect = {"risque": 1.0, "prive": -1.0, "nuance": -0.5}.get(j12011_debate_first, 0.0)
        _j12_final_effect = {"security": 4.0, "freedom": -4.0}.get(j12011_debate_stance, 0.0)
        _j12_vote_margin = _j12_margin + _j12_first_effect + _j12_final_effect
        _j12_ballots = {sid: "yes" for sid in ("elias", "mara", "lysa", "julian", "iris", "tomas", "elen", "kael", "nyra", "ryn", "sael")}
        _j12_ballots["noam"] = "abstain"
        if _j12_vote_margin >= 0:
            # Tomas ou Elias peut rester inquiet selon les arguments entendus.
            _j12_swing = "elias" if j12011_debate_first == "risque" or j12011_debate_stance == "security" else "tomas"
            _j12_ballots[_j12_swing] = "no"
        j12011_wire_result = "security" if "no" in _j12_ballots.values() else "freedom"
        _j12_data.update({"paradox_result": _j12_paradox_result, "result": j12011_wire_result, "debate_first": j12011_debate_first, "debate_stance": j12011_debate_stance, "vote_margin": _j12_vote_margin, "ballots": _j12_ballots, "yes": list(_j12_ballots.values()).count("yes"), "no": list(_j12_ballots.values()).count("no"), "abstain": list(_j12_ballots.values()).count("abstain")})
        j12011_vote_data = _j12_data
    $ kd_direct.begin("intimate", auto=False)
    $ trial_session_two_shot("elen", "sael", duration=.32)
    "Une chaise bouge derrière moi."
    elen inquiet "Je devrais peut-être..."
    sael neutre "Non, Elen. Reste ici."
    $ kd_direct.end()
    "Je ne sais pas si elle a raison. Je suis juste soulagé que personne ne me rattrape."
    $ trial_end()
    $ hideGroup()
    play sound sfx_door
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_65
    scene couloir_dortoir at adaptive_fullscreen, kd_sensory_focus(4.0,1.3) with dissolve
    play sound "audio/sfx_heartbeat.mp3" volume .35
    "Je marche trop vite et dois m'appuyer contre le mur au premier croisement."
    think "J’ai vraiment dit ça à Kael ? Sa photo... Putain, pourquoi j’ai parlé de sa photo ?"
    noam fatigue "Merde..."
    stop sound fadeout .6
    "Je sors ma tablette pour écrire à Elias. Je commence un message, puis je l’efface. Après ce que je viens de lui dire, je doute qu’il ait envie de me répondre."
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_66
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    # La période est fixée avant le chargement du décor.
    play music audio.music_sadness fadein 2.0 fadeout 0.6 volume .65 if_changed
    scene bg_chambre at adaptive_fullscreen, kd_cg_frame(.50,.50,1.0,1.035,2.0) with dissolve
    "La chambre est comme je l'ai laissée. Je reste une seconde dans l'entrée avant de refermer."
    noam fatigue "Quel abruti..."
    "Je m'assieds au bord du lit. Sur la tablette, l'heure du vote passe sans moi."
    think "J'espère que Tomas a pu finir ce qu'il voulait dire. J'ai même pas attendu qu'ils ouvrent le vote."
    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.54,.55,1.0,1.075,2.4) with dissolve
    "J'ouvre la messagerie. Le nom d'Elen est en haut. Je n'écris rien."
    "Je laisse la messagerie ouverte sur le lit."
    stop music fadeout .6
    play sound "audio/sfx_metal_creak.mp3" volume .18
    "Un frottement vient du conduit. Je lève les yeux d'un coup."
    pause 1.0
    "Le ventilateur accélère, puis reprend son rythme. Cette fois, je reconnais le bruit."
    noam fatigue "D'accord. Pas ce soir."
    $ current_period = "Nuit"
    $ kd_set_light("night")
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je m'allonge sans retirer mes vêtements."
    think "Demain, je lui parle. Pour de vrai."
    "Je m'endors avant de pouvoir décider par quoi commencer."
    $ kd_polish_reset()
    scene black with fade
    stop music fadeout 3.0
    call show_chapter_title("Fin du chapitre 4", "Chapitre 4 — Quelque chose ne tourne pas rond") from _call_show_chapter_title_18
    call end_day("13", sleeping=True) from _call_end_day_12_0_1_1
    # L'autre branche J13 n'a pas encore de scénario.
    if getattr(store, "j12011_wire_result", "security") != "security":
        call screen kd_route_vote_convergence("j12_debate")
    jump _13_0_1_1_0_REVEIL_CHAMBRE

    # Durée : 1m35
    # Durée variable selon les réponses du débat, l’exploration et PARADOX.
