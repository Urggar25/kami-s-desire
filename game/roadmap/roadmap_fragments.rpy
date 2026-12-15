# KAMI.CORE — moteur topologique de la roadmap locale.
# Les identifiants, dépendances, progression et téléportations restent dans roadmap_menu.rpy.
default kd_rm_active_day_node = None

init -1 python:
    import re as kd_rm_re
    from collections import deque as kd_rm_deque, OrderedDict as kd_rm_OrderedDict

    KD_RM_SPAN = 5
    KD_RM_LIMIT = 48
    KD_RM_CACHE = kd_rm_OrderedDict()
    KD_RM_INDEX = ROADMAP_NODE_BY_ID
    KD_RM_CHILDREN = {key: [] for key in KD_RM_INDEX}
    KD_RM_DAYS = {}
    KD_RM_ORDER = {node["id"]: i for i, node in enumerate(ROADMAP_NODES)}
    KD_RM_TEXT = {
        "title": ("ARCHIVES DU CONCLAVE", "CONCLAVE ARCHIVES", "议会档案", "ARQUIVOS DO CONCLAVE"),
        "timeline": ("CHRONOLOGIE / FRAGMENTS", "TIMELINE / FRAGMENTS", "时间线 / 片段", "CRONOLOGIA / FRAGMENTOS"),
        "day": ("JOUR", "DAY", "第", "DIA"),
        "back": ("PRÉCÉDENT", "PREVIOUS", "上一段", "ANTERIOR"),
        "next": ("SUIVANT", "NEXT", "下一段", "PRÓXIMO"),
        "fit": ("AJUSTER", "FIT", "适应", "AJUSTAR"),
        "close": ("FERMER", "CLOSE", "关闭", "FECHAR"),
        "clear": ("Fermer la sélection", "Clear selection", "关闭选择", "Limpar seleção"),
        "sealed": ("DOSSIER SCELLÉ", "SEALED FILE", "机密档案", "ARQUIVO SELADO"),
        "previous_fragment": ("Charger le fragment précédent", "Load previous fragment", "加载上一片段", "Carregar trecho anterior"),
        "continue": ("Explorer la suite", "Explore next fragment", "探索下一段", "Explorar próximo trecho"),
        "choice": ("CHOIX", "CHOICE", "选择", "ESCOLHA"),
        "vote": ("VOTE", "VOTE", "投票", "VOTAÇÃO"),
        "end": ("FIN", "ENDING", "结局", "FINAL"),
        "route": ("BRANCHE", "BRANCH", "分支", "ROTA"),
        "accepted": ("ADOPTION", "ADOPTED", "通过", "APROVADO"),
        "rejected": ("REJET", "REJECTED", "否决", "REJEITADO"),
        "debate": ("DÉBAT", "DEBATE", "辩论", "DEBATE"),
        "event": ("SÉQUENCE", "SEQUENCE", "情节", "SEQUÊNCIA"),
        "tip": ("Flèche sur un nœud : explorer ses descendants • Glisser : déplacer", "Arrow on a node: explore its descendants • Drag: pan", "节点箭头：探索后续 • 拖动：移动", "Seta no nó: explorar descendentes • Arrastar: mover"),
        "scope": ("FRAGMENT", "FRAGMENT", "片段", "TRECHO"),
        "visited": ("DÉCOUVERTS", "DISCOVERED", "已发现", "DESCOBERTOS"),
        "end_fragment": ("Aucune suite visible", "No visible continuation", "没有可见后续", "Sem continuação visível"),
        "developer": ("MODE DÉVELOPPEUR", "DEVELOPER MODE", "开发者模式", "MODO DESENVOLVEDOR"),
        "debug": ("CARTE DE TEST", "TEST MAP", "测试地图", "MAPA DE TESTE"),
        "zoom": ("ZOOM", "ZOOM", "缩放", "ZOOM"),
    }

    def kd_rm_text(key):
        return kd_ending_local(KD_RM_TEXT[key])

    for _kd_rm_node in ROADMAP_NODES:
        for _kd_rm_parent in _kd_rm_node.get("requires", []):
            if _kd_rm_parent in KD_RM_CHILDREN:
                KD_RM_CHILDREN[_kd_rm_parent].append(_kd_rm_node["id"])

    def kd_rm_day(key, visiting=None):
        if key in KD_RM_DAYS:
            return KD_RM_DAYS[key]
        node = KD_RM_INDEX[key]
        match = kd_rm_re.fullmatch(r"J(\d+)", str(node.get("short", "")))
        if match and roadmap_is_day(node):
            value = int(match.group(1))
        else:
            visiting = set() if visiting is None else visiting
            if key in visiting:
                return 0
            visiting.add(key)
            parents = [kd_rm_day(p, visiting) for p in node.get("requires", []) if p in KD_RM_INDEX]
            visiting.remove(key)
            value = max(parents, default=0)
        KD_RM_DAYS[key] = value
        return value

    for _kd_rm_key in KD_RM_INDEX:
        kd_rm_day(_kd_rm_key)
    KD_RM_LAST_DAY = max(KD_RM_DAYS.values(), default=0)

    def kd_rm_checkpoint_for(key):
        return {
            "choice_day1_door": "j1_door",
            "critical_choice_j15_vote": "j15_archive_choice",
            "j15_archive_rejected": "j15_archive_ballot",
            "devoures_choice_j22": "devoures_j22",
            "devoures_policy_j26": "devoures_j26",
            "split_noam_iris": "j20_knife", "qte_noam_iris": "j20_qte",
            "choice_kael_depart": "j20_kael", "day_21_kael_leave": "j21_qte",
            "critical_choice_j24_production": "j24_archives",
            "vote_vital_needs_j24": "j24_vote", "vote_vital_needs_j24_rejet": "j24_vote",
            "critical_choice_j26": "j26_camera", "tomas_hidden_verdict": "j26_trial",
            "critical_choice_j28_secret": "j28_target",
            "critical_choice_j29_julian_syringe": "j29_syringe",
            "critical_choice_tomas_release": "j29_release",
            "choice_escape_j30": "j30_escape", "critical_choice_j30_zero": "j30_zero",
        }.get(key)

    def kd_rm_allowed(key):
        return key in KD_RM_INDEX and roadmap_should_show(KD_RM_INDEX[key])

    def kd_rm_displayable(key):
        node = KD_RM_INDEX[key]
        # Include vote outcomes and same-day consequences, not just day labels.
        return roadmap_is_timeline_node(node) or node.get("kind") in ("route", "event")

    def kd_rm_children(key):
        return [child for child in KD_RM_CHILDREN.get(key, ()) if kd_rm_allowed(child)]

    def kd_rm_fragment(anchor, stop=None):
        start = KD_RM_DAYS[anchor]
        end = min(KD_RM_LAST_DAY, ((start // KD_RM_SPAN) + 1) * KD_RM_SPAN)
        if stop is not None:
            end = max(start, min(end, stop))
        # BFS is limited to this descendant slice; hidden branches are never traversed.
        visited = set()
        queue = kd_rm_deque([anchor])
        frontiers = set()
        while queue:
            key = queue.popleft()
            if key in visited or not kd_rm_allowed(key):
                continue
            if KD_RM_DAYS[key] > end:
                continue
            visited.add(key)
            children = kd_rm_children(key)
            # Stop at an actual day entry, not at every same-day choice.
            if key != anchor and KD_RM_DAYS[key] == end and end < KD_RM_LAST_DAY and roadmap_is_day(KD_RM_INDEX[key]) and children:
                frontiers.add(key)
                continue
            for child in children:
                if KD_RM_DAYS[child] > end:
                    frontiers.add(key)
                else:
                    queue.append(child)
        # Cut an exceptionally dense slice earlier, preserving same-day structure.
        if len(visited) > KD_RM_LIMIT and end > start + 1:
            return kd_rm_fragment(anchor, end - 1)
        nodes = tuple(sorted((k for k in visited if kd_rm_displayable(k) or k == anchor or k in frontiers), key=lambda k: (KD_RM_DAYS[k], KD_RM_ORDER[k])))
        # Cache only geometry and topology; the current discovery state stays live.
        cache_key = (anchor, end, nodes, tuple(sorted(frontiers)))
        if cache_key in KD_RM_CACHE:
            KD_RM_CACHE.move_to_end(cache_key)
            return KD_RM_CACHE[cache_key]
        visible = set(nodes)
        parents = {}
        for key in nodes:
            found = set()
            pending = list(KD_RM_INDEX[key].get("requires", []))
            seen = set()
            while pending:
                p = pending.pop()
                if p in seen or p not in visited:
                    continue
                seen.add(p)
                if p in visible:
                    found.add(p)
                else:
                    pending.extend(KD_RM_INDEX[p].get("requires", []))
            parents[key] = tuple(sorted(found, key=lambda p: KD_RM_ORDER[p]))
        # Rank nodes within each day; all routes share the same day bands.
        ranks = {}
        def rank(key, chain=None):
            if key in ranks:
                return ranks[key]
            chain = set() if chain is None else chain
            if key in chain:
                return 0
            chain.add(key)
            value = max((rank(p, chain) + 1 for p in parents[key] if KD_RM_DAYS[p] == KD_RM_DAYS[key]), default=0)
            chain.remove(key)
            ranks[key] = value
            return value
        rows = {}
        for key in nodes:
            rows.setdefault((KD_RM_DAYS[key], rank(key)), []).append(key)
        # Compact vertical chronology, with a common axis for parallel routes.
        card_w, card_h = 314, 106
        lane_step, row_step = 378, 137
        width = max(1280, max((len(row) for row in rows.values()), default=1) * lane_step + 160)
        positions, bands = {}, []
        y = 12
        for day in sorted({KD_RM_DAYS[k] for k in nodes}):
            top = y
            y += 40
            for rk in sorted(r for d, r in rows if d == day):
                row = rows[(day, rk)]
                # Original lane ordering is stable. Parent centers refine ordering when possible.
                def lane(k):
                    centers = [positions[p][0] for p in parents[k] if p in positions]
                    return (sum(centers) / len(centers) if centers else KD_RM_INDEX[k].get("y", 0), KD_RM_INDEX[k].get("y", 0), KD_RM_ORDER[k])
                row = sorted(row, key=lane)
                left = (width - (len(row) * lane_step - (lane_step - card_w))) // 2
                for i, key in enumerate(row):
                    positions[key] = (left + i * lane_step, y)
                y += row_step
            bands.append((day, top, y - top))
            y += 6
        height = max(824, y + 22)
        edges = tuple((p, k) for k in nodes for p in parents[k] if p in positions)
        model = dict(anchor=anchor, start=start, end=max((KD_RM_DAYS[k] for k in nodes), default=start), nodes=nodes, frontiers=tuple(k for k in nodes if k in frontiers), positions=positions, bands=tuple(bands), edges=edges, width=width, height=height, card_w=card_w, card_h=card_h)
        KD_RM_CACHE[cache_key] = model
        if len(KD_RM_CACHE) > 24:
            KD_RM_CACHE.popitem(last=False)
        return model

    def kd_rm_path(target):
        if target not in KD_RM_INDEX or not kd_rm_allowed(target):
            return ["day_0"]
        # Reverse BFS: one valid shortest ancestry path, deterministic for merges.
        queue = kd_rm_deque([(target, [target])])
        seen = set()
        while queue:
            key, path = queue.popleft()
            if key in seen:
                continue
            seen.add(key)
            if key == "day_0":
                return list(reversed(path))
            for parent in KD_RM_INDEX[key].get("requires", []):
                if kd_rm_allowed(parent):
                    queue.append((parent, path + [parent]))
        return ["day_0"]

    def kd_rm_fit(fragment):
        return min(1.0, max(0.88, 1280.0 / fragment["width"]))

    def kd_rm_open(target=None, zoom=None):
        # Main menu always starts at J0; gameplay uses the same day as the HUD.
        from_game = target is None and not getattr(store, "main_menu", False)
        if target is None:
            target = kd_rm_current_target() if from_game else "day_0"
        path = kd_rm_path(target)
        trail = []
        fragment = kd_rm_fragment("day_0")
        # Follow actual frontier nodes along target ancestry, never arbitrary sibling routes.
        while target not in fragment["nodes"]:
            next_anchor = next((k for k in path if k in fragment["frontiers"] and k != fragment["anchor"]), None)
            if not next_anchor:
                break
            previous_zoom = kd_rm_fit(fragment)
            previous_x, previous_y = kd_rm_center(fragment, next_anchor, previous_zoom)
            trail.append((fragment["anchor"], next_anchor, previous_zoom, previous_x, previous_y))
            fragment = kd_rm_fragment(next_anchor)
        # A boundary day in an active game opens its own forward fragment.
        if from_game and target in fragment["frontiers"] and target != fragment["anchor"]:
            previous_zoom = kd_rm_fit(fragment)
            previous_x, previous_y = kd_rm_center(fragment, target, previous_zoom)
            trail.append((fragment["anchor"], target, previous_zoom, previous_x, previous_y))
            fragment = kd_rm_fragment(target)
        selected = target if target in fragment["nodes"] else fragment["anchor"]
        scale = max(0.88, min(1.2, zoom)) if zoom else kd_rm_fit(fragment)
        x, y = kd_rm_center(fragment, selected, scale)
        return dict(fragment=fragment, trail=tuple(trail), forward=(), selected=selected, zoom=scale, direction=0, serial=0, detail_serial=0, x=x, y=y)

    def kd_rm_center(fragment, selected, zoom):
        nx, ny = fragment["positions"].get(selected, (0, 0))
        x = max(0.0, min(max(0, fragment["width"]*zoom-1280), (nx+fragment["card_w"]/2)*zoom-640))
        y = max(0.0, min(max(0, fragment["height"]*zoom-824), (ny+fragment["card_h"]/2)*zoom-412))
        return x, y

    def kd_rm_select(key):
        state = renpy.get_screen_variable("nav", screen="roadmap_menu")
        if state is None:
            return
        renpy.set_screen_variable("nav", dict(state, selected=key, detail_serial=state.get("detail_serial", 0)+1), screen="roadmap_menu")
        store.roadmap_selected_node = key
        renpy.restart_interaction()

    def kd_rm_scroll_values():
        return (renpy.get_screen_variable("pan_x", screen="roadmap_menu"), renpy.get_screen_variable("pan_y", screen="roadmap_menu"))

    def kd_rm_capture(state):
        x, y = kd_rm_scroll_values()
        return (state["fragment"]["anchor"], state["selected"], state["zoom"], float(x.value) if x else 0.0, float(y.value) if y else 0.0)

    def kd_rm_apply(state, fragment, trail, forward, selected, zoom, direction, x=0.0, y=0.0):
        nav = dict(fragment=fragment, trail=tuple(trail), forward=tuple(forward), selected=selected, zoom=zoom, direction=direction, serial=state["serial"]+1, detail_serial=state.get("detail_serial", 0)+1, x=x, y=y)
        renpy.set_screen_variable("nav", nav, screen="roadmap_menu")
        # New adjustment instances avoid retaining a stale range from the previous canvas.
        renpy.set_screen_variable("pan_x", ui.adjustment(range=max(1, int(fragment["width"]*zoom)-1280), value=x), screen="roadmap_menu")
        renpy.set_screen_variable("pan_y", ui.adjustment(range=max(1, int(fragment["height"]*zoom)-824), value=y), screen="roadmap_menu")
        store.roadmap_selected_node = selected
        renpy.restart_interaction()

    def kd_rm_advance(key):
        state = renpy.get_screen_variable("nav", screen="roadmap_menu")
        if not state or key not in state["fragment"]["frontiers"]:
            return
        fragment = kd_rm_fragment(key)
        if fragment["nodes"] == state["fragment"]["nodes"] or len(fragment["nodes"]) <= 1:
            return
        captured = kd_rm_capture(state)
        # Restore the clicked boundary as selection when returning.
        captured = (captured[0], key, captured[2], captured[3], captured[4])
        kd_rm_apply(state, fragment, state["trail"]+(captured,), (), key, kd_rm_fit(fragment), 1)

    def kd_rm_back_from(key):
        state = renpy.get_screen_variable("nav", screen="roadmap_menu")
        if state and state["fragment"]["anchor"] == key and state["trail"]:
            kd_rm_back()

    def kd_rm_back():
        state = renpy.get_screen_variable("nav", screen="roadmap_menu")
        if not state or not state["trail"]:
            return
        anchor, selected, zoom, x, y = state["trail"][-1]
        kd_rm_apply(state, kd_rm_fragment(anchor), state["trail"][:-1], (kd_rm_capture(state),)+state["forward"], selected, zoom, -1, x, y)

    def kd_rm_forward():
        state = renpy.get_screen_variable("nav", screen="roadmap_menu")
        if not state:
            return
        if not state["forward"]:
            frontiers = state["fragment"]["frontiers"]
            target = state["selected"] if state["selected"] in frontiers else (frontiers[0] if len(frontiers) == 1 else None)
            if target:
                kd_rm_advance(target)
            return
        anchor, selected, zoom, x, y = state["forward"][0]
        kd_rm_apply(state, kd_rm_fragment(anchor), state["trail"]+(kd_rm_capture(state),), state["forward"][1:], selected, zoom, 1, x, y)

    def kd_rm_zoom(value):
        state = renpy.get_screen_variable("nav", screen="roadmap_menu")
        if not state:
            return
        value = max(0.88, min(1.2, value))
        old = state["zoom"]
        x, y = kd_rm_scroll_values()
        px = max(0.0, (float(x.value)+640.0)*value/old-640.0) if x else 0.0
        py = max(0.0, (float(y.value)+412.0)*value/old-412.0) if y else 0.0
        renpy.set_screen_variable("nav", dict(state, zoom=value), screen="roadmap_menu")
        fragment = state["fragment"]
        renpy.set_screen_variable("pan_x", ui.adjustment(range=max(1, int(fragment["width"]*value)-1280), value=px), screen="roadmap_menu")
        renpy.set_screen_variable("pan_y", ui.adjustment(range=max(1, int(fragment["height"]*value)-824), value=py), screen="roadmap_menu")
        renpy.restart_interaction()

    def kd_rm_node_info(key):
        node = KD_RM_INDEX[key]
        status = roadmap_status(node)
        hidden = not store.roadmap_dev_mode and (status in ("locked", "unknown") or kd_evolution_pending(node))
        if roadmap_is_day(node):
            code = "J%02d" % KD_RM_DAYS[key]
        elif roadmap_is_ending(node):
            code = kd_rm_text("end")
        elif node.get("kind") == "vote":
            code = kd_rm_text("vote")
        elif node.get("kind") == "divergence":
            code = kd_rm_text("choice")
        elif node.get("kind") == "route":
            code = kd_rm_text("route")
        else:
            code = kd_rm_text("event")
        if key in ("route_trade_accepted", "route_trade_rejected"):
            code = kd_rm_text("accepted" if key == "route_trade_accepted" else "rejected")
        title = kd_rm_text("sealed") if hidden else roadmap_card_title(node)
        color = "#536a79" if hidden else {"ending":"#ff7189", "vote":"#e4b96c", "divergence":"#c299ff", "route":"#c299ff"}.get(node.get("kind"), "#65d5e6")
        # Type and discovery are orthogonal: unknown endings stay pink,
        # completed debates stay amber, and completed choices stay violet.
        if roadmap_is_ending(node):
            category = "ending"
        elif node.get("kind") == "vote":
            category = "vote"
        elif node.get("kind") == "scene" and roadmap_is_major_event(node):
            category = "debate"
            code = kd_rm_text("debate")
        elif node.get("kind") in ("route", "divergence"):
            category = "choice"
        else:
            category = "day"
        color = {"ending":"#f48aa8", "vote":"#f4cf85", "debate":"#f4cf85", "choice":"#c8a9ff", "day":"#87e2ee"}[category]
        if hidden and category == "day":
            color = "#8299b1"
        return dict(status=status, hidden=hidden, title=title, code=code, color=color, category=category)

    def kd_rm_local(fr, en, zh, pt):
        return kd_ending_local((fr, en, zh, pt))

    def kd_rm_font(display=False):
        if preferences.language == "chinese":
            return "fonts/SourceHanSansLite.ttf"
        return "fonts/Rajdhani-SemiBold.ttf" if display else "fonts/Barlow-Medium.ttf"

    def kd_rm_local_path(fragment, selected):
        if selected not in fragment["nodes"]:
            return set(fragment["nodes"])
        parents = {}
        for source, target in fragment["edges"]:
            parents.setdefault(target, []).append(source)
        found, queue = set(), [selected]
        while queue:
            key = queue.pop()
            if key not in found:
                found.add(key)
                queue.extend(parents.get(key, ()))
        return found

    def kd_rm_icon(info):
        return "gui/roadmap/icons/roadmap_icon_" + {"ending":"kami", "vote":"vote", "debate":"vote", "choice":"choice", "day":"day"}[info["category"]] + ".png"

    def kd_rm_skin(info):
        return "gui/roadmap/hologram/card_" + info["category"] + ".svg"

    def kd_rm_card_caption(title):
        # Two readable lines, with the original complete title in the details panel.
        limit = 16 if preferences.language == "chinese" else 38
        if len(title) <= limit:
            return title
        text = title[:limit-1]
        if preferences.language != "chinese" and " " in text:
            text = text.rsplit(" ", 1)[0]
        return text + "…"

    KD_RM_DAY_BY_LABEL = {n["label"]: n["id"] for n in ROADMAP_NODES if roadmap_is_day(n) and n.get("label")}
    KD_RM_DAY_NODES = {}
    for _kd_rm_node in ROADMAP_NODES:
        if roadmap_is_day(_kd_rm_node):
            KD_RM_DAY_NODES.setdefault(KD_RM_DAYS[_kd_rm_node["id"]], []).append(_kd_rm_node["id"])

    def kd_rm_track_day(label, abnormal=False):
        key = KD_RM_DAY_BY_LABEL.get(label)
        if key and not getattr(store, "main_menu", False) and not getattr(store, "_in_replay", False):
            store.kd_rm_active_day_node = key

    def kd_rm_saved_script_path():
        # A save predating the day tracker may still be resolved from its
        # active story context. The fallback is defensive, not required for new saves.
        try:
            ctx = renpy.game.context(0)
            stmt = renpy.game.script.lookup(ctx.current)
            return str(stmt.filename).replace(chr(92), "/")
        except Exception:
            return ""

    def kd_rm_day_route_prefix(label):
        match = kd_rm_re.match(r"^_(\d+(?:_\d+)*)(?:_|$)", label or "")
        return match.group(1) if match else None

    def kd_rm_current_target():
        try:
            day = max(0, int(getattr(store, "current_day", 0)))
        except (TypeError, ValueError):
            day = 0
        if day == 0:
            return "day_0"
        candidates = [k for k in KD_RM_DAY_NODES.get(day, ()) if kd_rm_allowed(k)]
        if not candidates:
            # Unknown future/unpublished day: do not fall back to another playthrough.
            return "day_0"
        if len(candidates) == 1:
            return candidates[0]
        tracked = getattr(store, "kd_rm_active_day_node", None)
        if tracked in candidates:
            return tracked
        current = getattr(store, "roadmap_current_node", None)
        if current in KD_RM_INDEX:
            ancestry = roadmap_ancestry(current)
            matching = [k for k in candidates if k in ancestry]
            if len(matching) == 1:
                return matching[0]
        path = kd_rm_saved_script_path()
        filename = path.rsplit("/", 1)[-1].split(".")[0]
        if filename == "tomas_trial_rework":
            nyra = getattr(store, "kd_tomas_verdict", "") == "nyra"
            target = "day_tomas_nyra_%d" % day if nyra else "day_%d_0_1_1_0_1" % day
            if target in candidates:
                return target
        matching = [k for k in candidates if kd_rm_day_route_prefix(KD_RM_INDEX[k].get("label")) == filename]
        if len(matching) == 1:
            return matching[0]
        if day in (4, 5):
            target = "day_%d_%s" % (day, "trade" if getattr(store, "vote1", None) == "OUI" else "statu_quo")
            if target in candidates:
                return target
        # Use only state from the active save, never renpy.seen_label (global).
        for key in reversed(getattr(store, "roadmap_unlocked_nodes", []) or []):
            if key in candidates:
                return key
        # If an older save cannot identify its exact branch, focus the same
        # day's first valid node rather than a later discovered day.
        return next((k for k in candidates if not kd_evolution_pending(KD_RM_INDEX[k])), candidates[0])

# Ren'Py 8.3 uses the single callback; preserve any existing callback.
init 100 python:
    if hasattr(config, "label_callbacks"):
        if kd_rm_track_day not in config.label_callbacks:
            config.label_callbacks.append(kd_rm_track_day)
    else:
        _kd_rm_previous_label_callback = config.label_callback
        def _kd_rm_combined_label_callback(label, abnormal):
            if _kd_rm_previous_label_callback is not None:
                _kd_rm_previous_label_callback(label, abnormal)
            kd_rm_track_day(label, abnormal)
        config.label_callback = _kd_rm_combined_label_callback
