# KAMI.CORE — catalogue et reprise des conclusions.
default persistent.kd_endings_discovered = []
default persistent.kd_ending_checkpoint_slots = []
default persistent.kd_ending_pack_counts = {}

init -30 python:
    KD_ENDINGS = {}
    KD_ENDING_UI = {
        "collection": ("COLLECTION", "COLLECTION", "收藏", "COLEÇÃO"),
        "collections": ("CHRONOLOGIES", "TIMELINES", "时间线", "CRONOLOGIAS"),
        "progress": ("FINS DÉCOUVERTES", "ENDINGS DISCOVERED", "已发现结局", "FINAIS DESCOBERTOS"),
        "unseen": ("NON DÉCOUVERTE", "UNDISCOVERED", "未发现", "NÃO DESCOBERTO"),
        "installed": ("INSTALLÉ", "INSTALLED", "已安装", "INSTALADO"),
        "not_installed": ("NON INSTALLÉ", "NOT INSTALLED", "未安装", "NÃO INSTALADO"),
        "expansion": ("EXTENSION", "EXPANSION", "扩展", "EXPANSÃO"),
        "select": ("Sélectionnez une fin découverte pour consulter son illustration.", "Select a discovered ending to view its illustration.", "选择已发现的结局查看插图。", "Selecione um final descoberto para ver sua ilustração."),
        "locked_body": ("Cette conclusion reste à découvrir.", "This ending is yet to be discovered.", "此结局尚未发现。", "Este final ainda não foi descoberto."),
        "replay_missing": ("Relecture indisponible pour cette ancienne partie.", "Replay unavailable for this older playthrough.", "旧存档无法重温此结局。", "Reexibição indisponível para esta partida antiga."),
        "no_collection": ("Aucune conclusion disponible.", "No endings available.", "暂无可用结局。", "Nenhum final disponível."),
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
        "dlc_locked": ("L’extension n’est pas installée.", "The expansion is not installed.", "尚未安装扩展内容。", "A expansão não está instalada."),
        "day": ("JOUR", "DAY", "第", "DIA"),
        "ending": ("FIN", "ENDING", "结局", "FINAL"),
    }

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
        # The existing persistent death counter is evidence of actually reaching
        # the asphyxia scene, including before the new registry was introduced.
        return ending_id in (persistent.kd_endings_discovered or []) or (
            ending_id == "free_asphyxia" and (getattr(persistent, "succes_day1_asphyxia_deaths", 0) or 0) > 0)

    def kd_ending_title(entry):
        return kd_ending_local(entry["titles"])

    def kd_ending_code(entry):
        return "%s %02d // %s %d" % (kd_ending_ui("ending"), entry["number"], kd_ending_ui("day"), entry["day"])

    def kd_ending_record(ending_id):
        entry = KD_ENDINGS.get(ending_id)
        if not kd_ending_available(entry) or getattr(store, "_in_replay", None):
            return
        if ending_id not in (persistent.kd_endings_discovered or []):
            persistent.kd_endings_discovered = list(persistent.kd_endings_discovered or []) + [ending_id]
            renpy.save_persistent()
        if entry["pack"]:
            counts = dict(persistent.kd_ending_pack_counts or {})
            counts[entry["pack"]] = sum(1 for item in kd_ending_catalog(entry["pack"]) if kd_ending_known(item["id"]))
            if counts != (persistent.kd_ending_pack_counts or {}):
                persistent.kd_ending_pack_counts = counts
                renpy.save_persistent()
        roadmap_complete(entry["node"])
        if ending_id == "prix":
            unlock_succes("succes065")
        elif ending_id == "poids":
            unlock_succes("succes066")
        elif ending_id == "ta_place":
            unlock_succes("succes067")
        succes_doppel_endings_check()

    def kd_ending_migrate():
        # Les nœuds simplement visités ne constituent pas une fin obtenue.
        completed = getattr(store, "roadmap_completed_nodes", []) or []
        known = list(persistent.kd_endings_discovered or [])
        for entry in KD_ENDINGS.values():
            if kd_ending_available(entry) and (entry["node"] in completed or kd_ending_known(entry["id"])) and entry["id"] not in known:
                known.append(entry["id"])
        counts = dict(persistent.kd_ending_pack_counts or {})
        for pack_id in KD_DLC_CATALOG:
            if kd_dlc_unlocked(pack_id):
                counts[pack_id] = sum(1 for e in kd_ending_catalog(pack_id) if e["id"] in known)
        if known != (persistent.kd_endings_discovered or []) or counts != (persistent.kd_ending_pack_counts or {}):
            persistent.kd_endings_discovered = known
            persistent.kd_ending_pack_counts = counts
            renpy.save_persistent()

    def kd_ending_slot(key):
        if key and (key.startswith("devoures_") or key.startswith("replay_devoures_")):
            edition = "devoures" if kd_dlc_unlocked("devoures_routes") else "base"
        else:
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

    def kd_ending_art(entry):
        cg = entry.get("cg")
        if cg and renpy.has_image(cg):
            return cg
        return "gui/main_menu_kami/bg_orbit.png"

    kd_ending_register("free_asphyxia", 1, 1, ("L'air vient à manquer", "Running Out of Air", "空气逐渐耗尽", "O ar começa a faltar"), "ending_day1_asphyxia", "cg007", "j1_door")
    kd_ending_register("free_grille", 2, 20, ("Derrière la grille", "Behind the Grille", "格栅之后", "Atrás da grade"), "ending_doppelganger_revelation", "bg_cg053", "j20_knife")
    kd_ending_register("devoures_free", 3, 22, ("Une place vide", "An Empty Seat", "空着的座位", "Um lugar vazio"), "ending_devoures_free", "bg_cafeteria", "devoures_j22")

    def kd_ending_font(display=False):
        if preferences.language == "chinese":
            return "fonts/SourceHanSansLite.ttf"
        return "fonts/Rajdhani-SemiBold.ttf" if display else "fonts/Barlow-Medium.ttf"

    def kd_ending_collections():
        # Counts live in the public DLC catalogue, not the paid narrative files.
        result = []
        packs = [(None, {})] + list(KD_DLC_CATALOG.items())
        for pack_id, pack in packs:
            entries = kd_ending_catalog(pack_id)
            installed = not pack_id or kd_dlc_unlocked(pack_id)
            total = len(entries) if installed else int(pack.get("ending_count", 0))
            known = sum(1 for entry in entries if kd_ending_known(entry["id"]))
            if not installed:
                known = min(total, int((persistent.kd_ending_pack_counts or {}).get(pack_id, 0)))
            titles = pack.get("ending_titles")
            title = kd_ending_ui("free") if pack_id is None else (kd_ending_local(titles) if titles else pack.get("title", pack_id))
            result.append(dict(id=pack_id, title=title, installed=installed, entries=entries, total=total, known=known, percent=int(100*known/total) if total else 0, accent="#80deeb" if not pack_id else "#f294b0"))
        return result

    def kd_ending_collection(pack_id):
        collections = kd_ending_collections()
        return next((c for c in collections if c["id"] == pack_id), collections[0])
