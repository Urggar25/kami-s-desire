# KAMI.CORE — catalogue et reprise des conclusions.
default persistent.kd_endings_discovered = []
default persistent.kd_ending_checkpoint_slots = []

init -30 python:
    KD_ENDINGS = {}
    KD_ENDING_UI = {
        "checkpoints": ("POINTS DE REPRISE", "CHECKPOINTS", "检查点", "PONTOS DE RETORNO"),
        "free_code": ("FIN GRATUITE // JOUR 20", "FREE ENDING // DAY 20", "免费结局 // 第20天", "FINAL GRATUITO // DIA 20"),
        "archives": ("ARCHIVES DES FINS", "ENDING ARCHIVES", "结局档案", "ARQUIVO DE FINAIS"),
        "free": ("JEU DE BASE", "BASE GAME", "本体游戏", "JOGO BASE"),
        "pack": ("L’ORIGINE", "THE ORIGIN", "起源", "A ORIGEM"),
        "sealed": ("DOSSIER CLASSIFIÉ", "CLASSIFIED FILE", "机密档案", "ARQUIVO CLASSIFICADO"),
        "found": ("CONCLUSION DÉCOUVERTE", "ENDING DISCOVERED", "已发现结局", "FINAL DESCOBERTO"),
        "all": ("ARCHIVES COMPLÈTES", "ARCHIVES COMPLETE", "档案已完成", "ARQUIVO COMPLETO"),
        "replay": ("REVOIR LA CONCLUSION", "REPLAY ENDING", "重温结局", "REVER FINAL"),
        "branch": ("REVENIR AU CHOIX", "RETURN TO CHOICE", "返回选择", "VOLTAR À ESCOLHA"),
        "map": ("ROADMAP", "ROADMAP", "路线图", "MAPA DE ROTAS"),
        "menu": ("MENU PRINCIPAL", "MAIN MENU", "主菜单", "MENU PRINCIPAL"),
        "back": ("RETOUR", "BACK", "返回", "VOLTAR"),
        "continue": ("CONTINUER", "CONTINUE", "继续", "CONTINUAR"),
        "no_save": ("Point de reprise indisponible : rejouez cette branche pour le créer.", "Checkpoint unavailable: play this branch to create it.", "暂无检查点，请重新游玩该路线。", "Ponto de retorno indisponível: jogue esta rota para criá-lo."),
        "confirm": ("Charger ce point de reprise ? La partie en cours sera remplacée.", "Load this checkpoint? Your current session will be replaced.", "加载检查点？当前进度将被替换。", "Carregar este ponto? A sessão atual será substituída."),
        "hint": ("INDICE", "HINT", "提示", "DICA"),
        "hide_hint": ("MASQUER L’INDICE", "HIDE HINT", "隐藏提示", "OCULTAR DICA"),
        "hint_generic": ("Explorez une autre décision ou un autre résultat de mini-jeu dans la roadmap.", "Explore a different choice or minigame result in the roadmap.", "在路线图中尝试其他选择或小游戏结果。", "Explore outra escolha ou resultado de minijogo no mapa."),
        "dlc_locked": ("L’extension n’est pas installée.", "The expansion is not installed.", "尚未安装扩展内容。", "A expansão não está instalada."),
        "day": ("JOUR", "DAY", "第", "DIA"),
        "ending": ("FIN", "ENDING", "结局", "FINAL"),
    }

    KD_ENDING_CHECKPOINTS = [
        ("j20_knife", "J20 — Le couteau", "D20 — The knife", "第20天 — 刀", "D20 — A faca"),
        ("j20_qte", "J20 — La confrontation", "D20 — Confrontation", "第20天 — 对峙", "D20 — Confronto"),
        ("j20_kael", "J20 — La décision de partir", "D20 — The decision to leave", "第20天 — 离开的决定", "D20 — A decisão de partir"),
        ("j21_qte", "J21 — L’épreuve", "D21 — The challenge", "第21天 — 考验", "D21 — O desafio"),
        ("j24_archives", "J24 — Les archives", "D24 — The archives", "第24天 — 档案", "D24 — Os arquivos"),
        ("j24_vote", "J24 — Le vote", "D24 — The vote", "第24天 — 投票", "D24 — A votação"),
        ("j26_camera", "J26 — Une décision difficile", "D26 — A difficult decision", "第26天 — 艰难的决定", "D26 — Uma decisão difícil"),
        ("j26_trial", "J26 — Dernière réfutation", "D26 — Final refutation", "第26天 — 最后反驳", "D26 — Última refutação"),
        ("j28_target", "J28 — Le choix", "D28 — The choice", "第28天 — 选择", "D28 — A escolha"),
        ("j29_syringe", "J29 — Le dilemme", "D29 — The dilemma", "第29天 — 两难", "D29 — O dilema"),
        ("j29_release", "J29 — La décision", "D29 — The decision", "第29天 — 决定", "D29 — A decisão"),
        ("j30_escape", "J30 — La sortie", "D30 — The way out", "第30天 — 出路", "D30 — A saída"),
        ("j30_zero", "J30 — Le dernier choix", "D30 — The final choice", "第30天 — 最后的选择", "D30 — A última escolha"),
    ]

    def kd_ending_local(values):
        return values[{"english": 1, "chinese": 2, "portuguese": 3}.get(preferences.language, 0)]

    def kd_ending_ui(key):
        return kd_ending_local(KD_ENDING_UI[key])

    def kd_ending_register(ending_id, number, day, titles, node, cg, choice, pack=None):
        if ending_id in KD_ENDINGS:
            raise Exception("Duplicate ending: " + ending_id)
        KD_ENDINGS[ending_id] = dict(id=ending_id, number=number, day=day, titles=titles, node=node, cg=cg, choice=choice, pack=pack)

    def kd_ending_available(entry):
        return bool(entry and (not entry["pack"] or kd_dlc_unlocked(entry["pack"])))

    def kd_ending_catalog(pack=None):
        return sorted([e for e in KD_ENDINGS.values() if e["pack"] == pack and kd_ending_available(e)], key=lambda e: e["number"])

    def kd_ending_by_node(node_id):
        return next((e for e in KD_ENDINGS.values() if e["node"] == node_id and kd_ending_available(e)), None)

    def kd_ending_known(ending_id):
        return ending_id in (persistent.kd_endings_discovered or [])

    def kd_ending_title(entry):
        return kd_ending_local(entry["titles"])

    def kd_ending_code(entry):
        if not entry["pack"]:
            return kd_ending_ui("free_code")
        return "%s %02d // %s %d" % (kd_ending_ui("ending"), entry["number"], kd_ending_ui("day"), entry["day"])

    def kd_ending_record(ending_id):
        entry = KD_ENDINGS.get(ending_id)
        if not kd_ending_available(entry) or getattr(store, "_in_replay", None):
            return
        if not kd_ending_known(ending_id):
            persistent.kd_endings_discovered = list(persistent.kd_endings_discovered or []) + [ending_id]
            renpy.save_persistent()
        roadmap_complete(entry["node"])

    def kd_ending_migrate():
        # Les nœuds simplement visités ne constituent pas une fin obtenue.
        completed = getattr(store, "roadmap_completed_nodes", []) or []
        known = list(persistent.kd_endings_discovered or [])
        for entry in KD_ENDINGS.values():
            if kd_ending_available(entry) and entry["node"] in completed and entry["id"] not in known:
                known.append(entry["id"])
        if known != (persistent.kd_endings_discovered or []):
            persistent.kd_endings_discovered = known
            renpy.save_persistent()

    def kd_ending_slot(key):
        edition = "dlc" if kd_dlc_unlocked("doppelganger_routes") else "base"
        return "_kd-ending-%s-%s" % (edition, key)

    def kd_ending_checkpoint(key):
        # Appel exclusivement depuis le script, avant une décision ou une scène.
        if getattr(store, "_in_replay", None):
            return
        slot = kd_ending_slot(key)
        try:
            renpy.take_screenshot()
            renpy.save(slot, extra_info="KAMI.CORE checkpoint")
            if slot not in (persistent.kd_ending_checkpoint_slots or []):
                persistent.kd_ending_checkpoint_slots = list(persistent.kd_ending_checkpoint_slots or []) + [slot]
                renpy.save_persistent()
        except Exception as exc:
            renpy.log("Ending checkpoint %s: %s" % (slot, exc))

    def kd_ending_has_checkpoint(key):
        if not key:
            return False
        slot = kd_ending_slot(key)
        return slot in (persistent.kd_ending_checkpoint_slots or []) and renpy.can_load(slot)

    def kd_ending_load_action(key):
        if not kd_ending_has_checkpoint(key):
            return NullAction()
        return Confirm(kd_ending_ui("confirm"), FileLoad(kd_ending_slot(key), confirm=False, slot=True), confirm_selected=True)

    def kd_ending_checkpoint_title(key):
        for row in KD_ENDING_CHECKPOINTS:
            if row[0] == key:
                return kd_ending_local(row[1:])
        return ""

    def kd_ending_hint(entry):
        if kd_ending_has_checkpoint(entry["choice"]):
            return kd_ending_checkpoint_title(entry["choice"]) + "\n" + kd_ending_ui("hint_generic")
        return kd_ending_ui("hint_generic")

    def kd_ending_art(entry):
        cg = entry.get("cg")
        if cg and renpy.has_image(cg):
            return cg
        return "gui/main_menu_kami/bg_orbit.png"

    kd_ending_register("free_grille", 0, 20, ("Derrière la grille", "Behind the Grille", "格栅之后", "Atrás da grade"), "ending_doppelganger_revelation", "bg_cg053", "j20_knife")
