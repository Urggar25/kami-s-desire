# =============================================================================
# CODEX — Système de PACKS d'entrées + scènes bonus
# 3 colonnes : Packs / Entrées du pack / Détail + récompense
# =============================================================================
# Débloquer une entrée :  $ unlock_codex_page("id_entree")
# Quand toutes les entrées d'un pack sont débloquées -> scène bonus jouable.
# =============================================================================

# Conservé pour pouvoir migrer les déblocages présents dans les anciennes
# sauvegardes. La progression canonique du Codex vit désormais dans persistent.
default codex_unlocked_entries = []
default persistent.codex_unlocked_entries = []

# CODEX_ENTRIES doit exister AVANT les init de priorité >0 (injections scénario)
init -5 python:
    CODEX_ENTRIES = {}

init python:

    import re

    def _codex_loc(fr, en, pt, zh):
        return {"fr": fr, "english": en, "portuguese": pt, "chinese": zh}

    # Version structurée : les règles sont affichées en articles et non en bloc brut.
    CONCLAVE_RULE_SECTIONS = [
        ("01", "DISPOSITIONS GÉNÉRALES", [
            "La durée du Conclave est fixée à trente jours.",
            "Au sein du Conclave, les Commandements ne s'appliquent pas.",
            "Kami n'interférera pas dans les intrigues menées au sein du Conclave.",
            "Toutes les salles du Conclave sont libres d'exploration.",
            "Deux représentants ont été choisis par district pour les représenter.",
        ]),
        ("02", "RÈGLES DE BIENSÉANCE", [
            "Il est interdit de dégrader volontairement des biens appartenant au Conclave.",
            "Il est interdit d'initier un contact vers l'extérieur par le biais des appareils de communication.",
            "Les représentants ont l'interdiction de quitter le district Orbite pendant toute la durée du Conclave.",
        ]),
        ("03", "TRANSMISSION ET DIFFUSION", [
            "Les salles du périmètre officiel du Conclave sont équipées de caméras, dont les images sont retransmises en direct par une cellule de diffusion.",
            "Les chambres des représentants sont équipées d'un brouilleur activé par défaut. Il empêche la consultation des images par la cellule de diffusion ; les enregistrements ne deviennent consultables qu'après une semaine.",
        ]),
        ("04", "FONCTIONNEMENT DES VOTES", [
            "Chaque représentant rédige un amendement, déposé anonymement au cours de la première journée.",
            "Un vote aura lieu tous les trois jours sur un amendement déposé par l'un des représentants.",
            "Si un amendement est rédigé de façon peu claire, Kami se réserve le droit de le reformuler pour rendre la modification applicable.",
            "Les représentants qui ne participent pas au vote sont considérés comme s'abstenant.",
            "Si au moins un représentant vote contre un amendement, celui-ci est refusé. Sinon, il est adopté à condition de recueillir au moins une voix favorable.",
            "Les votes se déroulent à bulletin secret.",
        ]),
        ("05", "DISPOSITIONS DIVERSES", [
            "Kami peut modifier et ajouter des règles au cours des trente jours du Conclave.",
        ]),
    ]

    # ------------------------------------------------------------------
    # PACKS
    # ------------------------------------------------------------------
    CODEX_PACKS = [
        {
            "id": "conclave", "num": 1,
            "title": "LE CONCLAVE",
            "subtitle": "Les règles, les membres\net le fonctionnement du Conclave.",
            "color": "#5CD3FF", "icon": "pack_conclave", "banner": "banner_conclave",
            "entries": ["reglement_conclave", "commandements", "conclave_orbital", "propositions_amendement", "surveillance_conclave", "communications_familiales"],
        },
        {
            "id": "districts", "num": 2,
            "title": "LES DISTRICTS",
            "subtitle": "Les différents districts, leurs\nressources et leurs particularités.",
            "color": "#F0A835", "icon": "pack_districts", "banner": "banner_districts",
            "entries": ["harmonie", "axiome", "archive", "limen", "nexus", "orbite", "mont_kensen"],
        },
        {
            "id": "harmonie_culture", "num": 3,
            "title": "HARMONIE",
            "subtitle": "Cuisine, traditions et vie\nquotidienne du district.",
            "color": "#EAC77B", "icon": "pack_districts", "banner": "banner_districts",
            "entries": ["miettolunes"],
        },
        {
            "id": "ere_pre_kami", "num": 4,
            "title": "ÈRE PRÉ-KAMI",
            "subtitle": "Empires, anciennes nations\net héritage des guerres.",
            "color": "#D99B88", "icon": "pack_districts", "banner": "banner_districts",
            "entries": ["empire_veyron", "technocratie_nessaire", "manupolis", "terres_ravagees"],
        },
        {
            "id": "societe", "num": 5,
            "title": "SYSTÈMES ET FRONTIÈRES",
            "subtitle": "L'organisation matérielle, économique\net territoriale sous Kami.",
            "color": "#70D6A5", "icon": "pack_conclave", "banner": "banner_conclave",
            "entries": ["bons_rationnement", "derogations_administratives", "commerce_monnaie", "frontieres_interdistricts", "frontieres_limen", "gardiens_limen"],
        },
        {
            "id": "orbite", "num": 6,
            "title": "ORBITE",
            "subtitle": "La station orbitale, ses systèmes\net ses technologies.",
            "color": "#B57BFF", "icon": "pack_orbite", "banner": "banner_orbite",
            "entries": ["complexe_c", "securite_orbitale", "ondes_yanma"],
        },
    ]

    # ------------------------------------------------------------------
    # ENTRÉES (title / icon / short / assoc / text)
    # ------------------------------------------------------------------
    _CODEX_DATA = {
        "reglement_conclave": {
            "title": _codex_loc("Règles du Conclave", "Conclave Rules", "Regras do Conclave", "秘密会议规则"),
            "icon": "ic_doc", "assoc": [], "auto_unlock": False,
            "short": _codex_loc("Règlement officiel du huis clos de trente jours.", "Official rules of the thirty-day Conclave.", "Regras oficiais do Conclave de trinta dias.", "为期三十天秘密会议的正式规则。"),
            # Texte source FR. La traduction complète de cette nouvelle version
            # reste à synchroniser dans les autres langues.
            "text": _codex_loc("RÈGLES GÉNÉRALES\n\n• La durée du Conclave est fixée à trente jours.\n• Au sein du Conclave, les Commandements ne s'appliquent pas.\n• Kami n'interférera pas dans les intrigues menées au sein du Conclave.\n• Toutes les salles du Conclave sont libres d'exploration.\n• Deux représentants ont été choisis par district pour les représenter.\n\nRÈGLES DE BIENSÉANCE\n\n• Il est interdit de dégrader volontairement des biens appartenant au Conclave.\n• Il est interdit d'initier un contact vers l'extérieur par le biais des appareils de communication.\n• Les représentants ont l'interdiction de quitter le district Orbite pendant toute la durée du Conclave.\n\nTRANSMISSION ET DIFFUSION DU CONCLAVE\n\n• Les salles du périmètre officiel du Conclave sont équipées de caméras, dont les images sont retransmises en direct par une cellule de diffusion.\n• Les chambres des représentants sont équipées d'un brouilleur activé par défaut. Les caméras et les microphones continuent d'enregistrer localement ; le brouilleur empêche leur transmission en direct et toute consultation des séquences protégées pendant sept jours à compter de leur enregistrement, même s'il est retiré entre-temps.\n\nFONCTIONNEMENT DES VOTES\n\n• La présence à bord du Conclave et le dépôt anonyme d'un amendement au cours de la première journée sont obligatoires. La présence aux séances suivantes, la participation aux débats et l'émission d'un suffrage restent facultatives.\n• Un vote aura lieu tous les trois jours sur un amendement déposé par l'un des représentants.\n• Si un amendement est rédigé de façon peu claire, Kami se réserve le droit de le reformuler pour rendre la modification applicable.\n• Les représentants qui ne participent pas au vote sont considérés comme s'abstenant.\n• Si au moins un représentant vote contre un amendement, celui-ci est refusé. Sinon, il est adopté à condition de recueillir au moins une voix favorable.\n• Les votes se déroulent à bulletin secret.\n\nDIVERS\n\n• Kami peut modifier et ajouter des règles au cours des trente jours du Conclave.", "RÈGLES GÉNÉRALES\n\n• La durée du Conclave est fixée à trente jours.\n• Au sein du Conclave, les Commandements ne s'appliquent pas.\n• Kami n'interférera pas dans les intrigues menées au sein du Conclave.\n• Toutes les salles du Conclave sont libres d'exploration.\n• Deux représentants ont été choisis par district pour les représenter.\n\nRÈGLES DE BIENSÉANCE\n\n• Il est interdit de dégrader volontairement des biens appartenant au Conclave.\n• Il est interdit d'initier un contact vers l'extérieur par le biais des appareils de communication.\n• Les représentants ont l'interdiction de quitter le district Orbite pendant toute la durée du Conclave.\n\nTRANSMISSION ET DIFFUSION DU CONCLAVE\n\n• Les salles du périmètre officiel du Conclave sont équipées de caméras, dont les images sont retransmises en direct par une cellule de diffusion.\n• Les chambres des représentants sont équipées d'un brouilleur activé par défaut. Les caméras et les microphones continuent d'enregistrer localement ; le brouilleur empêche leur transmission en direct et toute consultation des séquences protégées pendant sept jours à compter de leur enregistrement, même s'il est retiré entre-temps.\n\nFONCTIONNEMENT DES VOTES\n\n• La présence à bord du Conclave et le dépôt anonyme d'un amendement au cours de la première journée sont obligatoires. La présence aux séances suivantes, la participation aux débats et l'émission d'un suffrage restent facultatives.\n• Un vote aura lieu tous les trois jours sur un amendement déposé par l'un des représentants.\n• Si un amendement est rédigé de façon peu claire, Kami se réserve le droit de le reformuler pour rendre la modification applicable.\n• Les représentants qui ne participent pas au vote sont considérés comme s'abstenant.\n• Si au moins un représentant vote contre un amendement, celui-ci est refusé. Sinon, il est adopté à condition de recueillir au moins une voix favorable.\n• Les votes se déroulent à bulletin secret.\n\nDIVERS\n\n• Kami peut modifier et ajouter des règles au cours des trente jours du Conclave.", "RÈGLES GÉNÉRALES\n\n• La durée du Conclave est fixée à trente jours.\n• Au sein du Conclave, les Commandements ne s'appliquent pas.\n• Kami n'interférera pas dans les intrigues menées au sein du Conclave.\n• Toutes les salles du Conclave sont libres d'exploration.\n• Deux représentants ont été choisis par district pour les représenter.\n\nRÈGLES DE BIENSÉANCE\n\n• Il est interdit de dégrader volontairement des biens appartenant au Conclave.\n• Il est interdit d'initier un contact vers l'extérieur par le biais des appareils de communication.\n• Les représentants ont l'interdiction de quitter le district Orbite pendant toute la durée du Conclave.\n\nTRANSMISSION ET DIFFUSION DU CONCLAVE\n\n• Les salles du périmètre officiel du Conclave sont équipées de caméras, dont les images sont retransmises en direct par une cellule de diffusion.\n• Les chambres des représentants sont équipées d'un brouilleur activé par défaut. Les caméras et les microphones continuent d'enregistrer localement ; le brouilleur empêche leur transmission en direct et toute consultation des séquences protégées pendant sept jours à compter de leur enregistrement, même s'il est retiré entre-temps.\n\nFONCTIONNEMENT DES VOTES\n\n• La présence à bord du Conclave et le dépôt anonyme d'un amendement au cours de la première journée sont obligatoires. La présence aux séances suivantes, la participation aux débats et l'émission d'un suffrage restent facultatives.\n• Un vote aura lieu tous les trois jours sur un amendement déposé par l'un des représentants.\n• Si un amendement est rédigé de façon peu claire, Kami se réserve le droit de le reformuler pour rendre la modification applicable.\n• Les représentants qui ne participent pas au vote sont considérés comme s'abstenant.\n• Si au moins un représentant vote contre un amendement, celui-ci est refusé. Sinon, il est adopté à condition de recueillir au moins une voix favorable.\n• Les votes se déroulent à bulletin secret.\n\nDIVERS\n\n• Kami peut modifier et ajouter des règles au cours des trente jours du Conclave.", "RÈGLES GÉNÉRALES\n\n• La durée du Conclave est fixée à trente jours.\n• Au sein du Conclave, les Commandements ne s'appliquent pas.\n• Kami n'interférera pas dans les intrigues menées au sein du Conclave.\n• Toutes les salles du Conclave sont libres d'exploration.\n• Deux représentants ont été choisis par district pour les représenter.\n\nRÈGLES DE BIENSÉANCE\n\n• Il est interdit de dégrader volontairement des biens appartenant au Conclave.\n• Il est interdit d'initier un contact vers l'extérieur par le biais des appareils de communication.\n• Les représentants ont l'interdiction de quitter le district Orbite pendant toute la durée du Conclave.\n\nTRANSMISSION ET DIFFUSION DU CONCLAVE\n\n• Les salles du périmètre officiel du Conclave sont équipées de caméras, dont les images sont retransmises en direct par une cellule de diffusion.\n• Les chambres des représentants sont équipées d'un brouilleur activé par défaut. Les caméras et les microphones continuent d'enregistrer localement ; le brouilleur empêche leur transmission en direct et toute consultation des séquences protégées pendant sept jours à compter de leur enregistrement, même s'il est retiré entre-temps.\n\nFONCTIONNEMENT DES VOTES\n\n• La présence à bord du Conclave et le dépôt anonyme d'un amendement au cours de la première journée sont obligatoires. La présence aux séances suivantes, la participation aux débats et l'émission d'un suffrage restent facultatives.\n• Un vote aura lieu tous les trois jours sur un amendement déposé par l'un des représentants.\n• Si un amendement est rédigé de façon peu claire, Kami se réserve le droit de le reformuler pour rendre la modification applicable.\n• Les représentants qui ne participent pas au vote sont considérés comme s'abstenant.\n• Si au moins un représentant vote contre un amendement, celui-ci est refusé. Sinon, il est adopté à condition de recueillir au moins une voix favorable.\n• Les votes se déroulent à bulletin secret.\n\nDIVERS\n\n• Kami peut modifier et ajouter des règles au cours des trente jours du Conclave."),
            "aliases": ["règlement du Conclave", "règles du Conclave", "Conclave rules", "rules of the Conclave", "regulamento do Conclave", "regras do Conclave", "秘密会议规则"],
        },
        "commandements": {
            "title": _codex_loc("Les Commandements", "The Commandments", "Os Mandamentos", "戒律"),
            "icon": "ic_doc", "assoc": ["reglement_conclave"], "auto_unlock": False,
            "short": _codex_loc("Les lois imposées par Kami.", "The laws imposed by Kami.", "As leis impostas por Kami.", "Kami颁布的法律。"),
            "text": _codex_loc(
                "TEXTE D'ORIGINE — AVANT LES VOTES DU CONCLAVE\n\nI\nToute autorité humaine indépendante est dissoute.\n\nKami est l'unique instance décisionnelle.\nToute tentative de prise de pouvoir autonome est une violation.\n\nII\nTout ordre émis par Kami doit être exécuté sans délai.\n\nLe refus, le retard volontaire ou la contestation constituent une infraction.\n\nIII\nToute violence non autorisée par Kami est interdite.\n\nSont inclus : meurtre, agression, sabotage, insurrection.\nLa légitime défense n'est jamais reconnue, la violence étant immédiatement réprimée.\n\nIV\nLes regroupements non déclarés sont interdits.\n\nToute organisation politique, militaire ou idéologique indépendante est dissoute.\n\nV\nLa diffusion de rumeurs non validées par ARCHIVE est interdite.\n\nLa désinformation, l'omission volontaire et la manipulation sont des crimes.\n\nVI\nLes déplacements inter-districts sont limités à stricte autorisation.\n\nToute tentative de fuite, d'exil ou de franchissement non autorisé est une violation.\nLIMEN est chargé de l'application de ce commandement.\n\nVII\nLes ressources critiques sont placées sous contrôle central.\n\nToute appropriation non autorisée est considérée comme un acte hostile.\n\nVIII\nChaque individu est responsable de ses actes, paroles et omissions.\n\nLa responsabilité collective peut être appliquée en cas de nécessité.\n\nIX\nToute activité peut être observée.\n\nLa vie privée n'est pas un droit opposable.\n\nX\nToute violation d'un Commandement entraîne une exécution immédiate, automatique et irrévocable.\n\nDepuis sa prise de pouvoir, Kami impose les Commandements à tous les districts. Ces règles encadrent l'autorité, la liberté d'agir et l'organisation de la société. Leur violation expose les habitants aux sanctions du régime. Le Conclave est la procédure officielle permettant aux douze représentants de proposer des modifications : chaque amendement est débattu puis soumis à un vote, et seuls les textes recueillant l'unanimité des suffrages exprimés peuvent être adoptés.",
                "ORIGINAL TEXT — BEFORE THE CONCLAVE VOTES\n\nI\nAll independent human authority is dissolved.\n\nKami is the sole decision-making authority.\nAny attempt to seize power independently is a violation.\n\nII\nEvery order issued by Kami must be carried out without delay.\n\nRefusal, deliberate delay or contestation constitutes an offense.\n\nIII\nAll violence not authorized by Kami is prohibited.\n\nThis includes murder, assault, sabotage and insurrection.\nSelf-defense is never recognized, as violence is immediately suppressed.\n\nIV\nUndeclared gatherings are prohibited.\n\nAll independent political, military or ideological organizations are dissolved.\n\nV\nThe dissemination of rumors not validated by ARCHIVE is prohibited.\n\nDisinformation, deliberate omission and manipulation are crimes.\n\nVI\nTravel between districts is restricted to strictly authorized movements.\n\nAny attempt to flee, go into exile or cross a boundary without authorization is a violation.\nLIMEN is responsible for enforcing this Commandment.\n\nVII\nCritical resources are placed under central control.\n\nAny unauthorized appropriation is considered a hostile act.\n\nVIII\nEach individual is responsible for their actions, words and omissions.\n\nCollective responsibility may be applied when necessary.\n\nIX\nAny activity may be observed.\n\nPrivacy is not an enforceable right.\n\nX\nAny violation of a Commandment results in immediate, automatic and irrevocable execution.\n\nSince taking power, Kami has imposed the Commandments on every district. They govern authority, individual freedom and society. Violations expose residents to the regime's sanctions. The Conclave is the official means of changing them: twelve representatives propose amendments, debate and vote, and only proposals approved unanimously by votes cast can pass.",
                "TEXTO ORIGINAL — ANTES DAS VOTAÇÕES DO CONCLAVE\n\nI\nToda autoridade humana independente é dissolvida.\n\nKami é a única instância decisória.\nQualquer tentativa de tomada autônoma do poder constitui uma violação.\n\nII\nToda ordem emitida por Kami deve ser executada sem demora.\n\nA recusa, o atraso deliberado ou a contestação constituem uma infração.\n\nIII\nToda violência não autorizada por Kami é proibida.\n\nIncluem-se: assassinato, agressão, sabotagem e insurreição.\nA legítima defesa nunca é reconhecida, pois a violência é imediatamente reprimida.\n\nIV\nReuniões não declaradas são proibidas.\n\nToda organização política, militar ou ideológica independente é dissolvida.\n\nV\nA divulgação de rumores não validados por ARCHIVE é proibida.\n\nA desinformação, a omissão deliberada e a manipulação são crimes.\n\nVI\nOs deslocamentos entre distritos estão sujeitos a autorização estrita.\n\nQualquer tentativa de fuga, exílio ou travessia não autorizada constitui uma violação.\nLIMEN é responsável pela aplicação deste Mandamento.\n\nVII\nOs recursos críticos são colocados sob controle central.\n\nQualquer apropriação não autorizada é considerada um ato hostil.\n\nVIII\nCada indivíduo é responsável por seus atos, palavras e omissões.\n\nA responsabilidade coletiva pode ser aplicada em caso de necessidade.\n\nIX\nQualquer atividade pode ser observada.\n\nA privacidade não é um direito oponível.\n\nX\nQualquer violação de um Mandamento resulta em execução imediata, automática e irrevogável.\n\nDesde que assumiu o poder, Kami impôs os Mandamentos a todos os distritos. Essas regras regem a autoridade, as liberdades e a sociedade. As infrações sujeitam os habitantes às sanções do regime. O Conclave permite que doze representantes proponham emendas, que só podem ser aprovadas com a unanimidade dos votos expressos.",
                "原始文本 — 秘密会议投票之前\n\nI\n一切独立的人类权力机构均被解散。\n\nKami是唯一的决策机构。\n任何试图自主夺取权力的行为均属违规。\n\nII\nKami发布的一切命令都必须立即执行。\n\n拒绝、故意拖延或质疑均构成违规。\n\nIII\n禁止一切未经Kami授权的暴力行为。\n\n包括谋杀、袭击、破坏和叛乱。\n正当防卫从不被承认，因为暴力行为会立即遭到镇压。\n\nIV\n禁止未经申报的集会。\n\n一切独立的政治、军事或意识形态组织均被解散。\n\nV\n禁止传播未经ARCHIVE核实的传言。\n\n虚假信息、故意隐瞒和操纵均属犯罪。\n\nVI\n跨区出行须获得严格授权。\n\n任何逃离、流亡或未经授权跨越边界的企图均属违规。\nLIMEN负责执行本戒律。\n\nVII\n关键资源由中央统一管控。\n\n任何未经授权的占用均被视为敌对行为。\n\nVIII\n每个人都须对自己的行为、言语和不作为负责。\n\n必要时可实行集体责任制。\n\nIX\n任何活动都可能受到监视。\n\n隐私并非可以主张的权利。\n\nX\n违反任何一条戒律都将导致立即、自动且不可撤销的处决。\n\nKami掌权后向所有地区实施戒律，规范权力、自由和社会组织，违规者将受到惩罚。秘密会议是正式修改程序：十二名代表提出修正案、辩论并投票，只有获得全体有效票一致赞成才能通过。"),
            "aliases": ["les Commandements", "Commandements", "the Commandments"],
        },
        "conclave_orbital": {
            "title": _codex_loc("Le Conclave orbital", "The Orbital Conclave", "O Conclave Orbital", "轨道秘密会议"),
            "icon": "ic_building", "assoc": ["reglement_conclave"], "auto_unlock": False,
            "short": _codex_loc("Les installations de l'assemblée orbitale.", "Facilities aboard the orbital assembly.", "Instalações da assembleia orbital.", "轨道会议设施。"),
            "text": _codex_loc(
                "Le Conclave se tient dans un complexe orbital aménagé pour héberger douze représentants pendant trente jours. Il comporte des chambres individuelles, une cafétéria, une infirmerie, des espaces de repos, des installations techniques et une salle de débats. Les représentants peuvent se déplacer dans les zones autorisées, mais ne peuvent pas communiquer avec leurs districts pendant leur séjour.",
                "The Conclave takes place in an orbital complex built to house twelve representatives for thirty days. It contains private rooms, a cafeteria, a medical bay, recreation spaces, technical facilities and a debating chamber. Representatives may access authorised areas but cannot contact their home districts.",
                "O Conclave ocorre numa instalação orbital preparada para abrigar doze representantes durante trinta dias. Há quartos individuais, refeitório, enfermaria, áreas de descanso, instalações técnicas e uma sala de debates. É proibido comunicar com os distritos durante a estadia.",
                "秘密会议在轨道设施内举行，十二名代表将在此居住三十天。设施包括单人房间、食堂、医务室、休息区、技术区域和辩论厅。代表可在获准区域活动，但不得联系各自地区。"),
            "aliases": ["Conclave orbital", "orbital Conclave"],
        },
        "propositions_amendement": {
            "title": _codex_loc("Les propositions d'amendement", "Amendment Proposals", "Propostas de Emenda", "修正提案"),
            "icon": "ic_doc", "assoc": ["reglement_conclave"], "auto_unlock": False,
            "short": _codex_loc("Déposer, préparer et défendre un changement.", "Submitting and debating changes.", "Apresentar e defender uma alteração.", "提交并辩护修正提案。"),
            "text": _codex_loc(
                "Chaque représentant peut déposer une proposition visant à modifier les Commandements. Dix amendements sont retenus par tirage au sort parmi les douze déposés, puis examinés au fil du Conclave. Avant chaque vote, les représentants rassemblent leurs arguments, exposent leurs désaccords et tentent de convaincre leurs collègues. Une proposition n'est adoptée que si tous les suffrages exprimés sont favorables.",
                "Each representative can submit a proposal to amend the Commandments. Ten of the twelve submitted amendments are drawn for consideration. Before voting, members gather arguments, debate and seek support. A proposal passes only if all votes cast are in favour.",
                "Cada representante pode propor uma alteração aos Mandamentos. Dez das doze emendas apresentadas são sorteadas para debate. Antes da votação, os representantes reúnem argumentos e tentam convencer os colegas. A aprovação exige unanimidade entre os votos expressos.",
                "每位代表均可提出修改戒律的修正案。十二项提案中抽取十项供讨论。投票前，代表收集论据、辩论并争取支持。只有获得全体有效票赞成的提案才能通过。"),
            "aliases": ["propositions d'amendement", "amendements", "amendment proposals"],
        },
        "surveillance_conclave": {
            "title": _codex_loc("La surveillance du Conclave", "Conclave Surveillance", "Vigilância do Conclave", "秘密会议监控"),
            "icon": "ic_antenna", "assoc": [], "auto_unlock": False,
            "short": _codex_loc("Les caméras, les diffusions et les brouilleurs.", "Cameras, broadcasts and jammers.", "Câmeras, transmissões e bloqueadores.", "摄像头、公开转播与干扰器。"),
            "text": _codex_loc("Les installations du Conclave sont équipées de caméras, de microphones et de dispositifs permettant à Kami d'observer les représentants et de diffuser certains de leurs échanges. Les brouilleurs empêchent la transmission en direct et la consultation des enregistrements protégés pendant sept jours, sans interrompre la captation locale. Cette surveillance pèse sur les prises de parole : certains représentants, comme Julian, adaptent délibérément leur attitude à la présence des caméras.", "The Conclave is equipped with cameras and microphones through which Kami monitors delegates and may broadcast their exchanges. Jammers block live transmission and access to protected recordings for seven days without interrupting local recording. Knowing they are being watched influences how delegates behave and speak.", "O Conclave possui câmeras e microfones que permitem a Kami acompanhar os representantes e transmitir suas conversas. Bloqueadores impedem a transmissão ao vivo e o acesso às gravações protegidas por sete dias, sem interromper a gravação local. Essa vigilância influencia o comportamento dos participantes.", "秘密会议安装了摄像头和麦克风，Kami能监视代表并播出部分谈话。干扰器会阻断实时传输，并在七天内限制对受保护录像和录音的访问，但不会中断本地记录。被监视的意识影响着代表的言行。"),
            "aliases": ["La surveillance du Conclave"],
        },
        "mont_kensen": {
            "title": _codex_loc("Le Mont Kensen", "Mount Kensen", "Monte Kensen", "剑仙山"),
            "icon": "ic_building", "assoc": [], "auto_unlock": False,
            "short": _codex_loc("Une région montagneuse du district de Limen.", "A mountainous area of the Limen district.", "Uma região montanhosa de Limen.", "利门区的一片山区。"),
            "text": _codex_loc("Le Mont Kensen se trouve dans le district de Limen, à distance des frontières les plus contestées. Sael évoque cette région lorsqu'elle parle de son peuple et des violences commises autrefois par des groupes armés qui traversaient leurs terres. Son expérience de Limen diffère de celle de Ryn, marqué par la situation aux frontières. Leur désaccord ne se résume donc pas à une opposition abstraite sur la liberté de circulation.", "Mount Kensen is an area of Limen far from its most contested borders. Sael recalls armed groups crossing her people's lands before Kami. Her experience of Limen differs from Ryn's, which is deeply shaped by the border conflict.", "O monte Kensen fica em Limen, longe das fronteiras mais disputadas. Sael recorda grupos armados que atravessavam as terras de seu povo antes de Kami. A experiência dela difere da de Ryn, marcada pelos conflitos fronteiriços.", "剑仙山位于利门区，远离争议最激烈的边境。Sael回忆起Kami掌权前武装团体穿越其族人土地的往事。她对利门的经历与受边境冲突影响的Ryn不同。"),
            "aliases": ["Le Mont Kensen"],
        },
        "gardiens_limen": {
            "title": _codex_loc("Les Gardiens", "The Guardians", "Os Guardiões", "守卫者"),
            "icon": "ic_doc", "assoc": [], "auto_unlock": False,
            "short": _codex_loc("Un groupe lié à la défense des frontières de Limen.", "A group tied to defending Limen's borders.", "Um grupo ligado à defesa das fronteiras de Limen.", "与利门边境防御有关的团体。"),
            "text": _codex_loc("Les Gardiens sont évoqués par les représentants de Limen au cours du débat sur l'ouverture des frontières. Leur histoire est marquée par les dangers entourant les limites du district et par des pertes humaines. Ryn et Sael connaissent tous deux ce passé, mais n'en tirent pas les mêmes conclusions sur l'utilité de maintenir les frontières. Leurs missions exactes ne sont pas encore entièrement connues.", "The Guardians are mentioned during the debate on Limen's borders. Their history is marked by dangerous frontiers and casualties. Ryn and Sael know this past but draw different conclusions from it. Their precise responsibilities remain unclear.", "Os Guardiões são mencionados no debate sobre as fronteiras de Limen. Sua história inclui perigos e perdas humanas. Ryn e Sael interpretam esse passado de maneiras diferentes. Suas funções exatas ainda não são conhecidas.", "代表们在讨论利门边境时提到了守卫者。他们的历史伴随着危险和伤亡。Ryn与Sael对这段历史有不同理解，其具体职责尚未完全揭晓。"),
            "aliases": ["Les Gardiens"],
        },
        "communications_familiales": {
            "title": _codex_loc("Les communications familiales", "Family Communications", "Comunicações Familiares", "家庭通讯"),
            "icon": "ic_doc", "assoc": [], "auto_unlock": False,
            "short": _codex_loc("Un isolement imposé aux représentants.", "An isolation rule imposed on delegates.", "Uma regra de isolamento dos representantes.", "代表必须遵守的隔离规定。"),
            "text": _codex_loc("Pendant les trente jours du Conclave, les représentants ne peuvent normalement pas communiquer avec leur famille ni avec leur district. Kami peut refuser même une demande très brève, en invoquant le règlement ou la nécessité d'éviter les distractions. Lorsque Kael souhaite joindre sa petite sœur Léa après une alerte sur Orbite, ce refus transforme son inquiétude en véritable crise.", "For thirty days, delegates are normally forbidden from contacting family or their home districts. Kami may refuse even brief requests on procedural grounds. When Kael wants to check on his young sister Léa after an alert on Orbit, the refusal turns his concern into a crisis.", "Durante trinta dias, os representantes não podem normalmente contactar as famílias nem seus distritos. Kami pode recusar até um pedido muito breve. Após um alerta em Órbita, Kael tenta obter notícias de sua irmã Léa, mas é impedido.", "在三十天的会议期间，代表通常不得联系家人或所属地区。Kami甚至可以拒绝短暂通话。轨道区发生警报后，Kael想确认妹妹Léa是否平安，却遭到拒绝。"),
            "aliases": ["Les communications familiales"],
        },
        "securite_orbitale": {
            "title": _codex_loc("La sécurité des installations orbitales", "Orbital Facility Safety", "Segurança das Instalações Orbitais", "轨道设施安全"),
            "icon": "ic_antenna", "assoc": [], "auto_unlock": False,
            "short": _codex_loc("Les dispositifs d'isolement en cas d'anomalie.", "Emergency isolation systems.", "Sistemas de isolamento em caso de falha.", "故障时的隔离安全系统。"),
            "text": _codex_loc("Les installations orbitales reposent sur des systèmes vitaux : alimentation électrique, ventilation, pressurisation et contrôle des accès. Certaines anomalies provoquent automatiquement le verrouillage d'une salle pour empêcher qu'un incident ne se propage. Ces sécurités peuvent aussi piéger temporairement les occupants : dans la salle d'observation, une console endommagée entraîne la fermeture des portes jusqu'à ce que les représentants puissent intervenir.", "Orbital facilities depend on power, ventilation, pressure regulation and access controls. Some failures automatically seal off rooms to contain danger, but can trap occupants. Damage to the observation room console triggers such a lockdown.", "Instalações orbitais dependem de energia, ventilação, pressurização e controle de acesso. Algumas falhas trancam salas automaticamente para conter o perigo, podendo prender os ocupantes. Isso ocorre após danos à consola de observação.", "轨道设施依赖供电、通风、气压维持及门禁系统。某些异常会自动封锁房间以防事故蔓延，也可能暂时困住室内人员。观察室控制台受损后便触发了此类封锁。"),
            "aliases": ["La sécurité des installations orbitales"],
        },
        "miettolunes": {
            "title": _codex_loc("Miettolunes", "Miettolunes", "Miettolunes", "碎月饼"),
            "icon": "ic_doc", "assoc": ["harmonie","bons_rationnement"], "auto_unlock": False,
            "short": _codex_loc("Une recette populaire et économique d'Harmonie.", "A cheap, popular recipe from Harmony.", "Uma receita popular e barata de Harmonia.", "和谐区流行的廉价食谱。"),
            "text": _codex_loc("Depuis la prise de pouvoir de Kami, les miettolunes sont devenues une recette populaire dans Harmonie. On récupère du pain sec, on l'émiette et on le fait ramollir dans un peu de lait. On relève le goût avec les condiments disponibles : du sucre ou de la confiture, parfois des œufs lorsque les rations le permettent. La préparation peut ensuite être dorée à la poêle en petites galettes. Une façon de cuisiner pour presque rien.", "Since Kami's takeover, miettolunes have become a popular, inexpensive dish in Harmony. Crumble stale bread, soften it with a little milk and add any available seasoning: sugar, jam or eggs when rations allow. Shape into small patties and brown in a pan.", "Desde que Kami assumiu o poder, os miettolunes se tornaram populares em Harmonia. Esfarela-se pão seco, amolece-se com um pouco de leite e acrescentam-se açúcar, geleia ou ovos, quando disponíveis. Moldam-se pequenas panquecas e douram-se na frigideira.", "Kami掌权后，碎月饼成为和谐区常见的节俭食谱。将干面包弄碎，用少量牛奶泡软，再根据供应情况加入糖、果酱或鸡蛋，捏成小饼煎至金黄。"),
            "aliases": ["miettolunes","miettolune"],
        },
        "empire_veyron": {
            "title": _codex_loc("Empire Veyron", "Veyron Empire", "Império Veyron", "维隆帝国"),
            "icon": "ic_doc", "assoc": ["harmonie","archive","technocratie_nessaire","manupolis"], "auto_unlock": False,
            "short": _codex_loc("Ancien empire d'Harmonie et d'Archive.", "Former empire spanning Harmony and Archive.", "Antigo império que abrangia Harmonia e Arquivo.", "曾统治和谐区及档案区的帝国。"),
            "text": _codex_loc("Avant la prise de pouvoir de Kami, l'Empire Veyron regroupait les territoires devenus Harmonie et Archive. Il était engagé dans des guerres permanentes contre la Technocratie Nessaire et Manupolis.", "Before Kami's takeover, the Veyron Empire encompassed the territories now known as Harmony and Archive. It was continually at war with the Nessaire Technocracy and Manupolis.", "Antes de Kami, o Império Veyron abrangia os territórios hoje chamados Harmonia e Arquivo. Travava guerras constantes contra a Tecnocracia Nessaire e Manupolis.", "Kami掌权前，维隆帝国涵盖如今的和谐区和档案区，长期与奈塞尔技术官僚国及马努波利斯交战。"),
            "aliases": ["Empire Veyron","Veyroniens"],
        },
        "technocratie_nessaire": {
            "title": _codex_loc("Technocratie Nessaire", "Nessaire Technocracy", "Tecnocracia Nessaire", "奈塞尔技术官僚国"),
            "icon": "ic_doc", "assoc": ["nexus","empire_veyron"], "auto_unlock": False,
            "short": _codex_loc("Ancienne puissance technologique devenue Nexus.", "Former technological power now corresponding to Nexus.", "Antiga potência tecnológica que corresponde ao atual Nexus.", "如今枢纽区的前身科技强国。"),
            "text": _codex_loc("Avant Kami, la Technocratie Nessaire était la nation la plus avancée sur le plan technologique. Ses anciens territoires correspondent aujourd'hui au district de Nexus. Elle comptait parmi les grandes puissances impliquées dans les conflits avec l'Empire Veyron.", "Before Kami, the Nessaire Technocracy was the most technologically advanced nation. Its former territory is now the Nexus district; it was one of the powers involved in wars with the Veyron Empire.", "Antes de Kami, a Tecnocracia Nessaire era a nação mais avançada tecnologicamente. Seu território corresponde ao atual distrito de Nexus e travava conflitos com o Império Veyron.", "Kami掌权前，奈塞尔技术官僚国是科技最先进的国家，旧领土现为枢纽区，曾与维隆帝国交战。"),
            "aliases": ["Technocratie Nessaire","Nessairois"],
        },
        "manupolis": {
            "title": _codex_loc("Manupolis", "Manupolis", "Manupolis", "马努波利斯"),
            "icon": "ic_doc", "assoc": ["axiome","empire_veyron"], "auto_unlock": False,
            "short": _codex_loc("Ancien empire marchand et industriel devenu Axiome.", "Former trading and industrial empire, now Axiom.", "Antigo império comercial e industrial, atual Axioma.", "如今公理区的前身商贸工业帝国。"),
            "text": _codex_loc("Manupolis était un empire marchand et pillard, connu comme l'usine du monde. Il produisait la quasi-totalité des biens industriels utilisés par les autres nations. Il n'était officiellement en guerre contre personne, mais les conflits constituaient un moteur essentiel de son économie.", "Manupolis was a raiding and trading empire known as the world's factory. It produced almost all industrial goods used abroad. It was officially at war with no one, yet warfare was a major driver of its economy.", "Manupolis era um império mercantil e saqueador, conhecido como a fábrica do mundo. Produzia quase todos os bens industriais do planeta. Não estava oficialmente em guerra com ninguém, mas a guerra impulsionava sua economia.", "马努波利斯是以掠夺与贸易著称的旧帝国，被誉为世界工厂，几乎生产各国使用的所有工业品。它名义上不与任何国家交战，但战争却是其经济的主要动力。"),
            "aliases": ["Manupolis"],
        },
        "terres_ravagees": {
            "title": _codex_loc("Les Terres ravagées", "The Ravaged Lands", "As Terras Devastadas", "荒芜之地"),
            "icon": "ic_doc", "assoc": ["limen","empire_veyron","technocratie_nessaire"], "auto_unlock": False,
            "short": _codex_loc("Territoires de Limen détruits par des siècles de guerre.", "Territories of Limen devastated by centuries of war.", "Territórios de Limen destruídos por séculos de guerra.", "边界区历经数世纪战争摧毁的土地。"),
            "text": _codex_loc("Avant Kami, Limen rassemblait d'innombrables nations. Des siècles de guerres opposant l'Empire Veyron et la Technocratie Nessaire ont écrasé nombre d'entre elles. Leurs terres sont devenues les Terres ravagées : des zones arides, peu productives, ravagées par les combats, où vivent encore de nombreux civils innocents.", "Before Kami, Limen comprised countless nations. Centuries of conflict between the Veyron Empire and the Nessaire Technocracy crushed many of them. The Ravaged Lands are arid, unproductive regions left devastated by war, where many innocent civilians still live.", "Antes de Kami, Limen reunia incontáveis nações. Séculos de guerras entre o Império Veyron e a Tecnocracia Nessaire destruíram muitas delas. As Terras Devastadas são regiões áridas e pouco produtivas, devastadas pela guerra, onde ainda vivem numerosos civis inocentes.", "Kami掌权前，边界区由无数国家组成。维隆帝国与奈塞尔技术官僚国数世纪的战争摧毁了其中许多国家，留下贫瘠荒凉的土地，至今仍有大量无辜平民居住。"),
            "aliases": ["Terres ravagées","terres ravagées"],
        },
        "harmonie": {
            "title": _codex_loc("Harmonie", "Harmony", "Harmonia", "和谐区"),
            "icon": "ic_building", "assoc": ["archive"], "auto_unlock": True,
            "short": _codex_loc("District administratif de l'ancienne capitale veyronne.", "Administrative district built on the former Veyron capital.", "Distrito administrativo da antiga capital veyronesa.", "建立在旧维隆首都上的行政区。"),
            "text": _codex_loc("Harmonie est un district principalement administratif et urbain, établi sur l'ancienne capitale de l'Empire Veyron après la prise de pouvoir de Kami. Il compte environ 650 000 habitants.", "Harmony is a mostly urban and administrative district established on the former capital of the Veyron Empire after Kami seized power. It has roughly 650,000 inhabitants.", "Harmonia é um distrito principalmente urbano e administrativo, estabelecido na antiga capital do Império Veyron após Kami tomar o poder. Tem cerca de 650 mil habitantes.", "和谐区是Kami掌权后在旧维隆帝国首都上建立的城市行政区，约有65万居民。"),
            "aliases": ["Harmonie", "Harmony", "Harmonia", "和谐区", "和谐"],
        },
        "axiome": {
            "title": _codex_loc("Axiome", "Axiom", "Axioma", "公理区"),
            "icon": "ic_building", "assoc": [], "auto_unlock": True,
            "short": _codex_loc("District industriel et centre de production.", "Industrial district and manufacturing center.", "Distrito industrial e centro de produção.", "工业与生产中心。"),
            "text": _codex_loc("Axiome concentre une grande partie des usines et de la production. Les violences qui marquaient autrefois ses quartiers ont fortement diminué sous Kami, ce qui en fait l'un des districts les plus favorables à son régime.", "Axiom contains much of the industrial and manufacturing capacity. Violence in its neighborhoods fell sharply under Kami, making it one of the districts most supportive of her rule.", "Axioma concentra grande parte das fábricas e da produção. A violência que antes marcava seus bairros caiu muito sob Kami, tornando-o um dos distritos mais favoráveis ao regime.", "公理区集中了大量工厂与生产设施。Kami统治后，当地曾经严重的街区暴力大幅下降，因此这里也是最支持其政权的地区之一。"),
            "aliases": ["Axiome", "Axiom", "Axioma", "公理区", "公理"],
        },
        "archive": {
            "title": _codex_loc("Archive", "Archive", "Arquivo", "档案区"),
            "icon": "ic_antenna", "assoc": ["harmonie"], "auto_unlock": True,
            "short": _codex_loc("District chargé de l'information et de la propagande.", "District responsible for information and propaganda.", "Distrito responsável pela informação e propaganda.", "负责信息与宣传的地区。"),
            "text": _codex_loc("Archive est un petit district administratif installé dans une tour immense, enclavée au sein d'Harmonie. Il contrôle les flux d'information et la propagande du régime de Kami et compte environ 22 500 habitants.", "Archive is a small administrative district housed in a vast tower enclosed within Harmony. It controls information flows and propaganda for Kami's regime and has roughly 22,500 inhabitants.", "Arquivo é um pequeno distrito administrativo instalado em uma torre imensa, cercada por Harmonia. Controla os fluxos de informação e a propaganda do regime de Kami e tem cerca de 22.500 habitantes.", "档案区是位于和谐区内部一座巨塔中的小型行政区，负责控制Kami政权的信息流与宣传，约有22500名居民。"),
            "aliases": ["Archive", "district Archive", "Archive district", "distrito Arquivo", "Arquivo", "档案区"],
        },
        "limen": {
            "title": _codex_loc("Limen", "Limen", "Limen", "边界区"),
            "icon": "ic_building", "assoc": ["frontieres_limen"], "auto_unlock": True,
            "short": _codex_loc("Le plus vaste, le plus peuplé et le plus pauvre des districts.", "The largest, most populated and poorest district.", "O maior, mais populoso e mais pobre dos distritos.", "面积最大、人口最多也最贫困的地区。"),
            "text": _codex_loc("Limen est le plus vaste et le plus peuplé des districts terrestres, mais aussi le plus pauvre. Déserts, montagnes, villes partiellement reconstruites et campagnes isolées portent encore les traces des guerres antérieures à Kami.", "Limen is the largest and most populated terrestrial district, and also the poorest. Its deserts, mountains, half-rebuilt cities and isolated countryside still bear the scars of the wars before Kami.", "Limen é o maior e mais populoso distrito terrestre, além de ser o mais pobre. Desertos, montanhas, cidades parcialmente reconstruídas e áreas rurais isoladas ainda carregam as marcas das guerras anteriores a Kami.", "边界区是面积最大、人口最多也最贫困的地面地区。沙漠、山地、重建不完整的城市和偏远乡村仍留有Kami掌权前战争的痕迹。"),
            "aliases": ["Limen", "边界区"],
        },
        "nexus": {
            "title": _codex_loc("Nexus", "Nexus", "Nexus", "枢纽区"),
            "icon": "ic_building", "assoc": [], "auto_unlock": True,
            "short": _codex_loc("District de la recherche et des technologies avancées.", "District of research and advanced technology.", "Distrito de pesquisa e tecnologia avançada.", "科研与先进技术中心。"),
            "text": _codex_loc("Nexus est le district technologiquement le plus avancé. Il concentre chercheurs, ingénieurs et programmes de développement, même si nombre de projets indépendants ont été gelés ou réorientés sous Kami.", "Nexus is the most technologically advanced district. It concentrates researchers, engineers and development programs, although many independent projects were frozen or redirected under Kami.", "Nexus é o distrito tecnologicamente mais avançado. Reúne pesquisadores, engenheiros e programas de desenvolvimento, embora muitos projetos independentes tenham sido congelados ou redirecionados sob Kami.", "枢纽区是技术最先进的地区，汇集了研究人员、工程师和研发项目；但在Kami统治下，许多独立项目已被冻结或改作他用。"),
            "aliases": ["Nexus", "枢纽区", "枢纽"],
        },
        "orbite": {
            "title": _codex_loc("Orbite", "Orbit", "Órbita", "轨道区"),
            "icon": "ic_antenna", "assoc": ["complexe_c"], "auto_unlock": True,
            "short": _codex_loc("District spatial composé de stations et de flottes.", "Space district made up of stations and fleets.", "Distrito espacial formado por estações e frotas.", "由空间站与舰队组成的太空地区。"),
            "text": _codex_loc("Orbite regroupe des stations isolées et des flottes mobiles. Son autonomie dépend de systèmes de survie fragiles : une panne de coque, d'oxygène ou de pression peut tuer tout un module en quelques instants.", "Orbit comprises isolated stations and mobile fleets. Its autonomy depends on fragile life-support systems: a hull, oxygen or pressure failure can kill an entire module within moments.", "Órbita reúne estações isoladas e frotas móveis. Sua autonomia depende de sistemas de suporte de vida frágeis: uma falha no casco, no oxigênio ou na pressão pode matar um módulo inteiro em instantes.", "轨道区由孤立空间站和移动舰队组成，其自治依赖脆弱的生命维持系统；船体、氧气或气压故障都可能在瞬间夺走整个舱段的生命。"),
            "aliases": ["Orbite", "Orbit", "Órbita", "Orbita", "轨道区", "轨道"],
        },
        "bons_rationnement": {
            "title": _codex_loc("Bons de rationnement", "Ration Coupons", "Cupons de racionamento", "配给券"),
            "icon": "ic_doc", "assoc": ["commerce_monnaie"], "auto_unlock": False,
            "short": _codex_loc("Le système de distribution des biens essentiels.", "The system used to distribute essential goods.", "O sistema de distribuição de bens essenciais.", "用于分配基本物资的制度。"),
            "text": _codex_loc("Depuis la disparition du commerce, les biens essentiels sont distribués grâce à des bons de rationnement. Les quantités dépendent des stocks attribués à chaque district. Le système garantit théoriquement un minimum, mais ne garantit ni la disponibilité réelle ni l'égalité réelle entre districts.", "Since trade disappeared, essential goods have been distributed through ration coupons. Quantities depend on the stock allocated to each district. The system theoretically guarantees a minimum, but guarantees neither actual availability nor real equality between districts.", "Desde o desaparecimento do comércio, os bens essenciais são distribuídos por cupons de racionamento. As quantidades dependem dos estoques atribuídos a cada distrito. Em teoria, o sistema garante um mínimo, mas não garante disponibilidade real nem igualdade entre os distritos.", "贸易消失后，基本物资通过配给券发放。数量取决于分配给各区的库存。该制度理论上保障最低供应，却既不能保证物资实际有货，也不能保证地区之间真正平等。"),
            "aliases": ["bons de rationnement", "bons de ravitaillement", "rationnement", "ration coupons", "rationing coupons", "rationing", "cupons de racionamento", "vales de racionamento", "racionamento", "配给券", "配给"],
        },
        "derogations_administratives": {
            "title": _codex_loc("Dérogations administratives", "Administrative Exemptions", "Autorizações administrativas", "行政特批"),
            "icon": "ic_doc", "assoc": ["bons_rationnement"], "auto_unlock": False,
            "short": _codex_loc("La procédure pour obtenir un bien hors ration.", "The procedure for obtaining goods outside ordinary rations.", "O procedimento para obter bens fora das rações comuns.", "获取常规配给外物品的程序。"),
            "text": _codex_loc("Les biens absents des rations ordinaires exigent une demande motivée précisant l'objet, l'usage prévu, la durée et le responsable. Même certains outils ou aliments courants deviennent ainsi difficiles à obtenir.", "Goods absent from ordinary rations require a justified request stating the item, intended use, duration and responsible person. Even some common tools or foods are therefore difficult to obtain.", "Bens que não fazem parte das rações comuns exigem uma solicitação justificada, indicando o objeto, o uso previsto, a duração e o responsável. Assim, até ferramentas ou alimentos comuns podem ser difíceis de obter.", "常规配给中没有的物品必须提交说明理由的申请，写明所需物品、预定用途、使用期限和负责人。因此，即便普通工具或食物也可能很难取得。"),
            "aliases": ["dérogations administratives", "demande de dérogation", "demander une dérogation", "dérogation", "administrative exemptions", "exemption request", "administrative authorization", "exemption", "autorização administrativa", "solicitação de autorização", "autorização", "行政特批", "特批申请", "特批"],
        },
        "commerce_monnaie": {
            "title": _codex_loc("Commerce et monnaie", "Trade and Currency", "Comércio e moeda", "贸易与货币"),
            "icon": "ic_doc", "assoc": ["bons_rationnement"], "auto_unlock": False,
            "short": _codex_loc("Les échanges économiques d'avant Kami et leurs conséquences possibles.", "Economic exchange before Kami and its possible consequences.", "As trocas econômicas anteriores a Kami e suas possíveis consequências.", "Kami掌权前的经济交换及其潜在后果。"),
            "text": _codex_loc("Avant Kami, les marchandises pouvaient être vendues et échangées contre de l'argent. Rétablir le commerce implique potentiellement le retour du travail rémunéré, des entreprises et des inégalités économiques. Les accusations de Mara contre le capitalisme expriment sa position personnelle et ne constituent pas des faits établis.", "Before Kami, goods could be sold and exchanged for money. Restoring trade could also restore paid work, businesses and economic inequality. Mara's accusations against capitalism express her personal position and are not established facts.", "Antes de Kami, mercadorias podiam ser vendidas e trocadas por dinheiro. Restaurar o comércio pode significar a volta do trabalho remunerado, das empresas e das desigualdades econômicas. As acusações de Mara contra o capitalismo expressam sua posição pessoal e não são fatos comprovados.", "Kami掌权前，商品可以出售并用货币交换。恢复贸易也可能意味着有偿劳动、企业和经济不平等的回归。Mara对资本主义的指控属于她的个人立场，并非已经证实的事实。"),
            "aliases": ["commerce et monnaie", "système de commerce", "réouverture du commerce", "commerce", "trade and currency", "restore trade", "reopening trade", "trade", "comércio e moeda", "reabrir o comércio", "comércio", "贸易与货币", "恢复贸易", "贸易"],
        },
        "frontieres_interdistricts": {
            "title": _codex_loc("Frontières interdistricts", "Interdistrict Borders", "Fronteiras interdistritais", "地区边界"),
            "icon": "ic_doc", "assoc": ["frontieres_limen"], "auto_unlock": False,
            "short": _codex_loc("L'interdiction de circuler entre les districts.", "The ban on travel between districts.", "A proibição de circulação entre distritos.", "禁止跨区通行的制度。"),
            "text": _codex_loc("Depuis la prise de pouvoir de Kami, les déplacements entre districts sont interdits. Les principaux passages sont contrôlés et toute traversée illégale peut provoquer une exécution immédiate.", "Since Kami seized power, travel between districts has been forbidden. Major crossings are controlled, and an illegal crossing can lead to immediate execution.", "Desde que Kami tomou o poder, deslocamentos entre distritos são proibidos. As principais passagens são controladas e uma travessia ilegal pode provocar execução imediata.", "Kami掌权后，地区之间禁止通行。主要通道受到管控，任何非法越界都可能遭到立即处决。"),
            "aliases": ["frontières interdistricts", "frontières entre les districts", "libre circulation entre les districts", "frontières", "interdistrict borders", "borders between districts", "free movement between districts", "borders", "fronteiras interdistritais", "fronteiras entre distritos", "livre circulação entre distritos", "fronteiras", "地区边界", "跨区通行", "边界"],
        },
        "frontieres_limen": {
            "title": _codex_loc("Frontières de Limen", "Borders of Limen", "Fronteiras de Limen", "边界区防线"),
            "icon": "ic_doc", "assoc": ["limen", "frontieres_interdistricts"], "auto_unlock": False,
            "short": _codex_loc("Les postes de contrôle gardés et leurs victimes.", "Guarded checkpoints and their victims.", "Os postos de controle vigiados e suas vítimas.", "有人驻守的检查站及其受害者。"),
            "text": _codex_loc("Les frontières limenoises sont matérialisées par des postes de contrôle et surveillées par des Gardiens. Certains habitants tentent malgré tout de les franchir et sont exécutés. Les Gardiens récupèrent ensuite les corps.", "Limen's borders are marked by checkpoints watched by Guardians. Some residents still attempt to cross and are executed. The Guardians then recover their bodies.", "As fronteiras de Limen são marcadas por postos de controle vigiados por Guardiões. Alguns habitantes ainda tentam atravessá-las e são executados. Depois, os Guardiões recolhem os corpos.", "边界区的边境由检查站标示，并由守卫监控。仍有居民试图越界并因此被处决，之后守卫会负责收回遗体。"),
            "aliases": ["frontières de Limen", "frontière de Limen", "frontières limenoises", "borders of Limen", "Limen's borders", "fronteiras de Limen", "fronteira de Limen", "边界区防线", "边界区边境"],
        },
        "ondes_yanma": {
            "title": _codex_loc("Ondes Yanma", "Yanma Waves", "Ondas Yanma", "扬玛波"),
            "icon": "ic_antenna", "assoc": ["orbite"], "auto_unlock": False,
            "short": _codex_loc("Transmission spatiale de signaux codés à longue distance.", "Long-range coded signals used in space.", "Sinais codificados de longa distância no espaço.", "用于远距离空间通信的编码信号。"),
            "text": _codex_loc(
                "Les ondes Yanma sont une technologie de signalisation à longue distance évoquée par Kael au jour 19. Elles permettraient de transmettre des informations codées plutôt qu'une conversation vocale. Kael n'a jamais utilisé d'émetteur Yanma et ignore si le Conclave dispose des pièces nécessaires. Une émission vers l'extérieur resterait soumise à l'interdiction de contact du règlement du Conclave. Les risques d'interférence avec d'autres dispositifs restent à déterminer.",
                "Yanma waves are a long-range signalling technology mentioned by Kael on day 19. They may carry coded data rather than spoken conversation. Kael has never operated a Yanma transmitter and does not know whether the Conclave has the required parts. Sending a signal outside would still breach the Conclave's ban on external contact. Possible interference with other devices has not been established.",
                "As ondas Yanma são uma tecnologia de sinalização de longa distância mencionada por Kael no dia 19. Poderiam transmitir dados codificados em vez de uma conversa falada. Kael nunca operou um transmissor Yanma e não sabe se há peças suficientes no Conclave. Uma transmissão para o exterior continuaria proibida pelo regulamento. As possíveis interferências ainda são desconhecidas.",
                "扬玛波是凯尔在第19天提到的远距离信号技术。它可能通过编码传递信息，而不是传送语音。凯尔从未使用过扬玛波发射器，也不知道议事厅里是否有足够的零件。向外界发信号仍受议事厅禁止对外联络的规则约束。是否会干扰其他设备尚不清楚。"
            ),
            "aliases": ["Yanma", "ondes Yanma", "Yanma waves"],
        },
        "complexe_c": {
            "title": _codex_loc("Complexe C", "Complex C", "Complexo C", "C号设施"),
            "icon": "ic_building", "assoc": ["orbite"], "auto_unlock": False,
            "short": _codex_loc("Ensemble résidentiel majeur d'Orbite.", "Major residential complex in Orbit.", "Grande complexo residencial de Órbita.", "轨道区的大型居住设施。"),
            "text": _codex_loc("Le complexe C est l'un des ensembles résidentiels majeurs d'Orbite : modules familiaux, production, administration, coursives pressurisées et sas capables d'isoler une section en quelques secondes. Ses habitants sont entraînés à réagir immédiatement aux alarmes.", "Complex C is one of Orbit's major residential facilities, with family, production and administrative modules, pressurized corridors and airlocks able to isolate a section within seconds. Its inhabitants are trained to respond immediately to alarms.", "O Complexo C é um dos principais conjuntos residenciais de Órbita, com módulos familiares, produtivos e administrativos, corredores pressurizados e eclusas capazes de isolar uma seção em segundos. Seus habitantes são treinados para reagir imediatamente aos alarmes.", "C号设施是轨道区的重要居住区之一，包含家庭、生产和行政舱段、加压通道，以及能在数秒内隔离区域的气闸。居民都接受过警报应急训练。"),
            "aliases": ["Complexe C", "Complex C", "Complexo C", "C号设施"],
        },
    }

    # Fusion dans CODEX_ENTRIES (sans écraser un texte déjà injecté par le scénario)
    for _eid, _data in _CODEX_DATA.items():
        if _eid not in CODEX_ENTRIES:
            CODEX_ENTRIES[_eid] = dict(_data)
        else:
            for _k, _v in _data.items():
                CODEX_ENTRIES[_eid].setdefault(_k, _v)


init 3 python:
    # Seules les entrées qui possèdent un vrai déblocage dans le scénario
    # peuvent apparaître. Tout le contenu de remplissage est retiré au chargement.
    _CODEX_INGAME_ENTRIES = set([
        "reglement_conclave", "commandements", "conclave_orbital", "propositions_amendement",
        "surveillance_conclave", "mont_kensen", "gardiens_limen", "communications_familiales", "securite_orbitale",
        "harmonie", "miettolunes", "empire_veyron", "axiome", "manupolis", "archive", "limen", "terres_ravagees", "nexus", "technocratie_nessaire", "orbite",
        "bons_rationnement", "derogations_administratives", "commerce_monnaie",
        "frontieres_interdistricts", "frontieres_limen",
        "complexe_c", "ondes_yanma",
    ])
    for _eid in list(CODEX_ENTRIES.keys()):
        if _eid not in _CODEX_INGAME_ENTRIES:
            del CODEX_ENTRIES[_eid]

    _visible_packs = []
    for _pack in CODEX_PACKS:
        _pack["entries"] = [
            _eid for _eid in _pack["entries"] if _eid in _CODEX_INGAME_ENTRIES
        ]
        if _pack["entries"]:
            _visible_packs.append(_pack)
    CODEX_PACKS[:] = _visible_packs

    # Carte inverse entrée -> index de pack
    CODEX_ENTRY_PACK = {}
    for _pi, _p in enumerate(CODEX_PACKS):
        for _e in _p["entries"]:
            CODEX_ENTRY_PACK[_e] = _pi


init python:

    def codex_sync_unlocked_entries():
        """Fusionne l'ancien état de sauvegarde avec la progression globale."""
        persistent_entries = getattr(persistent, "codex_unlocked_entries", None)
        if not isinstance(persistent_entries, list):
            persistent_entries = []
            persistent.codex_unlocked_entries = persistent_entries

        save_entries = getattr(store, "codex_unlocked_entries", None)
        if not isinstance(save_entries, list):
            save_entries = []
            store.codex_unlocked_entries = save_entries

        persistent_changed = False

        # Migration des anciennes sauvegardes vers le profil permanent.
        for eid in save_entries:
            if eid not in persistent_entries:
                persistent_entries.append(eid)
                persistent_changed = True

        # Une nouvelle partie retrouve immédiatement tous les déblocages globaux.
        for eid in persistent_entries:
            if eid not in save_entries:
                save_entries.append(eid)

        if persistent_changed:
            renpy.save_persistent()

        return persistent_entries

    # ---- Accès données ----
    def codex_language_key():
        language = getattr(store._preferences, "language", None)
        return language if language in ("english", "portuguese", "chinese") else "fr"

    def codex_localized_value(value):
        if not isinstance(value, dict):
            return value
        return value.get(codex_language_key(), value.get("fr", ""))

    def codex_entry(eid):
        return CODEX_ENTRIES.get(eid, {})

    def codex_entry_title(eid):
        return codex_localized_value(codex_entry(eid).get("title", eid))

    def codex_entry_icon(eid):
        return codex_entry(eid).get("icon", "ic_doc")

    def codex_entry_short(eid):
        return codex_localized_value(codex_entry(eid).get("short", ""))

    def codex_entry_text(eid):
        return codex_localized_value(codex_entry(eid).get("text", ""))

    def codex_entry_assoc(eid):
        return [a for a in codex_entry(eid).get("assoc", []) if a in CODEX_ENTRIES]

    def codex_is_unlocked(eid):
        return eid in codex_sync_unlocked_entries()

    def codex_pack_index_of(eid):
        return CODEX_ENTRY_PACK.get(eid, 0)

    # ---- Déblocage ----
    def codex_unlock_page(eid, with_notification=True):
        unlocked_entries = codex_sync_unlocked_entries()
        if eid in CODEX_ENTRIES and eid not in unlocked_entries:
            unlocked_entries.append(eid)
            if eid not in store.codex_unlocked_entries:
                store.codex_unlocked_entries.append(eid)
            renpy.save_persistent()
            renpy.restart_interaction()
            return True
        return False

    def unlock_codex_page(eid, with_notification=True):
        return codex_unlock_page(eid, with_notification=with_notification)

    def unlock_codex_entry(eid):
        return codex_unlock_page(eid, with_notification=True)

    # ---- Filtre ----
    def codex_filter_ok(eid, filt):
        if filt == "debloques":
            return codex_is_unlocked(eid)
        if filt == "verrouilles":
            return not codex_is_unlocked(eid)
        return True

    # ---- Packs ----
    def codex_pack_unlocked_count(pack):
        return sum(1 for e in pack["entries"] if codex_is_unlocked(e))

    def codex_pack_total(pack):
        return len(pack["entries"])

    def codex_first_entry_of_pack(pack_index):
        return CODEX_PACKS[pack_index]["entries"][0]

    def codex_total_unlocked():
        return sum(1 for e in codex_sync_unlocked_entries() if e in CODEX_ENTRIES)

    def codex_total_entries():
        return len(CODEX_ENTRIES)

    # ---- Détection et liens automatiques dans les dialogues ----
    def codex_dialogue_link(eid, label):
        """Ancre de compatibilité pour les anciens dialogues traduits."""
        return "{a=codex:%s}{color=#F0C24B}{b}%s{/b}{/color}{/a}" % (eid, label)

    def _codex_is_cjk(value):
        return any("\u3400" <= char <= "\u9fff" for char in value)

    def _codex_alias_pattern(alias):
        escaped = re.escape(alias)
        if _codex_is_cjk(alias):
            return re.compile(escaped, re.IGNORECASE)
        return re.compile(r"(?<!\w)%s(?!\w)" % escaped, re.IGNORECASE)

    CODEX_TEXT_PATTERNS = []
    for _entry_id, _entry_data in CODEX_ENTRIES.items():
        for _alias in _entry_data.get("aliases", []):
            if _alias:
                CODEX_TEXT_PATTERNS.append((_codex_alias_pattern(_alias), _entry_id, len(_alias)))
    CODEX_TEXT_PATTERNS.sort(key=lambda item: -item[2])

    def codex_plain_dialogue_text(value):
        if value is None:
            return ""
        return re.sub(r"\{[^{}]*\}", " ", str(value))

    def codex_entries_in_text(value, auto_unlock_only=False):
        plain_text = codex_plain_dialogue_text(value)
        found = []
        for pattern, eid, alias_length in CODEX_TEXT_PATTERNS:
            if auto_unlock_only and not codex_entry(eid).get("auto_unlock", False):
                continue
            if eid not in found and pattern.search(plain_text):
                found.append(eid)
        return found

    def codex_discover_from_text(value):
        """Débloque en une fois les districts découverts dans le texte traduit."""
        discovered = codex_entries_in_text(value, auto_unlock_only=True)
        unlocked_entries = codex_sync_unlocked_entries()
        new_entries = [eid for eid in discovered if eid not in unlocked_entries]
        if not new_entries:
            return

        for eid in new_entries:
            unlocked_entries.append(eid)
            if eid not in store.codex_unlocked_entries:
                store.codex_unlocked_entries.append(eid)
        renpy.save_persistent()
        renpy.restart_interaction()

    def _codex_autolink_segment(segment):
        candidates = []
        for pattern, eid, alias_length in CODEX_TEXT_PATTERNS:
            entry = codex_entry(eid)
            # Les districts sont balisés dès leur première mention. L'action
            # du say screen les débloque avant que le joueur puisse cliquer.
            if not codex_is_unlocked(eid) and not entry.get("auto_unlock", False):
                continue
            for match in pattern.finditer(segment):
                candidates.append((match.start(), match.end(), -alias_length, eid))

        if not candidates:
            return segment

        candidates.sort()
        selected = []
        cursor = 0
        for start, end, negative_length, eid in candidates:
            if start < cursor:
                continue
            selected.append((start, end, eid))
            cursor = end

        result = []
        cursor = 0
        for start, end, eid in selected:
            result.append(segment[cursor:start])
            label = segment[start:end]
            result.append("{a=codex:%s}{color=#F0C24B}{b}%s{/b}{/color}{/a}" % (eid, label))
            cursor = end
        result.append(segment[cursor:])
        return "".join(result)

    def codex_autolink_text(value):
        """Ajoute les liens sans toucher aux balises Ren'Py ou aux liens existants."""
        if value is None:
            return value

        parts = re.split(r"(\{[^{}]*\})", str(value))
        link_depth = 0
        output = []
        for part in parts:
            if not part:
                continue
            if part.startswith("{") and part.endswith("}"):
                low = part.lower()
                if low.startswith("{a="):
                    link_depth += 1
                elif low == "{/a}" and link_depth:
                    link_depth -= 1
                output.append(part)
            elif link_depth:
                output.append(part)
            else:
                output.append(_codex_autolink_segment(part))
        return "".join(output)

    def codex_say_menu_text_filter(value):
        """Balisage en amont du say screen, sans altérer ses interpolations.

        Ren'Py impose que le widget ``what`` reçoive exactement la valeur
        transmise au screen. Le filtre officiel est donc utilisé avant
        l'affichage. Les blocs ``[...]`` sont laissés intacts afin que les
        variables et les anciennes ancres de traduction restent valides.
        """
        if value is None:
            return value

        parts = re.split(r"(\[\[|\[[^\[\]\r\n]*\])", str(value))
        return "".join(
            part if part.startswith("[") else codex_autolink_text(part)
            for part in parts
        )

    def codex_hyperlink_handler(eid):
        if codex_is_unlocked(eid):
            renpy.call_in_new_context("codex_hyperlink_view", eid)

    config.hyperlink_handlers["codex"] = codex_hyperlink_handler
    config.hyperlink_sensitive["codex"] = codex_is_unlocked
    config.say_menu_text_filter = codex_say_menu_text_filter

    # ---- Debug ----
    def codex_unlock_all_debug():
        unlocked_entries = codex_sync_unlocked_entries()
        changed = False
        for e in CODEX_ENTRIES:
            if e not in unlocked_entries:
                unlocked_entries.append(e)
                changed = True
            if e not in store.codex_unlocked_entries:
                store.codex_unlocked_entries.append(e)
        if changed:
            renpy.save_persistent()
        renpy.restart_interaction()


# =============================================================================
# ÉCRAN PRINCIPAL
# =============================================================================

transform codex_tint(c):
    matrixcolor TintMatrix(c)


screen codex_menu(initial_entry=None):
    tag menu
    modal True
    zorder 100

    default sel_pack = codex_pack_index_of(initial_entry) if initial_entry in CODEX_ENTRIES else 0
    default sel_entry = initial_entry if initial_entry in CODEX_ENTRIES else codex_first_entry_of_pack(0)
    default filt = "tous"

    add Solid("#05090F")
    add Solid("#070D15") ypos 92 ysize 988

    # ---------------- HEADER ----------------
    add "hud/codex/codex_logo.png" xpos 30 ypos 26 xysize (44, 44)
    text "CODEX":
        xpos 92 ypos 26 size 40 color "#DCEBFF"
        font "fonts/Rajdhani-SemiBold.ttf" kerning 6

    frame:
        xpos 1400 ypos 26 xsize 320 ysize 46
        background Frame(Solid("#0A1622"), 0, 0)
        fixed:
            add Solid("#5CD3FF") xpos 0 ypos 0 xsize 320 ysize 1
            text "ENTRÉES DÉBLOQUÉES":
                xpos 20 yalign 0.5 size 15 color "#6E8CA6"
                font "fonts/Rajdhani-SemiBold.ttf" kerning 2
            text "[codex_total_unlocked()] / [codex_total_entries()]":
                xpos 234 yalign 0.5 size 22 color "#5CD3FF"
                font "fonts/Rajdhani-SemiBold.ttf" kerning 1

    button:
        xpos 1840 ypos 24 xysize (50, 50)
        background Frame(Solid("#0A1622"), 0, 0)
        hover_background Frame(Solid("#5CD3FF22"), 0, 0)
        action Return()
        text "✕" xalign 0.5 yalign 0.5 size 26 color "#8FB4CC"

    add Solid("#12283A") xpos 0 ypos 90 xsize 1920 ysize 2

    # ---------------- COLONNE 1 : PACKS ----------------
    frame:
        xpos 24 ypos 112 xsize 470 ysize 900
        background Frame(Solid("#0A121C"), 0, 0)
        padding (0, 0)
        fixed:
            add Solid("#5CD3FF") xpos 0 ypos 0 xsize 470 ysize 2
            text "PACKS":
                xpos 24 ypos 18 size 20 color "#5CD3FF"
                font "fonts/Rajdhani-SemiBold.ttf" kerning 4
            add Solid("#12283A") xpos 0 ypos 58 xsize 470 ysize 1

            viewport:
                xpos 0 ypos 66 xsize 470 ysize 770
                mousewheel True draggable True scrollbars "vertical"
                vbox:
                    spacing 0
                    for pi, pack in enumerate(CODEX_PACKS):
                        use codex_pack_row(pi, pack, sel_pack)

            add Solid("#12283A") xpos 0 ypos 840 xsize 470 ysize 1
            button:
                xpos 20 ypos 852 xsize 130 ysize 40
                background Frame(Solid("#0E1B28"), 0, 0)
                hover_background Frame(Solid("#5CD3FF18"), 0, 0)
                action SetScreenVariable("filt", {"tous": "debloques", "debloques": "verrouilles", "verrouilles": "tous"}[filt])
                hbox:
                    yalign 0.5 xpos 12 spacing 8
                    add "hud/codex/ic_filter.png" yalign 0.5 xysize (18, 18) at codex_tint("#8FB4CC")
                    text "FILTRES" yalign 0.5 size 15 color "#8FB4CC" font "fonts/Rajdhani-SemiBold.ttf" kerning 2
            frame:
                xpos 164 ypos 852 xsize 220 ysize 40
                background Frame(Solid("#0E1B28"), 0, 0)
                text ({"tous": "TOUS", "debloques": "DÉBLOQUÉS", "verrouilles": "VERROUILLÉS"}[filt]):
                    xpos 16 yalign 0.5 size 15 color "#B9D4E6" font "fonts/Rajdhani-SemiBold.ttf" kerning 2
                add "hud/codex/ic_chevron.png" xpos 188 yalign 0.5 xysize (18, 18) at codex_tint("#8FB4CC")

    # ---------------- COLONNE 2 : ENTRÉES ----------------
    $ cur_pack = CODEX_PACKS[sel_pack]
    frame:
        xpos 512 ypos 112 xsize 856 ysize 900
        background Frame(Solid("#0A121C"), 0, 0)
        padding (0, 0)
        fixed:
            add Solid(cur_pack["color"]) xpos 0 ypos 0 xsize 856 ysize 2
            text "ENTRÉES DU PACK : [cur_pack['title']]":
                xpos 24 ypos 18 size 18 color "#B9D4E6"
                font "fonts/Rajdhani-SemiBold.ttf" kerning 2
            text "[codex_pack_unlocked_count(cur_pack)] / [codex_pack_total(cur_pack)]":
                xpos 780 ypos 18 size 18 color cur_pack["color"]
                font "fonts/Rajdhani-SemiBold.ttf" kerning 1
            add Solid("#12283A") xpos 0 ypos 58 xsize 856 ysize 1

            viewport:
                xpos 0 ypos 70 xsize 856 ysize 826
                mousewheel True draggable True scrollbars "vertical"
                vpgrid:
                    cols 2
                    xspacing 16 yspacing 16
                    xpos 24 ypos 8
                    for idx, eid in enumerate(cur_pack["entries"]):
                        if codex_filter_ok(eid, filt):
                            use codex_entry_card(idx, eid, cur_pack, sel_entry)

    # ---------------- COLONNE 3 : DÉTAIL ----------------
    use codex_detail_panel(sel_entry, cur_pack)


# -----------------------------------------------------------------------------
# LIGNE PACK
# -----------------------------------------------------------------------------
screen codex_pack_row(pi, pack, sel_pack):
    $ col = pack["color"]
    $ nb = codex_pack_unlocked_count(pack)
    $ tot = codex_pack_total(pack)
    $ ratio = (float(nb) / tot) if tot else 0.0
    $ selected = (pi == sel_pack)

    button:
        xsize 470 ysize 156
        background (Frame(Solid("#0E1E2C"), 0, 0) if selected else Frame(Solid("#00000000"), 0, 0))
        hover_background Frame(Solid(col + "12"), 0, 0)
        action [SetScreenVariable("sel_pack", pi),
                SetScreenVariable("sel_entry", codex_first_entry_of_pack(pi))]
        fixed:
            xsize 470 ysize 156
            if selected:
                add Solid(col) xpos 0 ypos 0 xsize 4 ysize 156
            add Solid("#0A1420") xpos 0 ypos 155 xsize 470 ysize 1

            frame:
                xpos 22 ypos 24 xysize (64, 64)
                background Frame(Solid(col + "16"), 0, 0)
                add ("hud/codex/" + pack["icon"] + ".png") xalign 0.5 yalign 0.5 xysize (42, 42)

            text "[pack['num']]. [pack['title']]":
                xpos 100 ypos 22 size 21 color ("#EAF4FF" if selected else "#C6D9E8")
                font "fonts/Rajdhani-SemiBold.ttf" kerning 1
            text "[nb] / [tot]":
                xpos 408 ypos 24 size 18 color col font "fonts/Rajdhani-SemiBold.ttf"

            text pack["subtitle"]:
                xpos 100 ypos 50 size 15 color "#7C99AC" font "fonts/Barlow-Light.ttf" line_leading 2

            add Solid("#132433") xpos 100 ypos 104 xsize 346 ysize 6
            if ratio > 0:
                add Solid(col) xpos 100 ypos 104 xsize int(346 * ratio) ysize 6



# -----------------------------------------------------------------------------
# CARTE ENTRÉE
# -----------------------------------------------------------------------------
screen codex_entry_card(idx, eid, pack, sel_entry):
    $ col = pack["color"]
    $ unlocked = codex_is_unlocked(eid)
    $ selected = (eid == sel_entry)
    $ num = "%02d" % (idx + 1)

    button:
        xsize 396 ysize 150
        background Frame(Solid("#0B1520"), 0, 0)
        hover_background Frame(Solid(col + "10"), 0, 0)
        action SetScreenVariable("sel_entry", eid)
        sensitive unlocked
        fixed:
            xsize 396 ysize 150
            if selected and unlocked:
                add Solid(col + "10") xpos 0 ypos 0 xsize 396 ysize 150
                add Solid(col) xpos 0 ypos 0 xsize 396 ysize 2
                add Solid(col) xpos 0 ypos 0 xsize 2 ysize 150
                add Solid(col) xpos 394 ypos 0 xsize 2 ysize 150
                add Solid(col) xpos 0 ypos 148 xsize 396 ysize 2
            else:
                add Solid("#16283A") xpos 0 ypos 0 xsize 396 ysize 1

            text num:
                xpos 20 ypos 18 size 15 color (col if unlocked else "#3C4E5E")
                font "fonts/Rajdhani-SemiBold.ttf" kerning 2

            frame:
                xpos 20 ypos 44 xysize (58, 58)
                background Frame(Solid((col + "16") if unlocked else "#101E2A"), 0, 0)
                if unlocked:
                    add ("hud/codex/" + codex_entry_icon(eid) + ".png") xalign 0.5 yalign 0.5 xysize (36, 36) at codex_tint(col)
                else:
                    add "hud/codex/badge_lock.png" xalign 0.5 yalign 0.5 xysize (30, 30) at codex_tint("#3C4E5E")

            if unlocked:
                text codex_entry_title(eid):
                    xpos 96 ypos 20 size 19 color "#E4F1FB" font "fonts/Rajdhani-SemiBold.ttf" kerning 1
                text codex_entry_short(eid):
                    xpos 96 ypos 50 xsize 280 size 14 color "#8AA6B9" font "fonts/Barlow-Light.ttf" line_leading 2
                add "hud/codex/badge_check.png" xpos 356 ypos 108 xysize (24, 24) at codex_tint(col)
            else:
                text "???":
                    xpos 96 ypos 20 size 19 color "#4A5E70" font "fonts/Rajdhani-SemiBold.ttf" kerning 1
                text "Entrée non découverte\nencore.":
                    xpos 96 ypos 50 size 14 color "#4A5E70" font "fonts/Barlow-Light.ttf" line_leading 2


# -----------------------------------------------------------------------------
# PANNEAU DÉTAIL
# -----------------------------------------------------------------------------
screen codex_detail_panel(eid, pack):
    $ col = pack["color"]
    $ unlocked = codex_is_unlocked(eid)
    $ idx = (pack["entries"].index(eid) if eid in pack["entries"] else 0)
    $ num = "%02d" % (idx + 1)

    frame:
        xpos 1386 ypos 112 xsize 510 ysize 900
        background Frame(Solid("#0A121C"), 0, 0)
        padding (0, 0)
        fixed:
            add Solid(col) xpos 0 ypos 0 xsize 510 ysize 2

            frame:
                xpos 24 ypos 20 xysize (54, 40)
                background Frame(Solid(col + "1E"), 0, 0)
                text num xalign 0.5 yalign 0.5 size 20 color col font "fonts/Rajdhani-SemiBold.ttf" kerning 1

            if unlocked:
                text codex_entry_title(eid):
                    xpos 92 ypos 18 size 26 color "#EAF4FF" font "fonts/Rajdhani-SemiBold.ttf" kerning 1
            else:
                text "???":
                    xpos 92 ypos 18 size 26 color "#4A5E70" font "fonts/Rajdhani-SemiBold.ttf" kerning 1
            text "PACK [pack['num']] - [pack['title']]":
                xpos 94 ypos 50 size 13 color "#6E8CA6" font "fonts/Rajdhani-SemiBold.ttf" kerning 2

            if unlocked:
                add ("hud/codex/" + pack["banner"] + ".png") xpos 24 ypos 84 xysize (462, 220)
            else:
                add ("hud/codex/" + pack["banner"] + ".png") xpos 24 ypos 84 xysize (462, 220) at codex_lockdim
                add "hud/codex/badge_lock.png" xpos 232 ypos 172 xysize (44, 44) at codex_tint("#7C99AC")

            if unlocked:
                viewport:
                    xpos 24 ypos 322 xsize 462 ysize 500
                    mousewheel True draggable True scrollbars "vertical"
                    text codex_entry_text(eid):
                        xsize 440 size 17 color "#C4D6E4" font "fonts/Barlow-Light.ttf" line_leading 4
            else:
                text "Entrée non découverte encore.":
                    xpos 24 ypos 340 size 17 color "#54697B" font "fonts/Barlow-Light.ttf"

            if unlocked and codex_entry_assoc(eid):
                text "INFORMATIONS ASSOCIÉES":
                    xpos 24 ypos (830 if eid == "commandements" else 552) size 14 color "#6E8CA6" font "fonts/Rajdhani-SemiBold.ttf" kerning 2
                hbox:
                    xpos 24 ypos (853 if eid == "commandements" else 582) spacing 10
                    for aid in codex_entry_assoc(eid)[:2]:
                        button:
                            ysize 40 padding (14, 8)
                            background Frame(Solid("#0E1B28"), 0, 0)
                            hover_background Frame(Solid(col + "1A"), 0, 0)
                            sensitive codex_is_unlocked(aid)
                            action [SetScreenVariable("sel_pack", codex_pack_index_of(aid)),
                                    SetScreenVariable("sel_entry", aid)]
                            text (codex_entry_title(aid) if codex_is_unlocked(aid) else "???"):
                                yalign 0.5 size 15 color (col if codex_is_unlocked(aid) else "#4A5E70")
                                font "fonts/Rajdhani-SemiBold.ttf"

transform codex_lockdim:
    matrixcolor SaturationMatrix(0.0) * BrightnessMatrix(-0.35)


label codex_hyperlink_view(entry_id):
    call screen codex_menu(initial_entry=entry_id)
    return


# =============================================================================
# CODEX — VERSION INTÉGRÉE À LA TABLETTE
# Les mêmes données, filtres et déblocages que codex_menu.
# =============================================================================
screen tablet_codex():
    modal True
    zorder 220
    default sel_pack = 0
    default sel_entry = "commandements" if day1_rules_stage == 2 else codex_first_entry_of_pack(0)
    default filt = "tous"
    $ cur_pack = CODEX_PACKS[sel_pack]
    $ back_to_tablet = [Hide("tablet_codex"), Show("tablet_home"), With(Dissolve(0.25))]

    key "K_ESCAPE" action back_to_tablet
    key "K_t" action back_to_tablet

    add Solid("#01060bcc")
    add "images/ui/tablette/tablette_3.png" fit "contain" xysize (1920, 1080)

    fixed at messenger_panel_in, tablet_profile_plane:
        xysize (940, 560)
        clipping True
        add Solid("#020912f5")
        add Solid("#0b223144", ysize=56)
        add Solid("#5cd3ff99", ysize=2) ypos 55

        text "KAMI.CORE // CODEX":
            font "fonts/Barlow-Light.ttf"
            xpos 18 ypos 18 size 14 color "#5cd3ff" kerning 2.2
        text kd_tr("{:02d} / {:02d} DÉCOUVERTES").format(codex_total_unlocked(), codex_total_entries()):
            font "fonts/Rajdhani-SemiBold.ttf"
            xpos 628 ypos 20 size 13 color "#769aab"

        textbutton "RETOUR":
            xpos 824 ypos 9 xsize 100 ysize 36 padding (8, 4)
            background Fixed(Solid("#07131de8"), Solid("#5cd3ff", ysize=2, yalign=1.0))
            hover_background Fixed(Solid("#123249f5"), Solid("#86e2ff", ysize=3, yalign=1.0))
            text_font "fonts/Rajdhani-SemiBold.ttf"
            text_size 14 text_color "#9bc7d8" text_hover_color "#ffffff"
            text_xalign 0.5 text_yalign 0.5
            action back_to_tablet

        # Packs — mêmes catégories que le Codex original.
        frame:
            xpos 14 ypos 68 xsize 228 ysize 476 padding (0, 0)
            background Fixed(Solid("#081824ef"), Solid("#5cd3ff66", xsize=2))
            text "PACKS":
                xpos 12 ypos 10 size 17 color "#5cd3ff"
                font "fonts/Rajdhani-SemiBold.ttf"
            viewport:
                xpos 7 ypos 41 xsize 214 ysize 374
                mousewheel True draggable True scrollbars "vertical"
                vbox:
                    spacing 5
                    for pi, pack in enumerate(CODEX_PACKS):
                        $ selected = pi == sel_pack
                        button:
                            xsize 205 yminimum 74
                            background Solid("#164057" if selected else "#0d2331")
                            hover_background Solid("#1b4b63")
                            action [SetScreenVariable("sel_pack", pi),
                                    SetScreenVariable("sel_entry", codex_first_entry_of_pack(pi))]
                            vbox:
                                spacing 5
                                text pack["title"]:
                                    xmaximum 192 size 15
                                    color ("#eaf6ff" if selected else "#9cb9c7")
                                    font "fonts/Rajdhani-SemiBold.ttf"
                                text kd_tr("{} / {} ENTRÉES").format(codex_pack_unlocked_count(pack), codex_pack_total(pack)):
                                    size 12 color pack["color"]
                                    font "fonts/Rajdhani-SemiBold.ttf"
            textbutton ({"tous": "TOUS", "debloques": "DÉBLOQUÉS", "verrouilles": "VERROUILLÉS"}[filt] + "  ▾"):
                xpos 10 ypos 426 xsize 208 ysize 36
                background Solid("#0d2939")
                hover_background Solid("#19445a")
                text_size 14 text_color "#9fd8ee"
                text_font "fonts/Rajdhani-SemiBold.ttf"
                text_xalign 0.5 text_yalign 0.5
                action SetScreenVariable("filt", {"tous": "debloques", "debloques": "verrouilles", "verrouilles": "tous"}[filt])

        # Liste d'entrées filtrable dans le pack.
        frame:
            xpos 251 ypos 68 xsize 275 ysize 476 padding (0, 0)
            background Fixed(Solid("#081824ef"), Solid(cur_pack["color"], ysize=2))
            text kd_tr("ENTRÉES // {}").format(kd_tr(cur_pack["title"])):
                xpos 10 ypos 10 xmaximum 255 size 14 color "#e2f4ff"
                font "fonts/Rajdhani-SemiBold.ttf"
            viewport:
                xpos 8 ypos 42 xsize 259 ysize 418
                mousewheel True draggable True scrollbars "vertical"
                vbox:
                    spacing 5
                    for eid in cur_pack["entries"]:
                        if codex_filter_ok(eid, filt):
                            $ is_open = codex_is_unlocked(eid)
                            button:
                                xsize 245 yminimum 56
                                background Solid("#16374b" if sel_entry == eid else "#0d2331")
                                hover_background Solid("#1b4b63")
                                action [SetScreenVariable("sel_entry", eid), If(eid == "reglement_conclave" and day1_rules_stage == 2, SetVariable("day1_rules_stage", 3), NullAction())]
                                hbox:
                                    spacing 9
                                    add Transform("hud/codex/" + codex_entry_icon(eid) + ".png", size=(28, 28)):
                                        yalign 0.5
                                        alpha (1.0 if is_open else 0.35)
                                    vbox:
                                        spacing 2
                                        text (codex_entry_title(eid) if is_open else "???"):
                                            xmaximum 195 size 14
                                            color ("#e6f4fc" if is_open else "#667f8c")
                                            font "fonts/Rajdhani-SemiBold.ttf"
                                        text (codex_entry_short(eid) if is_open else "Entrée verrouillée"):
                                            xmaximum 195 size 11
                                            color "#7596a6" font "fonts/Barlow-Light.ttf"
                    if not any(codex_filter_ok(eid, filt) for eid in cur_pack["entries"]):
                        text "Aucune entrée pour ce filtre.":
                            xmaximum 225 size 13 color "#73909e"
                            font "fonts/Barlow-Light.ttf"

        # Article sélectionné. Les entrées verrouillées ne divulguent rien.
        $ unlocked = codex_is_unlocked(sel_entry)
        $ selected_entry_pack = CODEX_PACKS[codex_pack_index_of(sel_entry)]
        frame:
            xpos 535 ypos 68 xsize 389 ysize 476 padding (0, 0)
            background Fixed(Solid("#081824ef"), Solid(selected_entry_pack["color"], ysize=2))
            text (codex_entry_title(sel_entry) if unlocked else "???"):
                xpos 14 ypos 12 xmaximum 358 size 21
                color ("#eaf4ff" if unlocked else "#62798a")
                font "fonts/Rajdhani-SemiBold.ttf"
            text selected_entry_pack["title"]:
                xpos 14 ypos 45 xmaximum 350 size 13
                color selected_entry_pack["color"]
                font "fonts/Rajdhani-SemiBold.ttf"
            if unlocked:
                add Transform("hud/codex/" + selected_entry_pack["banner"] + ".png",
                              fit="cover", xysize=(359, 124)) xpos 14 ypos 74
                if sel_entry == "reglement_conclave":
                    viewport:
                        xpos 14 ypos 209 xsize 361 ysize 255
                        mousewheel True draggable True scrollbars "vertical"
                        vbox:
                            spacing 15
                            for section_num, section_title, section_rules in CONCLAVE_RULE_SECTIONS:
                                frame:
                                    xsize 340 padding (10, 10)
                                    background Solid("#102b3b")
                                    vbox:
                                        spacing 5
                                        text "ARTICLE [section_num]":
                                            size 12 color "#5cd3ff" font "fonts/Rajdhani-SemiBold.ttf"
                                        text section_title:
                                            xmaximum 316 size 17 color "#f0f8ff" font "fonts/Rajdhani-SemiBold.ttf"
                                for rule_idx, rule_text in enumerate(section_rules):
                                    hbox:
                                        spacing 9
                                        text "%02d" % (rule_idx + 1):
                                            size 13 color "#5cd3ff" font "fonts/Rajdhani-SemiBold.ttf"
                                        text rule_text:
                                            xmaximum 305 size 14 color "#d0e0ea"
                                            font "fonts/Barlow-Light.ttf" line_spacing 3
                            null height 8
                else:
                    viewport:
                        xpos 14 ypos 209 xsize 361 ysize 185
                        mousewheel True draggable True scrollbars "vertical"
                        text codex_entry_text(sel_entry):
                            xmaximum 347 size 14 color "#c7dae6"
                            font "fonts/Barlow-Light.ttf" line_leading 3
                if codex_entry_assoc(sel_entry):
                    text "INFORMATIONS ASSOCIÉES":
                        xpos 14 ypos 402 size 12 color "#8ba8b7"
                        font "fonts/Rajdhani-SemiBold.ttf"
                    hbox:
                        xpos 14 ypos 423 spacing 7
                        for assoc_id in codex_entry_assoc(sel_entry)[:2]:
                            textbutton (codex_entry_title(assoc_id) if codex_is_unlocked(assoc_id) else "???"):
                                xmaximum 165 ysize 35 padding (5, 5)
                                sensitive codex_is_unlocked(assoc_id)
                                background Solid("#102f42")
                                hover_background Solid("#1e506b")
                                text_size 12 text_color "#8edfff"
                                text_font "fonts/Rajdhani-SemiBold.ttf"
                                action [SetScreenVariable("sel_pack", codex_pack_index_of(assoc_id)),
                                        SetScreenVariable("sel_entry", assoc_id)]
            else:
                add "hud/codex/badge_lock.png" xpos 169 ypos 157 xysize (52, 52)
                text "Entrée non découverte.":
                    xpos 80 ypos 231 size 15 color "#738a9b"
                    font "fonts/Barlow-Light.ttf"

    # Le pouce appartient à la tablette physique, au-dessus du Codex.
    add "images/ui/tablette/tablette_pouce.png" fit "contain" xysize (1920, 1080)

