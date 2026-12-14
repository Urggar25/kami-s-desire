# Scènes bonus indépendantes, sans modification de route.

label bonus_succes030:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE DESSIN DE JULIETTE{/size}"
    $ kd_music_cue(audio.music_sadness, fadein=1.2, fadeout=0.6)
    scene black
    "Le papier était déjà couvert de traits quand Juliette me l'avait tendu."
    "« Regarde bien. J'ai changé quelque chose depuis tout à l'heure. »"
    noam "Attends, tu m'as montré le dessin pendant dix secondes, comment tu veux que je me rappelle de tout ?"
    "« Mais c'est facile ! Regarde le nounours. »"
    noam "Il a un chapeau, maintenant ?"
    "« Non ! C'était déjà là. »"
    noam "Ah. Alors... ses oreilles ?"
    "« Regarde mieux, Noam. »"
    noam "Tu lui as mis deux chaussettes différentes !"
    "« Voilà ! Tu vois que t'es pas nul. »"
    noam "Merci, c'est très gentil."
    play sound "audio/sfx_paper.mp3" volume 0.2
    "Elle avait repris son crayon et commencé à ajouter quelque chose au bord de la feuille."
    noam "Tu comptes me faire recommencer ?"
    "« Oui, mais attends que j'aie fini. »"
    noam "D'accord. Je vais pas regarder."
    "Je m'étais retourné vers la fenêtre. Elle avait continué à dessiner en fredonnant."
    "« Maintenant tu peux ! »"
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes031:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LES PETITES HISTOIRES{/size}"
    $ kd_music_cue(audio.music_friendship_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("lysa", "neutre", 0.27), ("noam", "neutre", 0.73)])
    noam "Comment tu savais que Mara s'était disputée avec Ryn ?"
    lysa "J'étais dans la salle d'à côté. Ça aide quand les gens crient."
    noam "Et pour les affaires d'Elias ?"
    lysa "Elias m'en a parlé. Tu crois que je passe mes journées à écouter aux portes ?"
    noam "Non, mais tu sais toujours ce qui se passe."
    lysa "Parce que je laisse les gens finir leurs phrases. Toi, quand quelqu'un te raconte quelque chose, tu lui poses immédiatement une autre question."
    noam "C'est faux."
    lysa "Tiens, par exemple. Hier, Elen m'a raconté qu'elle cherchait un objet dans sa chambre. Je lui ai demandé si elle l'avait retrouvé."
    noam "Et c'était quoi ?"
    lysa "Voilà."
    noam "... Ah."
    lysa "C'était un élastique. Elle en avait un autour du poignet pendant toute la conversation."
    noam "Tu lui as dit ?"
    lysa "Évidemment. Elle était toute contente."
    noam "Bon, c'est pas exactement une information capitale."
    lysa "Non. Mais j'ai passé un bon moment avec elle. Ça compte aussi."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes032:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE ARCHIVE ORDINAIRE{/size}"
    $ kd_music_cue(audio.music_daily_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("kael", "neutre", 0.27), ("elias", "neutre", 0.73)])
    kael "Tu vois ce curseur ? Il permet de choisir le moment que tu veux regarder."
    elias "Ouais, mais pourquoi l'image change aussi lentement ?"
    kael "Parce que tu as sélectionné la lecture image par image. Appuie ici pour revenir à une lecture normale."
    elias "Ah. Oh ! C'est moi, là !"
    kael "Oui, je t'ai choisi une archive sans importance pour te montrer."
    elias "Attends, je veux voir ce que je faisais avec mes mains."
    kael "Tu es en train de ranger une boîte."
    elias "Non, je crois que je cherche un truc à l'intérieur. Regarde, je repose le couvercle et je le reprends juste après."
    kael "Tu veux que je t'apprenne à utiliser le logiciel ou que je t'aide à te souvenir de ce que tu as fait mardi ?"
    elias "Les deux, si ça te dérange pas."
    kael "Très bien. Alors sélectionne toi-même l'image suivante."
    elias "... Ah, c'était mes clés."
    kael "Tu vois ? Tu sais t'en servir."
    elias "Attends, je vais regarder où je les pose."
    kael "Elias, tu as tes clés dans la main."
    elias "Oui, mais maintenant je veux savoir."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes033:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — REVIENS EN ARRIÈRE{/size}"
    $ kd_music_cue(audio.music_mystery_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("elias", "neutre", 0.27), ("kael", "neutre", 0.73)])
    elias "Stop ! Là. Remets deux secondes en arrière."
    kael "Qu'est-ce que tu as vu ?"
    elias "J'ai l'impression qu'un truc a bougé sur la table."
    kael "C'est ton bras."
    elias "Non, à droite. Attends, avance un peu."
    kael "Voilà."
    elias "Encore un peu. Non, trop loin !"
    kael "Tiens. Je te laisse la tablette."
    elias "Merci. Tu vois, là ? Le truc blanc."
    kael "C'est un reflet."
    elias "Ah, mais il disparaît quand je bouge."
    kael "C'est généralement ce que font les reflets."
    elias "... Bon, d'accord."
    kael "On peut fermer l'enregistrement ?"
    elias "Attends ! Je viens de voir que j'avais mis mon pull à l'envers."
    kael "Je le savais déjà. Je te l'ai dit le matin même."
    elias "Pourquoi tu m'as laissé sortir comme ça ?"
    kael "Parce que tu m'as répondu que c'était la mode."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes034:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LA PHOTOGRAPHIE{/size}"
    $ kd_music_cue(audio.music_sadness, fadein=1.2, fadeout=0.6)
    scene black
    play sound "audio/sfx_paper.mp3" volume 0.22
    "Kael pose la photographie à plat sur son bureau, puis la rapproche de la lampe."
    kael "Bon. Je l'avais prise avant de partir, ça, j'en suis certain."
    "Il ouvre sa tablette et cherche parmi les anciennes images."
    kael "Où est-ce que je l'avais rangée... ?"
    "Il retrouve enfin une photographie du même objet, prise plusieurs mois auparavant."
    kael "Voilà. C'est bien celle-là."
    "Il compare les deux images pendant quelques secondes. Il ferme le dossier, puis le rouvre aussitôt."
    kael "Non, attends."
    "Il agrandit la date et la note sur un morceau de papier."
    kael "Il faudrait que je demande à quelqu'un. Pas seulement que je continue à regarder tout seul."
    "Il ouvre la messagerie et commence à écrire un texte. Après deux lignes, il efface son message."
    kael "Demain. Je vais lui demander demain."
    "Il range la photographie, éteint la lampe, puis revient sur ses pas."
    "Cette fois, il laisse la photographie sur le bureau."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes035:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — CE DONT ON SE SOUVIENT{/size}"
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("nyra", "neutre", 0.27), ("kael", "neutre", 0.73)])
    kael "Tu te rappelles du premier jour où on a travaillé ensemble ?"
    nyra "Tu avais apporté un dossier beaucoup trop épais pour la réunion."
    kael "Je me souviens surtout que tu m'avais demandé de le refaire."
    nyra "Non, je t'avais demandé une synthèse. Tu étais venu avec les résultats bruts."
    kael "Ah. Dans mon souvenir, tu m'avais dit que tout était inutilisable."
    nyra "Ça ne m'étonnerait pas que j'aie dit ça aussi."
    kael "Tu vois, c'est étrange. Je me rappelle très bien de la couleur du dossier, mais je serais incapable de te dire ce qu'il contenait."
    nyra "Moi, je me souviens des chiffres. Pas de la couleur."
    kael "Tu fais comment quand tu n'es plus sûr ?"
    nyra "Je vérifie, si je peux. Sinon je dis que je ne suis pas sûre."
    kael "Même quand on te demande une réponse tout de suite ?"
    nyra "Surtout dans ce cas-là. Pourquoi ?"
    kael "Pour rien. Je me demandais juste si tu avais déjà eu l'impression de te rappeler d'une chose qui n'était pas possible."
    nyra "Oui. Ça arrive. Mais si ça te préoccupe, dis-le-moi plutôt que de rester à travailler tout seul."
    kael "D'accord."
    nyra "Et pour le dossier, il était bleu."
    kael "Vert."
    nyra "... On vérifiera."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes036:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UN EMPLOI DU TEMPS{/size}"
    $ kd_music_cue(audio.music_comedy_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "neutre", 0.17), ("elen", "neutre", 0.52), ("tomas", "neutre", 0.87)])
    julian "Aujourd'hui, je compte travailler tranquillement jusqu'à midi. Je vous le précise parce que j'aimerais éviter d'être interrompu."
    elen "Ah, parfait ! Tu pourras me donner un coup de main avant de commencer ?"
    julian "Pour quoi faire ?"
    elen "Il y a un truc sous une table que je n'arrive pas à atteindre. Il faudrait juste la soulever un peu."
    julian "Très bien, mais après je m'en vais."
    tomas "Julian, tant que tu es là, j'ai une question sur ton intervention de la dernière fois."
    julian "Tomas, je viens littéralement de dire que je souhaitais travailler seul."
    tomas "Oui, bien sûr. Je peux te laisser le document si tu préfères."
    julian "Combien de pages ?"
    tomas "Une dizaine, mais j'ai surligné les passages concernés."
    elen "Tu as trouvé mon élastique ?"
    julian "Je suis encore en train de tenir la table, Elen."
    elen "Oh, pardon ! Voilà, tu peux la reposer."
    tomas "Je mets le document ici."
    julian "... Je vais prendre un café avant de commencer."
    elen "Tu nous en apportes ?"
    julian "Non."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes037:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — IL A CHANGÉ{/size}"
    $ kd_music_cue(audio.music_suspicion, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("elen", "neutre", 0.17), ("lysa", "neutre", 0.52), ("mara", "neutre", 0.87)])
    elen "Vous avez vu Noam ce matin ? Il m'a répondu, mais j'ai pas vraiment l'impression qu'il m'écoutait."
    mara "Il répond comme ça à tout le monde, en ce moment."
    lysa "Il a mal dormi. Ça fait plusieurs jours qu'il nous le dit."
    elen "Oui, je sais. Mais j'aime pas le voir partir chaque fois qu'on essaye de lui parler."
    mara "Alors laisse-le venir. S'il veut rester seul, on va pas lui courir après toute la journée."
    lysa "Pour une fois, je suis assez d'accord."
    elen "J'ai pas dit que j'allais le suivre partout ! Je voulais juste lui proposer de manger avec nous."
    mara "Bah, propose-lui."
    elen "Et s'il s'énerve encore ?"
    lysa "Tu lui dis que t'as pas envie qu'il te parle comme ça. Tu peux t'inquiéter pour lui sans tout accepter."
    elen "... Oui. D'accord."
    mara "En attendant, tu peux finir ton assiette ? On va pas rester ici jusqu'au prochain vote."
    elen "J'avais gardé ça pour toi."
    mara "Ah."
    lysa "Tu peux aussi lui dire merci, Mara."
    mara "Merci, Elen. Passe-moi la fourchette."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
